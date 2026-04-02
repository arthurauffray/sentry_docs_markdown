#!/usr/bin/env python3
"""
Transform Sentry's raw MDX documentation into clean, LLM-optimized Markdown.

Reads from:  temp/sentry-docs/docs/
             temp/sentry-docs/includes/
Writes to:   docs/

Handles:
  - YAML frontmatter extraction (title → H1)
  - JSX/MDX component stripping/conversion
  - <Include> resolution (inlines content from includes dir)
  - Code block annotation cleaning
  - Product option marker removal
  - Image reference stripping (remove images but leave alt text/descriptions)
  - Internal link cleaning
  - index.mdx → folder-named .md renaming
"""

import os
import re
import sys
import shutil
import time
import argparse
import yaml
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
SOURCE_DIR = Path("temp/sentry-docs/docs")
INCLUDES_DIR = Path("temp/sentry-docs/includes")
OUTPUT_DIR = Path("docs")

# Maximum include recursion depth.
# This is a cycle-guard only — NOT a content limiter.
# The actual Sentry includes nest at most 2 levels deep,
# so this limit is never triggered in practice.
MAX_INCLUDE_DEPTH = 20

# ---------------------------------------------------------------------------
# Include resolution cache
# ---------------------------------------------------------------------------
_include_cache: dict[str, str] = {}


def resolve_include(name: str, depth: int = 0) -> str:
    """Resolve an <Include name="..." /> to its content.

    Looks for:
      includes/{name}          (if it ends with .mdx or .md)
      includes/{name}.mdx
      includes/{name}.md
      includes/{name}/index.mdx
      includes/{name}/index.md
    """
    if depth > MAX_INCLUDE_DEPTH:
        return f"<!-- Include '{name}' (max depth exceeded) -->\n"

    if name in _include_cache:
        return _include_cache[name]

    candidates = []
    # If name already has extension
    if name.endswith('.mdx') or name.endswith('.md'):
        candidates.append(INCLUDES_DIR / name)
    # Without extension
    candidates.extend([
        INCLUDES_DIR / f"{name}.mdx",
        INCLUDES_DIR / f"{name}.md",
        INCLUDES_DIR / name / "index.mdx",
        INCLUDES_DIR / name / "index.md",
    ])

    content = None
    for cand in candidates:
        if cand.exists() and cand.is_file():
            raw = cand.read_text(encoding="utf-8", errors="ignore")
            # Strip frontmatter from included files
            raw = strip_frontmatter(raw)
            # Process the included content (recursive)
            content = process_content(raw, depth=depth + 1)
            break

    if content is None:
        content = ""  # Silently skip missing includes

    _include_cache[name] = content
    return content


# ---------------------------------------------------------------------------
# Frontmatter handling
# ---------------------------------------------------------------------------
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def extract_frontmatter(text: str) -> tuple[dict, str]:
    """Extract YAML frontmatter and return (metadata, remaining_text)."""
    m = FRONTMATTER_RE.match(text)
    if not m:
        return {}, text
    try:
        meta = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        meta = {}
    body = text[m.end():]
    return meta, body


def strip_frontmatter(text: str) -> str:
    """Remove frontmatter without parsing it."""
    m = FRONTMATTER_RE.match(text)
    if m:
        return text[m.end():]
    return text


# ---------------------------------------------------------------------------
# Component conversion
# ---------------------------------------------------------------------------

