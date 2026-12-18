## <span style="color:#2F7DDE">Control Flow and Data Structures</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Control Flow and Data Structures"]
  Q["<b>The Big Question</b><br/><i>How can a program make choices as it works through a collection?</i>"]
  CV["<b>Course use case</b><br/>Check three prompts before choosing which to keep."]
  RL["<b>Real-world example</b><br/>Sort a queue of songs for a community dance."]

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

Have you ever wondered how a music queue can skip a song and keep playing?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> how a choice changes when a song meets a rule.
- <span style="color:#D9660B">**Use**</span> repeated steps to visit songs and track their positions.
- <span style="color:#D9660B">**Determine**</span> when to skip a song or stop checking the queue.
- <span style="color:#D9660B">**Demonstrate**</span> how to change a song collection and select part of it.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Boolean expressions and conditional logic; loops and iteration with for, while, range(), and enumerate; break and continue; lists, mutability, slicing, and list methods.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You help plan music for a community dance. Guests suggest songs before the event. You check each song against the time left. One song is unavailable, so you skip it. The queue may also change when a guest adds a request.

A <span style="color:#D9660B">**list**</span> means an ordered collection of items that you can change.

In this course, you can use these choices and repeated steps to work through collections.

> <span style="color:#2F7DDE">**Think about it:**</span> How could the queue change without checking every song again?

---

### <span style="color:#2F7DDE">The Dance Queue Puzzle</span>

The queue has these requests, in order:

| Song | Available? |
|:----:|:----------:|
| Sunrise | Yes |
| Rain Dance | No |
| Moonlight | Yes |

<span style="color:#D9660B">**What you want to happen:**</span>

- Check each request in order.
- Skip unavailable songs and stop when time runs out.
- Add a request or select part of the queue.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How could you keep track of each song's place?
> - What might change when a new request arrives?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How would you decide what to do with each request?**
Hint: Look at whether each song is available.

**2. When would you skip a request, and when would you stop checking?**
Hint: Think about availability and time left.

**3. How might you choose only the first two requests after adding another song?**
Hint: Picture the queue in order.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a program keep a changing queue in order?**</span>
>
> How might it decide which request to check next?
