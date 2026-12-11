# Arquitetura Serverless de Dados na AWS — Startup XYZ (em desenvolvimento)

Laboratório de arquitetura serverless em nuvem: uma API recebe dados, uma função Lambda valida e organiza esses dados, e o S3 guarda tudo — com ciclo de vida para o Glacier, acesso controlado por IAM e monitoramento com CloudWatch.

> **Status: em desenvolvimento.** Este é um projeto de portfólio / laboratório. Não há recursos reais da AWS criados por este repositório e nenhum resultado de produção.

## O que o projeto faz

1. O cliente envia um JSON para a **API Gateway**.
2. A API chama uma função **Lambda** (`lambda/handler.py`).
3. A Lambda valida os campos obrigatórios do JSON.
4. Se os dados forem válidos, eles seriam salvos no **S3** (na versão local, a gravação é simulada em arquivo).
5. O **S3 Lifecycle** move os arquivos antigos para o **Glacier**, mais barato.
6. O **IAM** controla quem pode ler e escrever em cada recurso.
7. O **CloudWatch** registra logs e métricas da Lambda.

## Arquitetura (texto)

```
Cliente / sistema
      |
      v
API Gateway  (POST /dados)
      |
      v
Lambda (handler.py)
  - valida campos obrigatórios
  - organiza os dados
      |
      v
S3 (bucket de dados)
  - dados recentes: S3 Standard
  - dados antigos: Lifecycle -> Glacier
      |
IAM: só a Lambda pode escrever no bucket
CloudWatch: logs e métricas da Lambda
```

## Tecnologias

- AWS S3, Lambda, API Gateway, IAM, CloudWatch
- Python (Lambda)
- Terraform (infraestrutura como código — exemplo, não aplicado)

## Estrutura

```
arquitetura-serverless-aws/
├── README.md
├── lambda/
│   ├── handler.py          # Função Lambda: valida o JSON recebido
│   └── test_handler.py     # Teste simples do handler
├── docs/
│   └── arquitetura.md      # Arquitetura, Lifecycle, IAM e CloudWatch
├── terraform/
│   └── main.tf             # Exemplo de Terraform (S3 + Lambda + API Gateway)
├── run_local.py            # Roda o teste local, sem AWS
├── requirements.txt
└── .gitignore
```

## Como testar sem AWS (local)

```bash
python3 run_local.py
```

Ele chama o handler com um evento de exemplo e imprime a resposta. Não cria nenhum recurso na AWS.

## Como implantar na AWS (resumo, não executado aqui)

1. Criar o bucket S3 e a função Lambda no console da AWS, ou aplicar o Terraform de exemplo em `terraform/main.tf` — só depois de revisar os nomes e a região.
2. Criar a API no API Gateway e ligar o método `POST /dados` à Lambda.
3. Configurar a política de Lifecycle no S3 (ver `docs/arquitetura.md`).
4. Dar à Lambda apenas as permissões mínimas no IAM.
5. Acompanhar os logs e as métricas no CloudWatch.

## O que eu aprendi / próximos passos

- Serverless: não há servidor para gerenciar; a Lambda só roda quando recebe um evento.
- Separar validação (Lambda) de armazenamento (S3) deixa o pipeline mais simples de testar.
- Ciclo de vida no S3 reduz custo: dado antigo vai para o Glacier.
- Próximos passos: ligar a Lambda de verdade ao S3 com boto3, e criar o dashboard no CloudWatch.

## Autora

Rayanne da Silva Rosa Fernandes — Engenheira de Dados Júnior
LinkedIn: linkedin.com/in/rayannerosacloud — GitHub: github.com/rayanne071109-ship-it
