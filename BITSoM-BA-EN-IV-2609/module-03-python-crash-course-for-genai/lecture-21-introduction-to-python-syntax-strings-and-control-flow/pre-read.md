## <span style="color:#2F7DDE">Introduction to Python: Syntax, Strings, and Control Flow</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Introduction to Python: Syntax, Strings, and Control Flow"]
  Q["<b>The Big Question</b><br/><i>How can you give a computer clear instructions for words and numbers?</i>"]
  CV["<b>Course use case</b><br/>Prepare 3 short prompts for an AI assistant."]
  RL["<b>Real-world example</b><br/>Prepare a packing list for a weekend trip."]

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

Have you ever wondered how your weekend packing notes could become a tidy list?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Identify**</span> how instructions can help you work with your packing notes.
- <span style="color:#D9660B">**Describe**</span> where you can write and run instructions for your trip list.
- <span style="color:#D9660B">**Classify**</span> a towel name and its quantity as different kinds of information.
- <span style="color:#D9660B">**Use**</span> names and clear writing rules to hold a towel and its quantity.
- <span style="color:#D9660B">**Apply**</span> changes to find, trim, reshape, select letters, and display words in your packing notes.
- <span style="color:#D9660B">**Demonstrate**</span> how to keep your trip items in one ordered collection.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Python, Environment and IDE Workflow, Variables and Data Types, String Operations, Lists.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You are packing for a weekend away. Your notes contain item names and quantities. One name has extra spaces, and another uses capital letters. You want to find an item without reading every note again. A <span style="color:#D9660B">**program**</span> means a set of instructions a computer can follow. In this course, such instructions can help prepare text for an AI assistant.

> <span style="color:#2F7DDE">**Think about it:**</span> How could clear instructions turn your notes into a list you can use?

---

### <span style="color:#2F7DDE">The Weekend Packing Puzzle</span>

Your notes contain these items and quantities:

| Item in your notes | Quantity |
|:-------------------|---------:|
| ` Towel ` | 2 |
| `SOCKS` | 3 |
| `book` | 1 |

<span style="color:#D9660B">**What you want to happen:**</span>

- Remove the extra spaces around the towel name.
- Find the socks and show their name in lowercase.
- Keep the three item names together in their current order.

Here is how it might start. You do not need to understand it yet.

```python
item = " Towel "
print(item.strip())
```

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How might you show only the first few letters of an item?
> - How could you display an item name beside its quantity?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What might happen if you look for a towel before removing extra spaces?**  
Hint: Compare Towel with the first entry in your notes.

**2. How could you tell the name of an item apart from its quantity?**  
Hint: Look at the two columns in your notes.

**3. What order would you choose for the three items?**  
Hint: Think about what you want to pack first.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can you turn your packing notes into clear instructions?**</span>
>
> What would you ask the computer to do first?
