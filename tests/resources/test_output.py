import os
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator


TEST_OUTPUTS_DIR = Path(__file__).resolve().parents[1] / "outputs"


def get_test_output_path(filename: str | Path) -> Path:
    """Return a path for a generated test file inside the shared output directory."""
    TEST_OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    return TEST_OUTPUTS_DIR / Path(filename).name


@contextmanager
def in_test_output_directory() -> Iterator[Path]:
    """Run code from the output directory so implicit files are contained there too."""
    output_directory = TEST_OUTPUTS_DIR.resolve()
    output_directory.mkdir(parents=True, exist_ok=True)
    original_directory = Path.cwd()
    os.chdir(output_directory)
    try:
        yield output_directory
    finally:
        os.chdir(original_directory)