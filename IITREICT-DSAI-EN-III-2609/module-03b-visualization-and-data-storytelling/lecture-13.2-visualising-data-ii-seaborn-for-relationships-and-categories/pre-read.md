## <span style="color:#2F7DDE">Visualising Data II: Seaborn for Relationships and Categories</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Visualising Data II: Seaborn for Relationships and Categories"]
  Q["<b>The Big Question</b><br/><i>How can pictures reveal connections and differences in data?</i>"]
  CV["<b>Course use case</b><br/>Compare test scores and study hours for 30 students."]
  RL["<b>Real-world example</b><br/>Compare watering and growth in a plant log."]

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

Have you ever wondered whether plants given more water grow taller?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> how a picture can show water and growth together in the plant log.
- <span style="color:#D9660B">**Use**</span> a drawing tool to show one or multiple pairs of plant measurements.
- <span style="color:#D9660B">**Compare**</span> plant groups by their growth and by how often each group appears.
- <span style="color:#D9660B">**Justify**</span> a picture choice for a question about the plant log.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Seaborn, Relationships, Categorical Plots.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You care for plants on a sunny windowsill. You record their water, growth, and plant types. You want to spot patterns without reading every row. A <span style="color:#D9660B">**chart**</span> means a picture that shows information. In this course, you will use such pictures to ask questions about data.

> <span style="color:#2F7DDE">**Think about it:**</span> Can one picture answer every question about your plants?

---

### <span style="color:#2F7DDE">The Plant Log Puzzle</span>

Your log records one week of care for four plants.

| Plant | Type | Water (ml) | Growth (cm) |
|:---|:---|---:|---:|
| Fern | Fern | 200 | 2 |
| Mint | Herb | 150 | 3 |
| Basil | Herb | 250 | 4 |
| Ivy | Vine | 200 | 1 |

<span style="color:#D9660B">**What you want to happen:**</span>

- See water and growth together.
- Compare growth across plant types.
- Count plants of each type.

Here is how it might start. You do not need to understand it yet.

```python
import seaborn as sns
sns.scatterplot(data={"water": [200, 150, 250, 200], "growth": [2, 3, 4, 1]}, x="water", y="growth")
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What might each plant look like in a picture of water and growth?
> - How could you show which plant type appears most often?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which plants received the same amount of water?**  
Hint: Look down the water column.

**2. What could you compare between the herb plants?**  
Hint: Look at their growth values.

**3. What question could you ask about plant types?**  
Hint: Think about the number of plants in each type.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a picture help you ask a clearer question about your plants?**</span>
>
> Would the same picture show both growth and the number of plants in each type?
