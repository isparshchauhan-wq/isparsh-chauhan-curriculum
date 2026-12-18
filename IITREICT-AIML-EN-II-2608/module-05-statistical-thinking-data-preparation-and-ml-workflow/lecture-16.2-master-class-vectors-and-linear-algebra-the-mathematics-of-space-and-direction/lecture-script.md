# <font color='#1d4ed8'>Lecture Script: Master Class: Vectors & Linear Algebra — The Mathematics of Space and Direction</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Combine arrows | Add, subtract, and scale vectors both geometrically (arrows) and numerically | 20 |
| 2 | Measure length | Compute the magnitude of a 2D and 3D vector using Pythagoras | 20 |
| 3 | Multiply components | Calculate the dot product of two vectors by hand | 15 |
| 4 | Compare directions | Use the dot product formula to find the angle between two vectors<br>Explain geometrically what it means for two vectors to be perpendicular (dot product = 0) | 25 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Give learners time to draw and calculate in Topics 1, 2 and 4; keep the component multiplication in Topic 3 moving.

## <font color='blue'>Scenario</font>

A Tata Motors-style delivery planning team sketches movements on a flat grid. East and north are positive; each grid unit represents one kilometre. A proposed first movement is $\mathbf{a}=(3,4)$ and a second is $\mathbf{b}=(4,-3)$.

> <font color="red">**🎯 Instructor Note**</font> Tata Motors is only a setting; the movements are invented for teaching and do not describe its operations. Draw on a board or shared screen; no setup is required.

## <font color='blue'>Problem Statement</font>

A planner mistakes two movements with the same length for movements in the same direction. A driver following the second arrow ends up on a different line from the first.

> <font color='purple'>**How can we describe the combined movement and tell whether the two directions match or cross at a right angle?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Same length means same direction: true or false?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Term | Meaning | Rule |
|:--|:--|:--|
| Vector | An ordered set of components describing a displacement | $\mathbf{v}=(v_x,v_y)$ |
| Magnitude | Length of an arrow | $\|\mathbf{v}\|=\sqrt{v_x^2+v_y^2}$ |
| Dot product | Sum of corresponding component products | $\mathbf{u}\cdot\mathbf{v}=u_xv_x+u_yv_y$ |
| Angle | Angle between nonzero vectors placed tail to tail | $\cos\theta=\frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{u}\|\|\mathbf{v}\|}$ |

## <font color='blue'>How: Walking Through the Movements</font>

