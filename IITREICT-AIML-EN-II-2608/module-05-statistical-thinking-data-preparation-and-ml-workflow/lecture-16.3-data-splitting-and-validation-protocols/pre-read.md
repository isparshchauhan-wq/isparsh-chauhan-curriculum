## <span style="color:#2F7DDE">Data Splitting and Validation Protocols</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Data Splitting and Validation Protocols"]
  Q["<b>The Big Question</b><br/><i>How can you check a prediction on records it has not seen?</i>"]
  CV["<b>Course use case</b><br/>Keep records apart when predicting house prices."]
  RL["<b>Real-world example</b><br/>A park keeper watches a pond's water level."]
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

Have you ever wondered how a park keeper predicts a pond's water level?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> when a prediction fits familiar pond records but struggles with unseen ones.
- <span style="color:#D9660B">**Explain**</span> why you keep pond records apart when building and checking a prediction.
- <span style="color:#D9660B">**Use**</span> reserved pond records to choose between prediction approaches.
- <span style="color:#D9660B">**Apply**</span> a consistent record separation plan in the pond task and later projects.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Train-Test Split, Validation, Holdout, Overfitting.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A park keeper wants to predict a pond's water level. You look at past measurements together. A prediction rule matches those records closely. But a close match to old records may not work on new days. You want a fair way to check before relying on it.

<span style="color:#D9660B">**Overfitting**</span> means matching the records used to build a rule too closely to predict new records well.

In this course, you will use separate records to make choices and check predictions in projects.

> <span style="color:#2F7DDE">**Think about it:**</span> What could happen if you check a rule only on records used to build it?

---

### <span style="color:#2F7DDE">Pond Puzzle</span>

The keeper notes the pond depth on these past days.

| Day | Depth (cm) |
|:---:|:-----------:|
| Monday | 82 |
| Tuesday | 78 |
| Wednesday | 85 |
| Thursday | 80 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Use past records to build a prediction rule.
- Choose between rules using records kept apart for that choice.
- Save other records for a final check on unseen days.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which records might you keep for each purpose?
> - What might change if you use the final check to choose a rule?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How might you divide the pond records for building and checking a rule?**
Hint: Think about giving each record a purpose before building.

**2. How could reserved records help you choose between two rules?**
Hint: Imagine comparing their predictions with depths on those days.

**3. Why might a rule that matches old days struggle on a new day?**
Hint: Think about details that may not repeat.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can the keeper trust a prediction for a new day?**</span>
>
> What records should stay untouched until the final check?
