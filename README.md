# Arquitetura Serverless de Dados na AWS — Startup XYZ (em desenvolvimento)

Projeto de portfólio que desenha uma arquitetura serverless de dados na AWS, com ingestão por API, processamento sem servidor e armazenamento em camadas com arquivamento.

## O que o projeto faz

- Recebe dados por API Gateway e processa com funções Lambda.
- Armazena os dados no S3, com políticas de Lifecycle e arquivamento no Glacier.
- Controla o acesso com IAM e monitora a solução com CloudWatch.

## Stack

- AWS S3
- AWS Lambda
- API Gateway
- IAM
- CloudWatch

## Estrutura prevista

```
.
├── README.md
├── docs/        # diagramas e desenho da arquitetura
├── lambda/      # funções Lambda de ingestão e processamento
└── terraform/   # infraestrutura como código (quando houver)
```

## Status

Projeto (em desenvolvimento). Não há resultados, números ou uso em produção a declarar.
