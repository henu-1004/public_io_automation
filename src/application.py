"""Public application boundary without proprietary Engineering logic."""

from core.interface import GenerationRequest, GenerationResult


def generate_termination(request: GenerationRequest) -> GenerationResult:
    """Return a safe demo response instead of calling the private Core."""
    return GenerationResult(
        succeeded=False,
        message=(
            "Input validation completed. The private Engineering Core is not "
            "included in this public prototype."
        ),
    )
