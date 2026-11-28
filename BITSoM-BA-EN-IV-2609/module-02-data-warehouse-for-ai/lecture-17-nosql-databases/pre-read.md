## <span style="color:#2F7DDE">NoSQL Databases</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>NoSQL Databases"]
  Q["<b>The Big Question</b><br/><i>How can data be stored for different AI needs?</i>"]
  CV["<b>Course use case</b><br/>Store training examples and model details for an image classifier."]
  RL["<b>Real-world example</b><br/>Help a recipe app suggest meals to a cook."]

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

Have you ever wondered how a recipe app suggests a meal for you?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Describe**</span> how a recipe can hold ingredients and steps together.
- <span style="color:#D9660B">**Explain**</span> how recipe examples and details about a trained suggestion system can be stored.
- <span style="color:#D9660B">**Interpret**</span> how a saved answer can be found quickly using a label.
- <span style="color:#D9660B">**Trace**</span> links between a cook, a recipe and an ingredient.
- <span style="color:#D9660B">**Justify**</span> a storage choice for a recipe app's needs.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Document databases and MongoDB for nested AI data, training data and model metadata; key-value stores for AI caching (theoretical); graph databases for relationship-driven AI (theoretical); choosing NoSQL options for AI requirements.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You open a recipe app when you need dinner. You save a soup with its ingredients and steps. The app uses examples to train a system that suggests meals. It also keeps details about that trained system. You ask for a favourite meal again, and the app remembers its answer. Your choices connect you to recipes and ingredients.

A <span style="color:#D9660B">**NoSQL database**</span> means a data store that can organise information in forms beyond traditional tables.

In this course, you will consider how stored information supports AI systems.

> <span style="color:#2F7DDE">**Think about it:**</span> Would every part of the app need information arranged in the same way?

---

### <span style="color:#2F7DDE">Recipe App Puzzle</span>

The app has these pieces of information about dinner suggestions:

| Item | Details |
|:----:|:--------|
| Tomato soup | Ingredients: tomato, onion; steps: chop, simmer |
| Suggestion system | Training examples: saved recipes; version: 2 |
| Mira's last request | Label: Mira-dinner; saved answer: tomato soup |
| Mira's choices | Mira saved tomato soup; tomato soup contains tomato |

<span style="color:#D9660B">**What you want to happen:**</span>

- Keep each recipe's ingredients and steps together.
- Find Mira's saved answer quickly by its label.
- Follow connections from Mira to ingredients.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How could the app keep examples and system details together or apart?
> - Would following connections need the same arrangement as finding a saved answer?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. What belongs inside the tomato soup record?**
Hint: Look at the ingredients and steps in the table.

**2. What would help the app find Mira's saved answer again?**
Hint: Look for the label beside her request.

**3. How might the app connect Mira to tomato?**
Hint: Follow her saved recipe to its ingredient.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How would you choose where to keep the recipe app's information?**</span>
>
> Which need would you check first?
