# <font color='#1d4ed8'>Lecture Script: Data Lakes</font>

---

## <font color='blue'>Agenda</font>

| Topic | What we do | Learning objectives covered | Minutes |
|:-:|:--|:--|:-:|
| 1 | Organize a lake | Data lake architecture and organization for AI | 20 |
| 2 | Store media for AI | Handling multimedia data: images, audio, video for AI processing | 20 |
| 3 | Make data discoverable | Data cataloging and metadata management in data lakes | 20 |
| 4 | Choose storage and formats | Cost optimization strategies for large-scale AI data storage<br>File formats and storage optimization for AI workloads | 25 |
| — | Closing: Outcome & Summary | | 5 |
| | **Total** | | **90** |

> <font color="red">**🎯 Instructor Note**</font> Spend time on the decision and cost arithmetic in Topic 4; use the format comparison as a quick decision exercise.

---

## <font color='blue'>Scenario</font>

Imagine a Flipkart-style shopping app whose product team wants an AI system to find defective product listings from photographs, customer audio and short videos. The team receives many files and needs to find usable ones without losing track of their origins.

> <font color="red">**🎯 Instructor Note**</font> This is framing only; all records, sizes, prices, policies and results are invented for teaching and make no claim about Flipkart. The catalog is `data/teaching_catalog.csv`; locations are illustrative pointers, not accessible media.

---

## <font color='blue'>Problem Statement</font>

A reviewer cannot find a permitted photo from an old batch. A team pays to store multiple copies and cannot tell which copy is ready to use. The review is delayed.

> <font color='purple'>**How can the team organize, find and use its media while controlling storage cost?**</font>

> <font color="red">**🎯 Instructor Note**</font> Poll: “Should every file simply be put in the cheapest storage class?” Give learners 30 seconds to respond in chat. Reveal the answer in the Closing.

---

## <font color='blue'>What We Will Use</font>

| Topic | Tools | In one line |
|:-:|:--|:--|
| 1 | Lake zones | Keep received files and prepared outputs distinguishable |
| 2 | Media files and pointers | Preserve media while describing how to find and process it |
| 3 | Catalog and metadata | Record ownership, review and location for discovery |
| 4 | Cost model and file formats | Compare access needs, expenses and suitable representations |

---

## <font color='blue'>How: Walking Through the Media Decision</font>

```mermaid
flowchart LR
    A["Topic 1: Zones"] --> B["Topic 2: Media"]
    B --> C["Topic 3: Catalog"]
    C --> D["Topic 4: Cost and formats"]
    D --> E["Closing: Decision"]
```

---

## <font color='blue'>Topic 1: Organize a Lake</font> `20 min`

> <font color='purple'>**Where should the team put received files and prepared files so that people can tell them apart?**</font>

### <font color='green'>Example: two zones for 120 records</font>

A data lake is a storage environment that can retain different kinds of data, including files in their original form and prepared data for later analysis or AI. Storage alone does not make data trustworthy: organize it and apply permissions, ownership and checks. A lake can support analytics alongside a warehouse; neither is automatically a replacement for the other.

Here each catalog row represents one separately stored media asset; a row's zone describes that asset's current location. **Raw** means received with minimal change; **curated** means prepared for a defined use. A production design may add an intermediate zone and retain both original and derived files with lineage. These labels describe processing, not automatic permission to use an item.

| Zone | Example | Catalog records |
|:--|:--|--:|
| Raw | Received product photo | 60 |
| Curated | Prepared photo for a review task | 60 |
| Total | Both zones | 120 |

#### <font color='#c2410c'>Logic Explanation</font>

The inventory has $60+60=120$ records. The bars count catalog records, not files copied from one zone to another; zone membership alone does not prove quality.

<p align="center"><img src="images/01_zones.png" alt="Bar chart showing 60 raw and 60 curated catalog records." width="900"></p>

> <font color='green'>**Result**</font> A zone tells the team where a file is in the preparation journey; further checks determine whether it is usable.

### <font color='green'>Extending it: a new arrival</font>

> <font color='purple'>**A product video has just arrived and has not been reviewed. Where would it go and what should be recorded?**</font>

Give learners 30 seconds to respond in chat.

