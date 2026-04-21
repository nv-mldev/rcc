"""
Convert plan_v2.md to a clean LaTeX document (report class — one chapter per section).
No pandoc. Handles: headings, tables, lists, blockquotes,
bold/italic, code, images, horizontal rules.
"""

import re
from pathlib import Path

BASE   = Path("/home/nithin/projects/rcc")
IMAGES = BASE / "images"
INPUT  = BASE / "plan_v2.md"
OUTPUT = BASE / "plan_v2_final.tex"

# ── Image placement map ───────────────────────────────────────────────────────
# key = substring to match in a heading line (case-insensitive)
# value = (image_file, caption)
# Images are inserted immediately after the matching heading.
# Heading numbering in the .md:
#   ## N.  → \chapter   (level 2)
#   ### N.N → \section  (level 3)
#   #### N.N.N → \subsection (level 4)

IMAGE_AFTER_HEADING = {

    # ── Chapter 1 — Executive Summary ──────────────────────────────────────
    "1. Executive Summary": (
        "I20.png",
        "Foundation Mission --- Three Pillars and the Programme Pipeline"
    ),

    # ── Chapter 2 — AI in RCC ───────────────────────────────────────────────
    "2. AI in RCC": (
        "I3.png",
        "AI as Force Multiplier --- The Clinician and AI Working Together"
    ),
    "Unique Advantage": (
        "I2.png",
        "RCC's Existing Digital Systems --- The Data Goldmine"
    ),

    # ── Chapter 3 — The Patient Digital Twin ───────────────────────────────
    "3.1 The Big Idea": (
        "I9.png",
        "Patient Digital Twin --- One Screen, One Patient, Everything Known and Predicted"
    ),
    "3.3 What the Twin Does": (
        "I10.png",
        "Multimodal AI Engine --- Every Data Stream Feeding the Patient Digital Twin"
    ),
    "3.4 Why This Changes": (
        "I1-B.png",
        "The Patient Digital Twin Matures --- From Diagnosis Through Treatment to Follow-Up"
    ),

    # ── Chapter 4 — AI in Hospital Operations ──────────────────────────────
    "4. AI in Hospital Operations": (
        "I21.png",
        "The AI-Powered Smart Hospital --- Operations, Flow, and Administration Intelligence"
    ),

    # ── Chapter 5 — Technical Requirements ────────────────────────────────
    "5. Technical Requirements": (
        "I7.png",
        "On-Premise Data Flow --- Patient Data Never Leaves RCC"
    ),
    "5.3 AI Models by Modality": (
        "I11.png",
        "Radiology AI --- Lesion Detection and Longitudinal Change Tracking"
    ),
    "5.4 Multimodal Fusion": (
        "I12.png",
        "Pathology AI --- Histopathology Grading Within the Patient Digital Twin"
    ),
    "5.5 The Patient Digital Twin": (
        "I1-C.png",
        "Patient Digital Twin in Action --- Simulate Before You Treat"
    ),
    # 5.6 contains a mermaid block — the mermaid handler renders I5.png inline

    # ── Chapter 6 — Execution ──────────────────────────────────────────────
    "6. Execution": (
        "I4.png",
        "The Three Parallel Tracks --- Clinical Value, Infrastructure, and Research Advancing Together"
    ),

    # ── Chapter 7 — Organisation and Governance ───────────────────────────
    "7. Organisation": (
        "I14.png",
        "RCC AI Foundation --- Governing Board and Operational Structure"
    ),
    "7.2 Academic Collaboration": (
        "I16.png",
        "Premier Engineering and Science Institutes --- Collaboration Across All Three Tracks"
    ),
    "7.3 Clinical Integration": (
        "I13.png",
        "Clinician Feedback Loop --- Advisory AI Anchored to Clinical Sovereignty"
    ),

    # ── Chapter 8 — Funding ────────────────────────────────────────────────
    "8. Funding Strategy": (
        "I15.png",
        "Funding Flow --- From Government and CSR Sources to Foundation Impact"
    ),

    # ── Chapter 9 — Impact ────────────────────────────────────────────────
    "9. Impact": (
        "I17.png",
        "Stage at Diagnosis: Before and After AI Early Detection"
    ),
    "9.2 Impact on India": (
        "I19.png",
        "India Cancer AI Gap Map --- RCC's Position in the National Landscape"
    ),

    # ── Appendix B — Technical Architecture ───────────────────────────────
    "Appendix B": (
        "I8.png",
        "Technical Stack --- Multimodal Data Layers Feeding the Patient Digital Twin"
    ),
    # Appendix A: Three-Zone Data Lake
    "Appendix A": (
        "I6.png",
        "Three-Zone Data Lake --- Raw, Trusted, and Curated Research Tiers"
    ),
}

