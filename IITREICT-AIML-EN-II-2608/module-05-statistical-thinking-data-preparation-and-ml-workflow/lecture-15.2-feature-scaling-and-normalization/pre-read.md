## <span style="color:#2F7DDE">Feature Scaling and Normalization</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Feature Scaling and Normalization"]
  Q["<b>The Big Question</b><br/><i>How can numbers with different sizes share a fair comparison?</i>"]
  CV["<b>Course use case</b><br/>Compare age and income in a prediction task."]
  RL["<b>Real-world example</b><br/>Compare homes by size and travel time."]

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

Have you ever wondered how a home search compares floor space with travel time?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> why floor space can outweigh travel time in a number-based comparison.
- <span style="color:#D9660B">**Apply**</span> two ways to put home measurements on comparable ranges.
- <span style="color:#D9660B">**Compare**</span> situations where changing the ranges helps with those where it may not be needed.
- <span style="color:#D9660B">**Check**</span> that the rules for changing measurements use only the homes set aside for training.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Feature Scaling, Standardization, Normalization, Data Leakage.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You are looking for a home near work. You compare floor space and travel time. Floor space has numbers in the hundreds, while travel time takes only minutes. A search tool may treat the larger numbers as more important. You want both measurements to have a fair chance to matter.

<span style="color:#D9660B">**Feature scaling**</span> means changing the ranges of measurements so their sizes can be compared more fairly.

In this course, you will consider how these choices affect a prediction task.

> <span style="color:#2F7DDE">**Think about it:**</span> Would changing square feet to square metres change which home the tool suggests?

---

### <span style="color:#2F7DDE">Home Search Puzzle</span>

Here are three homes and their measurements.

| Home | Floor space (square feet) | Travel time (minutes) |
|:----:|:-------------------------:|:---------------------:|
| Maple | 600 | 20 |
| Cedar | 900 | 30 |
| Birch | 1200 | 15 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Compare both measurements on a fair footing.
- Keep one home aside to check the search tool later.
- Choose a method suited to the search tool.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Could the larger numbers drown out the smaller ones?
> - Should the home kept aside help set the comparison rules?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which measurement has the larger numbers in the table?**

Hint: Compare the hundreds with the minutes.

**2. How might two ways of changing the ranges give different views of these homes?**

Hint: Think about distance from a middle value and position between the ends.

**3. If Birch is kept aside for a later check, which homes should set the rules?**

Hint: Consider what the tool would know before it sees Birch.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a home search weigh different measurements fairly?**</span>
>
> When might changing their ranges be unnecessary?
