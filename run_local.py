"""Roda o teste da Lambda sem AWS.

Executa lambda/test_handler.py e imprime o resultado.
Rodar:  python3 run_local.py
"""

import sys
from pathlib import Path

BASE = Path(__file__).parent
sys.path.insert(0, str(BASE / "lambda"))

from test_handler import main

if __name__ == "__main__":
    main()
