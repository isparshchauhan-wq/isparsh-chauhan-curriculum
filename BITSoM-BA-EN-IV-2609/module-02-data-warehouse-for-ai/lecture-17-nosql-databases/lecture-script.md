# <font color='#1d4ed8'>Lecture Script: NoSQL Databases</font>

---

## <font color='blue'>Agenda</font>

The lecture runs as four topics. Each topic ends with a quiz.

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Organise nested records | Document databases for complex, nested AI data structures | 20 |
| 2 | Plan MongoDB records | MongoDB for AI training data and model metadata storage | 25 |
| 3 | Consider fast lookups | Key-value stores for high-performance AI caching (theoretical) | 15 |
| 4 | Follow relationships and choose | Graph databases for relationship-driven AI applications (theoretical)<br>Choosing between NoSQL options based on AI use case requirements | 20 |
| — | Closing: Outcome & Summary | | 10 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend most time on the document design and its trade-offs. Keep the cache and graph exercises conceptual.

---

## <font color='blue'>Scenario</font>

A PhonePe-style payments app team wants to train a model that flags suspicious transactions and respond to a new transaction quickly. Its analyst needs an example's details and a record of which model version was trained on which dataset.

> <font color="red">**🎯 Instructor Note**</font> PhonePe is only a familiar setting; all records and requirements below are invented for teaching, with no claim about its systems. The tables are the complete paper exercise.

---

## <font color='blue'>Problem Statement</font>

An analyst receives a model result but cannot find which training example and model version produced the decision. A colleague also needs a recent score and a way to inspect shared devices. A single undifferentiated list makes those tasks hard to answer.

> <font color='purple'>**How can the team organise these different kinds of information so each task can find what it needs?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Should every task use one storage model?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

We will reason on paper about the following access patterns; no database service is required.

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Documents, nested fields and arrays | Keep related details together |
| 2 | MongoDB collections and metadata | Plan retrievable training and model records |
| 3 | Key-value cache | Look up a temporary value by a known key |
| 4 | Nodes, edges and selection criteria | Follow relationships and choose by workload |

---

## <font color='blue'>How: Walking Through the Decision</font>

