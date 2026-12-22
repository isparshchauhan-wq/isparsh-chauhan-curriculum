## <span style="color:#2F7DDE">Introduction to Data Science: NumPy and Pandas</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Introduction to Data Science: NumPy and Pandas"]
  Q["<b>The Big Question</b><br/><i>How can we work with a collection of numbers together?</i>"]
  CV["<b>Course use case</b><br/>Compare scores for three sample text responses."]
  RL["<b>Real-world example</b><br/>Track books read in a neighbourhood reading challenge."]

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

Have you ever wondered how a reading challenge can track everyone's progress at once?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> a reader's entry and a column of counts in a table.
- <span style="color:#D9660B">**Describe**</span> how three counts can be arranged and how their positions help you find a value.
- <span style="color:#D9660B">**Explain**</span> how one change can apply to all counts and how a total can summarize them.
- <span style="color:#D9660B">**Use**</span> a condition to select readers and update their recorded counts.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> NumPy shapes, creation, indexing; NumPy vectorization, broadcasting and aggregation; Pandas Series/DataFrame and loc selection; filtering and assignment.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your neighbours start a reading challenge. Each reader reports a count of finished books. You collect the counts in one place. A late report means one count needs a change. You also want to see the group's progress.

A <span style="color:#D9660B">**table**</span> means information arranged in rows and columns.

In this course, you will use collections of values to examine and update information.

> <span style="color:#2F7DDE">**Think about it:**</span> How can you keep each count connected to the right reader?

---

### <span style="color:#2F7DDE">Reading Challenge Puzzle</span>

Here are the counts reported so far.

| Reader | Books finished |
|:------:|:--------------:|
| Asha | 2 |
| Ben | 4 |
| Chen | 3 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Find Ben's count without losing his name.
- Find the group's total and imagine adding one book to every count.
- Select readers above a chosen count and update a late report.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How could you pick one count from the collection?
> - What would change if each reader finished one more book?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How might you arrange the three counts so you can find each one?**
Hint: Think about their order in the table.

**2. How would you find the group's total from the counts?**
Hint: Consider what each reader contributed.

**3. How could you find readers with more than two books and record a new count?**
Hint: Look at each count before choosing which entry to change.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can one collection help you answer questions about the reading challenge?**</span>
>
> How could you change a count while keeping it with the right reader?
