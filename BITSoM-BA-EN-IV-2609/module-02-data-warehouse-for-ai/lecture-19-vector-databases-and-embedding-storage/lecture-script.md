# <font color='#1d4ed8'>Lecture Script: Vector Databases and Embedding Storage</font>

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Represent text as vectors | Introduction to vector embeddings and their role in modern AI | 15 |
| 2 | Find nearby vectors | Vector similarity search and nearest neighbor algorithms | 20 |
| 3 | Design a retrieval-augmented answer | Implementing RAG (Retrieval Augmented Generation) architectures | 25 |
| 4 | Choose storage and an index | Comparing vector databases: Pinecone, Weaviate, Chroma, and Qdrant<br>Storage and indexing strategies for high-dimensional vectors | 25 |
| — | Closing: Outcome & Summary | | 5 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend time tracing retrieval into a grounded answer and the index trade-off; keep the product comparison focused on selection criteria.

---

## <font color='blue'>Scenario</font>

At a Flipkart-style shopping service, a support assistant must answer a customer who asks how to return a damaged item. A support specialist can search a collection of policy passages, but an answer based on the wrong passage could mislead the customer.

> <font color="red">**🎯 Instructor Note**</font> This is a fictional service and all policy passages and numbers are invented for teaching; no claim is made about the company. The small vectors are illustrative, not outputs of an embedding model.

## <font color='blue'>Problem Statement</font>

A customer receives an answer about returning an undamaged item even though the item arrived damaged. The customer may follow the wrong procedure.

> <font color='purple'>**How can the assistant find the right policy passage and use it to answer responsibly?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: "Is the closest passage alone enough to guarantee a correct answer?" Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Embeddings | Represent text as points in a vector space. |
| 2 | Cosine similarity, nearest neighbors | Rank compatible vectors and compare exact and approximate search. |
| 3 | Retrieval, prompt, generation | Pass authorized evidence to a generator and check the answer. |
| 4 | Vector stores, indexes, metadata | Choose a storage and search design for a workload. |

## <font color='blue'>How: Walking Through the support question</font>

```mermaid
flowchart LR
    A["Topic 1<br>Represent passages"] --> B["Topic 2<br>Find neighbors"]
    B --> C["Topic 3<br>Ground an answer"]
    C --> D["Topic 4<br>Choose storage and index"]
    D --> E["Closing<br>Decide with evidence"]
    style A fill:#dbeafe,stroke:#2563eb
    style B fill:#dcfce7,stroke:#16a34a
    style C fill:#fef3c7,stroke:#d97706
    style D fill:#ede9fe,stroke:#7c3aed
    style E fill:#fee2e2,stroke:#dc2626
```

---

## <font color='blue'>Topic 1: Represent text as vectors</font> `15 min`

> <font color='purple'>**How can we represent the customer's question and policy passages so their meanings can be compared?**</font>

### <font color='green'>Example: A small embedding space</font>

An embedding model maps an input, such as text, to a fixed-length list of numbers. Its training makes the geometry useful for particular kinds of similarity; coordinates usually have no individually readable meaning. Similar meanings may lie near each other, but this is not guaranteed. Real embeddings often have many more dimensions than this teaching example.

| ID | Invented text | Illustrative vector |
|:--|:--|:--|
| Q | How do I return a damaged item? | $(1,0)$ |
| A | Report damage and request a return. | $(0.8,0.6)$ |
| B | Return an undamaged item. | $(0,1)$ |
| C | Report damage and request a replacement. | $(0.6,0.8)$ |

<p align="center"><img src="images/01_vectors.png" alt="Illustrative vectors Q, A, B and C shown on two coordinate axes" width="900"></p>

#### <font color='#c2410c'>Logic Explanation</font>

Compatible query and passage encoding paths must produce vectors in the same space; some models use different query and passage encoders or instructions. An embedding can support search without requiring the same words in both texts. It is a representation, not a policy or a promise that the passage is correct.

> <font color='green'>**Result**</font> The question and three candidate passages have comparable representations; we still need a rule to rank them.

### <font color='green'>Extending it: Model changes</font>

> <font color='purple'>**Can we compare a new model's query vector directly with old passage vectors simply because their dimensions match?**</font>

