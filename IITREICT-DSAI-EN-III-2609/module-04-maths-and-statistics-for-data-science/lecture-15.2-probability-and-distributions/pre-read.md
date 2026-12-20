## <span style="color:#2F7DDE">Probability and Distributions</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Probability and Distributions"]
  Q["<b>The Big Question</b><br/><i>How can past patterns help us reason about an uncertain outcome?</i>"]
  CV["<b>Course use case</b><br/>Read a model's 70% chance of a late payment."]
  RL["<b>Real-world example</b><br/>Plan a picnic using a weather log."]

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

Have you ever wondered how a weather forecast helps you plan a picnic?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> familiar patterns that might describe picnic weather records.
- <span style="color:#D9660B">**Interpret**</span> patterns in counts of rainy hours and measurements of rainfall.
- <span style="color:#D9660B">**Explain**</span> what a forecast's 60% chance of rain says about its confidence.
- <span style="color:#D9660B">**Compare**</span> the chance of rain across all days and across cloudy days.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Probability, Conditional Probability, Distributions.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You plan a picnic and look at the sky. Clouds appear, but the rain has not started. You check a forecast before packing a blanket. The forecast gives a chance of rain, not a promise. You wonder if the chance changes when the morning is cloudy.

A <span style="color:#D9660B">**probability**</span> means a number describing how likely an event is.

In this course, you will use such numbers to describe uncertainty in data and model predictions.

> <span style="color:#2F7DDE">**Think about it:**</span> What could past cloudy days tell you about your picnic plans?

---

### <span style="color:#2F7DDE">Picnic Weather Puzzle</span>

Imagine this small weather log from three picnic days.

| Day | Cloudy morning? | Rainy hours | Rainfall (mm) |
|:---:|:---:|:---:|:---:|
| Monday | Yes | 2 | 3.5 |
| Tuesday | No | 0 | 0.0 |
| Wednesday | Yes | 1 | 1.2 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Decide whether to pack a rain cover.
- Notice how rainy hours and rainfall amounts vary.
- Make sense of the forecast before choosing a picnic spot.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How might cloudy mornings change your estimate of rain?
> - Could a longer weather log reveal a familiar pattern?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How would you describe the chance of rain in this small log?**

Hint: Count days with rain and compare them with all three days.

**2. What changes if you look only at cloudy mornings?**

Hint: First find the rows marked Yes.

**3. How might rainy hours and rainfall amounts differ as records?**

Hint: One counts whole hours; the other can include fractions.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How much trust should you place in a forecast for your picnic?**</span>
>
> What could a longer weather record tell you about that forecast?