> <font color="red">**🎯 Instructor Note**</font> Expected: raw storage, its source, owner and location; review and access remain separate decisions.

> <font color='green'>**Result**</font> The team can preserve the arrival and trace it before producing a reviewed derivative.

### <font color='purple'>Quiz 1</font>

**Question:** What does placing a file in a curated zone establish by itself?

**Options:**
- A) The file is organized as a prepared asset, but its permission and fitness still need checks.
- B) Anyone can use the file for any purpose.
- C) All raw files have been deleted.
- D) The file cannot be changed.

**Correct Answer:** A

**Explanation:**
- **A)** Correct: the label identifies a stage, not a guarantee of authorization or quality.
- **B)** Wrong: access and permitted use must be checked.
- **C)** Wrong: a zone label says nothing about deletion.
- **D)** Wrong: immutability requires separate controls.

---

## <font color='blue'>Topic 2: Store Media for AI</font> `20 min`

> <font color='purple'>**Once files have a place, what must the team preserve to use images, audio and video?**</font>

### <font color='green'>Example: compare the media footprint</font>

The catalog describes 40 images of $1$ GB each, 40 audio files of $2$ GB each and 40 videos of $6$ GB each. These deliberately simple sizes make the arithmetic visible, not realistic estimates of actual files.

| Media | Count | Size per file | Total | Useful technical metadata |
|:--|--:|--:|--:|:--|
| Image | 40 | 1 GB | 40 GB | Dimensions and image format |
| Audio | 40 | 2 GB | 80 GB | Duration, sample rate and channels |
| Video | 40 | 6 GB | 240 GB | Duration, frame rate and codec |

#### <font color='#c2410c'>Logic Explanation</font>

Multiply count by size for each type: $40\times1=40$, $40\times2=80$, $40\times6=240$ GB. All files total $40+80+240=360$ GB. Video is $240/360=2/3$ of this invented footprint, despite having the same number of records as each other type.

<p align="center"><img src="images/02_media_volume.png" alt="Bar chart showing 40 GB of images, 80 GB of audio, and 240 GB of video." width="900"></p>

The media objects remain in storage. A catalog record carries a stable identifier and a location pointer, not the actual picture, waveform or video. A processing job retrieves an authorized file, decodes it using an appropriate reader and creates useful derivatives such as resized images, audio segments or sampled frames. Preserve the original and link each derivative to its source and processing version when required.

> <font color='green'>**Result**</font> Equal file counts do not mean equal storage needs; video dominates this particular example.

### <font color='green'>Extending it: sensitive audio</font>

> <font color='purple'>**An audio file may contain a customer's voice. Is its pointer sufficient permission for training?**</font>

> <font color="red">**🎯 Instructor Note**</font> No. Check permitted purpose, applicable privacy rules, approval and access controls; restrict or exclude recordings where use is not permitted.

> <font color='green'>**Result**</font> Discoverability and authorization are different checks.

### <font color='purple'>Quiz 2</font>

**Question:** Which design best supports finding and processing a video?

**Options:**
- A) Put the video name in a list and discard the file.
- B) Store the media file separately and record its location, format, owner and permitted-use information.
- C) Assume a location pointer grants every user access.
- D) Store only a count of videos.

**Correct Answer:** B

**Explanation:**
- **A)** Wrong: a name cannot reconstruct discarded media.
- **B)** Correct: the file remains available and metadata supports discovery and safe use.
- **C)** Wrong: a pointer is not authorization.
- **D)** Wrong: a count cannot locate or decode an individual video.

---

## <font color='blue'>Topic 3: Make Data Discoverable</font> `20 min`

> <font color='purple'>**How does a reviewer find the right permitted file among the stored objects?**</font>

### <font color='green'>Example: read a catalog record</font>

A **data catalog** is a searchable inventory of data assets and their metadata, meaning information that describes the assets. It can record a location and schema as well as business details such as ownership and intended use. The teaching CSV is a simplified catalog, not a production catalog service.

| Field | Example | Decision it supports |
|:--|:--|:--|
| Asset ID | `image-001` | Identify the individual record |
| Location | `example://lake/image/image-001.jpg` | Find the separately stored object; this is a fictional pointer |
| Owner | `media-team` | Know whom to contact |
| Zone / review | raw / approved | Understand preparation and review status |
| Size / modality | 1 GB / image | Plan processing and storage |

