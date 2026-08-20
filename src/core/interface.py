"""Public request/result contract used by the GUI and Application layer."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class GenerationRequest:
    io_path: Path
    output_dir: Path
    spare_percent: float


@dataclass(frozen=True)
class GenerationResult:
    succeeded: bool
    message: str
    output_path: Path | None = None
