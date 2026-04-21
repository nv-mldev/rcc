# Artificial Intelligence in Oncology
## A Strategic Vision for the Regional Cancer Centre

---

<div class="doc-meta-table">

| | |
|---|---|
| **Document Title** | Artificial Intelligence in Oncology — A Strategic Vision for the Regional Cancer Centre |
| **Version** | Version 2 — Revised April 2026 |
| **Prepared For** | The Director, RCC, Trivandrum |
| **Prepared By** | RCC AI Strategy Working Group |
| **Date** | April 2026 |
| **Classification** | 🔒 Confidential — For Internal Strategic Review Only |
| **Distribution** | Restricted to named recipients. Not for public circulation. |
| **Version Notes** | v2 incorporates revised timeline, phased budget, parallel track architecture, regulatory corrections (DPDPA 2023), Patient Digital Twin as the computational core and predictive modeling substrate, Premier Engineering & Science Institute collaboration from Month 1, and an assumptions table for RCC team verification. |

</div>

---

## ⚠️ Assumptions Checklist — For RCC Team Verification

**Before this plan is finalized, the RCC team must verify the following assumptions. Each unchecked item requires a plan adjustment.**

### Existing Digital Systems

| # | Assumption | Please Verify | Verified By |
|---|-----------|---------------|-------------|
| A1 | PACS is live and DICOM data is actively flowing from CT, MRI, and PET scanners | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A2 | PACS contains retrospective DICOM data (>2 years of scans accessible) | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A3 | LIS (Laboratory Information System) is live and lab results are stored digitally | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A4 | LIS exports are available in HL7/FHIR or structured format (CSV, database) | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A5 | Billing system is live and contains structured patient encounter and procedure data | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A5a | **No EHR is currently deployed at RCC — EHR deployment is part of Track B** | ✅ Confirmed | v2 |
| A6 | A digital pathology scanner is available at RCC | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A7 | Pathology slides (glass) are physically stored and retrievable for scanning | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A8 | Clinical notes are primarily handwritten (paper-based) | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A9 | Clinical notes contain mixed English and Malayalam (code-switching) | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A10 | Some clinical notes exist as voice dictations on devices/phones | ☐ Correct ☐ Partially correct ☐ Incorrect | |

### Data Volume and Quality

| # | Assumption | Please Verify | Verified By |
|---|-----------|---------------|-------------|
| A11 | PACS contains at least 5,000 CT scans available for retrospective AI training | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A12 | LIS contains at least 3 years of structured lab results linked to patient IDs | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A13 | Patient records span at least 10 years of longitudinal data | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A14 | A consistent patient ID exists across PACS, LIS, and billing (or can be linked) | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A15 | Physical paper records are stored in an organized, retrievable manner by patient | ☐ Correct ☐ Partially correct ☐ Incorrect | |

### Infrastructure and Connectivity

| # | Assumption | Please Verify | Verified By |
|---|-----------|---------------|-------------|
| A16 | RCC has dedicated server room space available for on-premise GPU infrastructure | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A17 | Reliable redundant power (UPS/generator) is available in the server room | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A18 | Internal hospital network connects clinical departments to a central server | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A19 | PACS can be queried programmatically (DICOM C-FIND/C-MOVE supported) | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A20 | LIS has an API or database access method for bulk data export | ☐ Correct ☐ Partially correct ☐ Incorrect | |

### Organizational

