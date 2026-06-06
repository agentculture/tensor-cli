"""Entry point for ``python -m tensor``."""

from __future__ import annotations

import sys

from tensor.cli import main

if __name__ == "__main__":
    sys.exit(main())