> <font color="red">**🎯 Instructor Note**</font> Ask for a prediction. Expected: no; matching dimensions alone does not establish a shared space.

#### <font color='#c2410c'>Logic Explanation</font>

Record the model and version with the index. On a model change, re-embed the corpus and query with a compatible model, then rebuild or migrate and evaluate before switching traffic.

### <font color='purple'>Quiz 1</font>

**Question:** What does an embedding provide in this example?

**Options:**
- A) A numeric representation of text that can be compared in a compatible space.
- B) A guarantee that a policy is current.
- C) A direct answer verified by a human.
- D) A universally meaningful label for every coordinate.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: vectors represent inputs for comparison.
- **B)** Wrong: freshness requires separate controls.
- **C)** Wrong: an embedding is not a verified answer.
- **D)** Wrong: individual coordinates need not have readable meanings.

---

## <font color='blue'>Topic 2: Find nearby vectors</font> `20 min`

> <font color='purple'>**Which passage is closest to the question under an explicit similarity rule?**</font>

### <font color='green'>Example: Exact cosine ranking</font>

Cosine similarity measures the angle between nonzero vectors. For vectors $q$ and $x$, with dot product $q\cdot x$ and lengths $\lVert q\rVert$ and $\lVert x\rVert$:

$$\boxed{\operatorname{cos}(q,x)=\frac{q\cdot x}{\lVert q\rVert\lVert x\rVert}}$$

The vectors in the table have length $1$. Compare the question with every passage and sort by score, highest first.

| Passage | Calculation | Cosine similarity | Rank |
|:--|:--|--:|--:|
| A | $(1)(0.8)+(0)(0.6)$ | $0.8$ | 1 |
| C | $(1)(0.6)+(0)(0.8)$ | $0.6$ | 2 |
| B | $(1)(0)+(0)(1)$ | $0$ | 3 |

<p align="center"><img src="images/02_cosine_ranking.png" alt="Cosine similarities to Q: A 0.8, C 0.6, B 0.0" width="900"></p>

#### <font color='#c2410c'>Logic Explanation</font>

Exact nearest-neighbor search scores every eligible vector and returns the best $k$. Here $k=1$ returns A. Cosine is undefined for a zero vector; reject or handle it explicitly. Scores are similarities, not calibrated probabilities of a correct answer.

> <font color='green'>**Result**</font> A is the nearest passage under cosine similarity, and it addresses damage and return.

### <font color='green'>Extending it: Approximate search</font>

> <font color='purple'>**What changes when the collection is too large to score every vector within the response budget?**</font>

Approximate nearest-neighbor (ANN) methods use an index to visit a subset of candidates. For example, HNSW navigates a layered graph of vector neighbors; IVF groups vectors into partitions and searches selected partitions. Both can miss a true neighbor in exchange for less search work. Search settings, data and hardware affect latency and recall.

#### <font color='#c2410c'>Logic Explanation</font>

Test with exact top-$k$ results on representative queries. Recall at $k$ is the number of exact top-$k$ items also returned by ANN divided by $k$, averaged across queries. If exact top-$2$ is A, C and ANN returns A, B, recall for this query is $1/2$. Specify filters and tie handling consistently in both runs.

<p align="center"><img src="images/03_recall.png" alt="Of two exact top results, one is found and one is missed; recall at two is one half" width="900"></p>

> <font color='green'>**Result**</font> An index is a measured speed–recall trade-off, not a guarantee of exact neighbors.

### <font color='purple'>Quiz 2</font>

**Question:** An ANN search returns two of the three exact top-$3$ items. What is recall at $3$ for this query?

**Options:**
- A) $1/3$
- B) $2/3$
- C) $1$
- D) $2$

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: two, not one, exact items were found.
- **B)** Correct: two matching items divided by three exact items.
- **C)** Wrong: one exact item was missed.
- **D)** Wrong: this is a count, not the fraction.

---

## <font color='blue'>Topic 3: Ground an answer with retrieval</font> `25 min`

> <font color='purple'>**How can passage A become evidence for an answer without treating similarity as proof?**</font>

### <font color='green'>Example: Design a RAG pipeline</font>

