## <span style="color:#2F7DDE">Machine Learning with Scikit-Learn and Visualization</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Machine Learning with Scikit-Learn and Visualization"]
  Q["<b>The Big Question</b><br/><i>How can past records help us make and check predictions?</i>"]
  CV["<b>Course use case</b><br/>Compare two kinds of prediction from a table."]
  RL["<b>Real-world example</b><br/>A bakery plans its bread for tomorrow."]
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

Have you ever wondered how a bakery guesses tomorrow's bread sales?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> the clues and the result to predict in a bread sales record.
- <span style="color:#D9660B">**Explain**</span> why you keep bread records aside to check a prediction.
- <span style="color:#D9660B">**Interpret**</span> pictures of bread records and predictions.
- <span style="color:#D9660B">**Apply**</span> a consistent preparation process to numbers and day types in bread records.
- <span style="color:#D9660B">**Compare**</span> predictions of bread counts and sell-out choices using records kept aside.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Estimator API workflow, features and targets, train/test splitting; StandardScaler, OneHotEncoder, ColumnTransformer and Pipeline; LinearRegression and LogisticRegression with held-out metrics; Matplotlib Figure/Axes and Seaborn plots.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A baker writes down each day's bread sales. The day type and loaves baked also go into the record. Tomorrow's sales are still unknown. The baker wants enough bread without making too much. A <span style="color:#D9660B">**prediction**</span> means a guess about an unknown result, based on available clues. In this course, you will use records to make and check such guesses.

> <span style="color:#2F7DDE">**Think about it:**</span> How could the baker check a guess before relying on it?

---

### <span style="color:#2F7DDE">The Bakery Puzzle</span>

These invented records show three days at the bakery.

| Day | Day type | Loaves baked | Loaves sold | Sold out? |
|:---:|:--------:|:------------:|:-----------:|:---------:|
| Monday | Weekday | 30 | 25 | No |
| Saturday | Weekend | 40 | 40 | Yes |
| Tuesday | Weekday | 35 | 32 | No |

<span style="color:#D9660B">**What you want to happen:**</span>

- Guess tomorrow’s loaf sales.
- Guess whether tomorrow's bread will sell out.
- See how the guesses compare with later records.

Here is how it might start. You do not need to understand it yet.

```python
loaves_sold = [25, 40, 32]
print(loaves_sold)
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What clues could you use before tomorrow begins?
> - How might a picture reveal a pattern in these records?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which column could help you guess a bread count?**

Hint: Look for a clue the baker knows before selling starts.

**2. Which records could you keep aside to check a guess?**

Hint: Think about records the guess has not seen.

**3. How might you picture bread sold on each day?**

Hint: Think about what each mark in a picture could stand for.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How much trust should the baker place in a prediction?**</span>
>
> What would you want to see before using it tomorrow?