Approval in this exercise is a review label; it does not itself grant access or prove consent. Actual permitted use, provenance, access policy and retention should also be maintained, checked with the owner, and kept current. The location and the object's permission must agree; a catalog entry does not enforce permission by itself.

<p align="center"><img src="images/03_review.png" alt="Bar chart showing 90 approved and 30 records requiring review." width="900"></p>

#### <font color='#c2410c'>Logic Explanation</font>

Of $120$ catalog rows, $90$ have review status approved and $30$ still require review. The approved share is $90/120=75\%$. This is a review count, not a count of assets cleared for every use.

> <font color='green'>**Result**</font> A catalog helps the reviewer locate a candidate and identify the checks and owner, but cannot alone guarantee authorized use.

### <font color='green'>Extending it: metadata becomes stale</font>

> <font color='purple'>**The media moves but the catalog location is not updated. What happens?**</font>

> <font color="red">**🎯 Instructor Note**</font> The pointer may fail or point to an old copy. Update metadata as part of the move, verify the link and retain an audit trail.

> <font color='green'>**Result**</font> Catalog maintenance matters as much as initial registration.

### <font color='purple'>Quiz 3</font>

**Question:** Which catalog field most directly tells a reviewer whom to contact about an asset?

**Options:**
- A) Size
- B) Media type
- C) Owner
- D) Zone

**Correct Answer:** C

**Explanation:**
- **A)** Wrong: size describes volume.
- **B)** Wrong: media type describes the kind of content.
- **C)** Correct: owner identifies the responsible team or person.
- **D)** Wrong: zone describes organization, not accountability.

---

## <font color='blue'>Topic 4: Choose Storage and Formats</font> `25 min`

> <font color='purple'>**Now that files can be found, how can the team reduce expense without preventing timely use?**</font>

### <font color='green'>Example: compare one month of storage</font>

The same $360$ GB inventory has $180$ GB tagged frequent and $180$ GB tagged infrequent, based on the teaching catalog's assumed access pattern. Compare the alternatives for one full month at constant volume. These are hypothetical rates, not a quote or a real provider's price.

| Assumption | Value |
|:--|:--|
| Frequent storage | ₹2 per GB-month |
| Infrequent storage | ₹0.50 per GB-month |
| Retrieval from infrequent storage | ₹0.20 per GB retrieved |
| Infrequent volume retrieved during the month | 36 GB, or 20% of 180 GB |
| Other charges in this simplified comparison | ₹0; requests, transfers, transitions, minimum durations, taxes and copies excluded |

$$\boxed{\text{monthly cost}=\text{storage cost}+\text{retrieval cost}+\text{other applicable charges}}$$

| Option | Storage | Retrieval | Total |
|:--|--:|--:|--:|
| All frequent | $360\times ₹2=₹720$ | ₹0 | ₹720 |
| Mixed | $180\times ₹2+180\times ₹0.50=₹450$ | $36\times ₹0.20=₹7.20$ | ₹457.20 |

#### <font color='#c2410c'>Logic Explanation</font>

The mixed option saves $₹720-₹457.20=₹262.80$ for this month, or $₹262.80/₹720=36.5\%$. The bars compare only the stated charges. Retrieval volume is an assumption, not a count of distinct files or a guarantee of future usage.

<p align="center"><img src="images/04_cost.png" alt="Bar chart of hypothetical monthly costs: 720 rupees for all frequent storage and 457.2 rupees for mixed tiers." width="900"></p>

> <font color='green'>**Result**</font> Mixed tiers cost less under these assumptions, provided the less frequent tier meets the team's retrieval time and access needs.

### <font color='green'>Extending it: lifecycle and access</font>

A **retention policy** defines how long an asset must be kept or when it may be deleted, subject to legal holds and business rules. A **lifecycle rule** can move an eligible object to another storage class or expire it according to a policy. The storage class controls an access and cost trade-off; retrieval charges are costs for getting data back, not the retention period. Minimum storage duration charges, transition fees and restore delays can apply in real services. Check the current provider terms, especially before deleting or moving files early. Do not delete merely because an object is infrequently used.