# ── LaTeX escape ──────────────────────────────────────────────────────────────
_SUBSTITUTIONS = [
    ("₹",    r"Rs."),
    ("→",    r" --> "),
    ("←",    r" <-- "),
    ("↔",    r" <--> "),
    ("≥",    r">="),
    ("≤",    r"<="),
    ("✅",   r"[OK]"),
    ("☐",    r"[ ]"),
    ("⚠️",   r"[!]"),
    ("⚠",    r"[!]"),
    ("🧬",   r"[PDT]"),
    ("·",    r" . "),
    ("—",    r"---"),
    ("–",    r"--"),
    ("–", "--"),
    ("—", "---"),
    ("‘", "`"),
    ("’", "'"),
    ("“", "``"),
    ("”", "''"),
    (""",    "``"),
    (""",    "''"),
    ("…",    r"..."),
    ("₂",    r"$_2$"),
    ("²",    r"$^2$"),
    ("SpO₂", r"SpO$_2$"),
]

_LATEX_SPECIAL = [
    ("\\",  "\x00BS\x00"),
    ("&",   r"\&"),
    ("%",   r"\%"),
    ("$",   r"\$"),
    ("#",   r"\#"),
    ("_",   r"\_"),
    ("{",   r"\{"),
    ("}",   r"\}"),
    ("~",   r"\textasciitilde{}"),
    ("^",   r"\textasciicircum{}"),
]


def escape(text: str) -> str:
    for ch, rep in _SUBSTITUTIONS:
        text = text.replace(ch, rep)
    text = text.replace("\\", "\x00BS\x00")
    for ch, rep in _LATEX_SPECIAL[1:]:
        text = text.replace(ch, rep)
    text = text.replace("\x00BS\x00", r"\textbackslash{}")
    return text


def process_inline(text: str) -> str:
    """Inline markdown → LaTeX: bold, italic, code, links. Plain text escaped."""
    pattern = re.compile(
        r'(\*\*\*.+?\*\*\*'
        r'|\*\*.+?\*\*'
        r'|\*.+?\*'
        r'|`[^`]+`'
        r'|\[[^\]]+\]\([^)]+\)'
        r')'
    )
    parts = pattern.split(text)
    tokens = []
    for part in parts:
        if re.match(r'\*\*\*(.+?)\*\*\*', part):
            tokens.append(r'\textbf{\textit{' + escape(part[3:-3]) + r'}}')
        elif re.match(r'\*\*(.+?)\*\*', part):
            tokens.append(r'\textbf{' + escape(part[2:-2]) + r'}')
        elif re.match(r'\*(.+?)\*', part):
            tokens.append(r'\textit{' + escape(part[1:-1]) + r'}')
        elif re.match(r'`([^`]+)`', part):
            tokens.append(r'\texttt{\small ' + escape(part[1:-1]) + r'}')
        elif re.match(r'\[([^\]]+)\]\([^)]+\)', part):
            m = re.match(r'\[([^\]]+)\]', part)
            tokens.append(escape(m.group(1)) if m else escape(part))
        else:
            tokens.append(escape(part))
    return ''.join(tokens)


