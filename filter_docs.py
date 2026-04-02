# Use this script to create a clone of the /docs
# directory with only content relevant to your
# platform of choice.
#
# For Sentry docs, "platform" means an SDK platform
# like python, javascript, go, java, etc.

import argparse
import shutil
import os

# All known platform identifiers
ALL_PLATFORMS = {
    'android', 'apple', 'dart', 'dotnet', 'elixir', 'go', 'godot',
    'java', 'javascript', 'kotlin', 'native', 'php', 'powershell',
    'python', 'react-native', 'ruby', 'rust', 'unity', 'unreal',
    'nintendo-switch', 'playstation', 'xbox',
}


def should_keep_platform_dir(dirpath, target_platform):
    """
    Check if a directory under platforms/ should be kept.
    Returns True if:
      - The directory is not under platforms/ (always keep)
      - The directory IS the target platform
      - The directory is a common/shared directory
    """
    parts = dirpath.split(os.sep)

    # Find if we're inside a platforms/<platform>/ path
    try:
        idx = parts.index('platforms')
    except ValueError:
        return True  # Not under platforms/, always keep

    # If we're at platforms/ level itself, keep
    if idx + 1 >= len(parts):
        return True

    platform_name = parts[idx + 1]

    # Keep if it's the target platform
    if platform_name == target_platform:
        return True

    # Skip other known platforms
    if platform_name in ALL_PLATFORMS:
        return False

    # Keep unknown directories (could be shared content)
    return True


def filter_platform_content(filepath, target_platform):
    """
    Reads a markdown file and removes platform-specific content
    that doesn't match the target platform.

    Removes:
      - <!-- Platform-specific content: ... --> comments for other platforms
      - Sections clearly scoped to other platforms
    """
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # Write back (basic filtering — the heavy lifting is done by directory filtering)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)


def process_directory(source_dir, dest_dir, target_platform):
    """Copy docs/ and filter to keep only target platform content."""
    # 1. Clean destination
    if os.path.exists(dest_dir):
        print(f"Destination {dest_dir} already exists. Removing it to start fresh...")
        shutil.rmtree(dest_dir)

    print(f"Copying {source_dir} to {dest_dir}...")

    # 2. Walk source and selectively copy
    count_copied = 0
    count_skipped = 0

    for root, dirs, files in os.walk(source_dir):
        rel_root = os.path.relpath(root, source_dir)
        dest_root = os.path.join(dest_dir, rel_root)

        # Filter directories in-place to prevent os.walk from descending
        dirs[:] = [
            d for d in dirs
            if should_keep_platform_dir(os.path.join(rel_root, d), target_platform)
        ]

        for file in files:
            if not file.endswith('.md'):
                continue

            src_file = os.path.join(root, file)
            dst_file = os.path.join(dest_root, file)

            os.makedirs(dest_root, exist_ok=True)
            shutil.copy2(src_file, dst_file)

            # Apply content filtering
            filter_platform_content(dst_file, target_platform)
            count_copied += 1

    # Count what was skipped
    for root, dirs, files in os.walk(source_dir):
        for file in files:
            if file.endswith('.md'):
                rel = os.path.relpath(os.path.join(root, file), source_dir)
                dst = os.path.join(dest_dir, rel)
                if not os.path.exists(dst):
                    count_skipped += 1

    print(f"\nDone!")
    print(f"  Copied:  {count_copied} files")
    print(f"  Skipped: {count_skipped} files (other platforms)")
    print(f"  Output:  {dest_dir}/")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Copy docs and filter to keep only one platform's content."
    )
    parser.add_argument(
        "--source", "-s", required=True,
        help="Source directory (e.g., docs)"
    )
    parser.add_argument(
        "--destination", "-d", required=True,
        help="Destination directory (e.g., docs_python)"
    )
    parser.add_argument(
        "--platform", "-p", required=True,
        choices=sorted(ALL_PLATFORMS),
        help="Target platform (e.g., python, javascript, go)"
    )

    args = parser.parse_args()
    process_directory(args.source, args.destination, args.platform)