> <font color='purple'>**If a team must retrieve a file immediately during an incident, does the lowest storage price alone settle the choice?**</font>

> <font color="red">**🎯 Instructor Note**</font> No. Compare retrieval time and charges, access frequency, required retention and minimum-duration terms with the business need.

> <font color='green'>**Result**</font> The cheapest storage rate can be a poor operational choice.

### <font color='green'>Extending it: match format to workload</font>

| Data and task | Suitable representation | Trade-off |
|:--|:--|:--|
| Search or analyze selected fields across many catalog records | Parquet, a column-oriented file format, for tabular metadata or derived features | Can read selected columns efficiently and supports compression; conversion has a cost and benefit depends on workload |
| Exchange a small human-readable table | CSV | Easy to inspect, but types and structure require care and large scans can be inefficient |
| Keep photographs, recordings and video for processing | Media files in suitable image, audio or video formats, referenced by IDs and locations | Preserve appropriate codecs and quality; decoding and storage still cost resources |

A columnar table can hold metadata or derived features and reference separate objects; it does not replace JPEG image encoding or the audio/video codecs used to decode media. Compression and partitioning by a frequently used filter can reduce read volume, but too many small files or badly chosen partitions can add overhead. Measure the actual workload rather than assuming one format or partition scheme always wins.

> <font color='green'>**Result**</font> Use a format for the access pattern, while retaining media in suitable media formats.

### <font color='purple'>Quiz 4</font>

**Question:** In the mixed-tier example, what is the hypothetical total for the month including retrieval?

**Options:**
- A) ₹450.00
- B) ₹720.00
- C) ₹367.20
- D) ₹457.20

**Correct Answer:** D

**Explanation:**
- **A)** Wrong: ₹450 is storage only and excludes ₹7.20 retrieval.
- **B)** Wrong: ₹720 is all-frequent storage.
- **C)** Wrong: ₹367.20 leaves out the ₹90 infrequent storage charge.
- **D)** Correct: ₹360 frequent storage + ₹90 infrequent storage + ₹7.20 retrieval = ₹457.20.

---

## <font color='blue'>Closing: Outcome & Summary</font> `5 min`

The reviewer needs a managed path from arrival to use: place each object in an appropriate zone, retain media in suitable formats, find a candidate through its catalog entry, and check authorization before retrieval. Use actual access needs and provider terms when choosing storage.

### <font color='green'>Outcome</font>

| Measure | All frequent | Mixed tiers |
|:--|--:|--:|
| Invented inventory | 360 GB | 360 GB |
| Illustrative monthly cost, including stated retrieval | ₹720 | ₹457.20 |
| Access consideration | Frequent access assumed | Check retrieval time and charges |

> <font color='green'>**Therefore,**</font> organize and catalog the files, enforce permitted use and choose tiers and formats for the workload. The mixed option saves ₹262.80 in this example, but the decision depends on timely access and the charges omitted from the simplified model.

> <font color="red">**🎯 Instructor Note**</font> Reveal the poll: no, the cheapest class for every file ignores retrieval time, retrieval charges, minimum durations and retention obligations.

### <font color='green'>Summary</font>

| Learning objective | Takeaway |
|:--|:--|
| Lake architecture and organization | Separate received and prepared data with clear controls and lineage. |
| Multimedia | Keep media objects in suitable formats and record pointers and processing details. |
| Catalog and metadata | Describe location, ownership and review status; keep entries current and check permission. |
| Storage cost | Compare storage, retrieval and other relevant charges against access and retention needs. |
| File formats | Match columnar metadata or features and media formats to the workload. |
| **Practical value** | A business team can find a candidate file, assess its use and make a reasoned storage decision. |

Technical references for the mentor: [Apache Parquet overview](https://parquet.apache.org/docs/overview/), [AWS catalog metadata](https://docs.aws.amazon.com/lake-formation/latest/dg/creating-tables.html), and [AWS lifecycle considerations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/lifecycle-transition-general-considerations.html). Provider examples illustrate concepts, not the hypothetical prices above.

---

# <font color='red'>Launch the Feedback Poll</font>

> <font color="red">**🎯 Instructor Note**</font> Reminder: launch the feedback poll now to collect learner feedback.
