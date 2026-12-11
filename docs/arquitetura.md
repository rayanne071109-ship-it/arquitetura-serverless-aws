# Arquitetura — Serverless de Dados na AWS (em desenvolvimento)

## Visão geral

O fluxo é simples, de propósito: cada parte faz uma coisa só.

```
Cliente -> API Gateway -> Lambda -> S3 -> Lifecycle -> Glacier
                                |
                          IAM (permissões mínimas)
                          CloudWatch (logs e métricas)
```

- **API Gateway:** é a porta de entrada. Recebe o `POST /dados` e chama a Lambda. Sem ela, o cliente precisaria falar direto com a Lambda.
- **Lambda:** valida o JSON. Se faltar um campo obrigatório (`id`, `tipo`, `valor`), devolve erro 400. Se estiver válido, o dado seria salvo no S3.
- **S3:** guarda os arquivos JSON. É o armazenamento barato e durável do projeto.

## S3 Lifecycle — regras em linguagem simples

O Lifecycle move os arquivos para classes de armazenamento mais baratas conforme envelhecem. Regras previstas neste laboratório:

1. **0 a 30 dias:** os arquivos ficam em S3 Standard (acesso rápido).
2. **Depois de 30 dias:** os arquivos vão para S3 Infrequent Access (mais barato, acesso menos frequente).
3. **Depois de 90 dias:** os arquivos vão para o Glacier (arquivo, bem mais barato, acesso lento).

A ideia é: dado recente é consultado com frequência, dado antigo quase nunca — então não faz sentido pagar o preço do acesso rápido para ele.

## IAM — princípio do menor privilégio

IAM é quem diz **quem pode fazer o quê**.

- A Lambda só pode **escrever** no bucket de dados — não pode apagar o bucket nem ler outros buckets.
- Nenhum usuário humano precisa ter a chave da Lambda.
- Cada recurso tem uma política só com as permissões que ele realmente precisa. Se uma permissão não for necessária, ela não existe.

## CloudWatch — o que monitorar

O CloudWatch guarda os logs da Lambda e as métricas. O que acompanhar:

- **Invocations:** quantas vezes a Lambda foi chamada.
- **Errors:** quantas chamadas deram erro (ex.: JSON inválido).
- **Duration:** quanto tempo a Lambda demorou. Se subir muito, algo está errado.
- **Throttles:** quantas chamadas foram limitadas por falta de capacidade.
- **Logs:** cada execução deixa um registro; é lá que se procura a causa de um erro.

Um alarme simples para começar: avisar quando `Errors` for maior que zero em 5 minutos.
