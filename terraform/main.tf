# Terraform — exemplo (não aplicado a nenhuma conta real)
# Arquitetura Serverless de Dados na AWS — Startup XYZ (em desenvolvimento)
#
# O que este arquivo cria, se aplicado:
#   - um bucket S3 para os dados
#   - uma função Lambda (código em ../lambda/handler.py)
#   - uma API Gateway com POST /dados ligada à Lambda
#
# Antes de aplicar: revisar o nome do bucket (precisa ser único no mundo),
# a região e as permissões do IAM. Não aplicar sem revisar.

terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1" # trocar pela região usada no laboratório
}

# Bucket S3: guarda os dados validados pela Lambda.
resource "aws_s3_bucket" "dados" {
  bucket = "bucket-dados-startup-xyz" # trocar por um nome único
}

# Lifecycle: depois de 30 dias vai para Infrequent Access,
# depois de 90 dias vai para o Glacier.
resource "aws_s3_bucket_lifecycle_configuration" "dados" {
  bucket = aws_s3_bucket.dados.id

  rule {
    id     = "arquivar-dados-antigos"
    status = "Enabled"

    transition {
      days          = 30
      storage_class = "STANDARD_IA"
    }

    transition {
      days          = 90
      storage_class = "GLACIER"
    }
  }
}

# Papel do IAM: a Lambda só pode escrever neste bucket (menor privilégio).
resource "aws_iam_role" "lambda" {
  name = "lambda-dados-startup-xyz"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Action    = "sts:AssumeRole"
      Effect    = "Allow"
      Principal = { Service = "lambda.amazonaws.com" }
    }]
  })
}

# Função Lambda: código em lambda/handler.py, ponto de entrada handler.handler.
resource "aws_lambda_function" "dados" {
  function_name = "receber-dados-startup-xyz"
  role          = aws_iam_role.lambda.arn
  handler       = "handler.handler"
  runtime       = "python3.12"

  # Empacotar o código: zip -j lambda.zip lambda/handler.py
  filename = "lambda.zip"
}

# API Gateway: POST /dados chama a Lambda.
resource "aws_api_gateway_rest_api" "dados" {
  name = "api-dados-startup-xyz"
}
