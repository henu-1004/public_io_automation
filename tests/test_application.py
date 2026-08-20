from pathlib import Path

from application import generate_termination
from core.interface import GenerationRequest


def test_public_demo_does_not_generate_private_output() -> None:
    request = GenerationRequest(
        io_path=Path("synthetic_io.xlsx"),
        output_dir=Path("local/output"),
        spare_percent=10.0,
    )

    result = generate_termination(request)

    assert result.succeeded is False
    assert result.output_path is None
    assert "private Engineering Core" in result.message
