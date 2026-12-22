## <span style="color:#2F7DDE">Hypothesis Testing, A/B Testing, and Correlation vs Causation</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Hypothesis Testing, A/B Testing, and Correlation vs Causation"]
  Q["<b>The Big Question</b><br/><i>When does a difference tell a convincing story?</i>"]
  CV["<b>Course use case</b><br/>Examine two versions of a website page."]
  RL["<b>Real-world example</b><br/>A school compares two reminder messages."]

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

Have you ever wondered whether a reminder message changes who returns a school form?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> two competing claims about the school messages and what a chance-based result tells you.
- <span style="color:#D9660B">**Interpret**</span> the comparison of messages A and B without claiming more than the result supports.
- <span style="color:#D9660B">**Differentiate**</span> a pattern in form returns from evidence that a message caused it.
- <span style="color:#D9660B">**Write**</span> a careful report about the school results and their limits.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Hypothesis Testing, A/B Testing, Correlation vs Causation.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

A school needs families to return a form. The staff try two reminder messages. Each family is assigned one message by chance. More families who receive one message return the form. The staff want to know what they can fairly say about the difference.

A <span style="color:#D9660B">**hypothesis**</span> means a claim you can check against evidence.

In this course, you will use evidence to make careful claims about data.

> <span style="color:#2F7DDE">**Think about it:**</span> Could the difference appear even if the messages had the same effect?

---

### <span style="color:#2F7DDE">School Reminder Puzzle</span>

The school records these results for families assigned to each message.

| Record | Result |
|:---|:---|
| Families sent message A | 100 |
| Forms returned after message A | 40 |
| Families sent message B | 100 |
| Forms returned after message B | 48 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Compare the two return rates fairly.
- Check whether chance could explain the gap.
- Tell the school what the results can and cannot show.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What would you expect to see if the messages had the same effect?
> - Would the same gap appear if the school repeated the comparison?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What two claims could the school compare about the messages?**

Hint: Consider a claim of no difference and a competing claim.

**2. What else might affect whether a family returns a form?**

Hint: Think about how much time a family has.

**3. What would you include when reporting the school results?**

Hint: Consider the number of families and what remains uncertain.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How much confidence should the school place in the gap?**</span>
>
> What further evidence would help the staff decide?
