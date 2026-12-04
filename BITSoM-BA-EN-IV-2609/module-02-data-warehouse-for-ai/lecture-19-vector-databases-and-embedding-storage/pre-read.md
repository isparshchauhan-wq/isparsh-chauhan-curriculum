## <span style="color:#2F7DDE">Vector Databases and Embedding Storage</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Vector Databases and Embedding Storage"]
  Q["<b>The Big Question</b><br/><i>How can a system find meaning in a collection?</i>"]
  CV["<b>Course use case</b><br/>Find relevant passages among 1,000 company documents."]
  RL["<b>Real-world example</b><br/>Find a helpful answer in a community garden's notes."]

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

Have you ever wondered how a garden helper could find advice when you use different words?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> how numbers can represent the meaning of a garden note.
- <span style="color:#D9660B">**Describe**</span> how a search can find notes closest in meaning to a question.
- <span style="color:#D9660B">**Compare**</span> four places to store and search those representations.
- <span style="color:#D9660B">**Examine**</span> ways to store and organize long lists of numbers for searching.
- <span style="color:#D9660B">**Design**</span> a path from a garden question to a response using retrieved notes.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Vector embeddings and AI, vector similarity search and nearest neighbors, retrieval augmented generation (RAG), vector databases and high-dimensional storage and indexing: Pinecone, Weaviate, Chroma, and Qdrant.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

Your community garden keeps notes from its volunteers. You ask why a tomato plant has yellow leaves. One note says its leaves turned pale after too much water. Another describes dry soil around a different plant. The words differ, but both notes might help your search.

A <span style="color:#D9660B">**vector embedding**</span> means a list of numbers that represents information for a task.

In this course, you will consider how stored representations help a system find source material for an answer.

> <span style="color:#2F7DDE">**Think about it:**</span> How could a helper find a related note without matching every word?

---

### <span style="color:#2F7DDE">Community Garden Puzzle</span>

The garden has these notes from volunteers:

| Volunteer | Note |
|:----------:|:----------:|
| Asha | Tomato leaves turned pale after frequent watering. |
| Ben | Dry soil surrounded a wilting bean plant. |
| Chitra | Compost helped the soil hold water. |
| Dev | A fence kept rabbits away from lettuce. |

<span style="color:#D9660B">**What you want to happen:**</span>

- Find notes related to your question, even when the words differ.
- Keep the notes organized as the collection grows.
- Use the found notes to help form an answer.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - Which notes might matter for yellow tomato leaves?
> - What might be lost if the helper checks only one note?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. Which note would you read first for the tomato question?**
Hint: Look for a possible link between the plant and its leaves.

**2. How might you organize more notes so a helper can find them?**
Hint: Consider what each note describes.

**3. How could a helper use a found note when answering you?**
Hint: Think about what the note says and what it leaves out.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can a garden helper find the right notes for a question?**</span>
>
> How might its answer change if it finds an unrelated note?
