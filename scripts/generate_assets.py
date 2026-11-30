"""Generates the profile README's SVGs (banner, section titles, project cards) in light and dark.

Black-and-white editorial style, the same as oseiasdfarias.github.io: off-white paper or true black,
serif titles, sans text, hairlines. Run: python3 scripts/generate_assets.py
"""

from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
SERIF = "'Source Serif 4','Iowan Old Style','Palatino Linotype',Georgia,serif"
SANS = "Inter,'Segoe UI',Helvetica,Arial,sans-serif"
THEMES = {
    "light": dict(bg="#faf9f5", ink="#141413", muted="#5e5d59", soft="#87867f", line="#e3e1d9", panel="#ffffff", inset="#f0eee6"),
    "dark": dict(bg="#0b0b0b", ink="#f5f4ef", muted="#b9b8b2", soft="#8b8a85", line="#2a2a28", panel="#141413", inset="#1a1a19"),
}


def t(x, y, s, size, fill, family=SANS, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def wrap(text, width):
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > width and cur:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


ICONS = {  # 24×24 line icons
    "shield": '<path d="M12 3l7 3v5c0 5-3 8-7 10-4-2-7-5-7-10V6z"/><path d="M9 12l2 2 4-4"/>',
    "mask": '<path d="M4 9h16v3c0 3-2 5-5 5-1.5 0-2.3-1-3-2-.7 1-1.5 2-3 2-3 0-5-2-5-5z"/><circle cx="8.5" cy="12" r="1.2"/><circle cx="15.5" cy="12" r="1.2"/>',
    "robot": '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9.5 13h.01M14.5 13h.01M9.5 16h5"/>',
}


def banner(c):
    w, h = 1200, 300
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
         f'aria-label="Oséias Farias, Agentic AI Engineer. Agentic AI and AI architecture, built on ML engineering.">',
         '<style>.pk{animation:pk 4.5s ease-in-out infinite}@keyframes pk{0%{transform:translateY(0);opacity:0}10%{opacity:1}'
         '80%{transform:translateY(176px);opacity:1}100%{transform:translateY(176px);opacity:0}}'
         '@media (prefers-reduced-motion:reduce){.pk{animation:none;opacity:0}}</style>',
         f'<rect width="{w}" height="{h}" rx="16" fill="{c["bg"]}" stroke="{c["line"]}"/>']
    p.append(f'<circle cx="62" cy="64" r="4" fill="{c["ink"]}"/>')
    p.append(t(76, 69, "AGENTIC AI · AI ARCHITECTURE", 16, c["soft"], weight=600, extra='letter-spacing="2"'))
    p.append(t(56, 134, "Oséias Farias", 58, c["ink"], SERIF, 500, extra='letter-spacing="-1.5"'))
    p.append(t(58, 178, "Agentic AI Engineer", 30, c["muted"], SERIF))
    p.append(t(58, 214, "Secure agents with tools, knowledge and memory, built on ML and MLOps.", 19, c["muted"]))
    x = 58
    for chip in ["MCP", "A2A", "RAG", "Guardrails", "AgentCore", "LGPD"]:
        cw = 16 + len(chip) * 9.6 + 16
        p.append(f'<rect x="{x}" y="234" width="{cw:.0f}" height="34" rx="17" fill="{c["panel"]}" stroke="{c["line"]}"/>')
        p.append(t(x + cw / 2, 257, chip, 16, c["ink"], weight=600, anchor="middle"))
        x += cw + 8
    # right: the request path through the security layers
    nx, ny = 900, 46
    for i, (icon, label) in enumerate([("mask", "Pseudonyms"), ("shield", "Guardrails"), ("robot", "Agents + MCP")]):
        y = ny + i * 76
        p.append(f'<rect x="{nx}" y="{y}" width="240" height="54" rx="12" fill="{c["panel"]}" stroke="{c["line"]}"/>')
        p.append(f'<g transform="translate({nx + 18},{y + 15})" fill="none" stroke="{c["ink"]}" stroke-width="1.7" '
                 f'stroke-linecap="round" stroke-linejoin="round">{ICONS[icon]}</g>')
        p.append(t(nx + 54, y + 34, label, 18, c["ink"], weight=600))
        if i < 2:
            p.append(f'<line x1="{nx + 30}" y1="{y + 54}" x2="{nx + 30}" y2="{y + 76}" stroke="{c["soft"]}" stroke-width="2"/>')
    p.append(f'<circle class="pk" cx="{nx + 30}" cy="{ny + 27}" r="4" fill="{c["ink"]}"/>')
    p.append("</svg>")
    return "\n".join(p)