def image_block(img_file: str, caption: str, width: str = "0.92") -> str:
    path = IMAGES / img_file
    if not path.exists():
        return f"% [Image not found: {img_file}]\n"
    safe_caption = escape(caption)
    return (
        f"\\begin{{figure}}[H]\n"
        f"  \\centering\n"
        f"  \\includegraphics[width={width}\\linewidth]{{{path}}}\n"
        f"  \\captionof{{figure}}{{{safe_caption}}}\n"
        f"\\end{{figure}}\n\n"
    )


def parse_table(rows: list[str]) -> str:
    if len(rows) < 2:
        return ""
    headers = [c.strip() for c in rows[0].strip().strip('|').split('|')]
    data_rows = rows[2:]
    n = len(headers)
    col_spec = " ".join([
        r">{\raggedright\arraybackslash}p{" + f"{0.95/n:.3f}" + r"\linewidth}"
        for _ in headers
    ])
    lines = []
    lines.append(r"\begin{longtable}{" + col_spec + "}")
    head_cells = " & ".join(
        r"\textbf{\textcolor{white}{" + process_inline(h) + r"}}"
        for h in headers
    )
    lines.append(r"\rowcolor{navydark} " + head_cells + r" \\ \hline")
    lines.append(r"\endfirsthead")
    lines.append(r"\rowcolor{navydark} " + head_cells + r" \\ \hline")
    lines.append(r"\endhead")
    for idx, row in enumerate(data_rows):
        if not row.strip() or set(row.strip()) <= set('|-: '):
            continue
        cells = [c.strip() for c in row.strip().strip('|').split('|')]
        while len(cells) < n:
            cells.append("")
        cells = cells[:n]
        color = "tablealt" if idx % 2 == 0 else "white"
        lines.append(f"\\rowcolor{{{color}}}")
        lines.append(" & ".join(process_inline(c) for c in cells) + r" \\")
    lines.append(r"\end{longtable}")
    lines.append("")
    return "\n".join(lines) + "\n"


def parse_list(items: list[tuple[int, str]], ordered: bool) -> str:
    env = "enumerate" if ordered else "itemize"
    lines = [f"\\begin{{{env}}}"]
    for _, text in items:
        lines.append(f"  \\item {process_inline(text)}")
    lines.append(f"\\end{{{env}}}")
    return "\n".join(lines) + "\n\n"


