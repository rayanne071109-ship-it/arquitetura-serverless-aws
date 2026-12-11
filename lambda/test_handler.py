"""Teste simples do handler da Lambda.

Roda o handler com um evento de exemplo e imprime a resposta.
Não precisa de AWS.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from handler import handler

EVENTO_EXEMPLO = {
    "id": "pedido-001",
    "tipo": "venda",
    "valor": 150.0,
}


def main():
    resposta = handler(EVENTO_EXEMPLO)
    print("Status:", resposta["statusCode"])
    print("Resposta:")
    print(json.dumps(json.loads(resposta["body"]), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