| # | Assumption | Please Verify | Verified By |
|---|-----------|---------------|-------------|
| A21 | At least one radiologist is willing to serve as Clinical Champion for PACS AI | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A22 | At least one pathologist is willing to serve as Clinical Champion for pathology AI | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A23 | RCC administration can allocate dedicated time for Clinical Champions (not voluntary/ad hoc) | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A24 | Ethics committee approval for retrospective data use can be obtained within 3 months | ☐ Correct ☐ Partially correct ☐ Incorrect | |
| A25 | RCC leadership can commit ₹3–5 Crore seed funding from reserves or state allocation | ☐ Correct ☐ Partially correct ☐ Incorrect | |

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [AI in RCC — Why Now and Why Here](#2-ai-in-rcc)
3. [The Patient Digital Twin](#3-the-patient-digital-twin)
4. [AI in Hospital Operations — The Smart Hospital](#4-ai-in-hospital-operations)
5. [Technical Requirements — Building Towards the Twin](#5-technical-requirements)
6. [Execution — The Three-Track Plan](#6-execution)
7. [Organisation and Governance](#7-organisation-and-governance)
8. [Funding Strategy](#8-funding-strategy)
9. [Impact — Local, National, and Global](#9-impact)
10. [The Ask — What We Need to Begin](#10-the-ask)
11. [Navigating the AI Landscape — A Decision Framework](#11-navigating-the-ai-landscape)
12. [Appendix A — Emerging Horizons](#appendix-a-emerging-horizons)
13. [Appendix B — Technical Architecture](#appendix-b-technical-architecture)
14. [Appendix C — Glossary](#appendix-c-glossary)
15. [Appendix D — Key References](#appendix-d-key-references)

---

## 1. Executive Summary

India registers over 1.4 million new cancer cases each year. Most patients across regional settings arrive at advanced stage — when the window for cure is already narrow. RCC already has the digital infrastructure to change this: an active PACS, a live Laboratory Information System, a billing system, and a digital pathology scanner. The AI programme proposed here starts on those systems today.

---

### What Patients Get

- **Earlier detection** — AI screening of radiology and pathology finds cancers that are easily missed at early stage, before symptoms appear.
- **More accurate diagnosis** — multimodal AI cross-checks imaging, histology, labs, and molecular markers simultaneously, reducing diagnostic error and missed co-pathologies.
- **Treatment simulated before it is given** — the Patient Digital Twin models how a tumour responds to proposed therapies on the computer, before any decision is made at the bedside, so clinicians choose the option most likely to work for *this* patient.
- **Adaptive therapy** — as treatment proceeds and new data arrives, the twin updates continuously; the plan adjusts, not months later but within days.
- **Continuous molecular surveillance** — liquid biopsy monitoring feeds the twin, giving the earliest possible signal of recurrence or treatment resistance — without waiting for a follow-up scan.

---

### What the Hospital Gets

- **Shorter queues and higher throughput** — AI triage prioritises urgent cases automatically, reducing bottlenecks in radiology, pathology, and OPD. Comparable implementations have cut median OPD wait times by 80% and moved appointments up by 14–15 days.
- **Higher bed utilisation** — predictive discharge modelling and length-of-stay forecasting reduce avoidable admissions and free beds faster; Cleveland Clinic's AI command centre lifted clinical capacity 30% in key departments.
- **Lower drug wastage** — chemotherapy compounding and inventory AI match preparation volumes to actual patient schedules, reducing expensive wastage and improving pharmacy safety.
- **Faster revenue cycle** — automated clinical coding and insurance pre-authorisation cut billing delays and reduce claim rejections. Cleveland Clinic's AI coding system improved documentation accuracy by 40%, processing hundreds of encounters per minute.
- **Smarter operations** — equipment downtime prediction, ward staffing optimisation, and OT scheduling AI reduce idle time and overtime; AI-driven OR scheduling has demonstrated 11× return on investment.

---

### What Clinicians and Administrators Get

- **Hours returned** — documentation AI drafts clinical notes, discharge summaries, and referral letters from structured data; clinicians review and sign rather than compose. Studies show 40–66 minutes saved per physician per day, with burnout falling from 51.9% to 38.8%.
- **One patient, one timeline** — the Digital Twin surfaces every data point — imaging, pathology, labs, treatment history, genomics — in a single longitudinal view. No more opening five systems to understand one patient.
- **Research as a by-product** — every consented patient interaction becomes a structured, de-identified research record; the same data that runs the clinic also builds the evidence base.

---

### The Foundation — Mission and Governance

This programme is delivered through the **RCC Centre for AI in Oncology**, a Section 8 non-profit Foundation whose mission extends well beyond deploying one system. The Foundation's mandate rests on three long-term pillars:

1. **Research** — sustained oncology AI research on prediction, early detection, and diagnostic augmentation, delivered through peer-reviewed publication, open benchmarks, and collaborations with premier engineering and medical institutes.
2. **Translation to Care** — moving validated research into everyday clinical practice at RCC, so the patients funding the work are the first to benefit.
3. **Public Good** — open access to data, models, and clinical tools wherever legally and ethically possible, so that regional cancer centres across India can replicate what RCC builds.

The **Patient Digital Twin** is the Foundation's first flagship research programme. Subsequent programmes — population screening AI, rare-cancer research, clinical trial simulation, federated learning with other cancer centres — will follow as the Foundation matures.

![Figure 1.1 — Foundation mission, pillars, and programme pipeline](images/I20.png)

*Figure 1.1 — Foundation mission: three pillars (Research / Translation to Care / Public Good) with the Patient Digital Twin as the first flagship programme and a pipeline of future programmes.*

---

### Organisation

The Foundation operates with a lean governance structure designed for a research-led institution embedded in a clinical centre:

| Role | Responsibility |
|---|---|
| **Board of Trustees** | Strategic oversight, fiduciary, Foundation mission |
| **Director, RCC** (ex officio) | Clinical authority, institutional linkage |
| **Chief AI Officer** | Technical direction, research programme leadership |
| **Clinical Leads** (Radiology, Oncology, Pathology) | Domain validation, clinical deployment sign-off |
| **Programme Manager** | Track execution, vendor oversight, reporting |
| **Data & Ethics Officer** | Consent, de-identification, IRB liaison |
| **Industry / Academic Partners** | Contracted delivery, joint research |

*Figure 1.2 — Organisation chart (detailed structure in §7 — Organisation and Governance)*

---

### Delivery — Three Parallel Tracks

The work runs as three parallel tracks, not phases, because clinical value, infrastructure, and research must advance together:

- **Track A — Immediate AI**: Deploy AI on existing PACS, LIS, billing, and pathology systems now — no new infrastructure required. Early clinical results within 6–12 months.
- **Track B — Data Infrastructure**: Build the EHR, central data lake, and digitisation pipeline to feed increasingly powerful AI.
- **Track C — Research**: Open the Premier Institute collaboration sandbox once clean, de-identified data is available.

**Track A produces measurable results before infrastructure is complete — giving leadership concrete evidence for funders and the board before committing to the larger investment.**

---

## 2. AI in RCC — Why Now and Why Here

### 2.1 The Cancer Burden in India

| Metric | Figure |
|--------|--------|
| New cancer cases per year (India) | ~1.46 million |
| Cancer deaths per year (India) | ~900,000 |
| Cases diagnosed at Stage III or IV | ~60–70% |
| Oncologists per 100,000 population | ~0.5 (vs. 8–10 in developed nations) |
| 5-year survival rate (all cancers, India) | ~40% (vs. 65%+ in the US) |

The challenge is structural. AI is not a replacement for clinical judgment — it is a force multiplier that lets every clinician do more, catch more, and decide better.

### 2.2 RCC's Unique Advantage — Digital Systems Already Running

Unlike many regional hospitals, RCC has a running digital infrastructure. This changes what is possible in the near term:

| System | What It Contains | AI Opportunity |
|--------|-----------------|----------------|
| **PACS** | CT, MRI, PET scans in DICOM format | Lung nodule detection, lesion flagging, radiotherapy planning AI — deployable within 6 months |
| **LIS** | Structured lab results, tumor markers, blood panels | Predictive risk models, treatment response indicators, toxicity early warning |
| **Billing System** | Patient encounter and procedure data | Operational AI — scheduling, bed management, no-show prediction |
| **Digital Pathology** | Scanner available; slides need to be taken | Histopathology grading AI for breast, cervical, oral cancers — deployable once slides are scanned |
| **Clinical Notes** | Handwritten/dictated; mixed English-Malayalam | Requires dedicated digitization effort — this is Track B, not Track A |

This is not a greenfield problem. AI work can begin on these systems today, in parallel with building the broader data infrastructure.

### 2.3 The Window of Opportunity

Leading cancer centres globally are racing to integrate AI. Mayo Clinic now runs over 250 active AI research and deployment projects; Cleveland Clinic operates a real-time AI command centre managing beds, surgery scheduling, and staffing across its entire system. In India, the conversation is just beginning — and RCC has the clinical volume, existing digital infrastructure, and institutional credibility to lead it in the regional cancer care landscape.

The cost of waiting is not zero. Every year without AI is another year of late-stage diagnoses that earlier detection could have caught, and another year of administrative burden that clinicians carry instead of patients.

---

## 3. The Patient Digital Twin

### 3.0 A Problem Every Clinician Knows

Consider a patient — let us call her Meena — who has been coming to RCC for three years. Over that time, she has had six CT scans, dozens of blood tests, three biopsy reports, two radiotherapy planning sessions, and scores of clinical consultations. Her oncologist knows her well. But when the doctor sits down to review her case today, the CT scans are in one system, the lab reports in another, the pathology slides in a third cabinet, and the clinical notes are handwritten across multiple files.

The doctor must mentally assemble this picture — under time pressure, between patients, without missing the connection between a rising tumour marker last month and a shadow on last year's scan. This is not a failure of clinical skill. It is a failure of information architecture.

But scattered data is only half the problem. Even with everything on one screen, the oncologist would still be left asking questions the data alone cannot answer: *How will Meena's disease progress over the next six months? How will she respond to regimen A versus regimen B? What happens if we reduce her dose to manage toxicity? Is today's lab value consistent with her expected trajectory, or is it an early signal?* Today, these questions are answered by mental simulation under time pressure — guideline lookup, recall of similar patients, extrapolation from memory. Under a full clinic load, they often do not get asked at all.

**This is not just a failure of information architecture. It is a failure of clinical computation — the absence of a model that unifies *and* predicts.**

**This is the problem we are solving.**

### 3.1 The Big Idea — A Living Model of Every Patient

What if every patient at RCC had a living digital replica? Not a static file, not a dashboard — a continuously updated, AI-powered model of the patient. It assembles every piece of clinical data across every modality, but it does not stop there. The twin **predicts** — modelling disease progression, simulating how the patient will respond to different treatments, and surfacing risks before they become crises. Clinicians access it through a single scrollable timeline; underneath, it is running the patient's data through predictive models and updating itself every time new information arrives.

The National Academies of Sciences, Engineering, and Medicine defines a digital twin as *"a set of virtual information constructs that mimics the structure, context, and behavior of a natural, engineered, or social system, is dynamically updated with data from its physical twin, has a predictive capability, and informs decisions that realize value."* In oncology, this means the twin is not just a record — it is a living model that evolves with the patient, recalibrates as new data arrives, and informs clinical decisions in real time.

When the doctor opens Meena's twin, they see her complete three-year journey — **and its predicted future**.

*What the twin shows (the past, unified on one timeline):*

- Her CT scans from six visits — side by side, with AI highlighting changes between them
- Her tumour marker trend over 36 months — a trajectory, not just today's value
- Her pathology grade from the biopsy — with AI confirming or flagging the human reading
- Her treatment history — chemotherapy cycles, radiotherapy doses, response markers
- Her clinical notes — searchable, summarised, translated from handwritten Malayalam and English

*What the twin predicts (the future, simulated):*

- Her recurrence risk over the next six months, with confidence intervals — a trajectory, not a single number
- Her projected response to each candidate next-line regimen, simulated on the twin before any decision is made at the bedside
- Her predicted toxicity profile at standard and reduced doses — so the oncologist can weigh benefit against harm with evidence, not intuition
- Alerts when her trajectory deviates from what the twin expected — early warning before a crisis emerges

**One screen. One patient. Everything known — and everything the twin can predict.**

This is the Patient Digital Twin. It is not a product you buy off a shelf, and it is not a dashboard. It is a living model of the patient — built piece by piece from the data RCC already has and the data that will be structured over the coming years, and continuously trained to predict what comes next.

> A digital twin moves beyond a single biomarker or diagnostic test. By modelling and simulating treatment predictions for multiple drugs simultaneously, it informs the decisions of clinicians and patients — while continuously deepening its own understanding of that patient's biology. *(Asghar & Chung, Nature Reviews Cancer, 2025)*

### 3.2 How the Twin is Built — From Data to Understanding

The Digital Twin is the destination. Everything else in this plan is the road to get there.

The twin is built in three stages that run in parallel — not sequentially:

| Stage | What it builds into the twin | Precondition to begin |
|---|---|---|
| **Track A — Immediate** | Imaging (CT/MRI/PET), pathology slides, lab results, billing data | PACS accessible · ethics approval · seed funding |
| **Track B — Infrastructure** | Electronic Health Records, clinical notes, full data lake | Track A delivering results · integrator contracted |
| **Track C — Research** | Genomics, advanced multimodal AI models, predictive analytics | Data lake live · clean de-identified data available |

From day one — even before the full infrastructure is built — the twin begins. It starts with what exists: the scans, the lab reports, the pathology. It grows richer as more data is connected. By Year 3, it is a complete, continuously updated portrait of every patient at RCC.

**The bidirectional loop — what makes the twin alive:**

The twin is not a one-way data repository. It operates as a continuous bidirectional loop between the real patient and their virtual representation:

- **Real patient → Twin:** Every new scan, lab result, biopsy, and clinical note updates the twin's model — recalibrating its predictions to reflect the current state of the patient's biology
- **Twin → Clinician:** The twin generates treatment simulations, risk scores, and alerts — presented to the oncologist at the point of care
- **Clinician → Twin:** The clinician's decision — confirm, override, or modify — is recorded back into the twin, closing the feedback loop and improving future predictions
- **Twin → Patient:** The treatment plan informed by the twin is administered to the real patient
- **Patient outcomes → Twin:** Response data, new scans, and lab results from that treatment flow back into the twin — deepening its accuracy for this patient and, in aggregate, for all future patients

*"The bidirectional interaction between the virtual and the physical is central to the digital twin."* — National Academies of Sciences, Engineering, and Medicine *(via Asghar & Chung, Nature Reviews Cancer, 2025)*

This loop is what distinguishes a digital twin from a simple dashboard. The twin learns. It improves. And it does so continuously, at every patient encounter.

### 3.3 What the Twin Does for a Clinician

The twin is not a tool that sits in a research lab. It is designed to live in the clinical workflow — visible to the treating doctor at the point of care. Published evidence from *Nature Reviews Cancer* (2025) identifies four core clinical applications of digital twin technology in oncology — all of which are within scope for RCC:

**1. Personalized, individualized treatment predictions.** Rather than relying on population-level response statistics, the twin generates predictions specific to this patient's biology, history, and data profile. Treatment decisions move from "what works for most patients like her" to "what is predicted to work for her."

**2. Tumour evolution tracking.** At the time of relapse, a new biopsy or liquid biopsy updates the twin's molecular model. Lab results and imaging obtained between biopsies are placed in context of the updated biology. The twin recalibrates — generating new treatment predictions that reflect how the tumour has changed.

**3. Treatment simulation before administration.** The twin can be used to simulate how a patient will respond to multiple drug combinations before treatment begins. For difficult-to-treat cancers — triple-negative breast cancer, pancreatic cancer — where adverse effects can be severe and irreversible, this simulation layer can identify the optimal regimen before a single dose is given. *Simulate before you treat.*

**4. Clinical trial simulation.** Digital twins of individual patients can be assembled into virtual trial cohorts — enabling RCC to participate in and design studies without requiring large physical patient populations. Companies can simulate how novel drugs perform as single agents or in combinations, accelerating drug development. The average cost of bringing a new cancer drug to market exceeds **$2 billion** — in silico trial simulation using digital twins is increasingly recognised by the FDA and EMA as a pathway to reduce that burden, particularly for rare cancers where large-scale physical trials are infeasible. *(Olawade et al., 2026)*

**5. The twin as clinical copilot.** As the technology matures, validated therapy-rehearsal twins act as clinical copilots — continuously recalibrating as new data arrives, running up to **1,000 therapy simulations in under one second**, and presenting the treating oncologist with ranked treatment options alongside projected survival benefits and toxicity profiles. *(Karaman & Sebin, 2025)*

> **Published evidence snapshot:**
> - Triple-negative breast cancer: MRI-based digital twin predicting treatment response — **AUC 0.82** *(Wu et al., 2025)*
> - Prostate cancer adaptive therapy: cyclical abiraterone protocol guided by PSA kinetics — delayed drug resistance and extended disease control *(Camacho-Gomez et al., 2025)*
> - Glioblastoma radiotherapy: adaptive dosing delayed median progression by **~6 days** with lower total radiation dose *(UT Austin, via Karaman & Sebin, 2025)*
> - AML chemotherapy scheduling: personalised model **avoided leukopenia in 10 of 13 cases** *(Academic consortium, via Karaman & Sebin, 2025)*

**What a clinician sees on the Patient Digital Twin:**

| Data Stream | What it shows |
|---|---|
| Medical Imaging | CT, MRI, PET scans across time — AI flags changes between visits |
| Pathology | Biopsy slide grades — AI confirms grading and flags disagreements |
| Lab Results | Tumour markers, blood counts, organ function — plotted as trends, not single values |
| EEG / ECG Signals | Cardiac and neurological monitoring where clinically relevant |
| Clinical Notes | Every consultation note — searchable, summarised, language-agnostic |
| Genomics | Mutation profile and drug sensitivity markers — available in Track C |
| AI Alerts | Risk scores, early warning flags, treatment response predictions |

The clinician does not interact with five systems. They interact with the twin. Every AI model in the system — radiology AI, pathology AI, lab AI, language AI — feeds its output into the twin. The twin is the single point of truth for every patient.

### 3.4 Why This Changes Everything

Today at RCC — as at most hospitals in India — a doctor's ability to detect a pattern across a patient's history is limited by time and fragmented systems. A rising creatinine three months ago and a new shadow on today's CT are both in the record — but no one has connected them because they live in different systems reviewed at different times.

The Digital Twin connects them. Automatically. Continuously. And surfaces the connection to the clinician before it becomes a crisis.

> *"Cancer is constantly evolving, and static snapshots are no longer enough. With Digital Twin technology, we can create advanced AI models that accelerate research, sharpen clinical decisions, and turn today's insights into tomorrow's breakthroughs."*
> — Jurgi Camblong, CEO, SOPHiA GENETICS (October 2025)

A useful analogy: smart city digital twins — already deployed in Singapore, Shanghai, and Helsinki — serve as central command centres for urban ecosystems, continuously integrating data from hundreds of sensors to simulate, predict, and optimise in real time. Shanghai's urban management twin has achieved **up to 30% gains in municipal efficiency** by combining IoT, AI, and real-time monitoring across districts. An oncology twin works on precisely the same principle — but instead of managing roads and power grids, it manages the dynamic, evolving biology of a cancer patient. *(Karaman & Sebin, Frontiers in Artificial Intelligence, 2025)*

> *"Like cities, tumors are dynamic, multiscale systems shaped by therapy, immunological responses, and genetic alterations. There must be less trial-and-error in cancer care if we can use dynamic, learning-based twins to practice therapy instead of static ones that rely on pre-treatment snapshots."*
> — Karaman & Sebin, Frontiers in Artificial Intelligence, 2025

**The result for RCC patients and clinicians:**
- **Earlier detection of recurrence** — because the trend is visible, not just the latest value
- **Safer treatment decisions** — because the full history is present, not reconstructed from memory
- **Faster diagnosis** — because AI has pre-read the scans and flagged what needs attention
- **Toxicity avoidance** — simulating drug combinations before administration reduces exposure to ineffective or harmful therapies
- **Better research** — because a de-identified twin of every patient is a research dataset of extraordinary depth

*This is not a technology project. It is a transformation in how RCC understands and cares for each patient.*

### 3.5 Reading the Digital Twin — A Clinical Walk-Through

*This section is written for clinicians. It explains what the Patient Digital Twin does at each stage of a patient's journey — and why the science behind it is credible.*

---

**Left: What the twin receives from the patient**

Seven data streams feed the twin continuously across the patient's care journey. Each stream is clinically distinct:

| Stream | Clinical meaning | Frequency |
|---|---|---|
| **Imaging** | CT, MRI, PET scans — spatial tumour map at each visit | Every 3–6 months |
| **Pathology** | Biopsy slide grades, Ki-67, receptor status — molecular identity of the tumour | At diagnosis, relapse, or progression |
| **Lab Results** | CA-125, CEA, PSA, CBC, organ function markers — systemic response indicators | Every visit |
| **Genomics · ctDNA** | Circulating tumour DNA fragments in blood — tracks emerging mutations between biopsies without requiring tissue | Periodically, or at relapse |
| **Vitals** | ECG, blood pressure, cardiac function — particularly relevant for cardiotoxic regimens | Ongoing |
| **Clinical Notes** | Consultation records, symptom reports, performance status — the narrative of the patient's experience | Every encounter |
| **Lifestyle & Nutrition** | Activity levels, dietary intake, weight trajectory — modifiable factors that influence treatment tolerance and immune response | Continuously via wearable or patient-reported |

The **ctDNA stream** deserves specific attention. Unlike a tissue biopsy — which is invasive, costly, and samples only one lesion — a liquid biopsy detects tumour-derived DNA fragments circulating in peripheral blood. These fragments carry the mutational signature of the tumour and change as the cancer evolves. ctDNA kinetics have been shown to predict relapse weeks to months before it becomes visible on imaging. *(Karaman & Sebin, Frontiers in Artificial Intelligence, 2025)*

---

**Centre: The Multimodal AI Engine — where synthesis happens**

Raw data from seven streams is clinically meaningless in isolation. A rising CA-125 means something different in the context of a stable CT scan versus a rising CEA and a new hepatic shadow. The Multimodal AI Engine fuses all seven streams simultaneously — not sequentially — to produce a unified, recalibrated model of the patient at each time point.

This is architecturally distinct from single-modality AI tools (radiology AI, pathology AI in isolation). Fusion across modalities is what enables the twin to detect patterns that no single data stream can reveal alone.

---

**Right: What the digital twin produces — five clinical capabilities**

**1. Treatment Simulation**
Before a single dose is administered, the twin simulates how the patient's specific tumour biology — informed by genomics, prior response, and current markers — is predicted to respond to each candidate regimen. The oncologist sees ranked treatment options alongside projected response rates. *Simulate before you treat.*

For difficult-to-treat cancers (TNBC, pancreatic, glioblastoma), where a failed first-line regimen means significant toxicity and lost time, this simulation layer is of immediate clinical value. Published evidence: MRI-based digital twin for TNBC predicted treatment response with **AUC 0.82** *(Wu et al., 2025)*; adaptive therapy for prostate cancer using PSA kinetics delayed drug resistance and extended disease control *(Camacho-Gomez et al., 2025)*.

**2. Recurrence Forecast with Uncertainty Bounds**
The twin does not produce a single probability number. It produces a **distribution** — a predicted trajectory with confidence intervals that widen as the horizon extends. This uncertainty quantification is clinically important: a narrow confidence interval justifies a watch-and-wait approach; a wide interval with an upper bound above a risk threshold justifies earlier intervention. The shaded region on the forecast curve is not a design artefact — it is the twin communicating what it does not know.

**3. What-If Scenarios**
The twin can simulate counterfactual futures. *"If we had started Regimen B at Month 4 instead of Month 6 — what does the model predict?"* This capability supports retrospective audit, clinical research, and training. More immediately, it allows the treating team to rehearse the clinical decision before making it.

**4. Drug Resistance Early Warning**
This is arguably the twin's most clinically urgent capability. Tumours under therapeutic pressure undergo clonal selection — sensitive cells die, resistant subclones expand. This emergence of resistance is detectable in ctDNA before it manifests in imaging or clinical deterioration. The twin's molecular pathway model monitors for branching mutation signatures associated with known resistance mechanisms — EGFR T790M in lung cancer, ESR1 mutations in ER-positive breast cancer, AR splice variants in prostate cancer — and raises an alert when the pattern is detected.

The clinical implication: **switch therapy before the patient progresses, not after.** *(Karaman & Sebin, 2025)*

**5. Toxicity Guard**
The twin models dose-response relationships for normal tissue alongside tumour tissue. For a patient with compromised renal function, it flags that standard-dose carboplatin will exceed safe nephrotoxicity limits and recommends dose reduction. For a patient on a cardiotoxic regimen, it monitors LVEF trajectory and alerts before subclinical cardiotoxicity becomes symptomatic. Published evidence: adaptive radiotherapy twin for head-and-neck cancer reduced acute toxicity while maintaining tumour control *(Wentzel et al., 2024, via Olawade et al., 2026)*; AML chemotherapy scheduling model avoided leukopenia in **10 of 13 cases** *(via Karaman & Sebin, 2025)*.

---

**The feedback arrow — why this is a twin and not a tool**

A software tool produces an output. A digital twin does something more: the clinical decision it informs generates a real-world outcome — which is measured, fed back into the twin, and used to recalibrate the model. This is the **VVUQ loop** — Verification, Validation, and Uncertainty Quantification.

In practical clinical terms:
- The twin predicts that Regimen B will produce a 68% response rate in this patient
- The oncologist reviews the prediction, confirms it, and records the decision back into the twin
- The twin's recommended plan is administered to the patient
- At 12 weeks, imaging and ctDNA are assessed — outcomes flow back into the twin
- If response is 72% — the model's confidence interval is narrowed; the prediction was valid
- If response is 40% — the model recalibrates; the gap between prediction and reality updates the twin's parameters for this patient and, in aggregate, improves predictions for all future similar patients

This continuous recalibration loop is what makes the twin a **living model** rather than a static prediction engine. It is also what gives it scientific legitimacy: a model that is tested against its own predictions and corrected when wrong is, by definition, a model that improves over time.

*"The bidirectional interaction between the virtual and the physical is central to the digital twin."* — National Academies of Sciences, Engineering, and Medicine *(via Asghar & Chung, Nature Reviews Cancer, 2025)*

> **A note on maturity and honest expectations.** Digital twin technology in oncology is clinically promising but still maturing. As SOPHiA GENETICS notes, current implementations are designated for research use as clinical validation accumulates. Key technical challenges include model validation on sparse or heterogeneous data, managing uncertainty in predictions, and establishing regulatory pathways. RCC's three-track plan is designed precisely for this: **Track A deploys proven, validated AI tools on existing systems today** — not experimental twin technology. The full Patient Digital Twin vision matures progressively as data quality improves, clinical evidence builds, and each track delivers. The twin begins partial and grows complete. *(Olawade et al., Critical Reviews in Oncology/Hematology, 2026; Asghar & Chung, Nature Reviews Cancer, 2025)*

### 3.6 The Modalities the Twin Integrates

The Patient Digital Twin is multimodal by design. It pulls from whatever data is informative about the patient at any given moment — not a fixed set of "supported inputs" but a growing set as new streams come online.

| Modality | What it contributes to the patient's model |
|---|---|
| **Medical Imaging** (CT, MRI, PET-CT) | Lesion history, tumour volume, radiotherapy planning, progression over time |
| **Digital Pathology** (WSI slides) | Histopathology grades, morphological trajectories, tumour evolution |
| **Laboratory (LIS)** | Biomarker time-series (CA-125, CEA, PSA, CBC, organ markers), toxicity signals |
| **Clinical Notes** | Physician observations, treatment rationale, longitudinal narrative — Malayalam and English, handwritten and typed |
| **Genomics & Molecular** (tissue) | Tissue mutation profiles, drug-sensitivity markers, germline risk — anchors the twin's biology at diagnosis |
| **Liquid Biopsy** (ctDNA, cfDNA, CTCs) | Longitudinal molecular surveillance — detects residual disease, emerging resistance, and recurrence months before imaging; minimally invasive sampling at any clinic visit |
| **Physiological Signals** | ECG/EEG where relevant, continuous vitals |
| **Wearables & Lifestyle** | Heart rate, activity, sleep, SpO₂, glucose; patient-reported outcomes |
| **Microbiome** | Gut composition and treatment-response correlates (research-grade) |
| **Imaging-derived features** | Radiomics, segmentation masks, virtual biopsies |

No single modality tells the whole story. The twin's value is in the fusion — patterns that emerge only when imaging, pathology, labs, and signals are seen together on the same patient's timeline.

### 3.7 What Digital Twins Can Do — The Possibilities

The capabilities below have been demonstrated in peer-reviewed literature and in active clinical and research programmes globally. They illustrate the breadth of what becomes possible once the twin is in place.

**Earlier detection — catching signals before symptoms.**
Digital twins operate on low-burden data streams to flag risk well before clinical presentation. Breath-gas volatile-organic-compound twins detect pre-clinical tumour shifts non-invasively, no biopsy required *(Karaman & Sebin, 2025)*. Risk stratification from routine lab trends and wearable anomalies can identify high-risk individuals for targeted follow-up — before a patient knows to seek care.

**More accurate diagnosis — multimodal fusion.**
Fusing imaging, pathology, and genomics catches what any single modality misses. The Stanford / NCI-DOE lung-cancer 3-D twin reconstructs the tumour from CT, digital pathology, and genomics — inferring EGFR mutation status and suggesting therapy switches before resistance emerges clinically *(Karaman & Sebin, 2025)*. At the level of routine reads, AI reduces missed diagnoses by 20–30% in radiology and cuts pathology reporting time by up to 40% — and every AI reading also feeds the twin, so a lesion flagged today is tracked, compared, and factored into tomorrow's prediction.

**Molecular surveillance — liquid biopsy feeding the twin continuously.**
Liquid biopsy — circulating tumour DNA (ctDNA), cell-free DNA, and circulating tumour cells — gives the twin a longitudinal molecular signal that tissue biopsy cannot provide: non-invasive sampling at every clinic visit, detecting minimal residual disease months before imaging shows recurrence, and tracking resistance mutations as they emerge under treatment. The Stanford / NCI-DOE lung-cancer 3-D twin updates its state from serial ctDNA, enabling therapy switches before clinical resistance appears *(Karaman & Sebin, 2025)*. For patients on adjuvant or maintenance treatment, this turns surveillance from scheduled imaging into continuous molecular monitoring — exactly the kind of early signal the twin is built to act on.

**Trajectory prediction — progression with confidence.**
The twin forecasts how disease will progress, not as a single risk score but as a distribution with confidence intervals. Bayesian tumour-growth models (glioblastoma, Oden Institute / UT Austin) predict progression during radiotherapy from serial MRI *(Karaman & Sebin, 2025)*. Recurrence trajectories drawn from imaging trends and biomarker kinetics replace static risk scores with time-resolved forecasts.

**Treatment simulation — tested before the bedside.**
Before administration, the twin simulates how the patient is likely to respond to each candidate regimen. The FarrSight virtual-trial twins (Concr, VISION trial) achieved higher response rates when actual therapy matched the twin's recommendation *(Karaman & Sebin, 2025)*. MRI-based twins for triple-negative breast cancer predict pathological complete response to neoadjuvant chemotherapy with AUC 0.82 *(Wu et al., 2025 via Olawade et al., 2026)*. For colorectal cancer, deep-learning models predict survival benefit from adjuvant chemotherapy, validated across multiple institutions *(Olawade et al., 2026)*.

> *"Digital twin technology enables integrative visualization of multimodal oncologic data, revealing latent correlations across modalities. By simulating disease trajectories and therapeutic responses within a virtual environment, Digital Twins offer a framework for in silico experimentation, supporting anticipatory and individualized clinical decision-making."*
> — Dr. Pierre Heudel, Medical Oncologist, Centre Léon Bérard *(SOPHiA GENETICS, 2025)*

> *"Having a digital model that can simulate potential outcomes before treatment has the potential to be transformative in how we deliver future care."*
> — Dr. Clara Montagut, Head of Gastrointestinal Cancer, Hospital del Mar *(SOPHiA GENETICS, 2025)*

**Adaptive therapy — dose and schedule tuned to the patient's actual response.**
Rather than fixed protocols, treatment adapts as the twin recalibrates. Glioblastoma adaptive radiotherapy delays median progression with a lower total dose *(Karaman & Sebin, 2025)*. Metastatic-prostate adaptive therapy cycles abiraterone based on PSA kinetics — delaying drug resistance and extending disease control compared to continuous dosing *(Olawade et al., 2026)*. The AML personalised chemotherapy scheduler avoided severe leukopenia in 10 of 13 cases by feeding longitudinal cell counts into a mechanistic kinetic model *(Karaman & Sebin, 2025)*.

**Continuous monitoring — surveillance between visits.**
Wearable streams, LIS trends, and patient-reported outcomes feed the twin in real time. Deviations from the twin's expected trajectory generate early alerts — turning follow-up from scheduled appointments into continuous safety-net surveillance. This is particularly valuable for patients on active treatment who cannot travel frequently to RCC *(Karaman & Sebin, 2025; Olawade et al., 2026)*.

**Virtual clinical trials — simulated cohorts, faster and more representative.**
Twins of individual patients can be assembled into virtual trial cohorts — accelerating drug development, enabling studies of rare cancers where physical enrolment is infeasible, and correcting the under-representation of Indian and South Asian populations (currently under 10% of participants in global oncology trials) *(Asghar & Chung, Nature Reviews Cancer, 2025)*. The FDA and EMA increasingly recognise in-silico trial simulation as a pathway to reduce the >$2B average cost of bringing a new cancer drug to market, particularly for rare cancers *(Olawade et al., 2026)*.

**Immunotherapy sequencing — predicting immune escape.**
Multiscale agent-based immune-tumour models (melanoma immunotherapy twin, Indiana University) predict immune escape and optimise checkpoint inhibitor sequencing before it is tested in the patient *(Olawade et al., 2026)*.

**Personalised pharmacology — PK/PD modelling.**
Population pharmacokinetic-pharmacodynamic twins optimise dosing and reduce adverse events — demonstrated for supportive care (fentanyl in pain management) *(Karaman & Sebin, 2025)*. The same approach applies to chemotherapy, immunotherapy, and targeted agents.

**Research acceleration — federated, continuously learning.**
The NCI-DOE Cancer Patient Digital Twins for Predictive Oncology programme has established shared validation standards and interoperable infrastructure for international federated learning *(Karaman & Sebin, 2025)*. RCC's twin programme can align with these standards from day one — contributing to global model training without any patient data leaving its servers.

### 3.8 Evidence Base

The table below — drawn from published peer-reviewed literature — demonstrates the breadth of dynamic digital twin applications already proven across oncology. This is the evidence base RCC's programme builds upon.

**Table: Representative Dynamic Twin Applications in Oncology — Published Evidence**
*(Source: Karaman & Sebin, Frontiers in Artificial Intelligence, 2025 — CC BY)*

| Application | Domain | Lead Institution | Core Data & Model | Reported Outcome |
|---|---|---|---|---|
| Glioblastoma radiotherapy twin | Neuro-oncology | Oden Institute, UT Austin | Bayesian tumour-growth model updated with serial MRI during radiotherapy | Adaptive dosing delayed median progression by ~6 days with lower total dose |
| Lung-cancer 3-D twin | Thoracic oncology | Stanford + NCI-DOE | Deep CNNs on CT, digital pathology, genomics; ctDNA updates | Reconstructs 3-D tumour, infers EGFR status, forecasts resistance, suggests therapy switches |
| FarrSight virtual-trial twins | Multicentre trial optimisation | Concr (VISION trial) | Patient-specific simulation of alternative regimens | Higher response when real therapy matched twin recommendation |
| Melanoma immunotherapy twin | Immuno-oncology | Indiana University | Multiscale agent-based immune-tumour model | Predicts immune escape; tests checkpoint sequencing |
| Pain-management twin | Supportive care / PK-PD | Multi-centre | Population PK/PD model of fentanyl | Optimises dosing, reduces adverse events |
| Personalised AML chemo scheduler | Haematology | Academic consortium | Longitudinal counts + mechanistic kinetics | Avoided leukopenia in 10/13 AML cases |
| Breath-gas early-detection twin | Non-invasive screening | Industry-academic group | Volatile metabolite ML signatures | Detects pre-clinical tumour shifts via breath |
| Clinical-trial design twin | Trial optimisation | Multi-centre | Virtual cohorts predicting toxicity vs efficacy | Reduced adverse events in trial simulations |

---

## 4. AI in Hospital Operations — The Smart Hospital

Patient care AI and hospital operations AI are two distinct programmes that share the same data infrastructure. This chapter covers the second: using AI to make RCC itself run smarter, faster, and with less administrative waste. These are the capabilities that reduce costs, return hours to clinicians, and directly improve the patient's experience of care — even before the Digital Twin is fully deployed.

Leading cancer centres globally have already moved in this direction. Mayo Clinic ranked #1 in the Hospital AI Readiness Index, running over 250 active AI projects including operations automation, scheduling, and documentation. Cleveland Clinic's AI Virtual Command Centre (built on Palantir) provides real-time visibility across beds, surgeries, and staffing — lifting clinical capacity by 30% in key departments and cutting patient service call volumes by 40%. The evidence for operational AI is no longer theoretical; it is measurable.

The priorities for RCC are outlined below.

---

### 4.1 Patient Flow and Appointment Management

The OPD at any large cancer centre in India is under constant pressure — long queues, unpredictable no-shows, sub-optimal triage of urgent versus routine cases. AI triage and scheduling systems address this directly:

- **Intelligent queue management** prioritises urgent cases automatically based on clinical flags from the LIS and billing system, reducing the risk that a deteriorating patient waits behind a routine follow-up.
- **Predictive no-show modelling** identifies appointments at high risk of cancellation or non-attendance and proactively fills the slot from a waiting list. Mayo Clinic's AI-driven FastPass system moved appointments up by 14–15 days on average and generated approximately $3 million annually from appointments that would otherwise have gone unfilled.
- **Self-service patient portals** reduce front-desk administrative load for booking, rescheduling, and result queries.

Comparable implementations in oncology outpatient settings have reduced median OPD wait times by up to 80% — from nearly two hours to under 25 minutes.

---

### 4.2 Bed Management and Length-of-Stay Forecasting

Inpatient bed availability is one of the most persistent constraints in a busy cancer centre. AI models trained on historical admission, treatment, and discharge data can:

- **Predict discharge readiness** 24–48 hours in advance, enabling proactive planning for transport, home care, medication, and room preparation.
- **Forecast bed demand** for upcoming admissions based on OPD schedules, surgical lists, and treatment plans — eliminating last-minute bed crises.
- **Identify delayed discharge triggers** (pending reports, delayed pharmacy, transport not arranged) and surface them to the ward team before they become bottlenecks.

Machine learning discharge prediction models have achieved AUC scores above 0.86 in published studies. Cleveland Clinic's Virtual Command Centre, which integrates real-time bed availability and capacity forecasting, lifted clinical capacity by 30% in key departments.

---

### 4.3 Chemotherapy Scheduling and Pharmacy Management

Oncology pharmacy is uniquely complex: chemotherapy doses are body-surface-area-adjusted, compounded fresh, highly toxic to staff, expensive, and time-sensitive. AI addresses this at multiple levels:

- **Chemotherapy scheduling optimisation** matches infusion chair availability, nursing capacity, pharmacy preparation time, and patient travel time — reducing patient waiting and pharmacy idle time simultaneously. McGill University Health Centre's (MUHC) Cedars Cancer Centre AI scheduling system reduced patient waiting times by 42% and nurse overtime by 27% compared to conventional scheduling.
- **Dose compounding preparation** is timed precisely to patient arrival, reducing drug wastage from preparations that are not used when patients cancel or are late. Robotic compounding systems have reduced preparation turnaround time by 17% while reducing staff exposure to hazardous agents.
- **Inventory demand forecasting** predicts medication needs based on the scheduled patient list, seasonal variation, and treatment protocol distributions — hospitals using AI inventory management have reported 70% improvement in inventory turnover rates and over €2.3 million in annual savings from optimised ordering.
- **Expired drug prevention**: AI-managed inventory has reduced expired inventory by 20% across hospitals that have implemented it.

---

### 4.4 Revenue Cycle and Medical Coding

Revenue cycle inefficiency is a silent drain at most Indian public and semi-public hospitals: delayed coding, rejected insurance claims, missed charges, and slow pre-authorisation all reduce cash flow without any clinical benefit.

- **Automated clinical coding** uses NLP to read discharge summaries and clinical notes and map them to ICD-10 codes, CGHS rates, and insurance procedure codes. Cleveland Clinic's AKASA AI system improved Present-on-Admission capture accuracy by 40% and processes over 100 clinical documents per 1.5 minutes. The system is now deployed across all US Cleveland Clinic locations.
- **Insurance pre-authorisation automation** reduces approval time from the typical 7–9 days to under 24 hours by electronically processing ~90% of standard claims without manual intervention. 90% of physicians surveyed identify prior authorisation as burdensome — automation directly addresses this.
- **Charge capture and missed-charge detection** audits billed procedures against documented services — identifying revenue that would otherwise be lost to incomplete documentation.

Across US hospitals, 46% now use AI in revenue cycle management, with documented 10–20% cost savings on staffing and process overhead.

---

### 4.5 Clinical Documentation and Physician Time

Documentation burden is one of the leading drivers of physician burnout globally — and it is no different in India. Studies consistently show that clinicians spend 30–50% of their working hours on documentation rather than patient care.

AI documentation tools change this:

- **Ambient AI scribes** listen to the consultation (with patient consent) and generate structured clinical notes automatically — the physician reviews and signs rather than typing. Eight in ten physicians using AI scribes report 40% reductions in charting time. AtlantiCare's implementation saved providers 66 minutes per day — over 40,000 hours annually for 100 providers.
- **Discharge summary generation** drafts summaries from structured EHR data and clinical notes, validated across multiple specialties. This alone addresses one of the most time-consuming documentation tasks in oncology, where discharge summaries must capture complex multi-week treatment histories.
- **Referral letter drafting** from the patient's structured record — replacing free-text composition with review-and-approve.

Physician burnout has fallen from 51.9% to 38.8% in studies where AI documentation tools were deployed — not a minor finding for a speciality facing a severe workforce shortage.

---

### 4.6 Operating Theatre and Surgical Scheduling

While RCC's primary volume is medical oncology and radiotherapy, surgical oncology — resections, biopsies, port insertions — places heavy demands on OT time. AI OT optimisation:

- **Predicts case duration** with 30% greater accuracy than average surgeon estimates, reducing the wasted OR time from over-runs and under-booking.
- **Identifies unused block time** up to 21 days in advance, enabling it to be offered to other surgeons before it is lost. LeanTaaS iQueue achieves 99% accuracy in predicting unused blocks.
- **Optimises anesthesia and nursing staffing** based on the actual case mix forecast — not fixed rosters.

AI-driven OR scheduling systems have demonstrated average 11× return on investment (Qventus, published case studies across US health systems). An empty OR costs approximately $1,000 per hour — AI-driven scheduling directly recovers this.

---

### 4.7 Equipment Predictive Maintenance

RCC's clinical operations depend on expensive, high-utilisation equipment: CT scanners, MRI machines, linear accelerators for radiotherapy, PET scanners, and digital pathology scanners. Unplanned downtime on any of these is not just a maintenance cost — it is a care continuity crisis.

AI predictive maintenance monitors equipment sensor data continuously, identifies anomalous patterns before human detection is possible, and generates risk scores and time-to-failure estimates:

- **40–50% reduction in unplanned downtime** in documented deployments
- **25–40% reduction in maintenance costs** from planned interventions replacing emergency repairs
- **Up to 35% extension of equipment operational life**
- **300–600% return on investment within 18–24 months**

For a linear accelerator or CT scanner that costs ₹5–15 Crore to replace and services hundreds of patients per month, predictive maintenance AI pays for itself in the first prevented breakdown.

---

### 4.8 Nursing and Staffing Optimisation

Nursing staff are the operational backbone of any inpatient oncology unit — and their allocation directly determines care quality. AI-powered nurse rostering:

- Integrates patient acuity, staff preferences, skills certifications, legal shift requirements, and predicted admission volumes into an optimised schedule.
- Dynamically adapts as admissions change, absences occur, or patient acuity rises.
- Has been shown to reduce nurse overtime by 27% and patient waiting times by 42% in oncology-specific deployments *(McGill MUHC, 2025)*.
- Massachusetts General Hospital reported $2 million in annual savings from AI-driven staffing optimisation in 2024.

---

### 4.9 Smart Hospital — Summary of Operational Impact

| Domain | AI Capability | Benchmarked Outcome |
|---|---|---|
| OPD Scheduling | Intelligent triage, FastPass waitlist | 80% reduction in median wait time; +$3M revenue from recaptured slots (Mayo) |
| Bed Management | Discharge forecasting, capacity planning | 30% clinical capacity increase (Cleveland Clinic) |
| Chemotherapy Scheduling | Infusion chair + pharmacy + nursing optimisation | 42% wait time reduction, 27% overtime reduction (MUHC Cedars) |
| Pharmacy Inventory | Demand forecasting, automated reorder | 70% inventory turnover improvement; €2.3M annual savings |
| Revenue Cycle | Automated coding, prior auth, charge capture | 40% coding accuracy improvement (Cleveland Clinic AKASA) |
| Clinical Documentation | Ambient AI scribe, discharge drafting | 40–66 min/day returned per physician; burnout 51.9% → 38.8% |
| Operating Theatre | Case duration prediction, block optimisation | 11× ROI; 30% case duration accuracy improvement |
| Equipment Maintenance | Predictive sensor monitoring | 40–50% downtime reduction; 300–600% ROI |
| Staffing | AI rostering, dynamic reallocation | 27% overtime reduction; $2M annual savings (MGH) |

*These figures are from comparable institutions globally. Actual baselines and targets for RCC will be established in Phase 0 and confirmed with department heads before deployment.*

---

## 5. Technical Requirements — Building Towards the Twin

The Patient Digital Twin and the Smart Hospital do not arrive ready-made. They are built — incrementally, from existing systems outward. This chapter describes the technical journey: the building blocks that must be assembled, in the order they need to be assembled.

The organising principle throughout is **data-available-first**: deploy AI on what exists today, while building the infrastructure that enables more powerful AI tomorrow. No step is contingent on completing the previous one — all three tracks run in parallel.

**All patient data remains on RCC's own servers. AI processing happens inside RCC's own infrastructure. This is non-negotiable.**

---

### 5.1 Data Ingestion and Digitisation

Before any AI can run, data must be accessible. RCC's existing digital systems are the starting point.

**What exists today (Track A ready):**

| Source | Format | How to connect |
|---|---|---|
| PACS (CT, MRI, PET) | DICOM | C-STORE listener intercepts imaging in real time |
| LIS (lab results) | HL7/FHIR or structured export | Automated ingestion via wrapper |
| Billing system | Structured records | Database export or API |
| Digital pathology scanner | Whole Slide Images (WSI) | Direct file ingestion once slides are scanned |

**What must be digitised (Track B):**

- **Clinical notes** at RCC are assumed to be handwritten, mixed English-Malayalam, with some dictated voice notes. This is not a "digitization pipeline" — it is a research and engineering problem that requires: custom OCR trained on Malayalam medical handwriting (no production-ready solution currently exists), NLP models fine-tuned on Indian oncology code-switched text, and on-premise voice transcription for dictated notes. This work is scoped to Track B and should be treated as an R&D programme, not a deployment task.
- **Physical paper records** — legacy patient files that pre-date PACS must be scanned, indexed, and run through Document AI for structured extraction.

**Digitisation targets by track:**

| Track | What gets digitised | Output |
|---|---|---|
| Track A | PACS pulls, LIS exports, billing data | Structured records ingested to AI layer |
| Track B | EHR deployment, clinical notes OCR/NLP, legacy record scanning | Full longitudinal patient record |
| Track C | Genomic data files (100–200 GB/patient for WGS) | Tiered storage with compute-near-storage |

---

### 5.2 Centralised Infrastructure — The Data Lake

The data lake is RCC's core scientific asset — a structured, de-identified repository of every patient's clinical data across all modalities. It is built in three zones:

| Zone | Contents | Access |
|---|---|---|
| **Raw Zone** | Original data exactly as received — DICOM files, LIS exports, scanned images | Append-only; never modified |
| **Processed / Trusted Zone** | Standardised, de-identified, quality-checked records mapped to SNOMED-CT, LOINC, HL7/FHIR | Clinical AI training and inference |
| **Curated / Research Zone** | Annotated, analysis-ready datasets | Premier Institute sandbox (air-gapped) |

**Storage architecture:**

| Store | Technology | Purpose |
|---|---|---|
| Object Store | MinIO | DICOM files, Whole Slide Images, large binary data |
| Structured Store | PostgreSQL | Clinical metadata, lab results, patient history |
| Vector Database | Qdrant / Milvus | Similarity-based case retrieval for clinical decision support |

**The difference in v2:** Track A AI systems feed into the data lake incrementally as Track B infrastructure is built, rather than the lake being a prerequisite. The lake grows richer over time — it does not have to be complete before AI begins.

**The ETL and orchestration layer** standardises disparate local data formats into global standards (SNOMED-CT for clinical terms, LOINC for lab codes, DICOM for imaging), runs the de-identification pipeline (automated PII scrubbing from DICOM headers and NLP-based masking for all text documents), and orchestrates data flows using Apache Airflow.

---

### 5.3 AI Models by Modality

Once data is ingested, AI models are applied modality by modality. Track A focuses on the modalities that already have accessible data; Track B and C extend as new data streams come online.

| Modality | AI Capability | Track | Published Evidence |
|---|---|---|---|
| **Medical Imaging** (CT/MRI/PET) | Lung nodule detection, lesion flagging, lesion change-over-time, radiotherapy planning AI | A | Missed diagnosis reduction 20–30% |
| **Digital Pathology** (WSI) | Histopathology grading (breast, cervical, oral), Ki-67 quantification, tumour morphology | A | Pathology reporting time reduction up to 40% |
| **Lab / LIS** | Biomarker trend analysis, toxicity early warning, treatment response indicators | A | — |
| **Clinical Notes** | Named entity recognition, treatment extraction, Malayalam NLP, voice transcription | B | — |
| **Genomics** (tissue) | Mutation profiling, drug sensitivity, germline risk | C | — |
| **Liquid Biopsy** (ctDNA) | Minimal residual disease, resistance mutation tracking | B/C | ctDNA predicts relapse weeks–months before imaging |
| **Physiological Signals** | Cardiotoxicity monitoring, vital sign trending | B | — |
| **Radiology AI — detail** | CAD (lesion detection) + CADx (benign/malignant classification with confidence + XAI) | A | — |

All AI model outputs — regardless of modality — converge into the patient's Digital Twin. A pathology AI reading is not a standalone result; it is a data point that recalibrates the twin's model of that patient.

---

### 5.4 Multimodal Fusion — The AI Engine

Raw data from individual modalities is clinically meaningful in isolation — but diagnostically powerful only when fused. The Multimodal AI Engine is the layer that integrates signals across all data streams into a unified, continuously updated model of each patient.

**What the fusion engine does:**
- Aligns spatial imaging features with genomic and laboratory markers into a unified patient representation
- Performs **radiomics and pathomics** — quantitative feature extraction from imaging and histology invisible to the human eye
- Tracks **longitudinal biomarker evolution** across treatment cycles — not static readings but trajectories
- Identifies **cross-modal correlations** that no single data stream can reveal: a rising CA-125 in the context of a stable CT and a rising ctDNA resistance signature means something different from a rising CA-125 alone

**Model architectures that power fusion:**
- **Transformer models** (adapted from NLP) process sequential clinical data — longitudinal imaging series and treatment histories — to detect subtle progression patterns *(Olawade et al., 2026)*
- **Graph Neural Networks** model molecular interactions and biological pathways for multi-omics integration — essential for Track C genomics fusion *(Olawade et al., 2026)*
- **Surrogate / Reduced-Order Models** deliver predictions in under one second at the point of care — essential for real-time clinical deployment *(Karaman & Sebin, 2025)*

This fusion layer is architecturally distinct from single-modality AI tools. It is the computational substrate of the Patient Digital Twin.

---

### 5.5 The Patient Digital Twin — The Computational Core

The Patient Digital Twin is not a feature added at the end of the technology stack. It is the **north star of the entire RCC AI programme** — the convergence point where every modality, every AI model output, and every clinical data stream comes together into a living, longitudinal, predictive model of each patient.

> Every patient at RCC is a Digital Twin. The twin is a unified, longitudinal, *predictive* model of that patient across all modalities — imaging, pathology, signals, lab results, clinical notes, genomics — assembled by multimodal AI. It models disease state over time, simulates treatment responses and disease trajectories on the computer — before any decision is made at the bedside, and is presented to clinicians as a single, scrollable patient timeline from first visit to today to predictive future.

**The philosophy:** Clinicians do not interact with five separate systems. They interact with the patient's twin. The scrollable timeline is the *access surface*; the model underneath is a simulation engine that supports what-if queries, trajectory simulation, and counterfactual reasoning.

**What the Digital Twin integrates and models:**

| Modality | What it contributes to the twin's model |
|---|---|
| Medical Imaging (CT/MRI/PET) | Lesion history, radiotherapy planning, progression modeling over time |
| Pathology (WSI slides) | Histopathology grades, tumour evolution, morphological trajectories |
| Lab / LIS | Biomarker trends, toxicity signals, treatment response indicators |
| EEG/ECG Signals | Cardiac and neurological monitoring where relevant |
| Clinical Notes | Physician observations, treatment decisions, longitudinal narrative |
| Genomics | Mutation profile, drug sensitivity markers (Track C) |
| AI Model Outputs | Risk scores, alerts, predictions, simulated trajectories — surfaced on the twin's timeline |

**How the twin matures across tracks:**
- **Track A:** The twin begins with available modalities — imaging, lab, pathology — as a partial but immediately useful view.
- **Track B:** The twin grows richer as EHR, clinical notes, and the full data lake come online.
- **Track C:** The twin reaches full depth with genomic and multimodal research-grade data.

The Digital Twin is not a Track C deliverable. It begins in Track A with partial data and matures across all three tracks.

### 5.6 Data-Available-First Architecture

Rather than waiting for a complete data lake before deploying AI, RCC operates three parallel tracks — all converging toward the Patient Digital Twin:

```mermaid
flowchart TD
    A[PACS - Live DICOM] --> T1[Track A: Multimodal AI\nPhase 0 gate passed]
    B[LIS - Live Lab Data] --> T1
    C[Billing System] --> T1
    D[Digital Pathology\nSlides to be scanned] --> T1

    E[EHR Deployment] --> T2[Track B: Infrastructure\nOnce Track A delivering]
    F[Clinical Notes\nDigitization] --> T2
    G[Data Lake Build] --> T2

    T2 --> T3[Track C: Research\nOnce data lake live]
    T1 --> T3

    T1 -->|Partial twin — imaging\nlab, pathology| PDT
    T2 -->|Richer twin — EHR\nclinical notes| PDT
    T3 -->|Full twin — genomics\nmultimodal research| PDT

    PDT["🧬 Patient Digital Twin\nUnified Longitudinal View\n— The North Star —"]
```

**Track A** delivers a partial but immediately useful Digital Twin within 6 months — imaging, lab, and pathology modalities unified on one patient timeline.
**Track B** enriches the twin as EHR, clinical notes, and the full data lake come online.
**Track C** brings the twin to full depth with genomic and multimodal research-grade data.

---

## 6. Execution — The Three-Track Plan

### Core Principle: Phases Unlock, Not Clocks Tick

No fixed month targets are committed at this stage. The actual timeline will be determined after the data audit, funding confirmation, and governance setup are complete. Each phase begins only when its preconditions are met — not on a calendar date. This is deliberately structured to prevent the common failure mode in hospital AI projects: deploying technology before the organisation is ready to use it.

The three tracks run in parallel. They are not sequential.

---

### Phase 0 — Foundation and Data Readiness

**This phase begins when:** Governing board constituted · seed funding secured · ethics committee application submitted

**What happens in this phase:**
- Full audit of all existing digital systems: PACS, LIS, billing, digital pathology — confirm data accessibility, volume, and quality against the assumptions checklist (Section 0)
- PACS connectivity test: connect AI server, pull a sample of scans, confirm DICOM compatibility
- LIS export test: extract a sample of lab records, assess data format and linkability to patient IDs
- Commercial systems integrator shortlisted for Track B EHR work
- Premier Institute MOUs initiated — annotation bootcamps scoped with AIIMS/medical school partners
- Ethics committee approval obtained for retrospective data use

**Gate: Data Readiness Report to Foundation Board**

The Board reviews findings and makes one of three decisions before Track A proceeds at scale:

| Finding | Decision |
|---------|---------|
| PACS accessible · >5,000 scans · patient IDs linkable to LIS | **Proceed — full Track A scope** |
| PACS accessible but limited volume or broken ID linkage | **Proceed — radiology-only pilot; defer LIS integration** |
| PACS inaccessible or data quality critically low | **Pause — fix infrastructure first; re-audit before AI deployment** |

---

### Track A — Immediate AI on Existing Systems

**Precondition to begin:** Phase 0 gate passed · ethics approval obtained · AI server provisioned

**No EHR required. No data lake required.**

Track A deploys AI directly on the digital systems RCC already operates. The goal is to produce measurable clinical results — sensitivity data, turnaround time reduction, scheduling improvement — before the infrastructure build is complete. These results are the evidence base for the CSR fundraising round and board approval for Track B investment.

| Milestone | Data Source | Precondition | Clinical Champion |
|-----------|------------|--------------|------------------|
| PACS connected to AI server | PACS | Phase 0 gate passed | Radiology |
| Chest CT lung nodule detection — pilot (500 cases) | PACS | PACS connected | Radiology |
| Pathology slide scanning protocol established | Digital pathology | Scanner confirmed accessible | Pathology |
| First pathology AI model — cervical or breast pilot | Digital pathology | Scanning protocol live | Pathology |
| LIS-based toxicity early warning — pilot | LIS | LIS export confirmed | Medical Oncology |
| Billing-based scheduling optimisation | Billing system | Billing data mapped | Administration |
| **Track A Results Board Presentation** | All Track A systems | All pilots complete | All Champions |

**Board Deliverable at Track A completion:** Sensitivity data from CT pilot + pathology turnaround reduction + scheduling efficiency improvement — all from existing data, before the data lake is built. This is the proof of concept that justifies Track B investment.

---

### Track B — Infrastructure Build

**Precondition to begin:** Track A delivering measurable results · commercial systems integrator contracted · infrastructure budget confirmed

Track B runs in parallel with Track A — it does not wait for Track A to complete. However, major investment decisions (GPU cluster procurement, EHR deployment contract) are gated on Track A producing credible results.

| Milestone | Precondition |
|-----------|-------------|
| Systems integrator contracted | Track A pilot results available · procurement process complete |
| GPU compute cluster procured and installed | Infrastructure budget approved by board |
| Open-source EHR (Bahmni/OpenMRS) — pilot department | Integrator contracted · department champion identified |
| Clinical notes digitization R&D begins (Malayalam NLP + OCR) | Premier Institute NLP team engaged |
| Data lake operational — PACS and LIS ingestion begins | GPU cluster live · data engineering team in place |
| EHR live across all departments | Pilot department successful · change management programme complete |
| Clinical notes digitization pipeline — first department | NLP R&D complete · pipeline validated |
| Full data lake operational (all data types) | All above milestones complete |

---

### Track C — Premier Institute Research Sandbox

**Precondition to begin:** Data lake operational · clean de-identified data available · MOUs signed

Track C is not a future phase — Premier Institute partners are engaged from Phase 0 for annotation, data architecture input, and NLP scoping. The research sandbox opens only once Track B has produced clean, structured, de-identified data.

| Milestone | Precondition |
|-----------|-------------|
| MOUs signed (IITs, NITs, IISc, AIIMS) | Governance board constituted |
| AIIMS/medical school annotation teams active | Track A labeling protocols established |
| Institute contribution to data architecture and de-ID design | Track B data lake scoping begun |
| Research sandbox operational | Data lake live · first clean dataset available |
| First joint research paper submitted | Sandbox operational · first model trained |
| PhD fellowship programme launched | Research sandbox producing results |
| First multi-modal research programme active | Full data lake operational |

---

### Key Performance Indicators

Targets below are indicative — actual baselines will be measured in Phase 0 and targets confirmed with clinical champions before Track A deployment. No target is committed before the baseline is known.

#### Track A — Clinical Pilot KPIs

| KPI | Baseline | Target after Track A pilot | Measurement |
|-----|----------|---------------------------|-------------|
| CT scans reviewed with AI assistance | 0 (measured in Phase 0) | Pilot volume agreed with Radiology | PACS logs |
| Pathology turnaround time | Current average (Phase 0 audit) | Reduction vs. baseline | LIS timestamps |
| Radiologist AI agreement rate | Baseline established in pilot | Tracked and reported | Structured audit |
| Clinician feedback events processed | 0 | Volume agreed with champions | Feedback system logs |

#### Track B — Infrastructure KPIs

| KPI | After Track B | Measurement |
|-----|--------------|-------------|
| Patient records in data lake | Scales with EHR rollout | Data lake metrics |
| EHR adoption (% departments live) | 100% at Track B completion | IT deployment records |
| Data types ingested into lake | All: PACS, LIS, EHR, pathology, notes | Data lake schema audit |

#### Clinical Outcome KPIs — Measured from Track A onwards

| Clinical Outcome | Baseline | Target | Measurement Method |
|-----------------|----------|--------|--------------------|
| **Early-stage detection rate** (Stage I/II at diagnosis) | Phase 0 cancer registry audit | Improvement vs. baseline | Cancer registry, tumour board |
| **Biopsy to diagnosis time** | Phase 0 LIS audit | Reduction vs. baseline | LIS timestamps |
| **Treatment protocol adherence** | Phase 0 clinical audit | Improvement vs. baseline | Clinical audit, EHR |
| **Radiotherapy plan preparation time** | Phase 0 workflow audit | Reduction vs. baseline | Radiation oncology logs |
| **Missed finding rate** (retrospective radiologist audit) | Established in Track A pilot | Reduction vs. baseline | Structured radiologist audit |
| **5-year survival rate** (pilot cancer type) | Current RCC figure | Improvement vs. baseline | Long-term cancer registry |

> **Note:** Survival rate improvement is a long-horizon metric — meaningful data will emerge in Year 4–5. The earlier KPIs (turnaround time, detection stage, protocol adherence) provide interim evidence of impact that can be presented to funders and the board annually.

---

## 7. Organisation and Governance

### 7.1 The Foundation — Structure and Purpose

*For the Foundation's mandate, three pillars, flagship programme, and pipeline of subsequent programmes, see §1 (Executive Summary) and Figure 1.1.*

The Foundation is registered as a **Section 8 (not-for-profit) company** — the appropriate legal structure for a public-good research institution embedded in a clinical centre. This gives it:
- Independent legal identity, separate from RCC's administrative structure
- Ability to receive CSR donations, government grants, and international research funding
- IP ownership of all AI models trained on RCC data
- Governance accountability to a Board of Trustees, not to a hospital administrator

**Key addition in v2:** The Foundation must contract a **commercial systems integrator** (a Bahmni/OpenMRS implementation partner with proven Indian hospital deployments) for the EHR build and data pipeline work in Track B. Premier Institute teams are scoped to research contribution only — they do not own production deployment or maintenance.

### 7.2 Academic Collaboration — Premier Engineering & Science Institutes

Premier Engineering and Science Institutes (IITs, NITs, IISc, AIIMS, and medical schools) are not a Track C resource. They are a cross-cutting partner engaged across all three tracks from the start.

| Role | Who Does It |
|------|------------|
| EHR deployment and customization | Commercial systems integrator (e.g., Bahmni implementation partner) |
| Data pipeline engineering, DICOM infrastructure | Commercial systems integrator + Foundation data engineering team |
| AI model development and research | Premier Institute teams (Track C — once data lake live) |
| Production model maintenance and iteration | Foundation AI team |
| Joint publications and grant applications | Premier Institutes + Foundation jointly |

| Track | Institute Role | Who | Starts |
|---|---|---|---|
| Track A | Clinical annotation bootcamps, labeling protocols for CT/pathology/lab data | AIIMS/medical schools + Premier Institute ML teams | From Phase 0 |
| Track B | De-identification protocol design, data standards, Malayalam NLP research | IITs/IISc | Once Track A pilots begun |
| Track C | Model development, benchmarking, publications, joint IP, PhD fellowships | All institutes | Once data lake live |

**Why annotation support at Month 1 matters:** AI model quality is fundamentally determined by label quality. Bringing clinical domain experts in at Track A — not as consultants but as active annotation partners — is what separates a clinically validated model from a technically functional one.

**Target Partner Institutions:**

| Institution | Strength | Engagement |
|---|---|---|
| IIT Madras | EHR deployment, data engineering, clinical NLP | Track A — data architecture and EHR systems |
| IIT Bombay | Medical imaging AI, radiology deep learning | Track A — PACS AI model development |
| IIT Delhi | Genomics AI, bioinformatics | Track C — multimodal research (once data lake live) |
| IISc Bangalore | Cancer systems biology, ML research | Track C — research programs (once data lake live) |
| AIIMS (Delhi/Regional) | Clinical annotation, medical validation | Track A — labeling and clinical validation from Phase 0 |
| NIT Calicut / Kerala Technical Universities | Regional partnerships, talent pipeline | Track B onwards |

**MOU Framework:** Each Premier Institute MOU covers: data access scope (de-identified only, sandbox-confined), IP ownership (RCC retains all rights to models trained on RCC data), publication rights (joint, with RCC as named institution), student placement provisions, and annual review clauses.

Once the data lake is operational, institute teams gain sandbox access for model development. Joint publications, PhD fellowships, and co-owned patents follow.

### 7.3 Clinical Integration and Change Management

#### Clinical Champions

In the first month of operation, the Foundation will nominate **Clinical Champions** from each major department: Radiology, Pathology, Radiation Oncology, Medical Oncology, and Surgical Oncology. These are respected, tech-comfortable senior clinicians who:

- Participate in the design of AI tools for their specialty — not just as end-users, but as co-designers
- Provide the clinical logic that shapes what the AI measures, flags, and presents
- Serve as internal advocates — peer adoption follows peer endorsement far more reliably than top-down mandates
- Act as the primary escalation point when clinicians in their department have concerns about AI recommendations

**Formal time allocation required:** Clinical Champions must receive formal, documented time allocation from their department heads — not voluntary participation. Suggested minimum: 4 hours per week for co-design during Track A deployment, reducing to 2 hours per week for ongoing feedback review.

#### Workflow-Native Design — Zero Extra Clicks

A core design principle of every AI tool deployed at RCC is that it must integrate into the clinician's existing workflow without adding steps, new logins, or new software to learn:
- AI findings appear as overlays within the existing DICOM image viewer
- Risk scores and AI alerts appear on the same screen where a doctor reviews a patient's record
- Pathology AI results are embedded in the existing reporting template
- No AI system requires a clinician to interact with it directly — it presents; the clinician decides

#### The Clinician Feedback Loop

- A single click allows a clinician to mark an AI finding as **Confirmed**, **Incorrect**, or **Uncertain**
- Incorrect and uncertain flags are automatically routed to the AI team with the relevant case context
- A monthly review meeting between the AI team and Clinical Champions examines flagged cases and decides on model corrections
- Feedback-driven model updates are documented and communicated back to clinical staff

#### Training and Onboarding

- Every department receives a 2-hour orientation before an AI tool goes live in their workflow
- Training focuses on *how to interpret* AI outputs and *when to override* — not on operating the software
- A clinical AI literacy module is developed for RCC's medical education programme

#### Clinical Harm Event Protocol

In the event that an AI recommendation is associated with a patient harm event:

**Immediate (within 24 hours):** The treating clinician notifies the AI Division Head and the Ethics & Compliance Officer. The AI system involved is flagged for review; the specific case is locked in the audit log.

**Short-term (within 7 days):** The AI Ethics Board convenes an emergency review. If the AI output is found to be materially contributing to harm, the model is suspended from clinical use.

**Resolution:** A root cause report is produced and shared with the Foundation Board. If the model contributed to harm, a corrective action plan is required before redeployment. The incident is reported to ICMR and relevant regulatory bodies as required by DPDPA 2023 and ICMR guidelines.

**Communication principle:** Clinician sovereignty means the clinician made the final decision. The AI was advisory. This distinction must be documented in the patient record at the time of AI-assisted decisions — not reconstructed after the fact.

### 7.4 Data Security and Governance

#### The On-Premise Guarantee

Every piece of patient data — every scan, every report, every laboratory result — **remains on RCC's own servers, inside RCC's own building**. There is no cloud storage. No third-party servers. No data transmission to AI vendors or research partners. This is a design choice, not a feature.

#### De-identification Before Research

Before any patient data is used for AI model training or shared with Premier Institute research teams, it passes through an automated **de-identification pipeline** that:
- Removes all patient identifiers from imaging metadata (DICOM headers)
- Masks names, dates, locations, and any identifying information from clinical text using NLP
- Assigns anonymous research IDs that cannot be reverse-mapped to individuals

#### Regulatory Compliance

> **⚠️ v1 cited DISHA (Digital Information Security in Healthcare Act) as the primary compliance framework. DISHA was a 2018 draft bill that was never enacted into law. This section has been corrected. Legal review required before external distribution.**

| Regulation | How We Comply |
|------------|---------------|
| **Digital Personal Data Protection Act (DPDPA), 2023** | On-premise storage; consent notice to patients (in Malayalam and English); appointment of Data Fiduciary responsibilities within the Foundation; breach notification within prescribed timelines; data minimization and purpose limitation principles applied to all AI training datasets |
| **IT Act 2000 (Sensitive Personal Data)** | Encrypted storage, access logging, data minimization |
| **ICMR Guidelines for Biomedical Research** | Ethics committee approval for all AI research studies |
| **ISO 27001** | Target certification for the Foundation's data security management system |

> **Note on DPDPA 2023:** The Act is new and its subordinate rules and enforcement mechanisms are still being finalized by the Data Protection Board of India. The Foundation must retain dedicated legal counsel with healthcare data expertise to track regulatory updates and ensure ongoing compliance as rules are published.

#### Regulatory Pathway for Continuously Learning AI Systems

AI models that update continuously with new data require a different regulatory approach than static software tools. Global regulatory bodies (FDA, EMA, IMDRF) are moving toward **total-product-lifecycle oversight**: requiring version control, change management plans, and ongoing post-market performance monitoring for every model update.

**Practical implications for RCC:**
- Every AI model deployed clinically must have a documented version history and change log
- Model updates triggered by feedback or new training data require internal re-validation before clinical redeployment
- Clinician override rates and flagged errors are the primary post-market surveillance mechanism

#### Liability and Accountability

**Every AI recommendation at RCC is advisory. The treating clinician makes the final decision and bears clinical responsibility.** The Foundation must establish clear contractual liability distribution among: clinicians (clinical authority), the Foundation (system governance), AI model developers (model accuracy), and Premier Institute partners (research models).

#### The Premier Institute Collaboration Sandbox

Premier Institute researchers do not access RCC's production systems. They work in a dedicated, **air-gapped research environment** — physically isolated from clinical networks — where only de-identified datasets are present, all access is logged and audited, no data can be exported without Foundation Board approval, and sessions are time-limited and purpose-specific.

#### Ethics and Governance

- **AI Ethics Board:** A committee including clinicians, ethicists, patient representatives, and legal experts reviews and approves every AI application before clinical deployment
- **Model Audit:** All deployed AI models are periodically audited for bias, accuracy drift, and clinical safety
- **Patient Consent:** A transparent consent framework in Malayalam and English; opt-out provisions for AI assistance in care
- **Clinician Override:** Every AI recommendation is advisory — the treating clinician retains full authority

### 7.5 AI Policy Principles

**Principle 1 — Clinician Sovereignty:** Every AI system at RCC is advisory. No AI recommendation is acted upon without clinician review and authorisation.

**Principle 2 — Data Stays Here:** No patient data leaves RCC's on-premise infrastructure without explicit approval from the Foundation Board and the Ethics Committee.

**Principle 3 — Validate Before You Deploy:** No AI tool enters the clinical environment without a validation study on RCC's own patient population. A pilot is not optional — it is the minimum.

**Principle 4 — Understand What You Buy:** RCC will not deploy AI systems whose decision logic cannot be explained to a clinician in plain language.

**Principle 5 — Own Your IP:** Any AI model trained on RCC's data is the intellectual property of RCC. No commercial partner receives model ownership or exclusive rights.

**Principle 6 — Pilot First, Scale Second:** Every new AI application begins as a time-limited, scope-limited pilot in one department with one Clinical Champion.

**Principle 7 — Name the Gap, Then Find the Solution:** Every AI initiative must begin with a named, documented clinical or operational gap.

---

## 8. Funding Strategy

### 8.1 The CSR Opportunity

India's Companies Act 2013 mandates that companies above a threshold spend 2% of net profits on CSR activities. Healthcare and medical research are explicitly eligible. This creates a large, structured pool of funding that is actively seeking credible, impactful recipients.

**Key CSR donors to target:**

| Category | Target Organizations | Rationale |
|----------|---------------------|-----------|
| **Pharma** | Sun Pharma, Cipla, Dr. Reddy's, AstraZeneca India, Roche India | Direct alignment with oncology mission; tax-deductible for them |
| **Technology** | TCS, Infosys, Wipro, HCL, Google India | Healthcare AI as CSR focus area; brand visibility |
| **Medical Devices** | Siemens Healthineers, GE Healthcare, Philips | Equipment + funding in exchange for data collaboration agreements |
| **FMCG / Conglomerates** | Tata Trusts, Reliance Foundation, Mahindra Foundation | Large CSR budgets, strong healthcare mandates |
| **Insurance** | Star Health, HDFC ERGO | Long-term interest in cancer early detection data |

### 8.2 Government Grants — Revised Priority

Government grants should be secured as the **foundational baseline**, not treated as secondary. CSR funding is volatile; government grants provide multi-year stability.

| Scheme | Body | Priority |
|--------|------|----------|
| PM-ABHIM | Ministry of Health | High — digital health infrastructure |
| National Biopharma Mission | DBT | High — biotech and medical AI |
| IMPRINT-2 | DST/MHRD | Medium — Premier Institute-linked |
| ICMR Extramural Research | ICMR | Medium — clinical AI validation |
| CSIR Intelligent Systems | CSIR | Medium — AI infrastructure |

### 8.3 Revised Phased Budget Estimate

| Phase | Duration | Budget Estimate | Primary Use |
|-------|----------|-----------------|-------------|
| **Phase 0: Foundation + Data Readiness** | Begins when seed funding secured | ₹50–80 Lakhs | Data audit, PACS/LIS connectivity tests, ethics approval, Track A pilot scoped |
| **Phase 1: Track A Scale + Infrastructure Start** | Begins when Phase 0 gate passed | ₹12–18 Crore | GPU cluster, Track A AI models live across PACS/LIS/pathology, systems integrator contracted for EHR, core team hired |
| **Phase 2: Track B Complete + Track C Open** | Begins when Track A producing results + infrastructure budget confirmed | ₹8–12 Crore | EHR live, data lake operational, clinical notes digitization, Premier Institute sandbox open |
| **Phase 3: Research + Scale** | Year 3+ | ₹5–8 Crore/year | Premier Institute research programs, model expansion, publications, federated learning pilot |

> **Revised Seed Requirement: ₹3–5 Crore.** Sized to complete Phase 0, deploy Track A PACS AI, and produce a demonstrable clinical result before the CSR fundraising round. CSR donors fund execution evidence, not registered entities.

### 8.4 Return on Investment

The Foundation is not purely a cost centre. It generates returns through:

- **Operational savings:** AI-driven scheduling and bed management — estimated ₹50–80 lakhs/year from Year 2
- **Diagnostic efficiency:** Reduced repeat testing, faster reporting, reduced clinician overtime — ₹30–50 lakhs/year
- **Chemotherapy cost avoidance:** Digital twin-guided therapy selection reduces exposure to ineffective chemotherapy regimens — eliminating associated toxicity management costs, extended hospitalisations, and repeat treatment cycles.
- **Research grant inflows:** Premier Institute joint grants, ICMR projects, international collaborations — ₹1–3 Crore/year by Year 3
- **Reputational capital:** National designation as AI Centre of Excellence, attracting top clinicians, trainees, and competitive grants
- **CSR leverage:** Every ₹1 of seed funding demonstrated as productive unlocks ₹5–10 in CSR commitments

---

## 9. Impact — Local, National, and Global

### 9.1 Impact on RCC and Its Patients

- **Earlier Detection:** AI-assisted screening catches cancers at Stage I–II, when curative treatment is possible
- **Faster Diagnosis:** Automated pathology and radiology reporting reduces turnaround time from 3–5 days to same-day
- **Reduced Clinical Burden:** AI handles the repetitive, high-volume tasks — freeing doctors to focus on complex clinical decisions and patient care
- **Better Outcomes:** Precision treatment planning improves survival rates and reduces treatment toxicity
- **Research Recognition:** RCC becomes a nationally recognised AI and research centre, attracting top talent and competitive grants

### 9.2 Impact on India

India's cancer AI landscape is shaped disproportionately by data from Western patient populations. RCC's initiative addresses a critical gap:

- **Indian Demographics:** AI models trained on RCC's patient population reflect the genetic, dietary, and environmental factors specific to the Indian context — producing more accurate predictions for Indian patients
- **Replicable Model:** The RCC AI Foundation becomes a blueprint that other regional cancer centres across India can replicate, multiplying impact nationally
- **Talent Pipeline:** Premier Institute partnerships create a generation of AI researchers with deep clinical context — a capability India currently lacks
- **LMIC Equity:** RCC's programme directly addresses the disproportionate cancer burden in low- and middle-income countries — building AI models on Indian patient data, deploying on on-premise infrastructure, and demonstrating a replicable model for resource-constrained settings. *(Olawade et al., 2026)*
- **Mobile-First Reach:** Lightweight digital twin platforms accessible through mobile devices have the potential to extend precision oncology to underserved areas across Kerala and beyond. *(Karaman & Sebin, 2025)*

> *"Ensuring equitable access to digital twin technology is a moral imperative and practical necessity. International partnerships and open-source platforms can democratise access, ensuring that precision oncology benefits are not confined to affluent populations."* — Olawade et al., Critical Reviews in Oncology/Hematology, 2026

### 9.3 Impact on the World

- **Open Research Contributions:** De-identified datasets and validated AI models shared with the global research community
- **Underrepresented Populations:** Models trained on Indian patients fill a significant gap — current global clinical trials enrol fewer than **10% participants from minority or Asian populations**. Digital twin virtual cohorts can correct this representational gap. *(Asghar & Chung, Nature Reviews Cancer, 2025)*
- **Federated Learning Node:** As the data lake matures, RCC can participate in international federated learning consortia — contributing to global model training without any patient data leaving its servers. The **NCI-DOE Cancer Patient Digital Twins for Predictive Oncology programme** and the **Cancer AI Alliance** (Dana-Farber, Fred Hutch, Memorial Sloan Kettering, Johns Hopkins — $40M funded) have established shared validation standards that RCC's Track C research can align with directly.

---

## 10. The Ask — What We Need to Begin

### Decision 1: Endorse the Vision
A formal resolution by RCC leadership endorsing the establishment of the RCC Centre for AI in Oncology and directing the administration to initiate the Foundation registration process.

### Decision 2: Revised Seed Funding Commitment
An initial commitment of **₹3–5 Crore** — revised upward from v1's ₹2–3 Crore — to fund:
- Foundation entity registration and legal setup
- Phase 0 data readiness audit and PACS connectivity work
- Track A AI infrastructure (GPU server, PACS integration)
- Systems integrator scoping and contract for Track B
- AI Division Head recruitment

This seed funding is sized to produce a **working clinical AI prototype** (PACS-based lung nodule detection with radiologist validation) before the CSR fundraising round. This demonstration is what converts warm CSR donors into committed funders.

### Decision 3: Letters of Intent to Premier Institute Partners
A letter from the Director's office to 2–3 target Premier Engineering and Science Institutes expressing RCC's interest in formal collaboration. This opens the MOU negotiation process and enables institute teams to begin scoping the EHR, digitisation work, and Track A data architecture from Month 1.

### Decision 4: Nominate the AI Division Head
Identify or recruit the individual who will lead the Foundation's technical operations — a person with both clinical informatics knowledge and AI/ML expertise. This is the single most critical hire. The right person makes the difference between a transformational initiative and an expensive pilot.

### Decision 5: Authorize Ethics Committee Application
Direct the relevant authority to submit an application to the Institutional Ethics Committee for retrospective use of PACS, LIS, and billing data for AI model development. This is a Month 1 action — delays here delay Track A.

---

*"The question is no longer whether AI will transform cancer care. The question is whether RCC will lead that transformation — or follow it."*

---

## 11. Navigating the AI Landscape — A Decision Framework for RCC Leadership

Every week, RCC will receive pitches, brochures, and demonstrations from AI companies claiming to solve cancer. Some will be genuine. Many will not be. This section is a practical compass — not to make RCC sceptical of AI, but to make it a demanding, informed buyer and partner.

The goal is simple: **before any AI solution enters RCC's clinical environment, leadership should be able to answer these questions with confidence.**

### 11.1 Start Here — What Problem Are We Actually Solving?

| Gap | Current State | What Needs to Change |
|-----|--------------|----------------------|
| **Data locked in paper** | Decades of clinical records exist only as physical files | Digitization — OCR, scanning, structured extraction |
| **Clinical notes unstructured** | Doctors dictate or handwrite — no machine-readable format | Voice-to-text + NLP, or structured input at point of care |
| **Imaging data siloed** | Scans stored in PACS, disconnected from clinical context | Integration into a unified patient record |
| **No longitudinal view** | Patient history spans departments, not connected | A data lake linking imaging, labs, and clinical records |
| **Diagnosis bottlenecks** | Pathology and radiology reporting is slow, high-volume | AI-assisted triage and reporting tools |
| **No early warning system** | High-risk patients not flagged proactively | Predictive risk models on structured patient data |
| **Research data unusable** | Rich clinical data exists but is not research-ready | De-identification, standardization, and a research sandbox |

**Rule 1: Any AI solution that does not address one of these named gaps is not a priority, regardless of how impressive the demonstration looks.**

### 11.2 Understanding RCC's Specific Digitization Challenges

| Claim | What to Actually Ask |
|-------|---------------------|
| *"Our AI transcribes clinical notes"* | Does it handle Indian-accented English? Does it handle code-switching between English and Malayalam mid-sentence? What is the Word Error Rate on your specific note style? |
| *"Our OCR reads handwritten records"* | What accuracy was achieved on handwritten Indian medical documents — not printed English text? Can we run a 200-record pilot before committing? |
| *"Our NLP extracts clinical entities"* | Was the model trained on Indian patient data, or Western EHR data? Can it recognise RCC-specific abbreviations and drug names? |
| *"Our system integrates with your EHR"* | We do not have a deployed EHR yet. What is your integration pathway for a greenfield deployment? |

**RCC's requirement for any voice digitization partner:** On-premise or on-device transcription only. Pilot on 500 real dictation samples before any commitment. Accuracy benchmark: >90% Word Error Rate on RCC-specific oncology vocabulary.

### 11.3 The AI Vendor Evaluation Checklist

#### Clinical Validity
- [ ] Has this solution been validated in a peer-reviewed clinical study? In India? In oncology?
- [ ] What is the sensitivity and specificity on a dataset comparable to RCC's patient population?
- [ ] Has it been compared against the current standard of care, or only against a baseline?
- [ ] Who is the regulatory body that has cleared this for clinical use (CDSCO, FDA, CE Mark)?

#### Data and Security
- [ ] Where does patient data go when this system processes it? On-premise, cloud, or hybrid?
- [ ] Who owns the data after processing? Who owns the model trained on our data?
- [ ] Is the system DPDPA 2023-compliant and consistent with RCC's on-premise data policy?
- [ ] Can you provide a full data flow diagram showing every system that touches patient data?

#### Integration and Operations
- [ ] Does this integrate with our existing systems (PACS, LIS, EHR)?
- [ ] What does the clinician's workflow look like with this tool in place? How many extra steps?
- [ ] Who maintains and updates the model after deployment? At what ongoing cost?
- [ ] What happens when the model is wrong? What is the escalation and correction process?

#### Commercial Terms
- [ ] What is the licensing model — per-use, subscription, perpetual?
- [ ] Is source code available, or are we locked into a black-box vendor?
- [ ] What happens to our data and models if the company shuts down or is acquired?
- [ ] Are you willing to begin with a time-limited, scope-limited pilot before full commitment?

**If a vendor cannot answer any of these questions clearly, that is the answer.**

### 11.4 Recognising AI Marketing Gimmicks — A Field Guide

| What You Hear | What It Often Means | What to Ask |
|---------------|--------------------|----|
| *"FDA-cleared AI"* | FDA clearance for a narrow indication is being implied as broad clinical endorsement | "What specific indication is the FDA clearance for?" |
| *"99% accuracy"* | Accuracy on a curated benchmark, not real-world clinical data | "What was the dataset? What is the false negative rate?" |
| *"Powered by GPT / deep learning"* | Naming a technology, not describing a validated clinical tool | "What clinical outcomes does this produce? What study validated it?" |
| *"Plug and play — works with any EHR"* | Usually means a web interface requiring manual data entry | "Show us the integration with Bahmni/OpenMRS. How long does integration take?" |
| *"Used by leading hospitals"* | Reference customers are often pilots, not production deployments | "Can we speak directly with the clinical lead at one of those hospitals?" |
| *"Our AI thinks like a doctor"* | No AI thinks like a doctor | Take it as a yellow flag for the entire pitch |
| *"No data leaves your system"* | Sometimes technically accurate but practically misleading | "Provide a full data flow diagram. What exactly leaves our network boundary?" |

### 11.5 How to Use This Framework

1. **Any AI proposal received by RCC** is evaluated against the checklist in §11.3 before a formal meeting is scheduled
2. **Any AI tool under serious consideration** runs through a structured pilot scoped against a named gap from §11.1
3. **The Foundation Board reviews** all AI deployments against the policy principles in §7.5 before sign-off
4. **An annual AI landscape review** — conducted by the AI Division Head with input from Clinical Champions — identifies new gaps and evaluates emerging technologies

---

## Appendix A — Emerging Horizons: Where the Field Is Heading

*This section is intentionally forward-looking. These are not immediate deliverables — they are directions that RCC's multi-modal data lake and AI infrastructure will make possible over a 3–5 year horizon.*

### A1. AR/VR for Surgical Planning and Medical Education

As RCC builds a data lake of high-resolution CT and MRI scans, a natural evolution is generating **patient-specific 3D anatomical models** from that imaging data:

**Surgical Rehearsal and Intraoperative Guidance:** Before a complex tumour resection, a surgeon reviews 2D cross-sections and mentally constructs a 3D picture. With a VR environment built on the patient's actual imaging data, the surgical team can "walk through" the patient's anatomy before the operating theatre. In the future, AR headsets can overlay the 3D tumour model onto the patient during surgery, providing real-time spatial guidance for margin assessment.

**Patient and Family Communication:** A 3D visual model of the patient's own tumour — navigable, shown on a tablet — transforms an abstract explanation into a concrete, shared understanding.

**Medical Education:** A library of anonymised 3D tumour models becomes a powerful teaching resource for RCC's training programme.

### A2. Advanced Patient Digital Twin Applications

- **Wearable and Remote Monitoring Integration:** Patients on active treatment generate continuous physiological data — heart rate, activity levels, SpO2. Integrated into the twin, this flags early signs of treatment toxicity before they become clinical emergencies and enables remote surveillance of patients who live far from RCC.
- **Federated Learning Across Cancer Centres:** Once RCC's data lake is mature, models can be trained across multiple institutions without patient data crossing boundaries. Only learned model weights are shared — not patient records. RCC can participate in a national oncology AI consortium, benefiting from patterns across tens of thousands of patients at partner centres.

### A3. The Data Challenges RCC Must Plan For

| Challenge | Why It Matters at RCC | How the Architecture Addresses It |
|-----------|----------------------|----------------------------------|
| **Data format heterogeneity** | Decades of records in paper, different PACS systems, non-standard lab exports | Standardisation engine (SNOMED-CT, LOINC, HL7/FHIR) in the ETL layer |
| **Data quality and completeness** | Missing fields, illegible handwriting, inconsistent terminology | Phase 0 Data Readiness Assessment; ongoing quality scoring in metadata catalogue |
| **Linking records to a single patient** | Same patient may have records under different IDs across systems | Master Patient Index (MPI) — a core component of the data lake |
| **Genomic data volume** | A single whole-genome sequencing file can be 100–200GB | Tiered storage with genomic data in the object store; compute-near-storage architecture |
| **Longitudinal data gaps** | Patients lost to follow-up create incomplete outcome records | Survival analysis methods that handle censored data; active follow-up flagging system |
| **Evolving data standards** | Medical data standards change; older records may not map cleanly | Versioned data pipelines; raw zone preserves original data permanently |

---

## Appendix B — Technical Architecture (Deep Dive)

### B.1 Data Ingestion Layer

- **DICOM Listener:** A C-STORE service to intercept imaging data directly from CT, MRI, and PET modalities in real time
- **Legacy Digitisation:** High-throughput scanning of physical patient files with AI-assisted indexing
- **Document AI:** OCR combined with layout-aware models to extract structured data from pathology reports, clinical notes, and referral letters
- **LIS Integration:** Automated ingestion of laboratory markers via HL7/FHIR wrappers for the existing Laboratory Information System

### B.2 ETL and Orchestration Layer

- **Standardisation Engine:** Mapping disparate local data formats into global standards (SNOMED-CT for clinical terms, LOINC for lab codes, DICOM for imaging)
- **De-identification Pipeline:** Automated PII scrubbing from DICOM headers and NLP-based masking for all text documents
- **Orchestration:** Apache Airflow manages dependencies between data arrival, processing jobs, and model inference runs

### B.3 On-Premise Data Lake

| Store | Technology | Purpose |
|-------|-----------|---------|
| Object Store | MinIO | DICOM files, Whole Slide Images, large binary data |
| Structured Store | PostgreSQL | Clinical metadata, lab results, patient history |
| Vector Database | Qdrant / Milvus | Similarity-based case retrieval for clinical decision support |

### B.4 Multimodality Fusion — The Patient Digital Twin

- **Radiomics and Pathomics:** Feature extraction from imaging and histology
- **Temporal Tracking:** Longitudinal tracking of biomarker evolution across treatment cycles
- **Cross-Modal Fusion:** Aligning spatial imaging features with genomic and laboratory markers into a unified patient representation

### B.5 Application Layer

- **CAD (Detection):** Automated lesion detection for breast (mammography), oral (camera vision), and lung (CT)
- **CADx (Diagnosis):** Diagnostic scoring — benign vs. malignant classification with confidence scores and XAI justifications
- **Predictive Analytics:** Survival analysis models, recurrence risk scoring, treatment response prediction
- **Admin AI:** Intelligent scheduling, bed occupancy forecasting, drug demand prediction
- **Transformer Models:** Adapted from NLP, transformer architectures process sequential clinical data — longitudinal imaging series and treatment histories — to detect subtle disease progression patterns invisible to static models *(Olawade et al., 2026)*
- **Graph Neural Networks:** Model molecular interactions and biological pathways for multi-omics data integration — essential for Track C genomics fusion into the Patient Digital Twin *(Olawade et al., 2026)*
- **Surrogate / Reduced-Order Models:** Simplified approximations of complex mechanistic models that deliver predictions in under one second at the point of care — essential for real-time clinical deployment without sacrificing accuracy *(Karaman & Sebin, 2025)*

### B.6 Clinical Interface

- **Zero-Footprint Viewer:** Browser-based interface — oncologists see AI overlays (segmentation masks, heatmaps) within the existing DICOM viewer without installing any software
- **Patient Digital Twin — Access Layer:** The clinician-facing surface of the twin's underlying predictive model. Surfaces multimodal patient history, AI risk scores, simulated disease trajectories, treatment-response predictions, and Explainable AI justifications for every recommendation. The timeline is how clinicians *access* the twin; the computational model beneath is described in §5.5
- **Wearable Integration (Track B+):** Continuous physiological streams from wearable devices — heart rate, activity, sleep, SpO2, glucose — feed into the twin as real-time toxicity monitoring for patients on active treatment *(Karaman & Sebin, 2025; Olawade et al., 2026)*

### B.7 Feedback and Continuous Learning

- **Active Learning Loop:** Clinicians confirm or correct AI findings. Corrections are automatically fed back into the training pipeline — the models improve with use
- **Version Control:** Every model update is versioned, documented, and re-validated internally before clinical redeployment — consistent with emerging FDA/EMA total-product-lifecycle regulatory expectations
- **Premier Institute Collaboration Sandbox:** A secure, air-gapped environment where academic researchers train models on RCC data without data leaving the premises

---

## Appendix C — Glossary

| Term | Plain Language Explanation |
|------|---------------------------|
| **DPDPA 2023** | Digital Personal Data Protection Act, 2023 — India's current data privacy law governing how personal data (including health data) is collected, processed, and protected |
| **Data Fiduciary** | Under the DPDPA, the organization that determines the purpose and means of processing personal data — RCC/the Foundation in this context |
| **Track A / B / C** | The three parallel implementation tracks in v2: Track A (immediate AI on existing systems), Track B (infrastructure build), Track C (Premier Institute research) |
| **Systems Integrator** | A commercial technology partner with proven experience deploying open-source EHR platforms (Bahmni/OpenMRS) in Indian hospital environments |
| **Go/No-Go Criteria** | Defined data quality thresholds from Phase 0 that determine whether the plan proceeds as written or requires adjustment |
| **AI (Artificial Intelligence)** | Computer systems that learn from data to perform tasks that normally require human intelligence |
| **CAD / CADx** | Computer-Aided Detection / Diagnosis — AI tools that assist radiologists and pathologists |
| **DICOM** | The international standard format for storing and transmitting medical images |
| **Data Lake** | A centralized repository where large volumes of raw data are stored until needed for analysis |
| **De-identification** | Removing patient names, dates, and other identifying information from medical records before research use |
| **EHR** | Electronic Health Record — a digital version of a patient's complete medical history |
| **Federated Learning** | Training AI models across multiple hospitals without sharing patient data |
| **FHIR / HL7** | International standards for exchanging healthcare information electronically |
| **On-Premise** | Computing infrastructure physically located at RCC |
| **Radiomics** | Extraction of quantitative features from medical images invisible to the human eye |
| **Patient Digital Twin** | The computational core of the RCC AI system — a living, longitudinal, predictive model of every patient across all modalities (imaging, pathology, lab, signals, clinical notes, genomics, AI outputs) assembled by multimodal AI. Models disease state over time, simulates treatment responses and disease trajectories on the computer — before any decision is made at the bedside, and continuously updates as new data arrives. Clinicians access the twin through a single scrollable patient timeline, but the timeline is the access surface — the twin itself is a modeling and simulation engine, not a dashboard. Not a Track C feature — begins with partial data in Track A and matures across all three tracks. The north star of the entire program. |
| **XAI** | Explainable AI — AI that provides human-readable justifications for its recommendations |
| **CSR** | Corporate Social Responsibility — the legal obligation of qualifying Indian companies to spend 2% of profits on social causes |
| **Section 8 Company** | A not-for-profit company under the Indian Companies Act |
| **MOU** | Memorandum of Understanding |
| **SNOMED-CT / LOINC** | International medical terminology standards |

---

## Appendix D — Key References

The following peer-reviewed publications and industry sources informed the digital twin framework, clinical evidence base, and strategic positioning of this document.

| # | Citation | Key Contribution |
|---|----------|-----------------|
| 1 | Asghar, U.S. & Chung, C. (2025). *Application of digital twins for personalized oncology.* Nature Reviews Cancer. https://doi.org/10.1038/s41568-025-00850-7 | Authoritative definition of digital twin (National Academies); four clinical applications; honest limitations and maturity assessment |
| 2 | Olawade, D.B. et al. (2026). *Digital twins in oncology: From predictive modelling to personalised treatment strategies.* Critical Reviews in Oncology/Hematology, 220, 105171. https://doi.org/10.1016/j.critrevonc.2026.105171 | Comprehensive narrative review across cancer care continuum; cancer-specific maturity levels; equity and LMIC access discussion |
| 3 | Karaman, I. & Sebin, B. (2025). *From data-driven cities to data-driven tumors: dynamic digital twins for adaptive oncology.* Frontiers in Artificial Intelligence, 8:1624877. https://doi.org/10.3389/frai.2025.1624877 | Smart city analogy; dynamic vs static twins; real clinical case studies (glioblastoma, lung cancer, AML, FarrSight trials); resource-limited settings applicability |
| 4 | McCoy, M. (2025). *Digital twins in oncology: where we are and where we hope to go.* BMJ Oncology, 4:e000893. https://doi.org/10.1136/bmjonc-2025-000893 | VVUQ iterative cycle framework; nested loop architecture; honest technical and ethical challenges |
| 5 | SOPHiA GENETICS (2025, October 16). *SOPHiA GENETICS Launches AI-Powered Digital Twins to Enhance Intelligent Decision-Making in Oncology.* Press Release. https://ir.sophiagenetics.com | Industry validation of digital twin launch for lung cancer; clinician endorsements; multimodal longitudinal dataset approach |
| 6 | Cleveland Clinic & AKASA (2025). *Strategic Collaboration to Launch AI Tools for the Revenue Cycle.* Cleveland Clinic Newsroom. | 40% POA coding accuracy improvement; enterprise-wide AI coding deployment |
| 7 | McGill University Health Centre / Cedars Cancer Centre (2025). *Smarter Chemotherapy Scheduling.* MUHC Research. | 42% wait time reduction, 27% nurse overtime reduction from AI-optimised chemo scheduling |
| 8 | Cancer AI Alliance (2024). *Dana-Farber, Fred Hutch, Memorial Sloan Kettering, Johns Hopkins — Cancer AI Alliance formation.* Fred Hutch News. | $40M federated AI platform for oncology; shared validation standards for cancer centre AI collaboration |

---

*Document Version 2 — April 2026. Prepared for internal strategic review. Budget estimates indicative, subject to formal feasibility assessment. Legal review of Section 8 (DPDPA compliance) required before external distribution.*