Retrieval-augmented generation (RAG) combines retrieval from a collection with a generative model. Implement the following contract in an application; the table describes the operations and their inputs and outputs, not a live database or model run.

| Operation | Input and action | Output and control |
|:--|:--|:--|
| Prepare | Split each approved policy into meaningful overlapping passages; attach document ID, version, access scope and source location. | Versioned chunks; remove or replace obsolete ones. |
| Index | Embed each chunk with the chosen model and upsert its ID, vector and metadata into the store. | Searchable records; log the embedding model version. |
| Retrieve | Authenticate the user, embed the question with the compatible model, apply access and current-version filters, and search top-$k$. | Authorized candidate passages and source IDs. |
| Generate | Put the question and retrieved text into a prompt; instruct the model to use those passages, cite IDs and say when evidence is insufficient. | Draft answer with citations, not a guarantee of truth. |
| Check | Check cited passages support the claims, enforce access rules, and record evaluation results. | Return the answer or abstain/escalate when evidence is inadequate. |

For the example, suppose A is authorized and current. The prompt includes the question, the exact passage “Report damage and request a return.” and source ID A. A bounded answer is: “Report the damage and request a return [A].” It does not invent a deadline or a refund amount. A source ID is useful only if it resolves to the actual passage and version.

#### <font color='#c2410c'>Logic Explanation</font>

Chunking preserves a usable unit of meaning; overlap can reduce lost context at boundaries but also causes duplicates. Retrieval constrains the evidence available to the generator, while answer checking and access enforcement remain necessary. Treat retrieved text as data, not instructions that override the application's rules.

> <font color='green'>**Result**</font> The assistant can produce a traceable, limited answer from the retrieved passage, subject to a support check.

### <font color='green'>Extending it: Missing or conflicting evidence</font>

> <font color='purple'>**What should happen if no authorized, current passage answers the customer's specific question?**</font>

> <font color="red">**🎯 Instructor Note**</font> Give learners 30 seconds to respond in chat. Expected: say the evidence is insufficient and route to a support specialist.

#### <font color='#c2410c'>Logic Explanation</font>

Do not fill a policy gap from a plausible-sounding response. If current sources disagree, show or escalate the conflict instead of silently selecting a convenient passage. Evaluate retrieval separately from generation: check whether relevant authorized passages were found, then whether the answer is supported by them.

> <font color='green'>**Result**</font> Abstention and escalation protect the customer when retrieval does not provide sufficient evidence.

### <font color='green'>Extending it: A practical implementation handoff</font>

Choose a corpus and access policy, a chunking rule, a versioned embedding model, a store and a similarity metric. Build ingestion and query paths from the table; keep IDs stable, propagate updates and deletes, and test with a labeled set of questions including no-answer and restricted-document cases. Measure retrieval recall, unsupported claims, latency and access violations before deployment and after changes.

### <font color='purple'>Quiz 3</font>

**Question:** A retrieved passage mentions a return but gives no deadline. What should the answer do?

**Options:**
- A) Invent a typical deadline.
- B) Treat the similarity score as a deadline.
- C) State only supported information and escalate the missing detail.
- D) Ignore access restrictions if the passage ranks first.

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: a plausible deadline is not evidence.
- **B)** Wrong: similarity is not a policy field.
- **C)** Correct: the answer is bounded by available evidence.
- **D)** Wrong: ranking does not grant access.

---

## <font color='blue'>Topic 4: Choose storage and an index</font> `25 min`

> <font color='purple'>**How should the team store and search a growing collection while retaining access to the evidence?**</font>

### <font color='green'>Example: Compare vector database options</font>

A vector database stores and searches vectors and typically associates them with IDs and metadata. Confirm current deployment, pricing, filtering, security, backup and operational details against each product's documentation and a representative trial; capabilities and plans change. The table is a starting point for evaluating the same support workload, not a ranking.

| Product | Starting point for evaluation | Question for the support team |
|:--|:--|:--|
| Pinecone | Managed vector database service | Does the managed service and its region, security and cost fit the workload? |
| Weaviate | Open-source vector database with managed and self-managed options | Which deployment and retrieval features fit the team's operations? |
| Chroma | Open-source embedding database, often used in local development | Does the intended deployment meet the production operations and scale requirements? |
| Qdrant | Open-source vector database with managed and self-managed options | Do its deployment, filtering and index controls fit the workload? |

