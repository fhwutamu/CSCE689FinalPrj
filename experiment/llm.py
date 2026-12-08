"""Model client: Ollama's chat API with an on-disk response cache.

Every request is keyed by its full payload (model, messages, temperature,
seed, token limit), so re-running a stage after an interruption replays
finished calls from the cache instead of hitting the model again.
"""
import hashlib
import json
import re
import sqlite3
import threading
import time
import urllib.error
import urllib.request

# Gemma 4 emits a (possibly empty) thought block before the answer; the
# runtime normally strips it, this is a second line of defence.
THOUGHT = re.compile(r"<\|channel>thought.*?<channel\|>", re.S)


class LLM:
    def __init__(self, model, host="http://localhost:11434", cache_path=None,
                 num_ctx=8192, timeout=900):
        # Several comma-separated hosts (one server per GPU) are used in turn.
        self.hosts = [h.strip().rstrip("/") for h in host.split(",") if h.strip()]
        self.model, self.num_ctx, self.timeout = model, num_ctx, timeout
        self._lock = threading.Lock()
        self._turn = 0
        self._db = None
        if cache_path:
            self._db = sqlite3.connect(str(cache_path), check_same_thread=False)
            self._db.execute("CREATE TABLE IF NOT EXISTS calls (key TEXT PRIMARY KEY, value TEXT)")
            self._db.commit()

    def _post(self, payload):
        with self._lock:
            host = self.hosts[self._turn % len(self.hosts)]
            self._turn += 1
        req = urllib.request.Request(
            host + "/api/chat", data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.load(resp)

    def chat(self, messages, temperature=0.0, seed=0, max_tokens=400):
        """Return (text, usage). usage has prompt/completion tokens, seconds, cached."""
        payload = {
            "model": self.model, "messages": messages, "stream": False, "think": False,
            "options": {"temperature": temperature, "seed": seed,
                        "num_predict": max_tokens, "num_ctx": self.num_ctx},
        }
        key = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()
        if self._db is not None:
            with self._lock:
                row = self._db.execute("SELECT value FROM calls WHERE key=?", (key,)).fetchone()
            if row:
                value = json.loads(row[0])
                return value["text"], dict(value["usage"], cached=True)

        start = time.time()
        failure = None
        for attempt in range(5):
            try:
                data = self._post(payload)
                break
            except urllib.error.HTTPError as err:
                body = err.read().decode(errors="replace")
                failure = f"HTTP {err.code} {body[:300]}"
                if err.code == 400 and "think" in body and "think" in payload:
                    payload.pop("think")          # runtime without a thinking switch
                    continue
                if "repeat limit" in body:
                    # The model fell into a loop and the server cut it off. That is
                    # an output of the model, not an outage: record it as empty.
                    data = {"message": {"content": ""}, "aborted": True}
                    break
            except (urllib.error.URLError, TimeoutError) as err:
                failure = f"server unreachable ({', '.join(self.hosts)}): {err}"
            time.sleep(2 * (attempt + 1))
        else:
            raise RuntimeError(f"model call failed: {failure}")
        text = THOUGHT.sub("", data.get("message", {}).get("content", "")).strip()
        usage = {"prompt_tokens": data.get("prompt_eval_count", 0),
                 "completion_tokens": data.get("eval_count", 0),
                 "seconds": round(time.time() - start, 3)}
        if data.get("aborted"):
            usage["aborted"] = True
        if self._db is not None:
            with self._lock:
                self._db.execute("INSERT OR REPLACE INTO calls VALUES (?, ?)",
                                 (key, json.dumps({"text": text, "usage": usage})))
                self._db.commit()
        return text, dict(usage, cached=False)
