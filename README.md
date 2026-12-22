# Aluguel de Patinetes - Equipe 22

Projeto back-end feito em Python com Django e Django REST Framework para gerenciar o aluguel de patinetes elétricos, estações, usuários e corridas.

## Equipe

- Eduane Silva da Conceição - Documentação (README.md) e organização do repositório
- Joaquim Lourenço - Liderança, integração do repositório e revisão geral
- Rômulo Marinho Mendes - Views, filtros, ação iniciar_corrida e rota resumo
- Marlyson Sousa Pereira - Models (Patinete, Estacao, Usuario, Corrida), serializers, migrations e Django Admin
- Naira Vitória Rosa Costa - Testes, coleção no Postman e relatório de qualidade

## Tecnologias

- Python 3
- Django 6.1.3
- Django REST Framework
- MySQL

## Como rodar o projeto

1. Clonar o repositório e entrar na pasta:
git clone https://github.com/joaquim7lsg/aluguel_de_patinetes--equipe22backend.git
cd aluguel_de_patinetes--equipe22backend

2. Criar e ativar o ambiente virtual:
python -m venv venv
Windows (PowerShell):
.\venv\Scripts\Activate.ps1
Linux/Mac:
source venv/bin/activate

3. Instalar as dependências:
pip install -r requirements.txt

4. Preparar as variáveis de ambiente:
Na raiz do repositório, copie o exemplo:
Windows (PowerShell):
Copy-Item aluguelpatinetes\.env.example aluguelpatinetes\.env
Linux/Mac:
cp aluguelpatinetes/.env.example aluguelpatinetes/.env

Gere uma chave secreta:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

No Windows, também é possível usar `py -3 -c` no lugar de `python -c`.
Copie o valor gerado para `SECRET_KEY` no arquivo `aluguelpatinetes/.env`, substituindo o placeholder. Não compartilhe nem versione esse arquivo. Configure também as credenciais do MySQL no `.env` e deixe o servidor MySQL em execução.

5. Rodar as migrations e subir o servidor:
cd aluguelpatinetes
python manage.py migrate
python manage.py runserver

A API vai rodar em http://127.0.0.1:8000/api/ e o painel administrativo em http://127.0.0.1:8000/admin/.

## Modelos de Dados

### Estacao
- nome: nome da estação (até 80 caracteres)
- endereco: endereço da estação (até 200 caracteres)
- capacidade: quantidade máxima de patinetes (inteiro positivo)
- ativa: booleano (True por padrão)

### Patinete
- codigo: texto único (até 20 caracteres, padronizado em maiúsculo e sem espaços extras)
- modelo: modelo do patinete (até 100 caracteres)
- bateria_percentual: inteiro de 0 a 100 (padrão 100)
- em_uso: booleano (False por padrão)
- estacao: chave estrangeira opcional (ForeignKey) vinculada a Estacao (null=True, blank=True, on_delete=SET_NULL)
- total_km: quilometragem rodada (decimal, padrão 0)
- data_cadastro: data e hora preenchidas automaticamente

### Usuario
- nome: nome completo do usuário (até 120 caracteres)
- email: e-mail único
- cpf: CPF único (11 dígitos)
- saldo: saldo disponível (decimal, padrão 0)

### Corrida
- patinete: chave estrangeira (ForeignKey) vinculada a Patinete (on_delete=PROTECT)
- usuario: chave estrangeira (ForeignKey) vinculada a Usuario (on_delete=PROTECT)
- inicio: data e hora de início da corrida (padrão timezone.now)
- fim: data e hora de término da corrida (null=True, blank=True)
- distancia_km: distância percorrida em km (decimal, padrão 0)
- valor: valor total da corrida (decimal, padrão 0)

## Painel Administrativo (Django Admin)

Os modelos Estacao, Patinete, Usuario e Corrida estão registrados no Django Admin (/admin/) com listagem, filtros e busca configurados (incluindo data_cadastro como somente leitura e paginação de 20 itens em Patinete).

## Endpoints da API

| Método | Endpoint | Descrição | Status |
| :--- | :--- | :--- | :--- |
| GET | /api/patinetes/ | Lista os patinetes (filtros: ?em_uso=, ?bateria_minima= e ?estacao=) | 200 OK |
| POST | /api/patinetes/ | Cadastra um patinete novo | 201 Created / 400 |
| GET | /api/patinetes/{id}/ | Busca um patinete pelo id | 200 OK / 404 |
| PUT | /api/patinetes/{id}/ | Atualiza todos os campos do patinete | 200 OK / 400 / 404 |
| PATCH | /api/patinetes/{id}/ | Atualiza parcialmente o patinete | 200 OK / 400 / 404 |
| DELETE | /api/patinetes/{id}/ | Remove um patinete (409 se houver corrida vinculada) | 204 No Content / 404 / 409 |
| GET / POST | /api/patinetes/{id}/iniciar_corrida/ | Inicia corrida (em_uso = True) se livre e bateria >= 15% | 200 OK / 409 Conflict |
| GET | /api/patinetes/resumo/ | Retorna total em uso e média de bateria dos que estão em uso | 200 OK |
| GET / POST | /api/estacoes/ | Lista ou cadastra estações | 200 OK / 201 Created / 400 |
| GET / PUT / PATCH / DELETE | /api/estacoes/{id}/ | Consulta, atualiza ou remove uma estação | 200 OK / 204 / 400 / 404 |
| GET / POST | /api/usuarios/ | Lista ou cadastra usuários | 200 OK / 201 Created / 400 |
| GET / PUT / PATCH / DELETE | /api/usuarios/{id}/ | Consulta, atualiza ou remove um usuário (409 se houver corrida vinculada) | 200 OK / 204 / 400 / 404 / 409 |
| GET / POST | /api/corridas/ | Lista ou cadastra corridas | 200 OK / 201 Created / 400 |
| GET / PUT / PATCH / DELETE | /api/corridas/{id}/ | Consulta, atualiza ou remove uma corrida | 200 OK / 204 / 400 / 404 |

## Exemplos de uso

Criar estação (POST /api/estacoes/):
{
  "nome": "Estação Centro",
  "endereco": "Av. Principal, 100",
  "capacidade": 15,
  "ativa": true
}

Criar patinete (POST /api/patinetes/):
{
  "codigo": "PAT001",
  "modelo": "Xiaomi M365",
  "bateria_percentual": 80,
  "em_uso": false,
  "estacao": 1,
  "total_km": "0.0"
}

Criar usuário (POST /api/usuarios/):
{
  "nome": "Maria Silva",
  "email": "maria@exemplo.com",
  "cpf": "12345678901",
  "saldo": "50.00"
}

Criar corrida (POST /api/corridas/):
{
  "patinete": 1,
  "usuario": 1,
  "distancia_km": "2.50",
  "valor": "7.50"
}

Resposta do resumo (GET /api/patinetes/resumo/):
{
  "quantidade_em_uso": 1,
  "media_bateria_em_uso": 80.0
}

Nota sobre exclusão: tentar excluir um patinete ou usuário que já possui corridas vinculadas retorna status 409 Conflict.

## Testes

Para rodar os testes automatizados do Django (atualmente cobrindo PatineteModelTest e PatinetesSerializerTest):
python manage.py test patinetes

O relatório de qualidade e os arquivos de evidência também estão disponíveis no repositório para consulta e validação das rotas.