## <span style="color:#2F7DDE">Introduction to Machine Learning</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Introduction to Machine Learning"]
  Q["<b>The Big Question</b><br/><i>How can past examples help with new ones?</i>"]
  CV["<b>Course use case</b><br/>Estimate house prices from past loans"]
  RL["<b>Real-world example</b><br/>A station plans umbrella loans for tomorrow"]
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

Have you ever wondered how an umbrella station might guess tomorrow's loans?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> details and outcomes in the station's past records.
- <span style="color:#D9660B">**Describe**</span> how past station examples can guide a guess for a new day.
- <span style="color:#D9660B">**Classify**</span> ways to learn from examples, groups, or rewards at the station.
- <span style="color:#D9660B">**Explain**</span> why keeping station records aside helps check a guess on unseen days.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Core concepts of machine learning, supervised learning (regression and classification), unsupervised learning (clustering), reinforcement learning, features, labels, datasets, training and testing sets, models and generalization.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

An umbrella station lends umbrellas to visitors. Too few umbrellas may leave visitors in the rain. Unused umbrellas remain at the station. The attendant records each day's weather and loans. You wonder whether past days can help with a new day.

<span style="color:#D9660B">**Machine learning**</span> means using examples or feedback to help a computer find patterns or make decisions.

In this course, you will consider how patterns can guide a guess for a new example.

> <span style="color:#2F7DDE">**Think about it:**</span> What might make tomorrow unlike the days in the record?

---

### <span style="color:#2F7DDE">The Umbrella Station Puzzle</span>

The attendant records these three days:

| Day and weather | Umbrellas borrowed |
|:----------:|:----------:|
| Monday, sunny | 40 |
| Tuesday, rainy | 25 |
| Wednesday, sunny | 45 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Guess tomorrow’s number of loans.
- Spot days with similar loan counts.
- Adjust a choice after seeing what happens.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Could past loans help you guess a number or a busy day?
> - What could you learn by grouping days or trying choices and observing results?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which details might you use to guess tomorrow's loans?**
Hint: Look at the day and weather in each row.

**2. Which days might belong together?**
Hint: Look for a shared detail or close loan counts.

**3. How could you check a guess for a day you have not looked at?**
Hint: Consider saving one day's record until after making the guess.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can an umbrella station use past days to prepare for a new one?**</span>
>
> What would make you trust its guess?
