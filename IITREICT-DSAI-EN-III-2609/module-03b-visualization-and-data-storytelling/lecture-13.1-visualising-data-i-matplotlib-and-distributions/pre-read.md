## <span style="color:#2F7DDE">Visualising Data I: Matplotlib and Distributions</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Visualising Data I: Matplotlib and Distributions"]
  Q["<b>The Big Question</b><br/><i>How can a picture help you read a set of numbers?</i>"]
  CV["<b>Course use case</b><br/>Show the spread of 100 test scores."]
  RL["<b>Real-world example</b><br/>Compare bus ride times across five days."]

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

Have you ever wondered why your bus ride takes longer on one day than another?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> what a picture of five bus ride times shows.
- <span style="color:#D9660B">**Use**</span> the five ride times to make different pictures of the data.
- <span style="color:#D9660B">**Apply**</span> a title and labels so a reader can follow the ride times.
- <span style="color:#D9660B">**Compare**</span> views of the ride times to see how the times are spread.
- <span style="color:#D9660B">**Judge**</span> what a picture of the ride times can tell you.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Matplotlib, Distributions, Chart Anatomy.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You ride the bus to school each weekday. You write down how long each ride takes. The times change, and a list makes them hard to compare. A <span style="color:#D9660B">**distribution**</span> means how values are spread across a set of numbers. In this course, you will make pictures that help you see that spread. A clear picture can help you plan when to leave home.

> <span style="color:#2F7DDE">**Think about it:**</span> What might you notice in a picture that is harder to spot in a list?

---

### <span style="color:#2F7DDE">The Bus Ride Puzzle</span>

Your notes show the length of each ride this week.

| Day | Ride time (minutes) |
|:---|---:|
| Monday | 18 |
| Tuesday | 22 |
| Wednesday | 19 |
| Thursday | 27 |
| Friday | 22 |

<span style="color:#D9660B">**What you want to happen:**</span>

- See how the ride time changes by day.
- See where the ride times gather and how far they spread.
- Help a reader tell what the picture measures.

Here is how it might start. You do not need to understand it yet.

```python
import matplotlib.pyplot as plt
plt.plot(["Mon", "Tue", "Wed", "Thu", "Fri"], [18, 22, 19, 27, 22])
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which picture might show the change from day to day?
> - Which picture might show where the times gather?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which day would you check first if you wanted to investigate a long ride?**
Hint: Look for the largest number of minutes.

**2. What words would help a reader know what the numbers measure?**
Hint: Think about the days and the unit of time.

**3. What could five days tell you about your next ride, and what might they leave uncertain?**
Hint: Think about how ride times can change.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a picture tell the story of your bus rides?**</span>
>
> What would you need to show so someone else can read it?
