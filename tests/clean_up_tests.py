"""
Test file cleanup utility for removing generated test files.
"""

from pathlib import Path

from resources.test_output import TEST_OUTPUTS_DIR


def _all_entries(directory: Path) -> list[Path]:
    entries = []
    for path in directory.iterdir():
        entries.append(path)
        if not path.is_symlink() and path.is_dir():
            entries.extend(_all_entries(path))
    return entries


def cleanup_test_files(
    extensions: list[str] | None = None,
    preserve_set: set[str] | None = None,
    dry_run: bool = False,
) -> int:
    """
    Clean up generated files from tests/outputs.

    Args:
        extensions: File extensions to delete. Defaults to all files.
        preserve_set: Filenames to preserve even if they match the extensions.
        dry_run: Show what would be deleted without removing files.

    Returns:
        Number of files deleted, or that would be deleted in dry-run mode.
    """
    if preserve_set is None:
        preserve_set = set()

    output_directory = TEST_OUTPUTS_DIR
    if output_directory.is_symlink() or not output_directory.is_dir():
        return 0

    entries = _all_entries(output_directory)
    deleted_count = 0

    for file_path in entries:
        if file_path.is_dir() and not file_path.is_symlink():
            continue
        if file_path.name in preserve_set:
            print(f"Preserving: {file_path}")
            continue
        if extensions is not None and not any(file_path.name.endswith(extension) for extension in extensions):
            continue

        try:
            if dry_run:
                print(f"Would delete: {file_path}")
            else:
                file_path.unlink()
                print(f"Deleted: {file_path}")
            deleted_count += 1
        except OSError as e:
            print(f"Error deleting {file_path}: {e}")

    if not dry_run:
        directories = sorted(
            (path for path in entries if path.is_dir() and not path.is_symlink()),
            key=lambda path: len(path.parts),
            reverse=True,
        )
        for directory in directories:
            try:
                directory.rmdir()
            except OSError:
                pass

    return deleted_count


def main():
    """Main function for command-line usage."""
    import argparse

    parser = argparse.ArgumentParser(description="Clean up test files")
    parser.add_argument("--extensions", nargs="+", default=None, help="File extensions to delete (default: all files)")
    parser.add_argument("--preserve", nargs="*", default=[], help="Filenames to preserve")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be deleted without actually deleting")

    args = parser.parse_args()

    deleted = cleanup_test_files(extensions=args.extensions, preserve_set=args.preserve, dry_run=args.dry_run)

    result = "would be deleted" if args.dry_run else "deleted"
    print(f"\nCleanup complete. {deleted} files {result}.")


if __name__ == "__main__":
    main()