def process_content(text: str, depth: int = 0) -> str:
    """Main pipeline: convert MDX content to clean markdown."""

    # 1. Remove JSX imports
    text = re.sub(r'^import\s+.*?;\s*$', '', text, flags=re.MULTILINE)
    text = re.sub(r'^import\s+\{[^}]*\}\s+from\s+["\'].*?["\'];?\s*$', '', text, flags=re.MULTILINE)

    # 2. Remove JSX/HTML comments
    text = re.sub(r'\{/\*.*?\*/\}', '', text, flags=re.DOTALL)

    # 3. Resolve <Include name="..." />
    def replace_include(m):
        name = m.group(1)
        return resolve_include(name, depth)
    text = re.sub(r'<Include\s+name=["\']([^"\']+)["\']\s*/>', replace_include, text)

    # 4. Convert <Alert> blocks
    text = convert_alerts(text)

    # 5. Convert <PlatformLink> to markdown links
    text = re.sub(
        r'<PlatformLink\s+to=["\']([^"\']+)["\']\s*>(.*?)</PlatformLink>',
        r'[\2](\1)',
        text,
        flags=re.DOTALL,
    )

    # 6. Convert <Link> to markdown links
    text = re.sub(
        r'<Link\s+to=["\']([^"\']+)["\']\s*>(.*?)</Link>',
        r'[\2](\1)',
        text,
        flags=re.DOTALL,
    )

    # 7. Convert <SandboxLink ...>text</SandboxLink> → text
    text = re.sub(r'<SandboxLink[^>]*>(.*?)</SandboxLink>', r'\1', text, flags=re.DOTALL)

    # 8. Convert <FileName>text</FileName> → `text`
    text = re.sub(r'<FileName>(.*?)</FileName>', r'`\1`', text, flags=re.DOTALL)

    # 9. Convert <PlatformIdentifier name="..." /> → the name
    text = re.sub(r'<PlatformIdentifier\s+name=["\']([^"\']+)["\']\s*/>', r'`\1`', text)

    # 10. Convert <Expandable title="...">content</Expandable>
    def replace_expandable(m):
        title = m.group(1)
        content = m.group(2).strip()
        return f"**{title}**\n\n{content}\n"
    text = re.sub(
        r'<Expandable\s+title=["\']([^"\']*)["\'][^>]*>(.*?)</Expandable>',
        replace_expandable,
        text,
        flags=re.DOTALL,
    )

    # 11. Convert <AvailableSince version="..." />
    text = re.sub(
        r'<AvailableSince\s+version=["\']([^"\']+)["\']\s*/>',
        r'_Available since version \1._',
        text,
    )

    # 12. Convert <DefinitionList> → keep inner content
    text = re.sub(r'</?DefinitionList>', '', text)

    # 13. Convert <SplitSection>/<SplitSectionText>/<SplitSectionCode>/<SplitLayout> → flatten
    for tag in ['SplitSection', 'SplitSectionText', 'SplitSectionCode', 'SplitLayout']:
        text = re.sub(rf'</?{tag}[^>]*>', '', text)

    # 14. Convert <PlatformSection ...>content</PlatformSection> → keep content
    text = re.sub(r'<PlatformSection[^>]*>', '', text)
    text = re.sub(r'</PlatformSection>', '', text)

    # 15. Convert <PlatformCategorySection ...>content</... → keep content
    text = re.sub(r'<PlatformCategorySection[^>]*>', '', text)
    text = re.sub(r'</PlatformCategorySection>', '', text)

    # 16. Convert <PlatformContent includePath="..." /> → note
    def replace_platform_content(m):
        path = m.group(1)
        return f"<!-- Platform-specific content: {path} -->\n"
    text = re.sub(
        r'<PlatformContent\s+includePath=["\']([^"\']+)["\']\s*/>',
        replace_platform_content,
        text,
    )

    # 17. Remove self-closing decorative/interactive components
    removable_self_closing = [
        'PageGrid', 'Break', 'OnboardingOptionButtons', 'TableOfContents',
        'GuideGrid', 'OrgAuthTokenNote', 'SignInNote', 'LambdaLayerDetail',
        'AgentSkillsCallout', 'PlatformLinkWithLogo', 'LinkWithPlatformIcon',
        'ConfigKey', 'Arcade', 'OnboardingOption', 'FeatureInfo',
    ]
    for tag in removable_self_closing:
        # Self-closing: <Tag ... />
        text = re.sub(rf'<{tag}\b[^>]*/>', '', text)
        # Opening + closing with content (remove the tags, keep content)
        text = re.sub(rf'<{tag}\b[^>]*>(.*?)</{tag}>', r'\1', text, flags=re.DOTALL)

    # 18. Convert <SdkOption ...>content</SdkOption> → keep content
    text = re.sub(r'<SdkOption[^>]*>(.*?)</SdkOption>', r'\1', text, flags=re.DOTALL)
    text = re.sub(r'<SdkOption[^>]*/>', '', text)

    # 19. Convert <SdkApi ...>content</SdkApi> → keep content
    text = re.sub(r'<SdkApi[^>]*>(.*?)</SdkApi>', r'\1', text, flags=re.DOTALL)
    text = re.sub(r'<SdkApi[^>]*/>', '', text)

    # 20. Remove remaining custom React-ish components (self-closing)
    text = re.sub(r'<[A-Z][a-zA-Z]+\s[^>]*/>', '', text)

    # 21. Remove remaining opening/closing custom component tags but KEEP their content
    # Match opening tags like <ComponentName ...> and closing </ComponentName>
    text = re.sub(r'<[A-Z][a-zA-Z]+(?:\s[^>]*)?>', '', text)
    text = re.sub(r'</[A-Z][a-zA-Z]+>', '', text)

    # 22. Remove anchor tags: <a name="..."></a>
    text = re.sub(r'<a\s+name=["\'][^"\']*["\']\s*>\s*</a>', '', text)

    # 23. Clean code block annotations {tabTitle:...} etc.
    text = re.sub(r'```(\w+)\s*\{[^}]*\}', r'```\1', text)

    # 24. Remove product option markers
    text = re.sub(r'\s*#\s*___PRODUCT_OPTION_(?:START|END)___\s*\w*\s*', '\n', text)
    text = re.sub(r'___PRODUCT_OPTION_(?:START|END)___\s*\w*', '', text)

    # 25. Strip image references (keep alt text as description)
    text = re.sub(r'!\[([^\]]*)\]\([^)]+\)', r'<!-- Image: \1 -->', text)

    # 26. Clean up ___PUBLIC_DSN___ and similar placeholders
    text = text.replace('___PUBLIC_DSN___', 'YOUR_DSN_HERE')
    text = text.replace('___ORG_SLUG___', 'YOUR_ORG')
    text = text.replace('___PROJECT_SLUG___', 'YOUR_PROJECT')

    # 27. Fix internal .mdx links to .md
    text = re.sub(r'\]\(([^)]*?)\.mdx\)', r'](\1.md)', text)

    # 28. Clean up excessive blank lines
    text = re.sub(r'\n{4,}', '\n\n\n', text)

    # 29. Remove lines that are just HTML-like self-closing tags we might have missed
    text = re.sub(r'^\s*<[a-z][^>]*/>\s*$', '', text, flags=re.MULTILINE)

    return text


