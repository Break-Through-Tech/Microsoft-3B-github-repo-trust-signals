"""Read immutable, packaged research and model resources."""

from functools import lru_cache
from importlib.resources import files
import json
from typing import Any


@lru_cache(maxsize=8)
def read_resource(name: str) -> Any:
    """Load a bundled JSON object without network requests."""
    return json.loads(files("gh_signals").joinpath("resources", name).read_text(encoding="utf-8-sig"))
