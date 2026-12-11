"""Lambda da Arquitetura Serverless de Dados na AWS — Startup XYZ.

O que esta função faz:
  1. Recebe um evento JSON (da API Gateway).
  2. Valida os campos obrigatórios.
  3. Devolve uma resposta dizendo o que seria salvo no S3.

Não há chamada real à AWS aqui: não usamos boto3 nem gravamos no S3.
A gravação é apenas simulada, para o projeto poder ser testado sem conta AWS.
"""

import json

# Campos que todo evento precisa ter.
CAMPOS_OBRIGATORIOS = ["id", "tipo", "valor"]


def validar(evento):
    """Devolve uma lista com os campos obrigatórios que faltam."""
    faltando = []
    for campo in CAMPOS_OBRIGATORIOS:
        if campo not in evento or evento[campo] is None:
            faltando.append(campo)
    return faltando


def handler(event, context=None):
    """Ponto de entrada da Lambda (o que a AWS chama).

    event: dict com os dados enviados (ex.: {"id": "1", "tipo": "venda", "valor": 100})
    context: objeto da AWS, ignorado no teste local.
    Retorna: dict no formato que a API Gateway espera.
    """
    # A API Gateway pode mandar o corpo como string JSON.
    corpo = event.get("body", event) if isinstance(event, dict) else event
    if isinstance(corpo, str):
        corpo = json.loads(corpo)

    faltando = validar(corpo)
    if faltando:
        return {
            "statusCode": 400,
            "body": json.dumps(
                {
                    "mensagem": "Dados invalidos",
                    "campos_faltando": faltando,
                },
                ensure_ascii=False,
            ),
        }

    # Aqui, na AWS de verdade, seria o ponto onde os dados iriam para o S3.
    # Exemplo (não executado aqui): s3.put_object(Bucket=..., Key=..., Body=...)
    destino = f"s3://bucket-dados-startup-xyz/bronze/{corpo['tipo']}/{corpo['id']}.json"

    return {
        "statusCode": 200,
        "body": json.dumps(
            {
                "mensagem": "Dados validos",
                "seria_salvo_em": destino,
                "dados": corpo,
            },
            ensure_ascii=False,
        ),
    }