def convert_alerts(text: str) -> str:
    """Convert <Alert ...>content</Alert> to markdown blockquotes."""

    def replace_alert(m):
        attrs = m.group(1) or ""
        content = m.group(2).strip()

        # Determine the alert prefix
        title_match = re.search(r'title=["\']([^"\']*)["\']', attrs)
        level_match = re.search(r'level=["\']([^"\']*)["\']', attrs)
        type_match = re.search(r'type=["\']([^"\']*)["\']', attrs)

        title = title_match.group(1) if title_match else None
        level = level_match.group(1) if level_match else None
        alert_type = type_match.group(1) if type_match else None

        # Determine prefix
        effective_level = level or alert_type or "info"
        if title:
            prefix = title
        elif effective_level == "warning":
            prefix = "Warning"
        elif effective_level == "success":
            prefix = "Tip"
        else:
            prefix = "Note"

        # Convert content to blockquote
        # Process inner content first (may have markdown)
        lines = content.split('\n')
        quoted = '\n'.join(f'> {line}' if line.strip() else '>' for line in lines)

        return f"> **{prefix}:** {lines[0]}\n" + '\n'.join(
            f'> {line}' if line.strip() else '>' for line in lines[1:]
        ) if len(lines) > 1 else f"> **{prefix}:** {content}"

    # Match <Alert ...>content</Alert>
    text = re.sub(
        r'<Alert\s*([^>]*)>(.*?)</Alert>',
        replace_alert,
        text,
        flags=re.DOTALL,
    )

    return text


# ---------------------------------------------------------------------------
# File processing
# ---------------------------------------------------------------------------

def get_output_filename(src_path: Path, src_root: Path) -> Path:
    """Convert source path to output path.

    Rules:
      - index.mdx → parent_folder_name.md (Stripe convention)
      - other.mdx → other.md
      - Preserves directory structure
    """
    rel = src_path.relative_to(src_root)
    parts = list(rel.parts)

    # Change extension
    filename = parts[-1]
    if filename == "index.mdx" or filename == "index.md":
        # Use parent directory name as filename
        if len(parts) >= 2:
            parent_name = parts[-2]
            parts[-1] = f"{parent_name}.md"
        else:
            parts[-1] = "index.md"
    else:
        # Just change extension
        parts[-1] = re.sub(r'\.mdx$', '.md', filename)

    return OUTPUT_DIR / Path(*parts)


