## <span style="color:#2F7DDE">Data Lakes</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Data Lakes"]
  Q["<b>The Big Question</b><br/><i>How can you keep different files ready to find and use?</i>"]
  CV["<b>Course use case</b><br/>Organise 10,000 product images for an AI task."]
  RL["<b>Real-world example</b><br/>Keep a family reunion's photos, recordings, and videos findable."]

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

Have you ever wondered how to find a reunion photo among years of family files?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> how you might arrange the reunion files for later AI use.
- <span style="color:#D9660B">**Classify**</span> the reunion photos, sound recordings, and videos for later processing.
- <span style="color:#D9660B">**Explain**</span> how a list of file details could help you find Maya's recording.
- <span style="color:#D9660B">**Compare**</span> ways to save a reunion video, considering its size and later AI use.
- <span style="color:#D9660B">**Plan**</span> how to keep reunion files available while managing the storage bill.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Data Lakes, Lake Organization, Multimedia Storage, Data Catalogs and Metadata, Storage Cost Optimization, File Formats.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your family shares photos after a reunion. Maya adds a sound recording, and Ravi shares a video. Next year, you want to find them again. You also want to use the files for an AI task without losing track of where they came from.

A <span style="color:#D9660B">**data lake**</span> means a place that stores different kinds of data, including original files, for later use.

In this course, you will consider how such a place can support AI work.

> <span style="color:#2F7DDE">**Think about it:**</span> How would you find Maya's recording without opening every file?

---

### <span style="color:#2F7DDE">The Family Reunion Puzzle</span>

Your family has saved these files from the reunion.

| File | Type | Date | Size | How often wanted |
|:---|:---|:---|:---|:---|
| Maya's song | Sound | 2024 | 20 MB | Often |
| Ravi's dance | Video | 2024 | 800 MB | Rarely |
| Family portrait | Photo | 2024 | 8 MB | Often |
| Group toast | Video | 2023 | 600 MB | Rarely |

<span style="color:#D9660B">**What you want to happen:**</span>

- Keep each file where you can find it again.
- Give an AI task the right photos, sounds, and videos.
- Keep the storage bill in check as the collection grows.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - What details would help you find the group toast?
> - Could a different way to save a video change its size or use?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How would you group the four files so your family can find them?**
Hint: Look at the dates and types in the table.

**2. Which details would you keep in a list beside each file?**
Hint: Think about the person, date, and type.

**3. How might you manage the bill as the collection grows?**
Hint: Consider the size of the group toast and how often your family wants it.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How would you keep a growing family collection ready for AI use?**</span>
>
> What would you trade to keep the files findable and the bill manageable?
