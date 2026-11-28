## <span style="color:#2F7DDE">Relational Database Management Systems</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Relational Database Management Systems"]
  Q["<b>The Big Question</b><br/><i>How can linked records support both orders and predictions?</i>"]
  CV["<b>Course use case</b><br/>Prepare customer history for a churn prediction model."]
  RL["<b>Real-world example</b><br/>A grocery store tracks orders and plans its next delivery."]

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

Have you ever wondered how a grocery store finds your past orders while taking a new one?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> when linked tables can support predictions from grocery orders.
- <span style="color:#D9660B">**Describe**</span> how a separate store of historical records can support analysis.
- <span style="color:#D9660B">**Compare**</span> recording a new order with studying five years of sales.
- <span style="color:#D9660B">**Examine**</span> ways to make order searches and summaries faster.
- <span style="color:#D9660B">**Check**</span> how a search shortcut affects finding orders and updating them.
- <span style="color:#D9660B">**Design**</span> a prediction record using only information available on its chosen date.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Relational databases for AI; MySQL optimization for AI and analytics; training data and feature design; indexing for query performance; data warehousing; OLAP and OLTP for AI.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your grocery store records each order as it arrives. It also keeps a record for each customer. The owner wants to see purchase history before planning deliveries. The team wants to predict which customers may stop ordering. It must use records that were available when each prediction was made.

A <span style="color:#D9660B">**relational database**</span> means a collection of tables linked through shared values.

In this course, you will consider how linked records can support predictions and analysis.

> <span style="color:#2F7DDE">**Think about it:**</span> How could the store link an order to its customer without repeating every customer detail?

---

### <span style="color:#2F7DDE">Grocery Store Puzzle</span>

The store has these orders in its records.

| Customer | Order date | Order value |
|:--------:|:----------:|:-----------:|
| Asha | 2 May | ₹450 |
| Dev | 8 May | ₹300 |
| Asha | 20 May | ₹600 |
| Mira | 2 June | ₹250 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Find Asha's May orders when she asks about them.
- Record Mira's new order while other customers shop.
- Use past orders to plan a prediction for 1 June.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which records should the store use for a prediction made on 1 June?
> - How might the store find Asha's orders without checking every order?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What shared value could link a customer's record to their orders?**
Hint: Think about a value that stays distinct for each customer.

**2. How could looking across years of sales affect people placing orders now?**
Hint: Both tasks may need the same records at the same time.

**3. What could go wrong if the 1 June prediction used Mira's 2 June order?**
Hint: Consider when that order became known.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can the store keep orders flowing while using their history to make predictions?**</span>
>
> What might the store gain or lose by keeping a separate copy for analysis?
