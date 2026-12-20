# <font color='#1d4ed8'>Lecture Script: Math Foundations for Data Science</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Scale and transform values | Apply transformations: scaling, logs, and exponentials, and explain when each helps | 35 |
| 2 | Interpret vectors | Build intuition for vectors as points and directions in space | 25 |
| 3 | Compare directions | Measure similarity between vectors and connect it to real applications | 30 |
| 4 | Recognise operations in models | Recognise these operations inside the machine learning and embeddings work ahead | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **120** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on transformation choices and cosine calculations; keep the model connection conceptual.

## <font color='blue'>Scenario</font>

Imagine a BookMyShow-style ticket app considering three audience profiles invented for teaching. Each profile records interest in music and comedy on the same scale.

| Profile | Music | Comedy |
|:--|--:|--:|
| A | $3$ | $4$ |
| B | $6$ | $8$ |
| C | $4$ | $3$ |

> <font color="red">**🎯 Instructor Note**</font> The values are invented for teaching; the company is only a setting and no claim is made about its data or systems.

## <font color='blue'>Problem Statement</font>

A mentor compares raw activity totals and concludes that the most active audience must have the most similar tastes. A recommendation based on that shortcut could miss a better match.

> <font color='purple'>**How can we compare audience preferences while making the role of scale clear?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Do nonzero profiles that are positive multiples of each other have the same direction?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Scaling, logarithm, exponential | Change the representation of a value. |
| 2 | Vector, magnitude | Describe a point or a displacement. |
| 3 | Dot product, cosine | Compare directions of nonzero vectors. |
| 4 | Features, embeddings | Represent inputs in a model or a vector space. |

## <font color='blue'>How: Walking Through the audience profiles</font>

```mermaid
flowchart LR
    A["Topic 1: Transform"] --> B["Topic 2: Vectors"]
    B --> C["Topic 3: Similarity"]
    C --> D["Topic 4: Model connections"]
    D --> E["Closing: Compare preferences"]
```

## <font color='blue'>Topic 1: Transformations</font> `35 min`

> <font color='purple'>**How can a large range of activity values become easier to compare?**</font>

### <font color='green'>Example: Scale interest values</font>

For a reference range from $0$ to $8$, min–max scaling is

$$\boxed{x'=\frac{x-\min}{\max-\min}}$$

The music values for A and B become $3/8=0.375$ and $6/8=0.75$. This keeps their order and puts the reference range in $[0,1]$. It requires a nonzero range; a new value above the reference maximum can exceed $1$. Fit scaling parameters on training data only to avoid leakage.

#### <font color='#c2410c'>Logic Explanation</font>

Subtract the reference minimum, then divide by the reference range. Scaling is useful when features have very different units or ranges, but it does not automatically remove outlier effects.

> <font color='green'>**Result**</font> B has twice A's scaled music value in this fixed range.

### <font color='green'>Extending it: Logs and exponentials</font>

For a positive quantity $x$, $\ln(x)$ compresses multiplicative differences; $\exp(\ln x)=x$. Thus $\ln(1)=0$, $\ln(e)=1$, and $\ln(e^2)=2$: equal ratios become equal differences. A log can help with strongly right-skewed positive values. It is undefined for zero and negative values; $\ln(1+x)$ handles nonnegative counts, but its inverse is $\exp(y)-1$. An exponential can express multiplicative growth, for example $2e^t$, but can grow rapidly.

#### <font color='#c2410c'>Logic Explanation</font>

Transformations change the meaning of differences. Choose them for the data and task; do not assume every transformation improves a model.

> <font color='green'>**Result**</font> A log compresses ratios; the matching exponential returns to the original positive scale.

### <font color='green'>Extending it: Transform a count</font>

Suppose a separate invented activity count is $3$. The nonnegative-count transform gives $y=\ln(1+3)=\ln 4$; its inverse gives $e^y-1=3$. A count of $0$ maps to $0$.

#### <font color='#c2410c'>Logic Explanation</font>

Adding $1$ before the log permits zero counts. Subtracting $1$ after exponentiating restores the original count.

> <font color='green'>**Result**</font> The transform can compress positive counts while retaining a way back to their original values.

### <font color='purple'>Quiz 1</font>

**Question:** With a reference minimum of $0$ and maximum of $8$, what is the scaled value of $4$?

**Options:**
- A) $0.5$
- B) $2$
- C) $4$
- D) $8$

**Correct Answer:** A

**Explanation:**
- **A)** $4/8=0.5$.
- **B)** This reverses the division.
- **C)** This leaves the value unscaled.
- **D)** This is the maximum.

## <font color='blue'>Topic 2: Vectors as points and directions</font> `25 min`

> <font color='purple'>**How can we keep the two interests together instead of comparing one value at a time?**</font>

### <font color='green'>Example: Locate A</font>

Write $\mathbf a=(3,4)$. As a point it is $3$ units along music and $4$ along comedy; as a displacement it is an arrow from the origin to that point. Its magnitude is

$$\boxed{\|\mathbf a\|=\sqrt{3^2+4^2}=5}.$$

#### <font color='#c2410c'>Logic Explanation</font>

The ordered components identify axes, so swapping them changes the point. Magnitude is the arrow's length, not its direction.

> <font color='green'>**Result**</font> A is a point and also an arrow with length $5$.

### <font color='green'>Extending it: Move along the same direction</font>