```mermaid
flowchart LR
    A["Topic 1<br>Nested records"] --> B["Topic 2<br>Training and metadata"]
    B --> C["Topic 3<br>Cache lookup"]
    C --> D["Topic 4<br>Relationships and choice"]
    D --> E["Closing<br>Match task to store"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Organise Nested Records</font> `20 min`

> <font color='purple'>**How can one training example keep its transaction and device details together?**</font>

### <font color='green'>Example: read a document</font>

A document database stores records as documents with named fields. A field can itself contain an object or an array. Documents in a collection need not all have identical fields; applications still need validation and a clear meaning for missing fields.

| Example ID | Transaction | Device | Signals | Label |
|:--|:--|:--|:--|:--|
| E1 | id T1; amount 900 | id D1; type phone | new_device, large_amount | review |
| E2 | id T2; amount 200 | id D1; type phone | new_device | normal |
| E3 | id T3; amount 500 | id D2; type tablet | none | review |

> <font color='purple'>**For E1, which details belong inside the transaction object, and how many signals does it have?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

- E1's transaction object has id T1 and amount 900; its device object has id D1 and type phone.
- The signals array has two entries: new_device and large_amount. The label is a separate field. E3 has an empty signals array, not an unknown value.

> <font color='green'>**Result**</font> One document can represent E1's nested details and its two signals without forcing each signal into a separate fixed column.

### <font color='green'>Extending it: a missing device type</font>

> <font color='purple'>**If E3's device type were unknown instead of tablet, would that be the same as having no signals?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask learners to explain the distinction. An unknown device type and a known empty list express different facts.

#### <font color='#c2410c'>Logic Explanation</font>

A missing or explicitly unknown type concerns the device field; an empty array says the example has no recorded signals. Agree on a schema and validation rules so the application handles each case deliberately. Embedding supports reading related details together, but duplicating frequently changing device details across documents can make updates harder.

> <font color='green'>**Result**</font> Flexible structure needs explicit conventions; it does not remove data design.

### <font color='purple'>Quiz 1</font>

**Question:** Which statement describes E1?

**Options:**
- A) It has two signals in an array and device D1 in a nested object.
- B) It has one signal and device D2.
- C) It has no label.
- D) A document cannot contain an array.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: both details are in the table.
- **B)** E1 has two signals and device D1.
- **C)** Its label is review.
- **D)** Documents can contain arrays.

---

## <font color='blue'>Topic 2: Plan MongoDB Records</font> `25 min`

> <font color='purple'>**How can the team retrieve the example and also trace the model that used it?**</font>

### <font color='green'>Example: separate examples from model metadata</font>

MongoDB is a document database: a collection holds documents encoded as BSON, which supports nested objects and arrays. Consider these conceptual collections; the values are paper records, not database output.

| Collection | Document key | Fields |
|:--|:--|:--|
| training_examples | E1 | transaction T1, device D1, signals [new_device, large_amount], label review, dataset_version V1 |
| training_examples | E2 | transaction T2, device D1, signals [new_device], label normal, dataset_version V1 |
| training_examples | E3 | transaction T3, device D2, signals [], label review, dataset_version V2 |
| models | M1 | dataset_version V1, feature_names [amount, new_device], artifact_ref model-M1 |
| models | M2 | dataset_version V2, feature_names [amount], artifact_ref model-M2 |

> <font color='purple'>**Which examples are associated with M1's dataset version, and what feature names does M1 record?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

M1 records V1. Compare that value to the dataset_version of each example: E1 and E2 match, while E3 has V2. M1's listed feature names are amount and new_device. A version reference must point to an immutable, well-defined dataset snapshot to support reproducibility; a label alone cannot prove exactly what a training run read.

> <font color='green'>**Result**</font> The paper lookup yields E1 and E2 and two feature names; the model record provides a traceable starting point.

### <font color='green'>Extending it: planning retrieval</font>

> <font color='purple'>**If the common request is “find examples for V1”, what field should the team investigate indexing?**</font>

> <font color="red">**🎯 Instructor Note**</font> Expected: dataset_version. An index is a candidate, not proof that a particular query will be fast.

#### <font color='#c2410c'>Logic Explanation</font>

An index on dataset_version can help locate matching documents, depending on selectivity, query shape and the database's chosen plan. Indexes consume space and add write work; assess the actual workload. Validate labels, version references and access permissions; do not place sensitive data in a model record merely for convenience. The artifact_ref identifies an external artifact, whose availability and versioning must be managed separately.

> <font color='green'>**Result**</font> The design separates training examples from model metadata and proposes an index to evaluate.

### <font color='green'>Extending it: changing the version</font>

> <font color='purple'>**What changes if the lookup uses M2?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

M2 references V2, so only E3 matches in this fixture. Its recorded feature list contains amount. This describes the record, not proof that the model performed well.

> <font color='green'>**Result**</font> The same matching rule produces E3 for M2.

### <font color='purple'>Quiz 2</font>

**Question:** Which examples match the dataset version recorded by M1?

**Options:**
- A) E3 only
- B) E1 and E2
- C) E1, E2 and E3
- D) None

**Correct Answer:** B

**Explanation:**
- **A)** E3 belongs to V2.
- **B)** E1 and E2 both have V1, as does M1.
- **C)** E3 does not match V1.
- **D)** Two examples match.

---

## <font color='blue'>Topic 3: Consider Fast Lookups</font> `15 min`

> <font color='purple'>**Once a model has produced a score, how might the app retrieve it by transaction ID?**</font>

### <font color='green'>Example: read a cache</font>

A key-value store associates a unique key with a value. A cache keeps copies of results for faster repeated retrieval; actual latency depends on the system and workload. Suppose this cache is checked at 10:05 and entries expire at the indicated times.

| Key | Value | Expires |
|:--|:--|:--|
| score:T1:M1 | review | 10:10 |
| score:T2:M1 | normal | 10:04 |
| score:T3:M2 | review | 10:15 |

> <font color='purple'>**What does a lookup of score:T2:M1 return at 10:05?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

The T2 entry expired at 10:04, before the lookup. Treat it as a cache miss; retrieve or recompute the authoritative result according to the application policy. T1 and T3 have not expired at 10:05.

> <font color='green'>**Result**</font> T2 is a miss even though the old value appears in the table.

### <font color='green'>Extending it: a model update</font>

> <font color='purple'>**Why include the model version in the key?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

A request for T1 scored by M2 must not accidentally reuse the value for T1 scored by M1. Versioned keys distinguish them, but expiry or invalidation is still needed when other inputs change. A cache miss does not mean the transaction is normal.

> <font color='green'>**Result**</font> Key design and freshness policy protect the meaning of a quick lookup.

### <font color='purple'>Quiz 3</font>

**Question:** At 10:05, which key is a cache miss under the table's expiry rule?

**Options:**
- A) score:T1:M1
- B) score:T3:M2
- C) score:T2:M1
- D) All three

**Correct Answer:** C

**Explanation:**
- **A)** It expires at 10:10.
- **B)** It expires at 10:15.
- **C)** It expired at 10:04.
- **D)** The T1 and T3 entries remain valid at 10:05.

---

## <font color='blue'>Topic 4: Follow Relationships and Choose</font> `20 min`

> <font color='purple'>**A key returns one score; how can the team explore which transactions share a device?**</font>

### <font color='green'>Example: follow edges</font>

A graph represents entities as nodes and relationships as edges. Here each directed edge means “transaction used device”; this is a relationship exercise, not evidence of fraud.

| Transaction node | Edge | Device node |
|:--|:--|:--|
| T1 | used | D1 |
| T2 | used | D1 |
| T3 | used | D2 |

> <font color='purple'>**Starting at T1, which other transaction shares its device?**</font>

#### <font color='#c2410c'>Logic Explanation</font>

Follow T1's used edge to D1, then inspect incoming used edges to D1. They come from T1 and T2. Excluding the starting transaction leaves T2. A shared device may have an innocent explanation and is a lead for further review, not a verdict.

> <font color='green'>**Result**</font> T2 shares D1 with T1 in this small graph.

### <font color='green'>Extending it: select by the question</font>

> <font color='purple'>**Which model fits each request, and what trade-off should the team test?**</font>

| Request | Candidate | Reason and trade-off |
|:--|:--|:--|
| Read a nested training example | Document | Related fields can be read together; duplicated changing fields need care. |
| Fetch a recent result using an exact key | Key-value cache | Direct key lookup fits the request; expiry and misses need handling. |
| Find transactions linked through a device | Graph | Relationships can be traversed; maintaining edges adds modelling work. |

#### <font color='#c2410c'>Logic Explanation</font>

Choose from the data shape, access pattern, freshness, consistency needs, expected scale and operational cost. A system can combine models; product capabilities overlap, so benchmark the actual workload before deciding. A graph is not automatically necessary for every relationship, and a cache is not automatically the source of truth.

> <font color='green'>**Result**</font> The three requests have different natural starting choices and different operational trade-offs.

### <font color='purple'>Quiz 4</font>

**Question:** Which choice best fits repeatedly exploring transactions connected through shared devices?

**Options:**
- A) A cache keyed only by transaction ID, with no relationship data
- B) An unstructured list without device associations
- C) A model metadata document containing only feature names
- D) A graph with transaction and device nodes connected by used edges

**Correct Answer:** D

**Explanation:**
- **A)** An exact-key cache alone does not describe the links to traverse.
- **B)** Without associations the shared device cannot be found.
- **C)** Feature names do not identify transaction-device links.
- **D)** The edges represent the relationships needed for traversal.

---

## <font color='blue'>Closing: Outcome & Summary</font> `10 min`

> <font color='purple'>**1. How do we keep one example's details together and trace the model?**</font>

E1's nested transaction, device and signals can be represented in a document. M1's metadata refers to V1, matching E1 and E2 in the fixture; retain a defined snapshot and artifact separately for reliable tracing.

> <font color='purple'>**2. How do we answer the recent-score and shared-device requests?**</font>

At 10:05, T2's cached score is expired, so use the miss policy. The graph leads from T1 through D1 to T2. The choice depends on the access pattern and operational needs.

### <font color='green'>Outcome</font>

| Request | Candidate | Fixture result |
|:--|:--|:--|
| Training examples for M1 | Document collection | E1, E2 |
| T2 score at 10:05 | Key-value cache | Miss; expired at 10:04 |
| Other transaction using T1's device | Graph | T2 via D1 |

> <font color='green'>**Therefore,**</font> use a document design for nested examples and metadata, consider a cache for repeated exact-key lookups, and consider a graph for relationship traversal. Each needs its own freshness, consistency and operational choices.

> <font color="red">**🎯 Instructor Note**</font> Reveal the opening poll: one storage model is not required for every task. Compare the choices in the Outcome table with learners' responses.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Document databases for nested AI data | Nested objects and arrays keep related example details together, with explicit conventions for missing fields. |
| MongoDB for training data and model metadata | Collections can store examples and model records linked by a defined dataset version. |
| Key-value stores for caching | An exact key retrieves a cached value; expiry and invalidation handle freshness. |
| Graph databases for relationships | Nodes and edges let us follow shared-device relationships. |
| Choosing NoSQL options | Match data shape and access pattern, then assess consistency, scale and cost. |
| **Practical value** | A team can explain why each request needs a particular representation and identify its trade-offs. |

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
