"""Build Elsevier Editorial Manager submission-ready Word (.docx) files from
PAPER.md, COVER_LETTER.md, SUPPLEMENTARY.md, and figures/fig1..fig7.png.

Outputs inside submission/:
  - Manuscript_CBAC.docx            (Title page, Abstract, Keywords, Main text, Tables 1-9,
                                     Figures 1-7 + captions, Declarations, References)
  - Highlights_CBAC.docx            (Standalone Elsevier Highlights, 5 bullets <= 85 chars)
  - Cover_Letter_CBAC.docx          (Standalone Cover Letter with 5 verified reviewers)
  - Supplementary_Material_CBAC.docx (Tables S1-S10 + S11 accompanying files)
"""
import os, re
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "submission")
os.makedirs(OUT, exist_ok=True)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_table_academic_borders(table):
    """Three-line academic table borders (top, header-bottom, table-bottom)."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '  <w:top w:val="single" w:sz="10" w:space="0" w:color="222222"/>'
        '  <w:bottom w:val="single" w:sz="10" w:space="0" w:color="222222"/>'
        '  <w:left w:val="none"/>'
        '  <w:right w:val="none"/>'
        '  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E0E0E0"/>'
        '  <w:insideV w:val="none"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)


def set_row_bottom_border(row, sz="8", color="222222"):
    for cell in row.cells:
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            f'  <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
            '</w:tcBorders>'
        )
        tcPr.append(tcBorders)


def clean_latex_inline(text: str) -> str:
    """Convert lightweight inline LaTeX math tokens to clean Unicode academic typography.
    Protects literal non-markdown asterisks (escaped \\*, code spans, math w*/m*, A*STAR,
    Tonsil*, 7,679*) with placeholder \\x01 so markdown bold/italic parsing never misfires.
    """
    # 1. Protect escaped markdown asterisks (\*)
    text = text.replace(r"\*", "\x01")

    # 2. Protect any asterisks and underscores inside inline code spans (`...`)
    text = re.sub(
        r"`([^`]+)`",
        lambda m: "`" + m.group(1).replace("*", "\x01").replace("_", "\x02") + "`",
        text,
    )

    def conv_math(m):
        s = m.group(1)
        # First unwrap LaTeX formatting commands with braces
        s = re.sub(r"\\(?:text|mathrm|mathcal|mathbf)\{([^}]*)\}", r"\1", s)
        reps = [
            (r"\tfrac{1}{2}", "1/2"),
            (r"\frac{\Delta G}{\Delta G - \Delta B}", "ΔG / (ΔG − ΔB)"),
            (r"\Delta B", "ΔB"),
            (r"\Delta G", "ΔG"),
            (r"\parallel", "‖"),
            (r"\tau_b", "τ_b"),
            (r"\times", "×"),
            (r"\pm", "±"),
            (r"\ge", "≥"),
            (r"\le", "≤"),
            (r"\to", "→"),
            (r"\in", "∈"),
            (r"\min", "min"),
            (r"\max", "max"),
            (r"\arg", "arg"),
            (r"\%", "%"),
            (r"\qquad", "   "),
            (r"\,", " "),
            (r"\!", ""),
            (r"\left(", "("),
            (r"\right)", ")"),
            (r"\bar{R}", "R̄"),
            (r"{,}", ","),
            (r"\{", "{"),
            (r"\}", "}"),
            (r" - ", " − "),
        ]
        for a, b in reps:
            s = s.replace(a, b)
        # Clean superscripts/subscripts (supports both w^* and w^{\ast})
        s = re.sub(r"([wm])\^(?:\{?\\ast\}?|\*)", lambda m: m.group(1) + "\x01", s)
        s = s.replace(r"\ast", "\x01")
        s = re.sub(r"F_1", "F1", s)
        s = re.sub(r"10\^\{-3\}", "10⁻³", s)
        s = re.sub(r"_\{([^}]+)\}", r"_\1", s)
        s = re.sub(r"\^\{([^}]+)\}", r"^\1", s)
        s = s.replace("{", "").replace("}", "")
        s = s.replace("*", "\x01").replace("_", "\x02")
        return s

    # 3. Convert display and inline LaTeX math
    text = re.sub(r"\$\$(.*?)\$\$", conv_math, text)
    text = re.sub(r"\$([^$]+)\$", conv_math, text)

    # 4. Protect known literal non-markdown asterisks/underscores outside math/code
    for lit in ("A*STAR", "Tonsil*", "7,679*", "figures_*"):
        text = text.replace(lit, lit.replace("*", "\x01").replace("_", "\x02"))
    # Protect intra-word underscores (e.g. snake_case identifiers or URLs outside backticks)
    text = re.sub(r"(?<=[A-Za-z0-9])_(?=[A-Za-z0-9])", "\x02", text)
    # Protect standalone math symbols w* or m* outside $...$ (never matches *w* or prose*)
    text = re.sub(r"(?<![A-Za-z0-9*])([wm])\*(?![A-Za-z0-9*])", lambda m: m.group(1) + "\x01", text)
    return text


def _emit_styled_text(p, content: str, bold: bool, italic: bool, font_name: str, base_size, base_color):
    """Emit runs with clean superscript/subscript formatting for mathematical notation."""
    content = content.replace("\x01", "*").replace("\x02", "_")
    if font_name == "Consolas":
        run = p.add_run(content)
        run.bold = bold
        run.italic = italic
        run.font.name = font_name
        run.font.size = Pt(base_size - 1)
        if base_color:
            run.font.color.rgb = base_color
        return

    token_re = re.compile(
        r"(w\*_pair|w\*_win|w\*_a,b|w\*|m\*|"
        r"w_pre|w_win|w_pair|N_genes|n_batches|p_d|m_d|R_i|t_jg|τ_b|"
        r"C_win|SS_method|SS_seed|SS_tier|SS_total|S_a|S_b|S_m|B_a|B_b|G_a|G_b|"
        r"argmax_m|max_m|min_c)"
    )
    for tok in token_re.split(content):
        if not tok:
            continue
        if tok in ("w*_pair", "w*_win", "w*_a,b"):
            sub_ch = tok.split("_", 1)[1]
            r1 = p.add_run("w")
            r1.bold = bold; r1.italic = True; r1.font.name = font_name; r1.font.size = Pt(base_size)
            r2 = p.add_run("*")
            r2.bold = bold; r2.font.superscript = True; r2.font.name = font_name; r2.font.size = Pt(base_size)
            r3 = p.add_run(sub_ch)
            r3.bold = bold; r3.font.subscript = True; r3.font.name = font_name; r3.font.size = Pt(base_size)
            if base_color:
                r1.font.color.rgb = base_color; r2.font.color.rgb = base_color; r3.font.color.rgb = base_color
        elif tok in ("w*", "m*"):
            r1 = p.add_run(tok[0])
            r1.bold = bold; r1.italic = True; r1.font.name = font_name; r1.font.size = Pt(base_size)
            r2 = p.add_run("*")
            r2.bold = bold; r2.font.superscript = True; r2.font.name = font_name; r2.font.size = Pt(base_size)
            if base_color:
                r1.font.color.rgb = base_color; r2.font.color.rgb = base_color
        elif "_" in tok and token_re.fullmatch(tok):
            base_ch, sub_ch = tok.split("_", 1)
            r1 = p.add_run(base_ch)
            r1.bold = bold; r1.italic = (base_ch not in ("SS", "max", "min", "argmax")); r1.font.name = font_name; r1.font.size = Pt(base_size)
            r2 = p.add_run(sub_ch)
            r2.bold = bold; r2.font.subscript = True; r2.font.name = font_name; r2.font.size = Pt(base_size)
            if base_color:
                r1.font.color.rgb = base_color; r2.font.color.rgb = base_color
        else:
            run = p.add_run(tok)
            run.bold = bold
            run.italic = italic
            run.font.name = font_name
            run.font.size = Pt(base_size)
            if base_color:
                run.font.color.rgb = base_color


def add_formatted_runs(p, text: str, base_size=11, base_color=None, default_bold=False, default_italic=False):
    """Parse **bold** (including nested *italic*/_italic_/`code`), *italic*, _italic_, and `code` cleanly."""
    text = clean_latex_inline(text)
    outer_re = re.compile(r"(\*\*(?:(?!\*\*).)+\*\*|\*[^*]+\*|_[^_]+_|`[^`]+`)")
    inner_re = re.compile(r"(\*[^*]+\*|_[^_]+_|`[^`]+`)")
    for part in outer_re.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            inner_txt = part[2:-2]
            for sub in inner_re.split(inner_txt):
                if not sub:
                    continue
                if (sub.startswith("*") and sub.endswith("*")) or (sub.startswith("_") and sub.endswith("_")):
                    _emit_styled_text(p, sub[1:-1].replace("`", ""), True, True, "Times New Roman", base_size, base_color)
                elif sub.startswith("`") and sub.endswith("`"):
                    _emit_styled_text(p, sub[1:-1], True, default_italic, "Consolas", base_size, base_color)
                else:
                    _emit_styled_text(p, sub, True, default_italic, "Times New Roman", base_size, base_color)
        elif (part.startswith("*") and part.endswith("*")) or (part.startswith("_") and part.endswith("_")):
            _emit_styled_text(p, part[1:-1].replace("`", ""), default_bold, True, "Times New Roman", base_size, base_color)
        elif part.startswith("`") and part.endswith("`"):
            _emit_styled_text(p, part[1:-1], default_bold, default_italic, "Consolas", base_size, base_color)
        else:
            _emit_styled_text(p, part, default_bold, default_italic, "Times New Roman", base_size, base_color)


def init_doc():
    doc = Document()
    for sec in doc.sections:
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.0)
        sec.right_margin = Inches(1.0)
    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(11)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(6)
    # Add page numbers to footer
    footer = doc.sections[0].footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fldSimple = OxmlElement("w:fldSimple")
    fldSimple.set(qn("w:instr"), "PAGE")
    fp._p.append(fldSimple)
    return doc


def add_md_table(doc, lines):
    rows = []
    for ln in lines:
        s = ln.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(re.match(r"^:?-{2,}:?$", c) for c in cells):
            continue
        rows.append(cells)
    if not rows:
        return
    ncols = len(rows[0])
    tbl = doc.add_table(rows=len(rows), cols=ncols)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_academic_borders(tbl)
    font_sz = 7.8 if ncols >= 8 else 9.0
    # Custom proportional widths for wide 10-column Table 1 so no header/word breaks mid-word
    col_widths_10 = [0.84, 0.44, 0.54, 0.98, 0.50, 0.56, 0.70, 0.46, 0.44, 1.04]
    if ncols == 10:
        tbl.autofit = False
    for r_idx, r_data in enumerate(rows):
        row = tbl.rows[r_idx]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        if r_idx == 0:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
            set_row_bottom_border(row, sz="8", color="222222")
        for c_idx, val in enumerate(r_data[:ncols]):
            cell = row.cells[c_idx]
            if ncols == 10:
                cell.width = Inches(col_widths_10[c_idx])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if r_idx == 0:
                set_cell_shading(cell, "F2F5F9")
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.12
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            add_formatted_runs(p, val, base_size=font_sz, default_bold=(r_idx == 0))
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_equation_paragraph(doc, eq_text: str):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(eq_text)
    r.italic = True
    r.font.name = "Cambria Math"
    r.font.size = Pt(11)


def render_markdown_to_doc(doc, md_text: str, is_manuscript=False):
    lines = md_text.splitlines()
    i = 0
    in_references = False
    in_highlights = False
    in_fig_captions = False
    fig_files = {
        "Fig. 1": os.path.join(ROOT, "figures", "fig1_framework.png"),
        "Fig. 2": os.path.join(ROOT, "figures", "fig2_metric_profile.png"),
        "Fig. 3": os.path.join(ROOT, "figures", "fig3_overall.png"),
        "Fig. 4": os.path.join(ROOT, "figures", "fig4_variance_rank.png"),
        "Fig. 5": os.path.join(ROOT, "figures", "fig5_weight_pareto.png"),
        "Fig. 6": os.path.join(ROOT, "figures", "fig6_cross_cohort.png"),
        "Fig. 7": os.path.join(ROOT, "figures", "fig7_task_reachability.png"),
    }

    while i < len(lines):
        ln = lines[i].rstrip()
        stripped = ln.strip()

        if not stripped or stripped == "---":
            i += 1
            continue

        # Skip Highlights inside main Manuscript (Elsevier expects Highlights in separate file, though keeping a note or omitting avoids duplicate; actually under Your Paper Your Way keeping Highlights on page 2 is also fine, or we include it cleanly!)
        # Display equations
        if stripped.startswith("$$") and stripped.endswith("$$"):
            raw_eq = stripped[2:-2].strip()
            # Nice readable display strings for the 4 equations in PAPER.md
            eq_map = {
                "S(w) = w B + (1 - w) G, \\qquad w_{\\text{pre}} = 0.40.":
                    "S(w) = w B + (1 − w) G,      w_pre = 0.40",
                "W = \\frac{12 \\sum_{i=1}^{n} (R_i - \\bar{R})^2}{k^2 (n^3 - n) - k \\sum_{j=1}^{k} \\sum_{g} (t_{jg}^3 - t_{jg})},":
                    "W = [ 12 Σᵢ (Rᵢ − R̄)² ] / [ k²(n³ − n) − k Σⱼ Σ_g (t_jg³ − t_jg) ]",
                "w^* = \\frac{\\Delta G}{\\Delta G - \\Delta B}.":
                    "w* = ΔG / (ΔG − ΔB)",
                "w^{\\ast} = \\frac{\\Delta G}{\\Delta G - \\Delta B}.":
                    "w* = ΔG / (ΔG − ΔB)",
                "\\mathrm{JSD}(p_d \\parallel q) = \\tfrac{1}{2} D_{\\mathrm{KL}}\\!\\left(p_d \\parallel m_d\\right) + \\tfrac{1}{2} D_{\\mathrm{KL}}\\!\\left(q \\parallel m_d\\right), \\qquad m_d = \\tfrac{1}{2}(p_d + q),":
                    "JSD(p_d ‖ q) = ½ D_KL(p_d ‖ m_d) + ½ D_KL(q ‖ m_d),      m_d = ½(p_d + q)",
            }
            add_equation_paragraph(doc, eq_map.get(raw_eq, clean_latex_inline(stripped)))
            i += 1
            continue

        # Headings
        if stripped.startswith("# "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(10)
            p.paragraph_format.line_spacing = 1.25
            r = p.add_run(stripped[2:].strip())
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(16)
            r.font.color.rgb = RGBColor(0x11, 0x22, 0x33)
            i += 1
            continue

        if stripped.startswith("## "):
            title = stripped[3:].strip()
            in_references = (title == "References")
            in_highlights = (title == "Highlights")
            in_fig_captions = (title == "Figure Captions")
            if is_manuscript and title in ("Abstract", "1. Introduction", "Figure Captions", "References"):
                doc.add_page_break()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.keep_with_next = True
            add_formatted_runs(p, title, base_size=13, base_color=RGBColor(0x11, 0x22, 0x33), default_bold=True)
            i += 1
            continue

        if stripped.startswith("### "):
            title = stripped[4:].strip()
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(9)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            add_formatted_runs(p, title, base_size=11.5, base_color=RGBColor(0x1D, 0x3A, 0x52), default_bold=True, default_italic=True)
            i += 1
            continue

        # Tables
        if stripped.startswith("|"):
            tbl_lines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tbl_lines.append(lines[i])
                i += 1
            add_md_table(doc, tbl_lines)
            continue

        # Bulleted / numbered lists (use explicit numbering so each section restarts cleanly at 1.)
        m_num = re.match(r"^(\d+)\.\s+(.*)$", stripped)
        if stripped.startswith("- ") or m_num:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.32)
            p.paragraph_format.first_line_indent = Inches(-0.22)
            p.paragraph_format.line_spacing = 1.35
            p.paragraph_format.space_after = Pt(3)
            if m_num:
                prefix = f"{m_num.group(1)}. "
                body = m_num.group(2)
            else:
                prefix = "•  "
                body = stripped[2:]
            r_pre = p.add_run(prefix)
            r_pre.bold = bool(m_num)
            r_pre.font.name = "Times New Roman"
            r_pre.font.size = Pt(10.5)
            add_formatted_runs(p, body, base_size=10.5)
            i += 1
            continue

        # Embedded figure inside Figure Captions section
        if is_manuscript and in_fig_captions and stripped.startswith("**Fig. "):
            mfig = re.match(r"\*\*(Fig\.\s*\d+)\.\*\*", stripped)
            if mfig and mfig.group(1) in fig_files and os.path.exists(fig_files[mfig.group(1)]):
                p_img = doc.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(8)
                p_img.paragraph_format.space_after = Pt(4)
                p_img.paragraph_format.keep_with_next = True
                run_img = p_img.add_run()
                w_in = 5.4 if mfig.group(1) == "Fig. 3" else 6.3
                run_img.add_picture(fig_files[mfig.group(1)], width=Inches(w_in))
            p = doc.add_paragraph()
            p.paragraph_format.line_spacing = 1.25
            p.paragraph_format.space_after = Pt(10)
            add_formatted_runs(p, stripped, base_size=10.0)
            i += 1
            continue

        # Reference entries (hanging indent, single-ish spacing)
        if in_references:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.35)
            p.paragraph_format.first_line_indent = Inches(-0.35)
            p.paragraph_format.line_spacing = 1.2
            p.paragraph_format.space_after = Pt(4)
            add_formatted_runs(p, stripped, base_size=9.5)
            i += 1
            continue

        # Table captions (keep with next table)
        if stripped.startswith("**Table "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.25
            p.paragraph_format.keep_with_next = True
            add_formatted_runs(p, stripped, base_size=10.0)
            i += 1
            continue

        # Standard paragraph
        p = doc.add_paragraph()
        add_formatted_runs(p, stripped, base_size=11.0)
        i += 1


def build_all():
    # 1. Main Manuscript
    paper_md = open(os.path.join(ROOT, "PAPER.md"), encoding="utf-8").read()
    doc_ms = init_doc()
    render_markdown_to_doc(doc_ms, paper_md, is_manuscript=True)
    ms_out = os.path.join(OUT, "Manuscript_CBAC.docx")
    doc_ms.save(ms_out)
    print("Saved:", ms_out)

    # 2. Standalone Highlights
    m_hl = re.search(r"## Highlights\s+(.*?)\s+---", paper_md, re.S)
    doc_hl = init_doc()
    p = doc_hl.add_paragraph()
    r = p.add_run("Highlights")
    r.bold = True
    r.font.size = Pt(14)
    p2 = doc_hl.add_paragraph()
    add_formatted_runs(p2, "*Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks*", base_size=11)
    if m_hl:
        for ln in m_hl.group(1).splitlines():
            if ln.strip().startswith("- "):
                bp = doc_hl.add_paragraph(style="List Bullet")
                add_formatted_runs(bp, ln.strip()[2:], base_size=11)
    hl_out = os.path.join(OUT, "Highlights_CBAC.docx")
    doc_hl.save(hl_out)
    print("Saved:", hl_out)

    # 3. Cover Letter (exclude internal author notes section? No, keep clearly separated at bottom with reminder!)
    cl_md = open(os.path.join(ROOT, "COVER_LETTER.md"), encoding="utf-8").read()
    doc_cl = init_doc()
    render_markdown_to_doc(doc_cl, cl_md, is_manuscript=False)
    cl_out = os.path.join(OUT, "Cover_Letter_CBAC.docx")
    doc_cl.save(cl_out)
    print("Saved:", cl_out)

    # 4. Supplementary Material
    sup_md = open(os.path.join(ROOT, "SUPPLEMENTARY.md"), encoding="utf-8").read()
    doc_sup = init_doc()
    render_markdown_to_doc(doc_sup, sup_md, is_manuscript=False)
    sup_out = os.path.join(OUT, "Supplementary_Material_CBAC.docx")
    doc_sup.save(sup_out)
    print("Saved:", sup_out)


if __name__ == "__main__":
    build_all()
