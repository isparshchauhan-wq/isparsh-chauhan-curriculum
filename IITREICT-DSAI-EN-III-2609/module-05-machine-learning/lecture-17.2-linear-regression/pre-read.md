## <span style="color:#2F7DDE">Linear Regression</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Linear Regression"]
  Q["<b>The Big Question</b><br/><i>How can a line help estimate an unknown amount?</i>"]
  CV["<b>Course use case</b><br/>Estimate delivery time from distance in kilometres."]
  RL["<b>Real-world example</b><br/>A print shop estimates the cost of a poster order."]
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

Have you ever wondered how a print shop estimates the price of your poster order?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> how a line connects poster count with order cost.
- <span style="color:#D9660B">**Interpret**</span> what a starting amount and changes in cost mean for the shop.
- <span style="color:#D9660B">**Use**</span> one or more order details to fit a line to past prices.
- <span style="color:#D9660B">**Examine**</span> estimates for new orders against their actual costs.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Linear Regression, Coefficients, Prediction.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You ask a print shop for posters. The shop checks its past orders before giving you an estimate. Larger orders may cost more. Colour printing may also change the price. The final bill may differ from the estimate.

<span style="color:#D9660B">**Linear regression**</span> means using a line to estimate an amount from known details.

In this course, you will use past records to make and inspect estimates.

> <span style="color:#2F7DDE">**Think about it:**</span> How could the shop use both poster count and colour printing when estimating a bill?

---

### <span style="color:#2F7DDE">Print Shop Puzzle</span>

The shop records these past poster orders and their total prices.

| Posters | Colour posters | Total price (₹) |
|:-------:|:-------------:|:---------------:|
| 10 | 0 | 150 |
| 20 | 10 | 300 |
| 30 | 20 | 450 |
| 40 | 0 | 450 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Use past orders to estimate a new bill.
- See how order details relate to price.
- Check how close an estimate comes to the final bill.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What might the shop charge before printing any posters?
> - How might the estimate change when more posters use colour?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What pattern do you notice between poster count and price?**
Hint: Compare the first and third orders.

**2. What might change the price besides the number of posters?**
Hint: Look at the colour posters column.

**3. How could you tell whether an estimate was close?**
Hint: Compare it with the final bill.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can past poster orders help estimate a new bill?**</span>
>
> What would you check after the final bill arrives?
