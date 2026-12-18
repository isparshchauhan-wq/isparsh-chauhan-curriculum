## <span style="color:#2F7DDE">Master Class: Vectors & Linear Algebra — The Mathematics of Space and Direction</span>

### <span style="color:#2F7DDE">Mental Map</span>

```mermaid
%%{init: {'flowchart': {'nodeSpacing': 45, 'rankSpacing': 55, 'padding': 20}}}%%
flowchart TB
  CUR["<b>Current Session</b><br/>Master Class: Vectors &amp; Linear Algebra — The Mathematics of Space and Direction"]
  Q["<b>The Big Question</b><br/><i>How can numbers describe distance and direction together?</i>"]
  CV["<b>Course use case</b><br/>Compare two data points using their directions."]
  RL["<b>Real-world example</b><br/>Plan a drone's movement across a park and upward."]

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

Have you ever wondered how a drone can find its way across a park?

By the end of this session, you will be able to:

- <span style="color:#D9660B">**Explain**</span> how a zero comparison number relates to drone moves at a right angle.
- <span style="color:#D9660B">**Demonstrate**</span> how to combine, subtract, and resize drone moves using arrows and numbers.
- <span style="color:#D9660B">**Calculate**</span> the length of a drone move across a flat map or through the air.
- <span style="color:#D9660B">**Determine**</span> a number by hand that compares two drone moves.
- <span style="color:#D9660B">**Use**</span> a formula and that number to find the angle between two drone moves.

> <span style="color:#2F7DDE">**Topics you will meet:**</span> Vector addition, subtraction and scaling; 2D and 3D magnitude using Pythagoras; dot products by hand; angles and perpendicular vectors.
>
> Join the session to learn each of these in detail.

---

### <span style="color:#2F7DDE">Why You Are Learning This Topic</span>

You watch a drone fly over a park. It moves east, then north, and then rises above a tree. You want to describe its change in position without listing every turn. An arrow can show both the length and direction of a move. You can also record that move with numbers.

A <span style="color:#D9660B">**vector**</span> means a quantity with a size and a direction.

In this course, such descriptions help you work with numbered data in space.

> <span style="color:#2F7DDE">**Think about it:**</span> Can two different routes lead to the same change in position?

---

### <span style="color:#2F7DDE">Park Drone Puzzle</span>

Each move starts at the same launch point; the numbers describe metres east, north, and up.

| Drone move | East, north, up (metres) |
|:----------:|:------------------------:|
| Tree | (3, 4, 0) |
| Bench | (0, 2, 0) |
| Flag | (0, 0, 5) |

<span style="color:#D9660B">**What you want to happen:**</span>

- Describe the move from the bench to the tree.
- Find how far the flag is from the launch point.
- Compare the directions toward the bench and flag.

> <span style="color:#D9660B">**Wonder about this:**</span>
>
> - How could arrows show a move made twice?
> - How might their lengths affect the comparison of two moves?

---

### <span style="color:#2F7DDE">Think It Through</span>

There is no wrong first try. Keep your guesses for the session.

**1. How could you draw the move toward the tree on a flat map?**
Hint: Start at the launch point and mark east and north.

**2. How could you show a move from the launch point to twice the height of the flag?**
Hint: Picture an arrow pointing up.

**3. How might you compare the direction toward the bench with the direction toward the flag?**
Hint: Imagine the angle where the arrows begin.

---

### <span style="color:#2F7DDE">One Question to Carry Into the Session</span>

> <span style="color:#2F7DDE">**How can numbers reveal the angle between two drone moves?**</span>
>
> What changes when the moves point at right angles?
