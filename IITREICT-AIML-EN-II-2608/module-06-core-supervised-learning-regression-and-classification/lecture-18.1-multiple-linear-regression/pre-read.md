## <span style="color:#2F7DDE">Multiple Linear Regression</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Multiple Linear Regression"]
  Q["<b>The Big Question</b><br/><i>How can more than one clue help predict a number?</i>"]
  CV["<b>Course use case</b><br/>Predict a test score using two study measures."]
  RL["<b>Real-world example</b><br/>A bakery estimates loaves sold using its daily records."]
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

Have you ever wondered how a bakery guesses its daily loaf sales?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> how two bakery clues can help estimate loaves sold, and what each clue's number means.
- <span style="color:#D9660B">**Describe**</span> why two closely linked bakery clues can make their separate roles hard to read.
- <span style="color:#D9660B">**Compare**</span> a one-clue estimate with a two-clue estimate of loaves sold.
- <span style="color:#D9660B">**Justify**</span> which bakery clues to include without trying every possible set.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Multiple Regression, Coefficients, Multicollinearity.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A baker wants to plan tomorrow's loaves. Past sales offer a starting point. The baker also records visitors and loaves ordered in advance. Those clues may move together on busy days. The baker wants to use them without reading too much into either one.

<span style="color:#D9660B">**Multiple regression**</span> means estimating a number using more than one input.

In this course, you will use such estimates to reason about recorded data.

> <span style="color:#2F7DDE">**Think about it:**</span> What can you learn when two clues tend to rise together?

---

### <span style="color:#2F7DDE">Bakery Puzzle</span>

These fictional daily records show the baker's clues and sales.

| Day | Visitors | Advance orders (loaves) | Loaves sold |
|:---:|:---:|:---:|:---:|
| Monday | 40 | 10 | 35 |
| Tuesday | 60 | 18 | 52 |
| Wednesday | 50 | 14 | 44 |
| Thursday | 70 | 20 | 58 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Estimate tomorrow's loaves sold.
- Consider visitors and advance orders together.
- Explain what each clue adds to the estimate.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How might the estimate change when you add advance orders to visitor counts?
> - What happens to your reading of each clue when both rise together?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which day had the most visitors, and what were its loaf sales?**
Hint: Scan the visitor column and then read across.

**2. How would you compare an estimate using visitors alone with one using both clues?**
Hint: Consider using the same records for both estimates.

**3. Which clues would you keep for tomorrow's estimate, and why?**
Hint: Think about what the baker can know before tomorrow's sales.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**When do two clues tell the baker more than one?**</span>
>
> How might closely linked clues change what the baker can say about each one?
