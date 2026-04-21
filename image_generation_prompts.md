# RCC AI Strategy Plan — Image Generation Prompts
**Date:** April 2026
**Usage:** Feed each prompt to Gemini + image generation model (e.g., Imagen 3 via Gemini, or DALL-E 3)
**Style guide (apply to ALL images):** Clean, professional medical/tech aesthetic. Color palette: deep navy (#0A1628), clinical white (#F8F9FA), teal accent (#00B4D8), warm amber (#F4A261) for highlights. No cartoonish style. No stock-photo people. Suitable for a hospital leadership PDF presentation.

---

## Group 1 — Concept / Hero Images

### I1 — Patient Digital Twin (3 prompt variants — generate all, pick best)
> **Embed at:** Section 4.5
> **Concept:** A living computational model of a cancer patient — imaging, genomics, lab results, treatment history, and microbiome data fused into a single continuously evolving digital profile. The twin is not a static record — it breathes, updates, and can simulate future treatment outcomes before the patient experiences them.

---

#### I1-A — Variant 1: Clean Editorial (recommended for PDF)
```
A professional medical technology illustration of a Patient Digital Twin for oncology.
Center of the image: a translucent, glowing human silhouette (gender-neutral, adult) rendered in soft teal light — clearly a digital representation, not a photograph.
Surrounding the silhouette in a circular orbital layout, six data streams flow inward and connect to the figure:
  - CT scan cross-section (chest/lung) — top left
  - DNA double helix with highlighted mutation markers — top right
  - Lab results time-series chart (tumor markers over 12 months) — middle left
  - Treatment timeline (horizontal bar showing chemotherapy cycles) — middle right
  - Gut microbiome circular composition chart — bottom left
  - Survival probability curve (two scenario lines diverging) — bottom right
Each data stream is a thin glowing line connecting to the silhouette, pulsing with data.
At the bottom: a faint label "Living model — updates with every clinical event."
Style: dark navy background, teal and white data elements, amber highlights on key data points. Clean, editorial, publication-quality. No clutter. No text other than the label.
```

---

#### I1-B — Variant 2: Timeline Evolution (shows the twin updating over time)
```
A cinematic horizontal illustration showing the evolution of a Patient Digital Twin across three time stages.
The image is divided into three panels from left to right:

Panel 1 — "At Diagnosis":
A dim, sparse silhouette with only a few data connections lit — CT scan outline, biopsy marker, basic clinical history. The figure is mostly dark, representing limited data.

Panel 2 — "During Treatment":
The same silhouette, now brighter and more detailed. Lab trend lines pulse around the figure. A chemotherapy timeline flows through the body. A toxicity heatmap glows on the organ regions. The twin is alive with data.

Panel 3 — "At Follow-Up":
The silhouette is fully illuminated — rich data connections from all sources. A treatment response curve shows improvement. Recurrence risk score floats beside the figure. The twin is complete.

A subtle timeline arrow runs across the bottom of all three panels.
Style: deep navy background, teal progression (dim → bright across panels), amber for treatment events, soft green for positive outcomes. Cinematic, professional, emotionally resonant. No cartoon style.
```

---

#### I1-C — Variant 3: Treatment Simulation (the most powerful concept — before/after simulation)
```
A split-scene professional medical illustration showing the core power of the Patient Digital Twin: treatment simulation before administration.

Left half — "Real Patient":
An Indian oncologist (silhouette, no facial features) standing beside a patient in a hospital bed. The oncologist is looking at a screen showing two treatment options (Regimen A vs. Regimen B). Expression conveys the weight of the decision — uncertainty.

Right half — "Digital Twin Simulation":
The same treatment options are being run against a glowing translucent digital twin of the patient (floating above a server visualization). For Regimen A: a red toxicity curve spikes sharply (predicted severe bone marrow suppression). For Regimen B: a smoother teal response curve showing predicted tumor shrinkage with manageable toxicity.

A subtle dividing line between the two halves, with the caption: "Simulate before you treat."
Style: dark navy background, the real-world side in warm amber/white tones, the digital twin side in cool teal/blue tones. Clean, cinematic, professional. Suitable for a hospital board presentation.
```

---

#### Generation notes for I1
- Generate all three variants
- I1-A is the safest for embedding in a formal PDF document
- I1-B works well as a full-width section header image
- I1-C is the most powerful for a presentation or executive summary page
- Negative prompts to add: `no cartoon, no robot, no humanoid AI, no stock photo faces, no text inside the image except specified labels`

---

### I2 — The Data Goldmine
**Prompt:**
```
A split-scene illustration in a professional medical technology style. Left half: a dimly lit hospital records room filled floor-to-ceiling with physical paper files, folders, and filing cabinets — warm amber light, slightly chaotic, a sense of untapped potential. Right half: the same space transformed — glowing teal data streams flowing upward from the files, converting into structured digital visualizations (CT scan thumbnails, lab charts, genomic sequences). A single oncologist stands at the boundary between the two halves, facing the digital side. Clean, editorial illustration style. Color palette: navy, white, teal, amber. No text in the image.
```
> **Embed at:** Section 2.2

---

### I3 — AI as Force Multiplier
**Prompt:**
```
A professional medical illustration showing a single oncologist at a workstation. Behind and around the doctor, a translucent glowing AI "presence" (visualized as interconnected nodes and light trails, not a humanoid robot) simultaneously reviews multiple screens showing CT scans, pathology slides, and lab charts. The doctor is focused and in control — the AI is an extension of their capability, not a replacement. Clean, modern, minimalist style. Dark navy background with teal and white accents. No text in the image.
```
> **Embed at:** Section 2.1

---

### I4 — The Three Tracks
**Prompt:**
```
An aerial perspective illustration of three parallel railway tracks converging toward a modern hospital building in the distance, labeled "RCC AI Cancer Centre." Track A (leftmost) is fully lit, active, trains running — labeled visually as fast and operational. Track B (middle) shows construction equipment and workers building the infrastructure — active but longer horizon. Track C (rightmost) shows a research laboratory structure being built in the far distance — future state. Clean, isometric illustration style. Color coding: Track A in teal (active), Track B in amber (under construction), Track C in soft purple (future). No dense text, minimal labels only.
```
> **Embed at:** Section 1 / Section 11

---

### I5 — Data-Available-First Architecture (replace Mermaid flowchart)
**Prompt:**
```
A clean professional technical diagram showing three vertical swim lanes. Each lane has a header showing both the track name and its precondition to begin — not a fixed month number.

Lane 1 header: "Track A — Immediate AI" with subtext "Begins when: PACS accessible · ethics approval · seed funding"
Lane 2 header: "Track B — Infrastructure" with subtext "Begins when: Track A delivering results · integrator contracted"
Lane 3 header: "Track C — Research" with subtext "Begins when: Data lake live · clean data available"

Track A lane contents (icons with labels): PACS (CT scanner icon), LIS (test tube icon), Billing (document icon), Digital Pathology (microscope slide icon) — all connected by arrows flowing down into a single "Multimodal AI" node with a checkmark. Below that node: label "Partial Digital Twin — imaging, lab, pathology"

Track B lane contents: EHR system icon, Data Lake (server stack icon), Clinical Notes digitization pipeline icon — flowing into a "Unified Data Platform" node. Below: label "Richer Digital Twin — adds EHR and clinical notes"

Track C lane contents: Premier Institute collaboration icon (university building), Research sandbox icon, Publications and joint patents icon — flowing into a "Full Multimodal Research" node. Below: label "Full Digital Twin — genomics, multimodal AI"

At the far right of all three lanes, a vertical arrow pointing upward labeled "Patient Digital Twin" in teal — showing all three tracks converge into the twin regardless of when they start.

At the bottom: a horizontal arrow labeled "Progress" (not months) pointing right — suggesting forward movement without committing to a timeline.

Track A: teal. Track B: amber. Track C: purple. Clean flat design, no gradients. White background. Professional infographic style.
```
> **Embed at:** Section 4.2

---

## Group 2 — Architecture / Technical Diagrams

### I6 — The Three-Zone Data Lake
**Prompt:**
```
A professional technical illustration of a three-zone data architecture shown as three nested horizontal layers inside a secure vault-like structure. Bottom layer (Raw Zone): shows raw DICOM files, scanned PDFs, lab exports flowing in from the left — labeled "Raw Zone: Unaltered data". Middle layer (Processed Zone): shows cleansed, standardized records with patient ID links — labeled "Processed Zone: De-identified, standardized". Top layer (Curated Zone): shows feature vectors, image arrays, embeddings — labeled "Curated Zone: AI-ready". On the left, data sources enter (CT scanner, microscope, lab machine, paper document icons). On the right, AI models and researchers draw from the curated zone. The entire structure sits inside a building outline labeled "On-Premise Only". Clean flat design. Navy, teal, white color palette. No clutter.
```
> **Embed at:** Section 4.3

---

### I7 — On-Premise Data Flow
**Prompt:**
```
A clean cross-section illustration of a hospital building. Inside the building: CT/MRI scanners on the left feed into a PACS server, which connects to an AI processing server, which feeds into clinician workstations showing dashboards. All connections shown as glowing teal data flow lines. Outside the building: a cloud icon labeled "External Cloud" with a clear red "prohibited" circle-slash symbol — showing patient data does not leave the building. A bold boundary line represents the hospital perimeter. Minimal, professional architectural diagram style. Navy and teal color palette with white interior. No dense text — icon labels only.
```
> **Embed at:** Section 4.1 / Section 8.1

---

### I8 — Technical Stack Layers
**Prompt:**
```
A clean layered architecture diagram showing 5 horizontal stacked layers from bottom to top:
Layer 1 (bottom) — "Data Ingestion": icons for DICOM listener, OCR scanner, LIS connector, with tool labels: "C-STORE, LayoutLM, HL7/FHIR"
Layer 2 — "ETL & Orchestration": standardization and de-identification icons, tool label: "Apache Airflow, SNOMED-CT"
Layer 3 — "Storage": three storage icons for object store, structured database, vector database, tool labels: "MinIO, PostgreSQL, Qdrant"
Layer 4 — "AI Models": icons for imaging AI, pathology AI, lab AI, signal AI, clinical language AI, tool label: "MONAI, PyTorch"
Layer 5 (top) — "Clinical Interface": dashboard and viewer icons, tool label: "OHIF Viewer, Clinical Cockpit"
Each layer in a distinct shade from navy (bottom) to teal (top). Clean, flat, professional. White background.
```
> **Embed at:** Appendix B

---

## Group 3 — Clinical Workflow Images

### I9 — Patient Digital Twin Viewer (Prime Visualization Layer)
**Prompt:**
```
A breathtaking conceptual illustration — not a dashboard, not a software screenshot. This is the complete story of the Patient Digital Twin in one image: raw patient data → multimodal AI → clinical insight → back to the patient.

OVERALL LAYOUT — THREE ZONES LEFT TO RIGHT:

LEFT ZONE — THE PATIENT AND THEIR DATA:
A translucent human figure, genderless, standing tall, rendered in soft warm white light. This is the real patient. Six streams of glowing data radiate outward from the figure, each labelled in small elegant white text:
- CT scan cross-section fragment, labelled "Imaging"
- Histopathology tile with cell clusters, labelled "Pathology"
- A glowing laboratory vial or test tube with amber-colored liquid, labelled "Lab Results"
- A delicate ECG waveform, labelled "Vitals"
- A thin double-helix DNA strand with tiny glowing nodes along it, labelled "Genomics · ctDNA" — a periodic blood draw that detects tumour DNA fragments, distinct from routine lab tests, giving the twin a window into how the tumour's genetics are evolving between imaging scans
- Flowing script text, partially visible, labelled "Clinical Notes"
- A nutrition plate and an activity ring / step counter icon, labelled "Lifestyle & Nutrition"
All seven streams point rightward — they are flowing toward the center. The ctDNA stream pulses with a slightly faster rhythm than the others — it is the most real-time of all inputs. The lifestyle stream is visually distinct — warmer, more human in tone — suggesting this twin knows the whole person, not just the tumour.

CENTER ZONE — THE MULTIMODAL AI ENGINE (THE HEART OF THE IMAGE):
A radiant, pulsing core — not a box, not a hexagon, but a sphere of dense neural light. Thousands of microscopic connection lines weave inside it, suggesting a vast neural network processing in real time. It glows intensely teal-white, brighter than anything else in the image. Above it, in clean glowing text: "Multimodal AI". The five data streams from the left arrive here and dissolve into the core. This is where synthesis happens. This is where a person becomes knowable.

From the core, a second set of streams emerges rightward — these are not raw data, they are transformed insights: sharper, more structured, purposeful beams of light.

RIGHT ZONE — THE DIGITAL TWIN AND ITS CAPABILITIES:
The same human silhouette as the left, but now rendered entirely in luminous teal light — this is the digital twin. It is precise, layered, alive with internal structure: faint organ outlines visible within, molecular patterns rippling across the surface like a living map. Between the AI core and the digital twin, the insight beams arrive and illuminate the twin from within.

Around the digital twin, four capability panels float in space like orbiting satellites — not UI boxes, but soft glowing cards, each one showing a different superpower of the twin:

TOP-LEFT of twin: a branching tree of glowing lines labelled "Treatment Simulation" — three treatment paths diverging, one highlighted in bright teal as optimal.

TOP-RIGHT of twin: a smooth predictive curve rising then falling, labelled "Recurrence Forecast" — with a faint shaded region showing uncertainty bounds. Amber dot marks a risk threshold.

BOTTOM-LEFT of twin: two overlapping silhouettes — one faint, one bright — labelled "What-If Scenarios" — suggesting the ability to simulate alternate futures for this patient.

BOTTOM-RIGHT of twin: a branching molecular pathway — two branches diverging, one continuing in healthy teal, one turning amber-red with a small warning glyph, labelled "Drug Resistance Early Warning" — the twin has detected a mutation pathway that could make the current treatment fail. This is the most clinically urgent panel. It glows slightly brighter than the others.

FLOATING SHIELD ICON near the twin: a soft glowing shield symbol with a cross inside, labelled "Toxicity Guard · Regimen B within safe limits" — showing the twin also protects the patient from harmful side effects, not just disease progression.

THE PREDICTION — MOST PROMINENT ELEMENT IN THE ENTIRE IMAGE:
Directly below the digital twin, occupying significant visual space, a large glowing prediction panel floats in space — not a small label, not a footnote. This is the climax of the image. It reads in large, luminous amber text:

    "RECURRENCE RISK: HIGH"
    "Recommended: Switch to Regimen B immediately"
    "Confidence: 81% · Horizon: 6 months"

The text is large enough to read at a glance from across a room. Behind it, a soft amber radial glow — like a spotlight illuminating the most important thing in the frame. This is what the whole system exists to produce. Everything else in the image leads to this moment.

THE FEEDBACK LOOP — CLOSING THE CIRCLE:
A second arrow, distinct from the data-in arrow, flows from the digital twin back leftward toward the real patient. This arrow is gold/warm white — a different colour from the teal data streams — and it is labelled "Personalised Care Plan". It passes through the AI core. It lands back on the real patient figure, which brightens slightly as it arrives — suggesting the patient's life is changed by what the twin discovered. This is the VVUQ loop made visible: the twin's prediction guides a real decision, real outcomes flow back, the twin learns and recalibrates. One continuous living circle.

MOOD AND STYLE:
Deep space navy background (#0A1628). Real patient: warm white glow. AI core: intense teal-white (#00B4D8) radiance, slightly overexposed at center. Digital twin: pure teal luminescence. Data streams left-to-right: soft blue. Insight streams: brighter, sharper teal. Clinical output text: amber (#FFB347).

No UI chrome. No window frames. No buttons. No dashboard panels. Only light, intelligence, and a person understood completely. The image must read instantly to a non-technical hospital director: data goes in, AI thinks, the patient is protected. Photorealistic digital art. Cover of Nature Medicine. Maximum emotional impact. Zero cartoon aesthetic.
```
> **Embed at:** Section 2.1 / Section 4.5 / Section 9.2

---

### I10 — Multimodal AI Engine (All Modalities Converging)
**Prompt:**
```
A professional technical illustration showing the Multimodal AI Engine — the layer that fuses all data modalities into the Patient Digital Twin.

Center of the image: a radiant pulsing sphere labeled "Multimodal Fusion Engine" — dense with neural connection lines inside, glowing intensely teal-white. This is where synthesis happens.

Seven input streams flow into the core from different directions, each with a distinct icon and label:
  - Medical Imaging AI (top-left): CT/MRI scan cross-section icon, teal stream, labeled "Imaging"
  - Pathology AI (top-right): histopathology slide with cell clusters icon, teal stream, labeled "Pathology"
  - Lab / LIS AI (middle-left): glowing laboratory vial / test tube with amber liquid, labeled "Lab Results"
  - Signal AI — ECG (bottom-left): ECG waveform trace icon, labeled "Vitals"
  - Genomics · ctDNA (bottom-right): DNA double-helix with glowing nodes, labeled "Genomics · ctDNA" — periodic blood test tracking tumour DNA mutations
  - Clinical Language AI (middle-right): flowing text snippet with mixed script, labeled "Clinical Notes"
  - Lifestyle & Nutrition AI (bottom-center): a nutrition plate icon alongside an activity ring / step counter, labeled "Lifestyle & Nutrition" — warmer amber-gold tone, visually distinct from the clinical streams, representing the whole person not just the tumour

All seven streams converge on the fusion core simultaneously — not sequentially.

From the center core, a single bold upward arrow rises toward a glowing human silhouette at the top of the image — the Patient Digital Twin — labeled "Unified Patient Understanding". The twin glows brighter than any individual stream, showing that synthesis produces something greater than the sum of its parts.

Style: dark navy background (#0A1628), teal glowing streams, amber-gold for Lifestyle stream, white labels. The fusion core is the brightest element in the image. Clean, professional. No clutter. Conveys: every dimension of a person's health — clinical, molecular, and human — fused into one living model.
```
> **Embed at:** Section 4.4 / Appendix B

---

### I11 — Radiology AI — Imaging Modality View (within the Twin)
**Prompt:**
```
A realistic but clean illustration of a radiologist's workstation showing the imaging panel within the Patient Digital Twin interface. A DICOM CT scan viewer occupies the main screen area (chest/lung view). Two AI-generated bounding boxes highlight suspicious nodules — one in teal, one in amber — with small confidence score labels ("94% — Review recommended"). The radiologist's hand is visible at the side, mouse in hand, in control.

A narrow breadcrumb at the top reads: "Patient Digital Twin › Medical Imaging › CT Chest — 14 Apr 2026".

A small side panel shows: "AI Finding: Pulmonary nodule, 8mm, right upper lobe" with three clinician action buttons: Confirm / Incorrect / Uncertain. A "Back to Twin" button is visible at the top-left, showing this is a drill-down from the unified patient view — not a standalone system.

Clean, professional medical software UI aesthetic. Dark interface theme. No unnecessary clutter.
```
> **Embed at:** Section 3, Pillar 1 / Section 9.2

---

### I12 — Pathology AI — Slide Modality View (within the Twin)
**Prompt:**
```
A professional illustration of a digital pathology workstation showing the pathology panel within the Patient Digital Twin interface. A whole slide image (histopathology, H&E stain appearance) occupies the main viewer. An AI heatmap overlay is visible: red regions indicate high malignancy probability, green regions indicate benign tissue, gradient in between.

A narrow breadcrumb at the top reads: "Patient Digital Twin › Pathology › Biopsy Slide — 10 Apr 2026".

A side panel shows: "AI Assessment: Invasive Ductal Carcinoma, Grade 2. Confidence: 91%." Three clinician action buttons: Confirm / Query / Override. A "Back to Twin" button is visible at the top-left.

A pathologist is partially visible reviewing the screen. Clinical, serious, precise aesthetic. Dark interface with teal accent colors. No text rendered within the slide image itself.
```
> **Embed at:** Section 3, Pillar 1

---

### I13 — Clinician Feedback Loop
**Prompt:**
```
A clean circular diagram illustration showing the continuous learning loop anchored to the Patient Digital Twin. Six stages arranged as a smooth circular flow with icons:

Stage 1 (top): "Multimodal AI generates finding" (hexagonal fusion core icon) — teal
Stage 2 (top-right): "Finding appears on Patient Digital Twin" (human silhouette with data orbit) — teal
Stage 3 (right): "Clinician reviews on Twin" (doctor icon at screen) — navy
Stage 4 (bottom-right): "Clinician action: Confirm / Incorrect / Uncertain" (three button UI element) — navy
Stage 5 (bottom-left): "Feedback enters training pipeline" (data flow arrow into server) — amber
Stage 6 (left): "Model improves — Twin gets smarter" (upward graph icon) — green, arrow back to Stage 1

The Patient Digital Twin icon (human silhouette with orbit ring) sits at the center of the circle — visually showing the twin as the hub through which all feedback flows.

Clean flat icon style. White background. Each stage clearly labeled.
```
> **Embed at:** Section 9.3

---

## Group 4 — Organisational / Strategy Diagrams

### I14 — Foundation Org Chart
**Prompt:**
```
A clean professional organizational chart. White background, colored boxes with rounded corners.

At the top: "RCC AI Foundation — Governing Board" (navy box).
Six branches below the board: "Chairperson: Director RCC", "Co-Chair: Clinical", "Co-Chair: Research", "Academic Representatives (Premier Engineering & Science Institutes)" (purple border), "Industry Advisors" (amber border), "Ethics Member".

Below the board via a solid vertical line: "Foundation Operations" (teal box).
Five branches below Foundation Operations: "AI Division Head (Chief AI Officer)", "Research Team", "Clinical Integration Team", "Data Engineering Team", "Ethics & Compliance Officer".

Two external entities on the sides connected to Foundation Operations via dashed lines:

Left side — "Commercial Systems Integrator" (amber box). Dashed line labeled: "EHR & infrastructure build (Track B)".

Right side — "Premier Engineering & Science Institutes" (purple box). Three dashed lines connecting to Foundation Operations at three levels, each labeled:
  - Top dashed line: "Clinical annotation & labeling — Track A (Month 1+)"
  - Middle dashed line: "Data standards & de-identification — Track B (Month 4+)"
  - Bottom dashed line: "AI model development & research — Track C (Month 18+)"

This makes clear the institutes are engaged across all three tracks, not just as a research-phase partner.

Clean, modern org chart style. Navy, teal, amber, purple color palette.
```
> **Embed at:** Section 5.2

---

### I15 — Funding Flow Diagram
**Prompt:**
```
A clean Sankey-style flow diagram showing funding sources on the left flowing into the Foundation in the center, then distributing to impact outputs on the right.

Left (sources):
  - "CSR Donors — Pharma, Tech, FMCG" (large amber arrow)
  - "Government Grants — DST, ICMR, PM-ABHIM" (medium teal arrow)
  - "RCC Seed Funding" (smaller navy arrow)

Center: "RCC AI Foundation" (central box, navy).

Right (outputs) — three implementation tracks shown as parallel output arrows, with a shared "Premier Engineering & Science Institutes" band visually overlapping all three tracks on the right side:
  - "Track A — Clinical AI on existing systems" (teal arrow) — with a small purple annotation tag: "Institutes: annotation & labeling from Month 1"
  - "Track B — Infrastructure Build" (amber arrow) — with a small purple annotation tag: "Institutes: data standards & de-ID from Month 4"
  - "Track C — Research & Model Development" (purple arrow) — with a small purple annotation tag: "Institutes: full AI research from Month 18"

Below the three tracks, two outcome arrows converge:
  - "Patient Digital Twin — unified longitudinal view per patient" (teal, bold)
  - "Research Output — Publications, patents, grants" (navy)

A vertical purple bracket on the far right spanning all three tracks labeled "Premier Engineering & Science Institutes — engaged across all tracks".

Clean flat design. Arrows proportional to funding magnitude. White background.
```
> **Embed at:** Section 7

---

### I16 — Premier Institute Collaboration Model
**Prompt:**
```
A professional illustration showing the bidirectional collaboration between RCC and Premier Engineering & Science Institutes across all three tracks — not just research.

Center: "Regional Cancer Centre" (hospital building with medical cross, navy). Inside: Patient Digital Twin icon (human silhouette with orbit ring), patient data layers, DICOM scans, lab records — with a lock icon "Data never leaves RCC".

Right side: a cluster of three academic institution icons labeled "Premier Engineering & Science Institutes — IITs · NITs · IISc · AIIMS & Medical Schools" (university buildings, purple).

Three bidirectional connection arrows between RCC and the institutes, stacked vertically and labeled by track:
  - Top arrow (teal, Track A): "Clinical annotation, labeling bootcamps → validated labels back"
  - Middle arrow (amber, Track B): "De-ID protocols, data standards → standardized pipelines back"
  - Bottom arrow (purple, Track C): "AI model development → validated models, publications, patents back"

Above all arrows: "Collaboration begins Month 1 — not Month 18."

A small secure sandbox icon on the Track C arrow labeled "Air-Gapped Research Sandbox — de-identified data only."

Clean, professional illustration. Navy, teal, amber, purple palette. Simple architectural icon style. White background.
```
> **Embed at:** Section 6 / Section 8.4

---

## Group 5 — Impact / Outcome Visuals

### I17 — Stage at Diagnosis: Before vs. After
**Prompt:**
```
A clean side-by-side bar chart comparison. Left chart labeled "Current — Stage at Diagnosis": two bars, Stage I/II (short, ~30-35%, teal), Stage III/IV (tall, ~65-70%, red/amber). Right chart labeled "Target (Year 3+) — With AI Early Detection": Stage I/II bar is now taller (~50%+, teal), Stage III/IV bar is shorter. Both charts share the same Y-axis scale (0-100%). Clean, minimal data visualization style. No gridlines. Bold bar labels. White background. A small arrow between the two charts shows the direction of change.
```
> **Embed at:** Section 10.1

---

### I18 — Implementation Roadmap Timeline
**Prompt:**
```
A horizontal swimlane roadmap illustration. Four horizontal swim lanes. No month numbers or fixed dates anywhere — progress is shown as phases unlocking, not a calendar.

Lane 0 (top, navy banner spanning full width): "Premier Engineering & Science Institutes — IITs · NITs · IISc · AIIMS" — a continuous band above all three tracks showing how institute engagement evolves across phases:
  - "Annotation & Labeling" above Phase 0 / Track A zone
  - "Data Standards & De-ID Research" above Track B zone
  - "Model Development & Publications" above Track C zone

Lane 1 (teal): "Track A — Immediate AI"
  Bar begins at the left. Milestone markers (no month numbers):
  - "Phase 0: Data Audit + Ethics Approval"
  - "PACS Connected · Imaging AI Pilot"
  - "Pathology AI Pilot"
  - "Board Demonstration · CSR Evidence"
  Bar ends with an upward arrow indicating it continues feeding the twin indefinitely.

Lane 2 (amber): "Track B — Infrastructure"
  Bar begins after a clear gate marker labeled "Begins when: Track A delivering results"
  Milestones:
  - "Integrator Contracted"
  - "EHR Pilot — First Department"
  - "Data Lake Live"
  - "Full EHR Rollout"
  - "Clinical Notes Pipeline"

Lane 3 (purple): "Track C — Premier Institute Research"
  Bar begins after a gate marker labeled "Begins when: Data lake live · clean data available"
  Milestones:
  - "Research Sandbox Open"
  - "First Joint Paper"
  - "PhD Fellowship Programme"

X-axis label: "Progress →" (not months). Gate markers between phases shown as vertical dashed lines with diamond-shaped gate icons labeled "Precondition met".

Convergence marker at the far right: "Patient Digital Twin — Full Depth" — all three track bars and the institute band converge into a glowing twin icon (human silhouette in teal).

Clean, professional project management style. White background. Each track clearly colour-coded: teal, amber, purple. Gate markers in gold. Premier Institute band in navy.
```
> **Embed at:** Section 11

---

### I19 — India Cancer AI Gap Map
**Prompt:**
```
A clean outline map of India with dots marking existing major AI-enabled cancer centers: Mumbai (Tata Memorial), Delhi (AIIMS), Bangalore (Kidwai). The Regional Cancer Centre location is highlighted with a larger, glowing teal marker and a label "RCC — Proposed AI Centre". Surrounding regions (Kerala, Tamil Nadu, Karnataka, Andhra Pradesh) shown as an underserved catchment area in a light amber wash. A legend shows: "Existing AI Cancer Centre" (small navy dot) and "RCC — Proposed" (teal star). Clean, minimal map style — no geographic clutter, just state outlines and markers. White background.
```
> **Embed at:** Section 10.2

---

## Summary Table

| ID | Title | Group | Section | Priority |
|----|-------|-------|---------|----------|
| I1-A | Patient Digital Twin — Clean Editorial | Hero | 4.5 | High |
| I1-B | Patient Digital Twin — Timeline Evolution | Hero | 4.5 | High |
| I1-C | Patient Digital Twin — Treatment Simulation | Hero | 4.5 / Exec Summary | High |
| I2 | Data Goldmine | Hero | 2.2 | High |
| I3 | AI as Force Multiplier | Hero | 2.1 | High |
| I4 | The Three Tracks | Hero | 1 / 11 | High |
| I5 | Data-Available-First Architecture (with Twin as north star) | Technical | 4.2 | High |
| I6 | Three-Zone Data Lake (with institute collaboration) | Technical | 4.3 | Medium |
| I7 | On-Premise Data Flow | Technical | 4.1 / 8.1 | Medium |
| I8 | Technical Stack Layers — Multimodal (no package names) | Technical | Appendix B | Low |
| I9 | Patient Digital Twin Viewer — Prime Visualization Layer | Clinical | 4.5 / 9.2 | High |
| I10 | Multimodal AI Engine — All Modalities Converging | Technical | 4.4 / Appendix B | High |
| I11 | Radiology AI — Imaging View within the Twin | Clinical | 3 / 9.2 | High |
| I12 | Pathology AI — Slide View within the Twin | Clinical | 3 | High |
| I13 | Clinician Feedback Loop (anchored to Twin) | Clinical | 9.3 | Medium |
| I14 | Foundation Org Chart (Premier Institutes) | Strategy | 5.2 | Medium |
| I15 | Funding Flow Diagram (Twin as output) | Strategy | 7 | Medium |
| I16 | Premier Institute Collaboration Model (all tracks, bidirectional) | Strategy | 6 / 8.4 | Medium |
| I17 | Stage at Diagnosis Before/After | Impact | 10.1 | High |
| I18 | Implementation Roadmap Timeline (with Institute band + Twin convergence) | Impact | 11 | High |
| I19 | India Cancer AI Gap Map | Impact | 10.2 | Low |
| I20 | Foundation Mission, Pillars & Programme Pipeline (pavilion metaphor) | Strategy | 1 (Executive Summary) | High |

| I21 | AI-Powered Smart Hospital — Operations Command Centre | Operations | 4 (Hospital Operations) | High |

**Generation order (by priority):** I21 → I5 → I10 → I18 → I11 → I12 → I2 → I3 → I4 → I17 → I6 → I7 → I13 → I14 → I15 → I16 → I8 → I19 → I20

---

### I21 — AI-Powered Smart Hospital — Operations Command Centre
> **Embed at:** Chapter 4 (AI in Hospital Operations) — opening image
> **Concept:** A modern hospital operations command centre powered by AI — showing the hospital as a smart, data-driven organism. Beds, OPD queues, pharmacy, operating theatres, and billing pipelines all monitored and optimised from a central AI layer. The contrast with a traditional, manually managed hospital should be implicit — this is a hospital that sees itself, anticipates demand, and acts before problems arise.

**Prompt:**
```
A professional editorial illustration of an AI-powered smart hospital operations command centre.

The image is divided into two layers:

Upper layer — a stylised hospital floor plan or cross-section from above, rendered as a clean architectural schematic in navy and teal. Visible zones are labelled in small sans-serif type:
  - OPD / Outpatient (with a queue indicator bar showing "AI-optimised")
  - Radiology / Imaging Suite
  - Inpatient Ward (with bed-occupancy grid — cells colour-coded green/amber/red)
  - Operating Theatre (with a schedule bar showing utilisation %)
  - Pharmacy / Compounding
  - Billing / Coding

Lower layer — a horizontal AI analytics dashboard panel, dark navy, with teal data visualisations:
  - A real-time bed occupancy heatmap grid
  - A predicted discharge timeline (horizontal Gantt-style bar chart, 24-hour window)
  - A pharmacy inventory forecast (line chart, drug demand vs. supply)
  - A revenue cycle status strip (claims in flight, approvals, denials)
  - A staffing optimisation panel (shift coverage by department)

Thin glowing teal lines connect each hospital zone in the upper layer to its corresponding analytics panel below — showing the AI reading the hospital in real time.

At the top centre, a small amber label node reads: "AI Operations Layer — Live"

Style: deep navy background, teal for data flows and active states, amber for alerts/flags, white for labels. Clean, modern, no clutter. Professional hospital leadership presentation quality. No photorealistic people. No cartoon style.
```

### I20 — Foundation Mission, Pillars & Programme Pipeline
> **Embed at:** Section 1 (Executive Summary) — Figure 1.1
> **Concept:** The RCC Centre for AI in Oncology as an enduring institution — a classical pavilion held up by three pillars (Research, Translation to Care, Public Good), with the Patient Digital Twin as the first flagship programme glowing in the foreground, and a pipeline of future programmes receding toward the horizon. The metaphor makes the "three pillars" language literal and signals permanence rather than a tech product.

**Prompt:**
```
A clean editorial illustration in the style of a modern architectural rendering, professional medical/tech aesthetic.

Central composition: a minimalist classical pavilion with three tall, slender pillars holding up a wide horizontal beam (pediment). The structure is rendered in clean teal and white lines against a deep navy background — architectural blueprint style, not photorealistic stone.

On the pediment (top beam): engraved-style text reading "AI FOR CANCER CARE — Detection · Diagnosis · Prediction".

Each of the three pillars is subtly labeled at its base in small clean sans-serif capitals:
  - Left pillar: "RESEARCH"
  - Center pillar: "TRANSLATION TO CARE"
  - Right pillar: "PUBLIC GOOD"

The pavilion stands on a solid foundation stone at the bottom, labeled "RCC CENTRE FOR AI IN ONCOLOGY · A NON-PROFIT RESEARCH FOUNDATION".

In the foreground, just in front of the pavilion, is a bright glowing amber node labeled "FLAGSHIP — PATIENT DIGITAL TWIN". A thin pathway extends from this node into the mid-distance, where three or four smaller, softly glowing nodes recede toward the horizon in increasingly muted teal tones, suggesting a pipeline of future programmes. These distant nodes are labeled in very small text: "Population Screening AI", "Rare-Cancer Research", "Trial Simulation", "Federated Research".

The overall mood: a timeless, enduring institution — not a tech product. The pavilion feels permanent; the pathway suggests a long journey.

Color palette: deep navy (#0A1628) background; clinical white (#F8F9FA) and teal (#00B4D8) for the pavilion structure and pillars; warm amber (#F4A261) only on the flagship node. No other accent colors.

Style: clean editorial illustration, minimalist, architectural. Suitable for a hospital leadership PDF.
```

**Negative prompts:** no cartoon style, no photorealism, no human figures, no Greek/Roman ornamentation (keep pillars modern and abstract), no clutter, no additional text beyond the specified labels.

**Companion family:** Pairs visually with I4 (Three Tracks as railway) — same long-horizon journey metaphor.