```mermaid
flowchart LR
    A["Topic 1<br>Combine arrows"] --> B["Topic 2<br>Measure length"]
    B --> C["Topic 3<br>Multiply components"]
    C --> D["Topic 4<br>Compare directions"]
    D --> E["Closing<br>Choose the description"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

## <font color='blue'>Topic 1: Combine Arrows</font> `20 min`

> <font color='purple'>**How do the two planned movements combine into one displacement?**</font>

### <font color='green'>Example: Add the movements</font>

An arrow has a tail, a head, length and direction. Draw $\mathbf{a}$ from the origin to $(3,4)$, then draw $\mathbf{b}$ from that head: $4$ east and $3$ south. The resultant goes from the original tail to the final head.

$$\boxed{\mathbf{a}+\mathbf{b}=(3+4,4-3)=(7,1)}$$

#### <font color='#c2410c'>Logic Explanation</font>

Add matching east and north components. Moving an arrow without changing its length or direction preserves the vector.

> <font color='green'>**Result**</font> The combined displacement is $7$ km east and $1$ km north.

### <font color='green'>Extending it: Subtract and scale</font>

To find $\mathbf{a}-\mathbf{b}$, add the reverse of $\mathbf{b}$: $-\mathbf{b}=(-4,3)$, so $\mathbf{a}-\mathbf{b}=(-1,7)$. With tails together, this is the arrow from the head of $\mathbf{b}$ to the head of $\mathbf{a}$. Scaling gives $2\mathbf{a}=(6,8)$, twice as long in the same direction; $-\mathbf{a}=(-3,-4)$ reverses direction.

> <font color="red">**🎯 Instructor Note**</font> Ask learners to sketch the head-to-tail construction and verify both coordinates. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 1</font>

**Question:** What is $\mathbf{a}-\mathbf{b}$?

**Options:**
- A) $(-1,7)$
- B) $(7,1)$
- C) $(1,-7)$
- D) $(-7,-1)$

**Correct Answer:** A

**Explanation:**
- **A)** Correct: $(3-4,4-(-3))=(-1,7)$.
- **B)** This is the sum.
- **C)** This reverses the subtraction.
- **D)** This is the negative of the sum.

## <font color='blue'>Topic 2: Measure Length</font> `20 min`

> <font color='purple'>**How far is the end of each arrow from its tail?**</font>

### <font color='green'>Example: Length in two dimensions</font>

The horizontal and vertical components form the legs of a right triangle. Pythagoras gives:

$$\boxed{\|\mathbf{a}\|=\sqrt{3^2+4^2}=5\text{ km}}$$

#### <font color='#c2410c'>Logic Explanation</font>

Square each leg, add the squares and take the nonnegative square root. Likewise $\|\mathbf{b}\|=\sqrt{4^2+(-3)^2}=5$ km. The sign shows direction, not negative length.

> <font color='green'>**Result**</font> Both arrows have length $5$ km, although their components differ.

### <font color='green'>Extending it: Three dimensions</font>

For a teaching example with an additional vertical displacement, let $\mathbf{c}=(3,4,12)$. The first two components give a horizontal length of $5$ km; use this as one leg and $12$ as the other:

$$\boxed{\|\mathbf{c}\|=\sqrt{3^2+4^2+12^2}=\sqrt{169}=13\text{ km}}$$

> <font color="red">**🎯 Instructor Note**</font> Ask learners to explain why the answer is not $3+4+12$.

### <font color='purple'>Quiz 2</font>

**Question:** What is the magnitude of $(2,3,6)$?

**Options:**
- A) $11$
- B) $7$
- C) $49$
- D) $\sqrt{13}$

**Correct Answer:** B

**Explanation:**
- **A)** This adds components without Pythagoras.
- **B)** Correct: $\sqrt{4+9+36}=7$.
- **C)** This is the sum of squares, before the square root.
- **D)** This omits the third component.

## <font color='blue'>Topic 3: Multiply Components</font> `15 min`

> <font color='purple'>**Equal lengths alone do not tell us how the arrows point. What does multiplying corresponding components show?**</font>

### <font color='green'>Example: Dot product by hand</font>

$$\boxed{\mathbf{a}\cdot\mathbf{b}=3(4)+4(-3)=12-12=0}$$

#### <font color='#c2410c'>Logic Explanation</font>

Multiply east by east, north by north, then add. The dot product is a number, not an arrow.

> <font color='green'>**Result**</font> The two component products cancel, giving zero.

### <font color='green'>Extending it: A different comparison</font>

Compare $\mathbf{a}$ with $\mathbf{d}=(3,0)$: $\mathbf{a}\cdot\mathbf{d}=3(3)+4(0)=9$. A different second direction changes the result.

### <font color='purple'>Quiz 3</font>

**Question:** What is $(2,-1)\cdot(3,4)$?

**Options:**
- A) $10$
- B) $-2$
- C) $2$
- D) $(6,-4)$

**Correct Answer:** C

**Explanation:**
- **A)** Ignores the negative sign.
- **B)** Reverses the sign of the sum.
- **C)** Correct: $2(3)+(-1)(4)=2$.
- **D)** Lists products but does not sum them.

## <font color='blue'>Topic 4: Compare Directions</font> `25 min`

> <font color='purple'>**What does the zero dot product tell us about the two nonzero arrows?**</font>

### <font color='green'>Example: Find the angle</font>

For nonzero vectors, the angle $\theta$ lies between $0^\circ$ and $180^\circ$. Their dot product relates length and direction:

$$\boxed{\mathbf{a}\cdot\mathbf{b}=\|\mathbf{a}\|\|\mathbf{b}\|\cos\theta}$$

Here $\cos\theta=0/(5\times5)=0$, so $\theta=\cos^{-1}(0)=90^\circ$.

#### <font color='#c2410c'>Logic Explanation</font>

Draw both arrows with tails at the origin. They form a right angle: each points perpendicular to the other. For nonzero vectors, a zero dot product is equivalent to perpendicular directions. The zero vector has no direction, so its angle is undefined; the formula cannot divide by its zero magnitude.

> <font color='green'>**Result**</font> The movements are perpendicular, even though both are $5$ km long.

### <font color='green'>Extending it: A non-right angle</font>

Using $\mathbf{d}=(3,0)$, $\|\mathbf{d}\|=3$ and $\mathbf{a}\cdot\mathbf{d}=9$. Thus $\cos\theta=9/(5\times3)=0.6$ and $\theta=\cos^{-1}(0.6)\approx53.13^\circ$. Use degree mode when evaluating the inverse cosine.

> <font color="red">**🎯 Instructor Note**</font> Ask learners to sketch both arrows from a common tail and identify the smaller angle. Give learners 30 seconds to respond in chat.

### <font color='purple'>Quiz 4</font>

**Question:** Nonzero vectors $\mathbf{u}$ and $\mathbf{v}$ have dot product $0$. What is their angle?

**Options:**
- A) $0^\circ$
- B) $45^\circ$
- C) $180^\circ$
- D) $90^\circ$

**Correct Answer:** D

**Explanation:**
- **A)** Same direction gives a positive dot product.
- **B)** Its cosine is positive, not zero.
- **C)** Opposite directions give a negative dot product.
- **D)** Correct: the cosine is zero at $90^\circ$.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The combined movement is $\mathbf{a}+\mathbf{b}=(7,1)$; each original arrow has magnitude $5$ km. Their dot product is $0$, so their angle is $90^\circ$.

### <font color='green'>Outcome</font>

| Measure | First movement $\mathbf{a}$ | Second movement $\mathbf{b}$ |
|:--|:--|:--|
| Components in km | $(3,4)$ | $(4,-3)$ |
| Magnitude in km | $5$ | $5$ |
| Angle between them | $90^\circ$ | $90^\circ$ |

> <font color='green'>**Therefore,**</font> The combined displacement is $7$ km east and $1$ km north; the original directions cross at a right angle rather than matching.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: false. Equal lengths do not imply equal directions.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Add, subtract and scale | Operate on matching components; draw head to tail or reverse an arrow. |
| Magnitude in 2D and 3D | Sum component squares and take the square root. |
| Dot product by hand | Multiply corresponding components and add. |
| Angle from dot product | Divide by both nonzero magnitudes and take inverse cosine. |
| Perpendicular vectors | Nonzero vectors with zero dot product meet at a right angle. |
| **Practical value** | Separate length from direction when interpreting movement. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
