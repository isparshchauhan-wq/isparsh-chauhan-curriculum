## <span style="color:#2F7DDE">Feature Engineering Strategies</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Feature Engineering Strategies"]
  Q["<b>The Big Question</b><br/><i>What details can help a model learn from records?</i>"]
  CV["<b>Course use case</b><br/>Prepare inputs for a model that estimates house prices."]
  RL["<b>Real-world example</b><br/>A cinema plans seats from its booking records."]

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

Have you ever wondered how a cinema could plan for a busy show?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> why a model needs chosen details from the cinema's records to learn.
- <span style="color:#D9660B">**Apply**</span> ways to create new details from a show date, a booking note, and a ticket count.
- <span style="color:#D9660B">**Use**</span> separate flags and assigned labels to represent show types as numbers.
- <span style="color:#D9660B">**Judge**</span> which new details might help estimate seats needed for a show.
- <span style="color:#D9660B">**Build**</span> a set of show details for a later model-building workflow.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Feature Engineering, Encoding, Categorical Variables, Feature Creation.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You help a cinema plan seats before each show. Its booking log holds dates, notes, ticket counts, and show types. A model needs details it can use to find patterns in those records. <span style="color:#D9660B">**Feature engineering**</span> means creating or changing those details for a model. In this course, you will prepare such details for later model-building work.

> <span style="color:#2F7DDE">**Think about it:**</span> Which parts of a booking might help you plan seats before a show?

---

### <span style="color:#2F7DDE">The Cinema Booking Puzzle</span>

Each row shows a booking recorded before its show.

| Show date | Booking note | Tickets | Show type |
|:---|:---|---:|:---|
| 2026-12-12 | Family outing | 4 | Animation |
| 2026-12-13 | School friends | 3 | Comedy |
| 2026-12-14 | Birthday group | 8 | Animation |
| 2026-12-15 | Evening trip | 2 | Drama |

<span style="color:#D9660B">**What you want to happen:**</span>

- Use the dates, notes, and counts to describe bookings in new ways.
- Make show types available as numbers a model can use.
- Choose details that may help plan seats for future shows.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What could a date or note tell you about a booking?
> - How might you represent each show type using numbers?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What new detail could you make from the date of the family outing?**
Hint: Think about where the date falls in a week.

**2. How could you describe the birthday booking using its note or ticket count?**
Hint: Look for a detail you can tell before the show.

**3. Which booking details would you keep for a future seat estimate?**
Hint: Consider what you can know before a show and why it might matter.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a booking record become a helpful set of model inputs?**</span>
>
> How would you decide which details to keep?
