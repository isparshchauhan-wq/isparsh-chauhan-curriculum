## <span style="color:#2F7DDE">Modular Programming, File I/O, and API Integration</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Modular Programming, File I/O, and API Integration"]
  Q["<b>The Big Question</b><br/><i>How can a program reuse work and exchange information?</i>"]
  CV["<b>Course use case</b><br/>Save and retrieve a text prompt for a future program."]
  RL["<b>Real-world example</b><br/>Keep a neighbourhood book club's reading list up to date."]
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

Have you ever wondered how a book club keeps its reading list current?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> how a reusable step can help arrange the club's titles.
- <span style="color:#D9660B">**Interpret**</span> a reply containing a requested book title.
- <span style="color:#D9660B">**Use**</span> saved work to read and update the club's list.
- <span style="color:#D9660B">**Check**</span> the reply after sending a new title to the club's list.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Functions and imports; pathlib text read/write; GET and JSON; POST and JSON/response error handling using requests.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your book club keeps a list of titles for its next meeting. A member suggests another book. You want the same steps to arrange each title. You also want to save the list and share updates. A reply may tell you that an update failed.

A <span style="color:#D9660B">**function**</span> means a named set of steps you can use again.

In this course, you will use reusable steps and exchange information between programs.

> <span style="color:#2F7DDE">**Think about it:**</span> How could you tell whether a new title reached the shared list?

---

### <span style="color:#2F7DDE">Book Club List Puzzle</span>

The club has these titles on its list.

| Title | Reader |
|:----------:|:----------:|
| The Blue Umbrella | Asha |
| Matilda | Ravi |
| The Jungle Book | Meera |

<span style="color:#D9660B">**What you want to happen:**</span>

- Arrange each title using the same steps.
- Save the list and read it again later.
- Ask for a title, send an addition, and check the reply.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What might happen if the saved list is missing?
> - How could a reply show that an addition did not work?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which step might you repeat for every title?**
Hint: Think about keeping the list in a consistent order.

**2. Why might the club save a copy of its list?**
Hint: Imagine returning to the list next week.

**3. What would you check after sending a title?**
Hint: A reply might report success or a problem.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can the club keep its list current without repeating every step by hand?**</span>
>
> What could you do when an update does not go through?