def process_file(src_path: Path, src_root: Path) -> None:
    """Process a single MDX/MD file."""
    raw = src_path.read_text(encoding="utf-8", errors="ignore")

    # Extract frontmatter
    meta, body = extract_frontmatter(raw)

    # Build the H1 heading from title
    title = meta.get("title", "")
    description = meta.get("description", "")

    # Process the body
    processed = process_content(body)

    # Assemble final output
    parts = []
    if title:
        parts.append(f"# {title}\n")
    if description:
        parts.append(f"{description}\n")
    parts.append(processed.strip())

    output = "\n\n".join(parts) + "\n"

    # Clean up final excessive blank lines
    output = re.sub(r'\n{4,}', '\n\n\n', output)

    # Determine output path
    out_path = get_output_filename(src_path, src_root)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output, encoding="utf-8")


def main():
    global SOURCE_DIR, OUTPUT_DIR

    parser = argparse.ArgumentParser(
        description="Transform Sentry MDX docs to clean LLM-optimized Markdown."
    )
    parser.add_argument(
        "--no-clean",
        action="store_true",
        help="Skip wiping the output directory before running (incremental update).",
    )
    parser.add_argument(
        "--source",
        default=str(SOURCE_DIR),
        help=f"Source docs directory (default: {SOURCE_DIR})",
    )
    parser.add_argument(
        "--output",
        default=str(OUTPUT_DIR),
        help=f"Output directory (default: {OUTPUT_DIR})",
    )
    args = parser.parse_args()

    SOURCE_DIR = Path(args.source)
    OUTPUT_DIR = Path(args.output)

    if not SOURCE_DIR.exists():
        print(f"Error: Source directory '{SOURCE_DIR}' not found.")
        sys.exit(1)

    if not INCLUDES_DIR.exists():
        print(f"Warning: Includes directory '{INCLUDES_DIR}' not found. Includes will not be resolved.")

    # Optionally clean output directory
    if not args.no_clean:
        if OUTPUT_DIR.exists():
            print(f"Cleaning {OUTPUT_DIR}/...")
            shutil.rmtree(OUTPUT_DIR)
    else:
        print(f"--no-clean: keeping existing files in {OUTPUT_DIR}/ (incremental update)")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Find all MDX/MD files
    mdx_files = sorted(SOURCE_DIR.rglob("*.mdx"))
    md_files = sorted(SOURCE_DIR.rglob("*.md"))
    all_files = mdx_files + md_files

    # Exclude changelog (single huge file, not useful for LLMs)
    all_files = [f for f in all_files if "changelog" not in f.name.lower()]

    print(f"Found {len(all_files)} documentation files to process")
    print(f"  - {len(mdx_files)} .mdx files")
    print(f"  - {len(md_files)} .md files")
    print()

    # Process each file
    start_time = time.time()
    processed = 0
    errors = 0
    for src_path in all_files:
        try:
            process_file(src_path, SOURCE_DIR)
            processed += 1
        except Exception as e:
            print(f"  Error processing {src_path}: {e}")
            errors += 1

        if processed % 200 == 0 and processed > 0:
            elapsed = time.time() - start_time
            rate = processed / elapsed
            remaining = (len(all_files) - processed) / rate
            print(f"  [{processed}/{len(all_files)}]  {elapsed:.1f}s elapsed  ~{remaining:.0f}s remaining")

    elapsed = time.time() - start_time

    # Stats
    output_files = list(OUTPUT_DIR.rglob("*.md"))
    total_lines = sum(f.read_text(errors='ignore').count('\n') for f in output_files)

    print()
    print(f"Done in {elapsed:.1f}s  ({elapsed/60:.1f} min)")
    print(f"  Processed:    {processed} files  ({errors} errors)")
    print(f"  Output files: {len(output_files)} .md files")
    print(f"  Total lines:  {total_lines:,}")
    print(f"  Output:       {OUTPUT_DIR}/")


if __name__ == "__main__":
    main()
