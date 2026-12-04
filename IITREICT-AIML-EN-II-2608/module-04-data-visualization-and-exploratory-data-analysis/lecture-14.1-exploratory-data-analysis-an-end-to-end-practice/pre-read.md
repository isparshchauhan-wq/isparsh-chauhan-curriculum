## <span style="color:#2F7DDE">Exploratory Data Analysis: An End-to-End Practice</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Exploratory Data Analysis: An End-to-End Practice"]
  Q["<b>The Big Question</b><br/><i>How can a set of records become a story worth sharing?</i>"]
  CV["<b>Course use case</b><br/>Turn Delhi rainfall records into a short story about weather."]
  RL["<b>Real-world example</b><br/>A community garden checks its watering log."]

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

Have you ever wondered how a garden team knows where its water goes?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Use**</span> a real set of garden records to follow a question from start to finish.
- <span style="color:#D9660B">**Examine**</span> garden records, fix gaps, group amounts, and show them in a picture.
- <span style="color:#D9660B">**Compare**</span> garden beds to spot patterns and ask questions about them.
- <span style="color:#D9660B">**Write**</span> a short story about what the garden records show and leave uncertain.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Exploratory Data Analysis, End-to-End Workflow.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A garden team writes down water used in each bed. One day, a number is missing. Two entries may describe the same visit. The team wants to plan its next watering day. You can help them ask what the records say before they decide.

<span style="color:#D9660B">**Exploratory data analysis**</span> means looking through records to find patterns and questions.

In this course, you will turn records into pictures and a short account of what you found.

> <span style="color:#2F7DDE">**Think about it:**</span> What could a missing entry hide from the garden team?

---

### <span style="color:#2F7DDE">Community Garden Puzzle</span>

Here is a small made-up slice of the garden's watering log.

| Bed | Water used (litres) |
|:---:|:---:|
| Tomato | 8 |
| Herb | 4 |
| Tomato | 6 |
| Flower | Not recorded |

<span style="color:#D9660B">**What you want to happen:**</span>

- Notice entries that need a closer look.
- See how much water each bed received in the recorded visits.
- Share a clear picture and a short account with the team.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What might you ask before filling the empty entry?
> - What might a picture of the recorded amounts leave out?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What would you check before treating the two Tomato entries as separate visits?**

Hint: Think about what else a visit record could include.

**2. How might you show the team's recorded water use by bed?**

Hint: Think about grouping entries with the same bed name.

**3. What could you tell the team, and what would you still need to ask?**

Hint: Look at both the recorded amounts and the missing entry.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can the garden team trust the story its records tell?**</span>
>
> What would you want to check before sharing that story?