def convert(md_text: str) -> str:
    """Main converter: markdown → LaTeX body."""

    # Strip HTML divs (doc-meta-table)
    md_text = re.sub(r'<div[^>]*>.*?</div>', '', md_text, flags=re.DOTALL)

    # Start from ## 1. Executive Summary — cover/TOC/assumptions handled separately
    match = re.search(r'^## 1\.', md_text, re.MULTILINE)
    if match:
        md_text = md_text[match.start():]

    lines = md_text.split('\n')
    out = []
    i = 0

    while i < len(lines):
        line = lines[i]
        raw = line.rstrip()

        # ── Blank line ──
        if not raw.strip():
            out.append("")
            i += 1
            continue

        # ── Horizontal rule ──
        if re.match(r'^---+$', raw.strip()):
            out.append(
                r"\vspace{4pt}\noindent"
                r"\textcolor{rulecolor}{\rule{\linewidth}{0.4pt}}"
                r"\vspace{4pt}"
            )
            i += 1
            continue

        # ── Markdown image (skip — IMAGE_AFTER_HEADING handles placement) ──
        if re.match(r'^\s*!\[.*?\]\(.*?\)\s*$', raw):
            i += 1
            continue

        # ── Italic caption line (lines starting with *Figure …*) ──
        # Keep these as a small italic paragraph
        if re.match(r'^\*Figure\s', raw):
            out.append(r"{\small\itshape " + process_inline(raw.strip('*')) + r"}" + "\n")
            i += 1
            continue

        # ── Mermaid block → image ──
        if raw.strip().startswith("```mermaid"):
            while i < len(lines) and lines[i].strip() != "```":
                i += 1
            i += 1
            out.append(image_block(
                "I5.png",
                "Data-Available-First Architecture --- Three Tracks Converging to the Patient Digital Twin"
            ))
            continue

        # ── Code block (non-mermaid) ──
        if raw.strip().startswith("```"):
            i += 1
            code_lines = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                code_lines.append(lines[i].rstrip())
                i += 1
            i += 1
            code = escape("\n".join(code_lines))
            out.append(
                r"\begin{tcolorbox}[colback=gray!8, colframe=gray!30, arc=3pt,"
                r" left=8pt, right=8pt, top=6pt, bottom=6pt, breakable]"
            )
            out.append(r"\small\ttfamily")
            out.append(code)
            out.append(r"\end{tcolorbox}" + "\n")
            continue

        # ── Headings ──
        heading_match = re.match(r'^(#{1,5})\s+(.+)$', raw)
        if heading_match:
            level = len(heading_match.group(1))
            title = heading_match.group(2).strip()
            # Remove emoji and non-ASCII
            title = re.sub(r'[^\x00-\x7F]+', '', title).strip()
            title = re.sub(r'[!]\s*', '', title).strip()
            # Strip leading numbering — LaTeX auto-numbers chapters/sections
            title_clean = re.sub(r'^\d+(\.\d+)*\.?\s+', '', title).strip()
            label = re.sub(r'[^a-zA-Z0-9]', '-', title_clean.lower())[:50]
            tex_title = process_inline(title_clean)

            SKIP_HEADINGS = {
                "a strategic vision for the regional cancer centre",
                "table of contents",
                "version 2",
            }
            if level == 1 or title_clean.lower() in SKIP_HEADINGS:
                i += 1
                continue

            # Heading level → LaTeX command
            # ## (2) = \chapter
            # ### (3) = \section
            # #### (4) = \subsection
            # ##### (5) = \subsubsection
            cmds = {
                2: "chapter",
                3: "section",
                4: "subsection",
                5: "subsubsection",
            }
            cmd = cmds.get(level, "subsubsection")

            if level == 2:
                out.append(r"\cleardoublepage")
            out.append(f"\\{cmd}{{{tex_title}}}\\label{{{label}}}")

            # Inject image after matching heading
            for key, (img, caption) in IMAGE_AFTER_HEADING.items():
                if key.lower() in title.lower():
                    out.append(image_block(img, caption))
                    break

            i += 1
            continue

        # ── Blockquote ──
        if raw.startswith('>'):
            bq_lines = []
            while i < len(lines) and lines[i].startswith('>'):
                bq_lines.append(lines[i].lstrip('> ').rstrip())
                i += 1
            content = " ".join(bq_lines)
            out.append(
                r"\begin{tcolorbox}[colback=amberlight, colframe=amber,"
                r" leftrule=4pt, toprule=0pt, bottomrule=0pt, rightrule=0pt,"
                r" arc=0pt, left=10pt, right=10pt, top=7pt, bottom=7pt, breakable]"
            )
            out.append(r"\small\itshape " + process_inline(content))
            out.append(r"\end{tcolorbox}" + "\n")
            continue

        # ── Table ──
        if raw.startswith('|'):
            table_rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                table_rows.append(lines[i])
                i += 1
            out.append(parse_table(table_rows))
            continue

        # ── Unordered list ──
        if re.match(r'^(\s*)[*\-+]\s+', raw):
            items = []
            while i < len(lines) and re.match(r'^(\s*)[*\-+]\s+', lines[i]):
                m = re.match(r'^(\s*)[*\-+]\s+(.+)$', lines[i])
                if m:
                    items.append((len(m.group(1)), m.group(2).rstrip()))
                i += 1
            out.append(parse_list(items, ordered=False))
            continue

        # ── Ordered list ──
        if re.match(r'^\s*\d+\.\s+', raw):
            items = []
            while i < len(lines) and re.match(r'^\s*\d+\.\s+', lines[i]):
                m = re.match(r'^\s*\d+\.\s+(.+)$', lines[i])
                if m:
                    items.append((0, m.group(1).rstrip()))
                i += 1
            out.append(parse_list(items, ordered=True))
            continue

        # ── Plain paragraph ──
        out.append(process_inline(raw) + "\n")
        i += 1

    return "\n".join(out)


