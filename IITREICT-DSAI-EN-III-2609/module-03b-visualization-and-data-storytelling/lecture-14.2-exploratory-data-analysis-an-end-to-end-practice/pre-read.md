## <span style="color:#2F7DDE">Exploratory Data Analysis: An End-to-End Practice</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Exploratory Data Analysis: An End-to-End Practice"]
  Q["<b>The Big Question</b><br/><i>How can a set of records tell a clear story?</i>"]
  CV["<b>Course use case</b><br/>Tell a story from 30 days of shop sales."]
  RL["<b>Real-world example</b><br/>A household checks its recycling log."]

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

Have you ever wondered what your recycling bin holds most often?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> questions that the household's recycling records might answer.
- <span style="color:#D9660B">**Use**</span> real records to correct entries, total materials, and show results in a picture.
- <span style="color:#D9660B">**Compare**</span> totals for paper and plastic and spot patterns worth questioning.
- <span style="color:#D9660B">**Build**</span> a short story about the household's recycling, supported by its records.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Exploratory Data Analysis, Data Storytelling, Narrative.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your household keeps a record of items placed in the recycling bin. One week, a count is missing. Another entry uses a different name for the same material. You want to see what the records can tell you before sharing a finding.

<span style="color:#D9660B">**Exploratory Data Analysis**</span> means checking and examining records to find patterns and questions. In this course, you can turn such findings into a story for other people.

> <span style="color:#2F7DDE">**Think about it:**</span> What might make someone trust a story about these records?

---

### <span style="color:#2F7DDE">The Recycling Log Puzzle</span>

Your household has recorded these items over four weeks.

| Week | Material | Items |
|:----:|:---------|------:|
| 1 | Paper | 8 |
| 2 | Plastic | 5 |
| 3 | paper | 6 |
| 4 | Plastic | — |

<span style="color:#D9660B">**What you want to happen:**</span>

- Check the entries before using them.
- See how the material totals compare in a picture.
- Share one finding and a question it raises.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What could the missing count mean for your comparison?
> - What would you want to check before sharing a picture?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which entries would you check first?**
Hint: Look for a blank count and names that differ.

**2. How might you group the entries to compare materials?**
Hint: Think about what each material name describes.

**3. What would you include in a short story about this log?**
Hint: Consider a finding and something the log cannot yet tell you.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can you turn this log into a story people can trust?**</span>
>
> What question would you keep open for the household?