$\mathbf b=(6,8)=2\mathbf a$ has magnitude $10$ and points in the same direction. By contrast, $\mathbf c=(4,3)$ has magnitude $5$ but a different direction. The zero vector has no direction.

#### <font color='#c2410c'>Logic Explanation</font>

Multiplying by a positive constant changes length but not direction. Equal lengths alone do not imply equal directions.

> <font color='green'>**Result**</font> B has twice A's length but the same direction.

### <font color='purple'>Quiz 2</font>

**Question:** What is the length of $(3,4)$?

**Options:**
- A) $7$
- B) $5$
- C) $25$
- D) $1$

**Correct Answer:** B

**Explanation:**
- **A)** This adds the components.
- **B)** $\sqrt{3^2+4^2}=5$.
- **C)** This is the squared length.
- **D)** This is the length after normalisation, not the original length.

## <font color='blue'>Topic 3: Similarity</font> `30 min`

> <font color='purple'>**Which profile points most like A, irrespective of its length?**</font>

### <font color='green'>Example: Cosine similarity</font>

For nonzero vectors, the dot product sums component products and cosine divides by the lengths:

$$\boxed{\cos(\mathbf a,\mathbf b)=\frac{\mathbf a\cdot\mathbf b}{\|\mathbf a\|\|\mathbf b\|}}.$$

For A and B, the dot product is $3(6)+4(8)=50$ and the denominator is $5(10)=50$, so similarity is $1$. For A and C, it is $(3(4)+4(3))/(5\cdot5)=24/25=0.96$.

#### <font color='#c2410c'>Logic Explanation</font>

Cosine ranges from $-1$ for opposite directions to $1$ for the same direction, with $0$ for perpendicular nonzero vectors. It is undefined when either vector is zero.

> <font color='green'>**Result**</font> B is the closer directional match to A, although B is longer.

### <font color='green'>Extending it: A different comparison</font>

The dot products with A are $50$ for B and $24$ for C; their difference reflects magnitude as well as direction. Cosine removes the effect of positive uniform rescaling of a whole vector, but rescaling individual features can change the direction and hence the similarity.

#### <font color='#c2410c'>Logic Explanation</font>

Choose a measure based on whether overall activity matters. Similarity indicates a mathematical relationship, not a guarantee that a recommendation will be useful.

> <font color='green'>**Result**</font> Cosine answers a direction question while raw dot product also reflects length.

### <font color='purple'>Quiz 3</font>

**Question:** What is the cosine similarity of A and B?

**Options:**
- A) $0$
- B) $0.5$
- C) $1$
- D) Undefined

**Correct Answer:** C

**Explanation:**
- **A)** This would mean perpendicular vectors.
- **B)** The dot product and denominator are equal here.
- **C)** B is a positive multiple of A.
- **D)** Neither vector is zero.

## <font color='blue'>Topic 4: Model and embedding connections</font> `20 min`

> <font color='purple'>**Where might these representations appear in a data science system?**</font>

### <font color='green'>Example: Features and embeddings</font>

A model can take an ordered feature vector such as $(3,4)$. Scaling inputs can matter for methods sensitive to feature magnitudes. An embedding is a vector representation of an item or other object; a system may compare embeddings using cosine similarity to retrieve candidates with related representations. The coordinates and similarity depend on how the embedding was built and the task.

#### <font color='#c2410c'>Logic Explanation</font>

The simple audience vectors are hand-defined features, not evidence of learned embeddings. In both cases, the representation and the comparison rule affect the result.

> <font color='green'>**Result**</font> Transformations, vectors and similarity can all be parts of a modelling workflow.

### <font color='green'>Extending it: Check the choice</font>

If an embedding is the zero vector, cosine is undefined. Flag it or use a task-appropriate alternative; do not silently report a cosine score. A high score is a candidate for evaluation, not proof of relevance.

#### <font color='#c2410c'>Logic Explanation</font>

Measure relevance using appropriate evaluation data as well as a similarity score.

> <font color='green'>**Result**</font> A reliable comparison needs a valid vector and a measure suited to the task.

### <font color='purple'>Quiz 4</font>

**Question:** Which statement about embeddings is sound?

**Options:**
- A) Every embedding coordinate is an interpretable interest score.
- B) Cosine is defined for a zero vector.
- C) High cosine guarantees a useful recommendation.
- D) Embeddings can represent items as vectors for comparison.

**Correct Answer:** D

**Explanation:**
- **A)** Coordinates need not be individually interpretable.
- **B)** The denominator is zero.
- **C)** Usefulness requires evaluation.
- **D)** This is one common use of vector representations.

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

The fixed-range transformation makes a single value comparable; vectors retain both interests; cosine compares directions; a model can use vector representations for candidate retrieval.

### <font color='green'>Outcome</font>

| Measure | A versus B | A versus C |
|:--|:-:|:-:|
| Cosine similarity | $1$ | $0.96$ |
| Magnitudes | $5$ and $10$ | $5$ and $5$ |

> <font color='green'>**Therefore,**</font> B is the closer directional match to A in this example, while C has the same activity magnitude as A. The choice depends on whether direction or magnitude matters.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: yes, positive proportional profiles have the same direction.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Transformations | Scaling changes ranges; logs compress ratios and exponentials reverse logs. |
| Vectors | Ordered components locate a point and define a displacement. |
| Similarity | Cosine compares directions of nonzero vectors. |
| Model connections | Features and embeddings represent inputs for modelling or retrieval. |
| **Practical value** | Choose comparisons that reflect the decision. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Launch the feedback poll now to collect learner feedback.
