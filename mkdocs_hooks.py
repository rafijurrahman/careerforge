"""Resolve source-file links at build time without changing GitHub Markdown."""


_SOURCE_LINKS = (
    "careerforge/data/eligibility_rules.yaml",
    "careerforge/data/anti_ai_rules.yaml",
)


def on_page_markdown(markdown, *, page, config, files):
    """Link to the public repository for files outside the documentation tree."""
    if page.file.src_uri not in {"ELIGIBILITY.md", "RESEARCH.md"}:
        return markdown
    base = config["repo_url"].rstrip("/") + "/blob/main/"
    for path in _SOURCE_LINKS:
        markdown = markdown.replace(f"](../{path})", f"]({base}{path})")
    return markdown
