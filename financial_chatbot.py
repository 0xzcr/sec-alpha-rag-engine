"""Legacy compatibility entrypoint for the financial RAG chatbot."""

import sys
from pathlib import Path

# generation/app.py imports its siblings (config, prompts, mlx_client) by bare name
sys.path.insert(0, str(Path(__file__).resolve().parent / "generation"))

from app import main  # noqa: E402


if __name__ == "__main__":
    main()
