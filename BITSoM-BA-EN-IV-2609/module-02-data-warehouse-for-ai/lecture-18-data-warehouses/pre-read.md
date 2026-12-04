## <span style="color:#2F7DDE">Data Warehouses</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Data Warehouses"]
  Q["<b>The Big Question</b><br/><i>How can records from different places help us spot patterns?</i>"]
  CV["<b>Course use case</b><br/>Prepare sales history for an AI demand forecast."]
  RL["<b>Real-world example</b><br/>A community garden plans its next harvest."]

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

Have you ever wondered how a garden decides what to plant next season?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> how a shared home for garden records supports a prediction.
- <span style="color:#D9660B">**Explain**</span> two ways to arrange harvest amounts with their dates and plots.
- <span style="color:#D9660B">**Trace**</span> different orders for gathering and preparing garden records for a prediction.
- <span style="color:#D9660B">**Examine**</span> harvest patterns by date and plot to find clues.
- <span style="color:#D9660B">**Compare**</span> places to keep garden records and consider three online services in theory.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Data warehouse architecture and design principles for AI; dimensional modeling: facts, dimensions, and star/snowflake schemas; ETL/ELT for AI data preparation; OLAP operations and analytical processing for AI insights; data warehouse, data lake, and database trade-offs for AI; Snowflake, BigQuery, and Redshift in theory.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You volunteer at a community garden. One person records harvests in a notebook. Another keeps plot details in a file. You want to plan next season using both records. The team also wants to look back across dates and plots.

A <span style="color:#D9660B">**data warehouse**</span> means a place that brings records together for analysis.

In this course, you will consider how such records can support predictions.

> <span style="color:#2F7DDE">**Think about it:**</span> What might go wrong if the two records describe plots differently?

---

### <span style="color:#2F7DDE">Community Garden Puzzle</span>

The garden team notes these harvests from two plots.

| Date | Plot | Crop | Harvest (kg) |
|:---:|:---:|:---:|---:|
| 1 June | East | Tomato | 4 |
| 1 June | West | Spinach | 2 |
| 8 June | East | Tomato | 6 |
| 8 June | West | Spinach | 3 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Bring the harvest and plot records together.
- Compare harvests across dates and plots.
- Use past harvests to help plan planting.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which details should stay with each harvest amount?
> - When should the team check records for differences?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How could you arrange the garden records to find harvests by plot?**
Hint: Look at the details shared by rows from the same plot.

**2. What would you check before bringing the notebook and file together?**
Hint: Consider how each record names a plot.

**3. What might the team gain or give up by keeping all records in one place?**
Hint: Think about finding information and updating it.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can the garden turn its separate records into a trusted view of past harvests?**</span>
>
> How could that view help the team plan what to plant?
