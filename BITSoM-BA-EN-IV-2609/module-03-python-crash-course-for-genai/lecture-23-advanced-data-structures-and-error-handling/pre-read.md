## <span style="color:#2F7DDE">Advanced Data Structures and Error Handling</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Advanced Data Structures and Error Handling"]
  Q["<b>The Big Question</b><br/><i>How can you organize information and respond when an entry goes wrong?</i>"]
  CV["<b>Course use case</b><br/>Organize three prompts and their settings for a text assistant."]
  RL["<b>Real-world example</b><br/>Organize a neighbourhood tool-sharing shelf."]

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

Have you ever wondered how a shared shelf keeps track of who can borrow each tool?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> how a shelf record can hold a tool's name and borrowing details.
- <span style="color:#D9660B">**Use**</span> a saved record to find and update details for the drill.
- <span style="color:#D9660B">**Compare**</span> a sorted tool list with a separate copy of the original list.
- <span style="color:#D9660B">**Examine**</span> how two sets of shelf records can be joined, including details within details.
- <span style="color:#D9660B">**Design**</span> a response to an invalid entry, including a final action and a clear warning.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> List sorting and copying; Dictionary creation, access and methods; Nested dictionaries and merging; Error handling with try, except, finally and custom errors.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your neighbours share tools from a shelf. You keep a list so everyone can find a tool. Each tool also has a name and a borrower. Two neighbours send updates, but one entry has an invalid return date. You need to combine their notes and flag the problem without losing track of the rest.

A <span style="color:#D9660B">**dictionary**</span> means a collection that pairs a label with a value.

In this course, you can use organized records to manage information for a text assistant.

> <span style="color:#2F7DDE">**Think about it:**</span> How might you keep the shelf records clear when an update contains a mistake?

---

### <span style="color:#2F7DDE">Tool-Sharing Shelf Puzzle</span>

The shelf has these records today:

| Tool | Borrower | Return day |
|:---:|:---:|:---:|
| Drill | Asha | Monday |
| Hammer | Ben | Tuesday |
| Saw | Chen | Friday |

<span style="color:#D9660B">**What you want to happen:**</span>

- Put the tool names in order while keeping the original order safe.
- Find a borrower's return day and combine updates from two neighbours.
- Flag an invalid day and still finish the shelf check.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What could happen if an update changes the original list by accident?
> - How could a warning help when a return day is invalid?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Why might you keep the original tool order as well as a sorted version?**
Hint: Think about what the original order might tell a neighbour.

**2. How could you find Asha's return day among the tool details?**
Hint: Start with the tool Asha borrowed.

**3. What should happen after someone enters a return day that does not exist?**
Hint: Consider both a warning and the final shelf check.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can you keep shared records organized when updates contain mistakes?**</span>
>
> What should remain available after you flag an invalid entry?
