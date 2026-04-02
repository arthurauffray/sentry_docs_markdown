#!/usr/bin/env python3
"""
Generate structure.md — a complete file tree of the docs/ directory
with doc counts per section, following the stripe_docs_markdown format.
"""

from pathlib import Path

OUTPUT_DIR = Path("docs")
OUTPUT_FILE = Path("structure.md")


def get_dir_tree(root: Path, prefix: str = "", depth: int = 0, max_depth: int = 8) -> list[str]:
    """Generate tree lines for a directory."""
    lines = []

    if depth > max_depth:
        return lines

    # Get sorted entries: dirs first, then files
    dirs = sorted([e for e in root.iterdir() if e.is_dir()], key=lambda x: x.name.lower())
    files = sorted([e for e in root.iterdir() if e.is_file() and e.suffix == '.md'], key=lambda x: x.name.lower())

    for d in dirs:
        md_count = sum(1 for _ in d.rglob("*.md"))
        lines.append(f"{prefix}- 📁 **{d.name}** ({md_count} docs)")

        # Show files directly in this subdirectory
        sub_files = sorted([f for f in d.iterdir() if f.is_file() and f.suffix == '.md'], key=lambda x: x.name.lower())
        for sf in sub_files:
            is_intro = sf.stem == d.name
            intro_tag = " *(intro)*" if is_intro else ""
            lines.append(f"{prefix}  - 📄 `{sf.name}`{intro_tag}")

        # Recurse into nested subdirectories
        sub_dirs = sorted([sd for sd in d.iterdir() if sd.is_dir()], key=lambda x: x.name.lower())
        if sub_dirs:
            for sd in sub_dirs:
                sub_md_count = sum(1 for _ in sd.rglob("*.md"))
                lines.append(f"{prefix}  - 📁 **{sd.name}** ({sub_md_count} docs)")
                # Show this sub-dir's files
                sd_files = sorted([f for f in sd.iterdir() if f.is_file() and f.suffix == '.md'], key=lambda x: x.name.lower())
                for sf in sd_files:
                    is_intro = sf.stem == sd.name
                    intro_tag = " *(intro)*" if is_intro else ""
                    lines.append(f"{prefix}    - 📄 `{sf.name}`{intro_tag}")
                # If there are deeper levels, recurse
                deeper_dirs = [dd for dd in sd.iterdir() if dd.is_dir()]
                if deeper_dirs:
                    sub_lines = get_dir_tree(sd, prefix=prefix + "    ", depth=depth + 2, max_depth=max_depth)
                    # Filter out the files we already showed
                    for sl in sub_lines:
                        if sl.startswith(f"{prefix}    - 📁"):
                            lines.append(sl)
                        elif sl.startswith(f"{prefix}      "):
                            lines.append(sl)

    # Top-level files at this level
    for f in files:
        lines.append(f"{prefix}- 📄 `{f.name}`")

    return lines


def main():
    lines = []
    lines.append("# Sentry Documentation Structure")
    lines.append("")
    lines.append("This document describes the full structure of the Sentry documentation.")
    lines.append("")
    lines.append("## Naming Conventions")
    lines.append("")
    lines.append("File titles follow the original Sentry document structure with these transformations:")
    lines.append("")
    lines.append("- `index.mdx` → renamed to `{parent_folder}.md` (e.g., `platforms/python/index.mdx` → `platforms/python/python.md`)")
    lines.append("- Other `.mdx` files → `.md` extension")
    lines.append("- Directory hierarchy preserved from the original Sentry docs")
    lines.append("")
    lines.append("## Hierarchy")
    lines.append("")
    lines.append("The documentation is organized into three levels:")
    lines.append("")
    lines.append("1. **Category**: Top-level groups (e.g., `platforms`, `product`, `concepts`, `api`, `organization`)")
    lines.append("2. **Section**: Folders within categories (e.g., `python`, `issues`, `alerts`, `search`)")
    lines.append("3. **Document**: Markdown files containing specific documentation")
    lines.append("")
    lines.append("### Section Notes")
    lines.append("")
    lines.append("- Each section may contain a markdown file with the **same name as the section folder** which serves as an intro (e.g., `/issues/issues.md`)")
    lines.append("- The `platforms/` category contains SDK-specific documentation for 20+ languages/frameworks")
    lines.append("- The `product/` category covers Sentry's product features and UI")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Full Structure")
    lines.append("")

    # Get top-level categories
    categories = sorted([d for d in OUTPUT_DIR.iterdir() if d.is_dir()], key=lambda x: x.name.lower())

    for cat in categories:
        md_count = sum(1 for _ in cat.rglob("*.md"))
        lines.append(f"### {cat.name} ({md_count} docs total)")
        lines.append("")

        # Show direct files in category
        cat_files = sorted([f for f in cat.iterdir() if f.is_file() and f.suffix == '.md'], key=lambda x: x.name.lower())
        cat_dirs = sorted([d for d in cat.iterdir() if d.is_dir()], key=lambda x: x.name.lower())

        for d in cat_dirs:
            d_count = sum(1 for _ in d.rglob("*.md"))
            lines.append(f"- 📁 **{d.name}** ({d_count} docs)")

            # Direct files in section
            d_files = sorted([f for f in d.iterdir() if f.is_file() and f.suffix == '.md'], key=lambda x: x.name.lower())
            for f in d_files:
                is_intro = f.stem == d.name
                intro_tag = " *(intro)*" if is_intro else ""
                lines.append(f"  - 📄 `{f.name}`{intro_tag}")

            # Sub-sections
            d_dirs = sorted([sd for sd in d.iterdir() if sd.is_dir()], key=lambda x: x.name.lower())
            for sd in d_dirs:
                sd_count = sum(1 for _ in sd.rglob("*.md"))
                lines.append(f"  - 📁 **{sd.name}** ({sd_count} docs)")
                sd_files = sorted([f for f in sd.iterdir() if f.is_file() and f.suffix == '.md'], key=lambda x: x.name.lower())
                for f in sd_files:
                    is_intro = f.stem == sd.name
                    intro_tag = " *(intro)*" if is_intro else ""
                    lines.append(f"    - 📄 `{f.name}`{intro_tag}")

                # One more level deep for deeply nested docs
                sd_dirs = sorted([ssd for ssd in sd.iterdir() if ssd.is_dir()], key=lambda x: x.name.lower())
                for ssd in sd_dirs:
                    ssd_count = sum(1 for _ in ssd.rglob("*.md"))
                    lines.append(f"    - 📁 **{ssd.name}** ({ssd_count} docs)")
                    ssd_files = sorted([f for f in ssd.iterdir() if f.is_file() and f.suffix == '.md'], key=lambda x: x.name.lower())
                    for f in ssd_files:
                        is_intro = f.stem == ssd.name
                        intro_tag = " *(intro)*" if is_intro else ""
                        lines.append(f"      - 📄 `{f.name}`{intro_tag}")

        for f in cat_files:
            lines.append(f"- 📄 `{f.name}`")

        lines.append("")

    output = "\n".join(lines) + "\n"
    OUTPUT_FILE.write_text(output, encoding="utf-8")
    print(f"Generated {OUTPUT_FILE} ({len(lines)} lines)")


if __name__ == "__main__":
    main()
