## <span style="color:#2F7DDE">Simple Linear Regression</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Simple Linear Regression"]
  Q["<b>The Big Question</b><br/><i>How can one number help us estimate another?</i>"]
  CV["<b>Course use case</b><br/>Estimate house price from floor area."]
  RL["<b>Real-world example</b><br/>A flower stall estimates sales from passing visitors."]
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

Have you ever wondered how a flower seller guesses how much to expect from a busy day?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> how a line connects visitor counts with the stall's sales.
- <span style="color:#D9660B">**Interpret**</span> what the line's starting value and rate of change mean for the seller.
- <span style="color:#D9660B">**Use**</span> a Python tool to fit a line to the stall's records.
- <span style="color:#D9660B">**Estimate**</span> sales for a new visitor count.
- <span style="color:#D9660B">**Examine**</span> differences between estimated and actual sales.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Linear Regression, Slope, Intercept, Prediction.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A flower seller counts visitors passing the stall each morning. The seller also records how much the stall earns. Busy mornings seem to bring more sales. But the amount changes from day to day. The seller wants a starting point for planning.

<span style="color:#D9660B">**Linear regression**</span> means using a line to describe a relationship between numbers.

In this course, you will use a line to make estimates from recorded data.

> <span style="color:#2F7DDE">**Think about it:**</span> Could one line capture every day's sales exactly?

---

### <span style="color:#2F7DDE">Flower Stall Puzzle</span>

The seller keeps these morning records:

| Visitors passing the stall | Sales (rupees) |
|:--------------------------:|:--------------:|
| 20 | 400 |
| 30 | 550 |
| 40 | 650 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Use the records to draw a line.
- Estimate sales for a new visitor count.
- Compare the estimate with the actual sales.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What might the line show if more visitors passed the stall?
> - What might the line show when no visitors pass?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What pattern do you notice as visitor counts rise?**
Hint: Compare the first and last rows.

**2. What might make an estimate differ from the actual sales?**
Hint: Not every visitor buys flowers.

**3. How could the seller check an estimate for a new morning?**
Hint: Save the sales amount recorded that morning.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How much can one visitor count tell the seller about sales?**</span>
>
> What would you look for when the estimate misses?