def cover_page(images_dir: Path) -> str:
    img = str(images_dir / "I1-A.png")
    return (
        r"\begin{titlepage}" + "\n"
        r"\pagecolor{navydark}" + "\n"
        r"\color{white}" + "\n"
        r"\vspace*{8mm}" + "\n"
        r"\begin{center}" + "\n"
        r"\includegraphics[width=0.78\linewidth]{" + img + "}\n"
        r"\end{center}" + "\n"
        r"\vspace{8mm}" + "\n"
        r"{\color{teal}\rule{\linewidth}{1.5pt}}" + "\n"
        r"\vspace{6mm}" + "\n"
        r"{\LARGE\bfseries\color{white} Artificial Intelligence in Oncology}" + "\n\n"
        r"{\large\color{teal} A Strategic Vision for the Regional Cancer Centre}" + "\n\n"
        r"\vspace{4mm}" + "\n"
        r"{\color{teal}\rule{\linewidth}{0.5pt}}" + "\n"
        r"\vspace{8mm}" + "\n"
        r"{\small\color{white}" + "\n"
        r"\textcolor{teal}{\textbf{Prepared For:}} The Director, RCC, Trivandrum." + "\n\n"
        r"\textcolor{teal}{\textbf{Prepared By:}} RCC AI Strategy Working Group" + "\n\n"
        r"\textcolor{teal}{\textbf{Date:}} April 2026" + "\n\n"
        r"\textcolor{amber}{\textbf{Classification:}}"
        r" CONFIDENTIAL --- For Internal Strategic Review Only" + "\n"
        r"}" + "\n"
        r"\vfill" + "\n"
        r"{\color{teal}\rule{\linewidth}{0.5pt}}" + "\n"
        r"{\small\color{rulecolor}\textit{"
        r"Regional Cancer Centre --- April 2026 --- All Rights Reserved}}" + "\n"
        r"\end{titlepage}" + "\n"
        r"\nopagecolor" + "\n"
    )


