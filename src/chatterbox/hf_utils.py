"""
Offline checkpoint resolution utilities for the loscrossos/chatterbox fork.

Enforces strictly local model loading with zero runtime Hugging Face downloads.
Checkpoints are expected in:
  - `<repo_root>/checkpoints/chatterbox-turbo`       (ResembleAI/chatterbox-turbo)
  - `<repo_root>/checkpoints/chatterbox-multilingual` (ResembleAI/chatterbox)
or under `CHATTERBOX_MODELS_DIR`.
"""

import os
from pathlib import Path
from typing import Optional

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CHECKPOINTS_DIR = REPO_ROOT / "checkpoints"


def resolve_local_model_dir(
    variant: str = "chatterbox-turbo",
    model_dir: Optional[str | Path] = None,
    required_file: Optional[str] = None,
) -> Path:
    """
    Resolve a local Chatterbox checkpoint directory strictly on disk.
    Never downloads from Hugging Face at runtime.
    """
    candidates = []

    if model_dir:
        p = Path(model_dir)
        candidates.append(p)
        candidates.append(p / variant)

    env_dir = os.environ.get("CHATTERBOX_MODELS_DIR", "").strip()
    if env_dir:
        ep = Path(env_dir)
        candidates.append(ep / variant)
        candidates.append(ep)

    candidates.append(DEFAULT_CHECKPOINTS_DIR / variant)
    # Fallback alias: "chatterbox" <-> "chatterbox-multilingual"
    if variant == "chatterbox-multilingual":
        candidates.append(DEFAULT_CHECKPOINTS_DIR / "chatterbox")
    elif variant == "chatterbox":
        candidates.append(DEFAULT_CHECKPOINTS_DIR / "chatterbox-multilingual")
    candidates.append(DEFAULT_CHECKPOINTS_DIR)

    for cand in candidates:
        if not cand.is_dir():
            continue
        if required_file:
            if (cand / required_file).is_file():
                return cand.resolve()
        else:
            if any(cand.glob("*.safetensors")) or any(cand.glob("*.pt")):
                return cand.resolve()

    searched = ", ".join(str(c) for c in candidates[:6])
    raise FileNotFoundError(
        f"[chatterbox offline] Local checkpoint for '{variant}' not found. "
        f"Runtime downloads from Hugging Face are disabled. "
        f"Download the weights via the Pynst recipe into '{DEFAULT_CHECKPOINTS_DIR / variant}'. "
        f"Searched: {searched}"
    )
