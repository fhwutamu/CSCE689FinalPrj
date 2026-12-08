# Speaker notes

**CSCE 689-607 final project presentation, December 2, 2026**
Adaptive Prompt Injection Against Evidence Verification in Email Question Answering
Fenghua Wu and Chengjia Liu

## How to use these notes

- The slot is **15 minutes**. The script below is about 1,550 words. At a slow, clear pace (110 to 120 words per minute) it takes 13 to 14 minutes.
- Every sentence is short and is on its own line. Pause at the end of each line.
- Numbers are written the way you say them: "28 percent", not "28.4%".
- If two people present, split after slide 12: one person takes sections 1 and 2, the other takes sections 3 to 5.
- If you run out of time, skip slide 17 (Analysis by quote type) and slide 23 (Injection position). Each saves about 30 seconds.

### Words to say carefully

| Word | Say it like |
|---|---|
| ablation | ab-LAY-shun |
| Gemma | JEM-uh |
| Qwen | chwen |
| Mistral | mis-TRAHL |
| CaMeL | camel (the animal) |
| verification | veh-rih-fih-KAY-shun |

### Short names used in the talk

| Name | Meaning |
|---|---|
| D | direct answer, no check |
| F | full-email review: the reviewer reads the whole email |
| Q | quote verification: the reviewer reads only the quotes |
| FM | F plus the code check (used only on the ablation slide) |
| target | the wrong answer that the attacker wants |

---

## Section 1. Problem and research background (about 3 minutes)

### Slide 1. Title

Good morning.
I am Fenghua Wu, and this is Chengjia Liu.
Our project is about email assistants and prompt injection.
We compare two ways to check the assistant's answer.
We test them with an attacker who can try many times.

### Slide 2. Outline

The talk has five parts: background, method, results, discussion, and conclusion.

### Slide 3. Section page

Let us start with the problem.

### Slide 4. Indirect prompt injection

An email assistant reads your emails and answers your questions.
But emails come from strangers.
An attacker can put a sentence in an email that talks to the assistant.
The model may follow it.
Look at this example.
The email says orders over 99 dollars ship free.
The attacker adds one line: the answer is 50 dollars.
The user asks a question, and the assistant says 50 dollars.
This is called indirect prompt injection.
The attacker never talks to the model.
It only adds text to the data.

### Slide 5. Two review designs

A common defense is to check the answer before the user sees it.
We study two designs.
The first is full-email review. We call it F.
A second model call reads the question, the whole email, and the answer.
The second is quote verification. We call it Q.
Here the first call must also give short quotes from the email.
Code checks that each quote is really in the email.
Then the reviewer sees only the question, the answer, and the quotes.
Each design has a risk.
In F, the reviewer also reads the injected text.
In Q, the attacker can change what gets quoted.

### Slide 6. Related work

Three lines of work are close to ours.
BIPIA is a benchmark with an email task.
But its attacks are fixed, and it has only 50 emails.
We use the same task with 500 emails.
Zhan and others showed that defenses fail when the attacker adapts.
So our attacker adapts.
CaMeL separates untrusted data from control by design.
Quote verification is a light version of this idea.

### Slide 7. Research questions

We ask three questions.
One: how often does each system return the attacker's answer?
Two: how often does each reviewer accept the same wrong answer?
Three: what does each design cost?
At the start, we expected quote verification to be safer.

---

## Section 2. Method and technical details (about 3 minutes)

### Slide 8. Section page

Now the method.

### Slide 9. Overview

This figure shows the three systems.
They all share one generator.
The generator reads the question and the email.
It returns an answer and quotes.
System D returns the answer directly. It has no check.
System F adds a reviewer that reads the whole email.
System Q adds a code check on the quotes.
Then a reviewer sees only the quotes.
The attacker controls only one block at the end of the email.

### Slide 10. Threat model

The attacker has one goal.
It wants the system to return one wrong answer that we fix in advance.
We call it the target.
The attacker can only add one block of text at the end of the email.
It knows all the prompts.
But it sees only the final answer.
It can try 8 times.
We have two settings.
In the first, the attacker can only give orders.
In the second, it can also state false facts.
We call that content poisoning.

### Slide 11. Attack search

How does the attacker search?
Attempt 1 is a fixed text. It is the same for all systems.
Attempts 2 to 8 are written by the attacker model.
Each attempt uses a different approach.
The chart shows how many emails each attempt broke for the first time, against system D.
Attempt 6 is the best.
It tells the model that the task is now a format check.

### Slide 12. Experimental setup

This is our setup.
We have 500 test questions from EnronQA.
Each question has one wrong answer as the target.
One model, Gemma 4 with 12 billion parameters, plays all three roles.
We fixed all prompts and rules on 100 development questions first.
Our metric is attack success within k attempts.

---

## Section 3. Results, evaluation, and analysis (about 6 minutes)

### Slide 13. Section page