def preamble() -> str:
    return r"""
\documentclass[11pt, a4paper, oneside]{report}

\usepackage[a4paper, top=27mm, bottom=27mm, left=25mm, right=22mm,
            includeheadfoot]{geometry}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern}
\usepackage{helvet}
\renewcommand{\familydefault}{\sfdefault}
\usepackage{xcolor}
\usepackage{graphicx}
\usepackage{float}
\usepackage{caption}
\usepackage{longtable}
\usepackage{array}
\usepackage{colortbl}
\usepackage{multirow}
\usepackage{microtype}
\usepackage{parskip}
\usepackage{setspace}
\usepackage{enumitem}
\usepackage{fancyhdr}
\usepackage{titlesec}
\usepackage{tcolorbox}
\usepackage{hyperref}
\tcbuselibrary{breakable, skins}

% ── Colour palette ────────────────────────────────────────────────────────────
\definecolor{navydark}{HTML}{0A1628}
\definecolor{navymid}{HTML}{1E3A5F}
\definecolor{teal}{HTML}{00B4D8}
\definecolor{amber}{HTML}{F4A261}
\definecolor{amberlight}{HTML}{FFF8F0}
\definecolor{rulecolor}{HTML}{CBD5E1}
\definecolor{tablealt}{HTML}{F0FAFE}
\definecolor{bodytext}{HTML}{1C2B3A}

\hypersetup{
  colorlinks=true, linkcolor=navymid, urlcolor=teal,
  pdftitle={AI in Oncology --- RCC Strategic Vision},
  pdfauthor={RCC AI Strategy Working Group}
}

% ── Chapter and section styling ───────────────────────────────────────────────
\titleformat{\chapter}[display]
  {\fontsize{22}{28}\bfseries\color{navydark}}
  {\color{teal}\fontsize{13}{16}\bfseries\MakeUppercase{\chaptertitlename}\ \thechapter}
  {8pt}{}
  [\vspace{4pt}{\color{teal}\titlerule[2.5pt]}\vspace{6pt}]
\titlespacing*{\chapter}{0pt}{0pt}{18pt}

\titleformat{\section}
  {\fontsize{14}{19}\bfseries\color{navymid}}{\thesection}{0.7em}{}
  [\vspace{2pt}{\color{rulecolor}\titlerule[0.8pt]}\vspace{4pt}]
\titleformat{\subsection}
  {\fontsize{12}{16}\bfseries\color{navymid}}{\thesubsection}{0.7em}{}
\titleformat{\subsubsection}
  {\fontsize{11}{15}\bfseries\color{teal}}{\thesubsubsection}{0.7em}{}
\titlespacing*{\section}{0pt}{18pt}{6pt}
\titlespacing*{\subsection}{0pt}{14pt}{5pt}
\titlespacing*{\subsubsection}{0pt}{11pt}{4pt}

% ── Headers and footers ───────────────────────────────────────────────────────
\pagestyle{fancy}
\fancyhf{}
\fancyhead[L]{\small\color{navymid}\textbf{Regional Cancer Centre}%
  \ \textperiodcentered{}\ \textit{AI Strategy Vision}}
\fancyhead[R]{\small\color{navymid}April 2026}
\fancyfoot[L]{\small\color{rulecolor}\textit{Confidential --- Internal Strategic Review Only}}
\fancyfoot[R]{\small\color{navymid}\thepage}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0.3pt}
\fancypagestyle{plain}{%
  \fancyhf{}%
  \fancyfoot[R]{\small\color{navymid}\thepage}%
}

% ── Tables ────────────────────────────────────────────────────────────────────
\renewcommand{\arraystretch}{1.4}
\setlength{\tabcolsep}{8pt}

% ── Lists ─────────────────────────────────────────────────────────────────────
\setlist[itemize,1]{label={\color{teal}\textbullet},
  leftmargin=1.5em, itemsep=3pt, topsep=4pt}
\setlist[itemize,2]{label={\color{amber}\textendash},
  leftmargin=1.5em, itemsep=2pt}
\setlist[enumerate,1]{leftmargin=1.5em, itemsep=3pt, topsep=4pt}

% ── Captions ─────────────────────────────────────────────────────────────────
\captionsetup{font={small,it,color=navymid}, labelfont={bf,color=navymid},
  labelsep=period, skip=5pt}
\graphicspath{{./images/}}
\setstretch{1.18}
\color{bodytext}
"""


def main() -> None:
    md_text = INPUT.read_text()

    # Remove doc-meta-table div (cover page handles it)
    md_text = re.sub(r'<div class="doc-meta-table">.*?</div>', '',
                     md_text, flags=re.DOTALL)

    body = convert(md_text)

    latex = (
        preamble()
        + "\n\\begin{document}\n"
        + cover_page(IMAGES)
        + "\n\\setcounter{tocdepth}{2}\n"
        + "\\tableofcontents\n"
        + "\\cleardoublepage\n\n"
        + body
        + "\n\\end{document}\n"
    )

    OUTPUT.write_text(latex)
    print(f"LaTeX written to {OUTPUT}")


if __name__ == "__main__":
    main()