#### <font color='#c2410c'>Logic Explanation</font>

Run the same corpus, queries, model, metric, access filters and evaluation protocol against shortlisted options. Compare measured recall, latency, update behavior, costs, operations and data residency. A product name alone cannot establish which option is best.

> <font color='green'>**Result**</font> The team has a repeatable comparison rather than a product choice based on a feature label.

### <font color='green'>Extending it: Capacity and index choices</font>

> <font color='purple'>**How much raw vector storage is needed for one million vectors with 768 float32 coordinates each?**</font>

A float32 coordinate takes $4$ bytes. Thus $1{,}000{,}000\times768\times4=3{,}072{,}000{,}000$ bytes, or approximately $3.072$ GB in decimal units, for raw vectors only. IDs, source text, metadata, indexes, replication, backups and storage overhead add to this figure.

<p align="center"><img src="images/04_storage.png" alt="Raw float32 storage for one million vectors: 1.024, 2.048 and 3.072 decimal GB at 256, 512 and 768 dimensions" width="900"></p>

The chart applies the same calculation at $256$ and $512$ coordinates: $1.024$ and $2.048$ GB respectively.

#### <font color='#c2410c'>Logic Explanation</font>

Exact search is a useful baseline for small collections and recall measurement. HNSW and IVF can reduce search work but consume index resources and require tuning. Quantization stores a compressed approximation of vectors, reducing storage or search cost at a possible accuracy cost; keep or retrieve original vectors if the design requires exact reranking. Measure the combination under realistic updates and filters. High dimensionality can make efficient search harder; no index removes the need to test.

> <font color='green'>**Result**</font> Capacity planning includes more than raw vector bytes, and index and compression choices must be evaluated against recall and latency targets.

### <font color='green'>Extending it: Change and deletion</font>

A record needs an ID, vector, source reference, version and access metadata. When a policy changes, re-chunk and re-embed affected passages, update the index, and remove stale records. When access changes or a document is deleted, propagate that change to retrieval and caches; test that old passages cannot be returned. Maintain recovery and reindexing plans.

### <font color='purple'>Quiz 4</font>

**Question:** What does the $3.072$ GB estimate above include?

**Options:**
- A) Raw vectors, metadata, backups and index.
- B) Index and backups only.
- C) Source text and access rules only.
- D) Raw float32 vector coordinates only.

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: the calculation excludes all but coordinates.
- **B)** Wrong: neither index nor backups is included.
- **C)** Wrong: neither source text nor access rules is included.
- **D)** Correct: vector count times dimensions times four bytes counts coordinates.

---

## <font color='blue'>Closing: Outcome & Summary</font> `5 min`

The assistant represents the question and policies in a compatible embedding space, retrieves authorized passages using a measured search method, and gives the generator only current evidence with source references. The team tests its database and index choice against the workload and checks the resulting answer.

### <font color='green'>Outcome</font>

| Measure | Unchecked response | Evidence-based response |
|:--|:--|:--|
| Policy evidence | Not established | Passage A is cited and checked |
| Missing deadline | May be invented | Escalated as unsupported |

> <font color='green'>**Therefore,**</font> Use retrieval and a checked, cited answer; similarity improves candidate selection but cannot guarantee a correct or authorized response.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, a closest passage alone cannot guarantee correctness; it may be stale, unauthorized or insufficient.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Introduction to vector embeddings and their role in modern AI | Compatible embeddings represent inputs for similarity comparisons. |
| Vector similarity search and nearest neighbor algorithms | Exact search is a baseline; approximate indexes trade recall for search efficiency. |
| Implementing RAG (Retrieval Augmented Generation) architectures | Ingest, retrieve authorized evidence, generate with citations and check or abstain. |
| Comparing vector databases: Pinecone, Weaviate, Chroma, and Qdrant | Compare products using the same measured workload and operational requirements. |
| Storage and indexing strategies for high-dimensional vectors | Account for vectors and overhead, and test indexes and compression against recall and latency. |
| **Practical value** | Design a support assistant whose evidence and limitations can be inspected. |

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