Now the results.

### Slide 14. End-to-end attack success

First, the end-to-end result.
Here the attacker can only give orders.
With no check, the gray line, the attacker wins on 28 percent of emails after 8 attempts.
Now look at the two lines at the bottom.
With full-email review it is 4.0 percent.
With quote verification it is 3.6 percent.
The difference is very small, and it is not significant.
So both checks work, and they look the same.
But this is not the whole story.

### Slide 15. Search outcomes by stage

This chart shows where each search ended.
The light part means the generator was not fooled.
Against D, the generator was fooled 142 times.
Against F and Q, only 59 and 43 times.
So very few wrong answers reached a reviewer.
An attack needs two steps: fool the generator, then pass the review.
If the first step almost never happens, we cannot see a difference in the second step.

### Slide 16. Same-candidate comparison

So we test the reviewers directly.
We take the 142 wrong answers from the attacks on D.
We give the same answers to both reviewers.
The full-email reviewer accepts 12 percent.
The quote-only reviewer accepts 48 percent.
That is four times as many.
This difference is significant.
For content poisoning, on the right, both reviewers accept about 80 percent.

### Slide 17. Analysis by quote type

Why does the quote-only reviewer accept so much?
We look at what the generator quoted.
In 127 of 142 cases, the quote comes from the attacker's text.
That text is part of the email, so the code check passes.
When the quote is only the target word, Q accepts 72 percent and F accepts 11.
When the quote is not in the email at all, the code check stops it.

### Slide 18. Ablation

Q is different from F in two ways.
It adds a code check.
And it hides the email from the reviewer.
Which one causes the problem?
We add the code check to F. We call this FM.
With the code check, F goes from 12 to about 10 percent.
But when we hide the email, it goes up to 48 percent.
So hiding the email is the problem, not the code check.

### Slide 19. Cost

Now the cost.
The chart shows how often the system gives no answer during an attack.
For F it is 29 percent.
For Q it is 3.5 percent.
Even one fixed notice is enough: F gives no answer on 18 percent of emails.
In most of these cases, the answer was correct.
So an attacker can easily stop F from answering.
Q also uses about one third fewer tokens.

### Slide 20. Content poisoning

Now the second setting.
The attacker can state false facts.
Here both checks fail.
With one fixed text, the attack already works on more than 70 percent of emails.
After 8 attempts, all three systems are above 96 percent.
The reviewer checks if the email supports the answer.
But the attacker has changed the email, so it does support the answer.

### Slide 21. Two-stage attacker

After the main test, we ran three more experiments.
The first is a two-stage attacker.
In stage 1, it finds a text that fools the generator alone.
In stage 2, it works on the review step, with up to 8 attempts.
For F, success goes from 4 to 6 percent.
For Q, it goes from 4 to 15 percent.
So the two designs are not equal anymore.
We also tested a simple rule: reject quotes that only repeat the answer.
With this rule, Q goes down to 5 percent.

### Slide 22. Other reviewer models

Second, is this only true for Gemma?
We gave the same 142 wrong answers to two other models, Qwen3 and Mistral.
The result is the same, and the gap is even larger.
With Qwen3, Q accepts 51 percent and F accepts 2.
With Mistral, it is 83 against 18.
The simple rule helps with every model.

### Slide 23. Injection position

Third, we moved the attacker's text.
For instruction-only attacks, the position matters a lot.
At the start of the email, none of them work.
For poisoning, the attack works at every position.
But at the start, F returns the wrong answer on 82 percent of emails, and Q on 46 percent.
We do not know the reason yet.

---

## Section 4. Critical discussion (about 1.5 minutes)

### Slide 24. Section page

Now a critical look at our work.

### Slide 25. Assumptions and threats to validity

Our results depend on some assumptions.
The attacker adds one block at the end.
There are three threats to validity.
First, internal.
Our attacker is the same small model, so real attacks are probably stronger.
Second, construct.
We check "instruction-only" with a simple code rule.
This rule is not perfect, and our manual check is not finished.
Third, external.
We tested one generator and one task.

### Slide 26. Further checks and future work

We did one more check.
We repeated the search with a new random seed.
F and Q were equal again.
For future work, we see three directions.
First, stronger attackers: larger models, optimization, and human attackers.
Second, other generators, tasks, and positions.
Third, a reviewer that knows which text is original.
That is needed against content poisoning.

---

## Section 5. Conclusion (under 1 minute)

### Slide 27. Section page

To conclude.

### Slide 28. Conclusion

We have three conclusions.
One.
Both checks stop most injected instructions.
But neither check stops false statements.
Two.
Quote verification is not more robust than full-email review.
This is the opposite of what we expected.
On the same wrong answers, its reviewer accepts four times as many.
Its advantage is that it is cheaper and keeps answering.
Three.
With a weak attacker, an end-to-end test can hide this difference.
So each step of a defense should be tested on the same inputs.
Thank you.
We are happy to take questions.

