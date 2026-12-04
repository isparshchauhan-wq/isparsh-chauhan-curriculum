## <span style="color:#2F7DDE">Master Class Probability & Counting: The Mathematics of Uncertainty</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Master Class Probability &amp; Counting: The Mathematics of Uncertainty"]
  Q["<b>The Big Question</b><br/><i>How does a clue change what you expect?</i>"]
  CV["<b>Course use case</b><br/>Read a table of 100 flagged messages."]
  RL["<b>Real-world example</b><br/>Make sense of a screening test result."]

  CUR ==> Q
  Q ==>|&nbsp;Used in the course&nbsp;| CV
  Q ==>|&nbsp;Seen in real life&nbsp;| RL

  classDef currSes fill:#ffe0b2,stroke:#ef6c00,color:#4e342e,stroke-width:3px
  classDef ask fill:#e3f2fd,stroke:#1565c0,color:#0d47a1,stroke-width:3px
  classDef val fill:#e8f5e9,stroke:#2e7d32,color:#1b5e20

  class CUR currSes
  class Q ask
  class CV,RL val

  linkStyle default stroke-width:3px
```

---

### <span style="color:#2F7DDE">What You'll Learn</span>

Have you ever wondered what a positive screening result can tell you?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the possible results and groups in a screening table, and express a chance as a ratio.
- <span style="color:#D9660B">**Explain**</span> how a positive result changes the group you look at, compared with counting two facts together.
- <span style="color:#D9660B">**Calculate**</span> chances for either of two groups and for one group given another from a table.
- <span style="color:#D9660B">**Solve**</span> a screening example using the test results and disease counts.
- <span style="color:#D9660B">**Trace**</span> each step from the definition of a chance given a result to a rule for reversing it.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Sample spaces, events and probability ratios; unions and conditional probability; joint and conditional probability; deriving and applying Bayes' theorem.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Imagine you receive a positive result from a screening test. You wonder what the result says about your health. A test can give a positive result even when a person does not have the disease. The disease may also be rare among people taking the test. The test result and the number of people with the disease both matter.

A <span style="color:#D9660B">**probability**</span> means a number describing how likely something is to happen.

In this course, you will use counts to reason about uncertain results.

> <span style="color:#2F7DDE">**Think about it:**</span> Does a positive result mean the disease is certain?

---

### <span style="color:#2F7DDE">The Screening Test Puzzle</span>

Imagine 10,000 people take a test; the table shows their results and disease status.

| Disease status | Test result | People |
|:---|:---|---:|
| Has disease | Positive | 90 |
| Has disease | Negative | 10 |
| No disease | Positive | 990 |
| No disease | Negative | 8,910 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Count all possible people in the table.
- Find the people with a positive result or the disease.
- Find how often disease occurs among those with a positive result.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which people belong in both the disease group and the positive-result group?
> - How would you change the group you count after seeing a positive result?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How would you count people who have the disease or a positive result?**
Hint: Look for people who appear in both groups.

**2. Which people would you count when looking only at positive results?**
Hint: Find both rows marked positive.

**3. How could you compare a positive result among people with the disease with disease among positive results?**
Hint: Consider which group you start with in each question.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How much should a positive result change your expectation?**</span>
>
> How might the rarity of the disease affect your answer?
