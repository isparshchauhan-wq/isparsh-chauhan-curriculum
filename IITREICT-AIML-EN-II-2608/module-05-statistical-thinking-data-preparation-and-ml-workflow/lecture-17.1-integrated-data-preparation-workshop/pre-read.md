## <span style="color:#2F7DDE">Integrated Data Preparation Workshop</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Integrated Data Preparation Workshop"]
  Q["<b>The Big Question</b><br/><i>How can messy records become ready for a fair test?</i>"]
  CV["<b>Course use case</b><br/>Prepare California housing records for a prediction task."]
  RL["<b>Real-world example</b><br/>Prepare a school library's borrowing records."]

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

Have you ever wondered how a library could use old borrowing records to plan ahead?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Demonstrate**</span> how to clean, add relevant details, adjust number ranges, and separate borrowing records for a fair test.
- <span style="color:#D9660B">**Justify**</span> your choices when the library's records are messy.
- <span style="color:#D9660B">**Critique**</span> a peer's choices and give feedback with a reason and suggestion.
- <span style="color:#D9660B">**Build**</span> a ready-to-use set of borrowing records and write down your changes.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Data Preparation Workshop, Applied Practice, Model-Ready Data.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A school library wants to plan the number of books to have ready. Staff have kept a record of past days. One day has no borrowing count. Another appears twice. The team wants to use these records to help predict future demand.

<span style="color:#D9660B">**Data preparation**</span> means getting recorded information ready for a particular use.

In this course, you will practice making and recording choices before using records for prediction.

> <span style="color:#2F7DDE">**Think about it:**</span> How could an unexplained change to a record affect the team's plans?

---

### <span style="color:#2F7DDE">School Library Puzzle</span>

The library's log contains these entries:

| Day | Books borrowed | Students present |
|:---:|:------------:|:----------------:|
| Monday | 120 | 300 |
| Tuesday | — | 280 |
| Wednesday | 140 | 320 |
| Wednesday | 140 | 320 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Make the records clear enough to use.
- Keep a fair way to test the result later.
- Let a teammate understand your choices.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Does the repeated Wednesday entry describe one day or two?
> - What might the number of students present tell you about books borrowed?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What could you ask before deciding what to do with Tuesday's blank?**
Hint: Think about who wrote the record.

**2. How might you set aside records to check a future prediction?**
Hint: Consider what would be known when that prediction is made.

**3. How could you help a peer improve their choice for Wednesday?**
Hint: Name a concern and suggest a question to investigate.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When are the library's records ready to help plan for borrowing?**</span>
>
> How could a teammate check the choices you made along the way?