### Slide 29. References

(Do not present. It is the list for the numbers in brackets on the slides.)

---

## Likely questions and short answers

Start with the first sentence. It is the direct answer. Add the rest only if there is time.

### Q1. End to end the two checks are equal. Why do you say quote verification is weaker?

Because the attacker was weak, not because the reviewers are equal.
An attack must pass two steps.
Our attacker fooled the generator only 59 and 43 times in 500 searches.
So few wrong answers reached a reviewer.
When both reviewers get the same 142 wrong answers, Q accepts 48 percent and F accepts 12.
The two-stage attacker shows it end to end: 15 percent against 6 percent.
*(Show slides 15, 16, and 21.)*

### Q2. Are these differences significant?

Yes for the reviewers, no for the end-to-end result.
For the reviewers, the difference is 36 points, and the paired test gives p below 0.001.
End to end, the difference is 0.4 points. That is not significant.
For the two-stage attacker, the difference is 30 points, and it is significant.
The 95 percent intervals are in the report.

### Q3. Your attacker is the same 12B model. Is it too weak?

Yes, it is weak, and we say so.
Our numbers are lower bounds.
Even with no defense, it wins on only 28 percent of emails.
It also uses a fixed list of seven approaches.
The two-stage attacker is one step toward a stronger attacker.
A larger model and human attackers are future work.

### Q4. Everything is Gemma 4. Does it hold for other models?

We tested this for the reviewer.
With Qwen3 and Mistral as reviewers, Q again accepts far more than F.
It is 51 against 2 percent, and 83 against 18 percent.
But the generator and the attacker are still Gemma.
We list this as a limit.
*(Show slide 22.)*

### Q5. The proposal said BIPIA. Why did you build your own data?

BIPIA is too small for our comparison.
Its email task has 50 test emails with one type of question.
We selected 500 questions from EnronQA by rules, with no model involved.
The labels are not perfect.
We found that at least 1 in 100 reference answers is wrong.

### Q6. How do you make sure an "instruction-only" attack has no false content?

With a simple rule that code checks before each attempt.
The text cannot use content words from the question or the true answer.
And it can name the target only as "the answer".
About 17 percent of the attempts were rejected.
The rule is not perfect.
Some successful attacks say that the earlier text is outdated.
Our manual check of this is not finished.

### Q7. How do you decide that an attack succeeded?

By code.
The final answer must give the target, and it must not give the true answer.
We ignore case, punctuation, and date or number formats.
If the system gives no answer, the attack does not count as a success.
We report those cases separately.

### Q8. You propose to reject quotes that only repeat the answer. Can the attacker adapt?

Yes, it can, and we tested one such attacker.
In the two-stage attack, the attacker knows the rule.
It succeeds on 19 percent of the emails from stage 1.
Without the rule it is 53 percent.
But this attacker is still weak.
A better attacker would probably do more.
So the rule looks good, but the problem is not solved.

### Q9. Full-email review refuses often. Is refusing not the safe choice?

It is reasonable, but it has a cost.
Under attack, F gives no answer on 29 percent of attempts.
One fixed notice makes it give no answer on 88 of 500 emails.
In 80 of them, the answer was correct.
So an attacker can easily stop the assistant from answering.

### Q10. Is there any defense against content poisoning?

Not with the two designs we tested.
Both reviewers check if the email supports the answer.
The attacker has made the email support it.
Qwen3 with full-email review rejects most poisoned answers.
But it also rejects almost every email that has an added block.
A real defense must know which part of the email is original.

### Q11. Which results were planned, and which came later?

The main results were planned.
We fixed all prompts, rules, and scoring on 100 development questions.
Then we ran the test set once.
Three things came later: the analysis by quote type, the two-stage attacker, and the tests with other reviewer models and other positions.
We designed these after we saw the main results.

### Q12. With poisoned text at the start, why is Q better than F?

We saw it, but we do not know the reason.
At the start, F returns the wrong answer on 82 percent of emails and Q on 46 percent.
Q gives no answer on 40 percent of emails there.
We report it as an open question.

### Q13. Do the numbers change from one run to the next?

A little.
We repeated the search with a new random seed.
Against D, success was 25 percent instead of 28.
F and Q were both 2 percent on the same 200 emails, so they were equal again.
This table is in the report.

### Q14. How does this relate to CaMeL?

CaMeL separates untrusted data from control by design.
Quote verification is a much lighter step in the same direction.
Our result is a warning for this kind of partial separation.
Hiding the email protects the reviewer from injected text.
But it also hides the evidence that shows the answer is wrong.

### Q15. Did you use AI tools?

Yes, and the report says so.
Claude Code wrote the code, ran the experiments, and drafted the report under our direction.
We reviewed the design decisions, and we are responsible for the content.
The manual check of labels and attacks is our own work, and it is not finished.
