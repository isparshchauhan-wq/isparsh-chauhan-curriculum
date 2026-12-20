## <span style="color:#2F7DDE">Math Foundations for Data Science</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Math Foundations for Data Science"]
  Q["<b>The Big Question</b><br/><i>How can numbers help us compare choices?</i>"]
  CV["<b>Course use case</b><br/>Compare two numerical descriptions of a text."]
  RL["<b>Real-world example</b><br/>Find a matching walking route."]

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

Have you ever wondered how an app finds a walk like your favourite one?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> comparisons of number lists in future work with machine learning and word representations.
- <span style="color:#D9660B">**Explain**</span> when changing route numbers can make comparisons clearer.
- <span style="color:#D9660B">**Describe**</span> a route's two numbers as a location and a direction.
- <span style="color:#D9660B">**Apply**</span> changes to route numbers, including shrinking large gaps and reversing that change.
- <span style="color:#D9660B">**Calculate**</span> a measure of likeness between two route descriptions.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Transformations, Scaling, Logs, Vectors, Similarity.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You want a new walk that feels like your favourite route. An app records distance and climbing height for each walk. The numbers use different units and can have wide gaps. You want both features to play a fair part in a comparison. A <span style="color:#D9660B">**vector**</span> means an ordered list of numbers that can describe a point or direction. In this course, you will meet number lists when comparing descriptions of words and other data.

> <span style="color:#2F7DDE">**Think about it:**</span> How might the units affect which walk the app suggests?

---

### <span style="color:#2F7DDE">Walking Route Puzzle</span>

Here are three walks recorded by the app.

| Walk | Distance (km) | Climb (m) |
|:---|---:|---:|
| Lake | 2 | 20 |
| Hill | 4 | 80 |
| Park | 4 | 40 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Compare walks without letting units decide the result.
- Notice walks with similar proportions of distance and climb.
- Handle a climb number that becomes much larger than the rest.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How could you change the numbers while keeping their order?
> - How might you undo a change to a number?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which walk looks most like Lake to you?**
Hint: Look at both columns before choosing.

**2. How could you mark each walk on a sheet of graph paper?**
Hint: Give each column its own axis.

**3. What might change if distance were written in metres?**
Hint: The walks themselves stay the same.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can numbers capture what makes two walks alike?**</span>
>
> Would your answer change if you cared more about climbing than distance?