def section(title, c):
    w = 1200
    tw = len(title) * 13.5 + 20
    return "\n".join([
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="60" viewBox="0 0 {w} 60" role="img" aria-label="{escape(title)}">',
        t(0, 40, title, 28, c["ink"], SERIF, 500, extra='letter-spacing="-.5"'),
        f'<line x1="{tw:.0f}" y1="31" x2="{w}" y2="31" stroke="{c["line"]}"/>',
        "</svg>"])


def card(name, title, desc, tags, c):
    w, h = 448, 218
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(name)}: {escape(title)}">',
         f'<rect x="14.5" y="14.5" width="419" height="189" rx="14" fill="{c["panel"]}" stroke="{c["line"]}"/>',
         t(38, 52, name, 21, c["ink"], SERIF, 500),
         t(410, 50, "↗", 15, c["soft"], anchor="end"),
         t(38, 76, title, 14, c["ink"], weight=600)]
    for i, line in enumerate(wrap(desc, 52)[:3]):
        p.append(t(38, 102 + i * 19, line, 13.5, c["muted"]))
    x = 38
    for tag in tags:
        tw = len(tag) * 7.3 + 20
        p.append(f'<rect x="{x}" y="166" width="{tw:.0f}" height="24" rx="6" fill="{c["inset"]}" stroke="{c["line"]}"/>')
        p.append(t(x + tw / 2, 182, tag, 12, c["muted"], weight=500, anchor="middle"))
        x += tw + 6
    p.append("</svg>")
    return "\n".join(p)


SECTIONS = {
    "highlights": "Highlights", "experience": "Experience", "projects": "Featured projects", "stack": "Tech stack",
    "research": "Research & publications", "teaching": "Teaching & writing", "connect": "Connect",
}
CARDS = {
    "secure-agentic": ("secure-agentic-supply-chain", "AI agents with security and LGPD",
                       "AWS Agentic AI lab rebuilt with MCP, A2A, RAG, memory and guardrails; personal data is "
                       "pseudonymized before the model.",
                       ["MCP", "A2A", "Guardrails", "AgentCore"]),
    "rastro": ("rastro", "Complaint-to-root-cause AI agent",
               "LangGraph agent that follows a CRM complaint through SAP-format ERP records to the machine, with cited "
               "evidence, human review and evals.", ["LangGraph", "LiteLLM", "pgvector", "Docker"]),
    "fraud-detection": ("realtime-fraud-detection", "Fraud decisions in milliseconds",
                        "End-to-end card fraud detection: real-time scoring, an event-driven AWS back office and "
                        "retraining from analyst feedback, on LocalStack.", ["MLOps", "event-driven", "MLflow", "Terraform"]),
    "youfy": ("youfy", "MLOps lab built around music",
              "Reproducible pipeline with DVC, deterministic training tracked in MLflow, model registry with an "
              "automated promotion gate.", ["DVC", "MLflow", "in progress"]),
}

for theme, c in THEMES.items():
    (OUT / f"banner-{theme}.svg").write_text(banner(c))
    for key, title in SECTIONS.items():
        (OUT / f"section-{key}-{theme}.svg").write_text(section(title, c))
    for key, (name, title, desc, tags) in CARDS.items():
        (OUT / f"card-{key}-{theme}.svg").write_text(card(name, title, desc, tags, c))
print("assets written")
