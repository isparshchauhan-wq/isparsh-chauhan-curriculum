## <span style="color:#2F7DDE">The Machine Learning Workflow</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>The Machine Learning Workflow"]
  Q["<b>The Big Question</b><br/><i>How can data help us make and check a prediction?</i>"]
  CV["<b>Course use case</b><br/>Predict house prices from past sales."]
  RL["<b>Real-world example</b><br/>A campsite plans for booking cancellations."]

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

Have you ever wondered how a campsite might guess which bookings will be cancelled?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> the steps from a campsite question to checking a prediction.
- <span style="color:#D9660B">**Classify**</span> campsite tasks by whether past answers are available.
- <span style="color:#D9660B">**Explain**</span> how keeping steps together protects a fair check and helps you repeat the work.
- <span style="color:#D9660B">**Build**</span> a sequence that prepares campsite records and makes predictions.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> ML Workflow, scikit-learn workflow, Supervised vs Unsupervised.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your campsite takes bookings for its pitches. Visitors sometimes cancel before they arrive. Staff keep records of bookings and cancellations. They want to plan for bookings that might be cancelled. They also want to spot groups of bookings with similar patterns.

A <span style="color:#D9660B">**machine learning workflow**</span> means a sequence of steps for using data to answer a question and check the result.

In this course, you will connect those steps to work with data.

> <span style="color:#2F7DDE">**Think about it:**</span> How could the campsite check its guess using records it has not already used?

---

### <span style="color:#2F7DDE">Campsite Booking Puzzle</span>

Here are three past bookings from the campsite's records.

| Booking | Nights booked | Cancelled? |
|:---|---:|:---:|
| Pine | 2 | No |
| Oak | 3 | Yes |
| Birch | 2 | Yes |

<span style="color:#D9660B">**What you want to happen:**</span>

- Ask a clear question about future cancellations.
- Use past records to make a guess or find groups.
- Check the guess fairly and repeat the same steps.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What could you predict when past records include cancellation outcomes?
> - What patterns might you find without those outcomes?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What question could the campsite ask before using its records?**

Hint: Think about what staff want to plan.

**2. Which records could you keep aside to check a guess?**

Hint: Consider records the campsite did not use to make the guess.

**3. Why might the campsite save its preparation steps in order?**

Hint: Imagine a second staff member repeating the work.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can the campsite trust a guess about a future cancellation?**</span>
>
> What would you keep separate while checking it?
