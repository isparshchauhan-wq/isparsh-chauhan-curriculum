## <span style="color:#2F7DDE">The ML Workflow and Problem Framing</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>The ML Workflow and Problem Framing"]
  Q["<b>The Big Question</b><br/><i>How can you trust a prediction before using it?</i>"]
  CV["<b>Course use case</b><br/>Predict whether a parcel will arrive late."]
  RL["<b>Real-world example</b><br/>A household plans tomorrow's electricity use."]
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

Have you ever wondered how a household could guess tomorrow's electricity use?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> why a fair final check helps you trust the household's guess.
- <span style="color:#D9660B">**Determine**</span> what number the household should predict from its planning question.
- <span style="color:#D9660B">**Plan**</span> separate groups of past days for learning, choosing and a final check.
- <span style="color:#D9660B">**Design**</span> a way to measure success before the household starts making predictions.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> ML Workflow, Problem Framing, Success Metrics, Data Splits.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A household wants to plan tomorrow's electricity use. A low guess can leave too little in its daily budget. A high guess can leave less money for other needs. The family has a record of earlier days and wants a guess for tomorrow. You can help decide what to predict and how to judge the guess.

A <span style="color:#D9660B">**target**</span> means the answer you want to predict.

In this course, you will practise turning a practical question into a prediction you can check.

> <span style="color:#2F7DDE">**Think about it:**</span> What would make the family trust a guess for a day that has not happened yet?

---

### <span style="color:#2F7DDE">The Household Electricity Puzzle</span>

The household recorded its electricity use on these past days.

| Day | Electricity used (units) |
|:---:|:-----------:|
| Monday | 42 |
| Tuesday | 36 |
| Wednesday | 48 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Pick one clear number to predict for tomorrow.
- Agree on how to judge a guess before making it.
- Check the guess using days kept apart from earlier choices.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Would a guess that misses by two units help the family plan?
> - What could go wrong if tomorrow's electricity use was known while making tomorrow's guess?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What answer should the household try to predict for tomorrow?**

Hint: Look at the number the family needs for planning.

**2. How could the family decide whether a guess is close enough?**

Hint: Think about the household's daily budget.

**3. How could you use past days to learn, choose and make a final check?**

Hint: Consider keeping separate days for each job.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can the household know whether its guesses will work on a new day?**</span>
>
> What information should stay hidden until the final check?
