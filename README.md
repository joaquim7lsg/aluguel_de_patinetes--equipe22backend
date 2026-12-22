# API de Aluguel de Patinetes — Equipe 22 (Programa Trilhas)

API REST desenvolvida em Django e Django REST Framework para gerenciamento de patinetes, estações, usuários e corridas, no âmbito do Programa Trilhas (FAPEMA / SECTI / Inova Maranhão).

## Integrantes e papéis

| Integrante | Papel |
|---|---|
| Joaquim Lourenço da Silva Gonçalves | Liderança, arquitetura e integração |
| Marlyson Sousa Pereira | Modelagem, serializers, admin e testes |
| Rômulo Marinho Mendes | Views, rotas, regras de negócio e merges |
| Eduane Silva da Conceição | Documentação e revisão do README |
| Naira Vitória Rosa Costa | Testes no Postman e relatórios de qualidade |

## Estrutura do projeto

- `aluguelpatinetes/config/`: configurações do projeto Django (`pt-br`, `America/Sao_Paulo`, prefixo `/api/`).
- `aluguelpatinetes/patinetes/`: app principal (`models.py`, `serializers.py`, `views.py`, `urls.py`, `admin.py`, `tests.py`).
- `aluguelpatinetes/docker-compose.yml` e `.env.example`: configuração de ambiente e banco MySQL.
- `relatorios/`: coleção do Postman (`API Patinetes- Testes de Qualidade - Equipe 22.postman_collection`) e `Relatório_testes.md`.
- `requirements.txt`: dependências do projeto.

## Instalação e execução

1. Clonar o repositório:

```bash
git clone [https://github.com/joaquim7lsg/aluguel_de_patinetes--equipe22backend.git](https://github.com/joaquim7lsg/aluguel_de_patinetes--equipe22backend.git)
cd aluguel_de_patinetes--equipe22backend
```

2. Criar e ativar o ambiente virtual:

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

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
```

6. Criar usuário administrativo (opcional, para acessar o `/admin/`):

```bash
python manage.py createsuperuser
```

7. Subir o servidor:

```bash
python manage.py runserver
```

8. Executar os testes automatizados:

```bash
python manage.py test
```

## Endpoints principais

| Método | Rota | Descrição |
|---|---|---|
| `GET` | `/api/patinetes/` | Lista patinetes (suporta `?em_uso=` e `?bateria_minima=`) |
| `POST` | `/api/patinetes/` | Cadastra um patinete |
| `GET` | `/api/patinetes/{id}/` | Detalha um patinete |
| `PUT` | `/api/patinetes/{id}/` | Atualiza todos os campos do patinete |
| `PATCH` | `/api/patinetes/{id}/` | Atualiza campos específicos do patinete |
| `DELETE` | `/api/patinetes/{id}/` | Remove um patinete |
| `GET` | `/api/patinetes/resumo/` | Retorna quantidade em uso e média de bateria |
| `POST` | `/api/patinetes/{id}/iniciar_corrida/` | Inicia corrida (`em_uso=true`) |
| `POST` | `/api/patinetes/{id}/finalizar_corrida/` | Finaliza corrida ativa (`em_uso=false`) |
| `GET/POST/...` | `/api/estacoes/`, `/api/usuarios/`, `/api/corridas/` | Recursos gerenciados pelo router |

## Exemplos de requisição e resposta

### Listar patinetes (`GET /api/patinetes/?em_uso=false&bateria_minima=20`)

Resposta `200 OK`:

```json
[
  {
    "id": 1,
    "codigo": "P01",
    "modelo": "Xiaomi Pro 2",
    "bateria_percentual": 85,
    "em_uso": false,
    "localizacao": "Centro",
    "total_km": 12.5,
    "data_cadastro": "2026-12-04T12:00:00-03:00"
  }
]
```

### Detalhar patinete (`GET /api/patinetes/1/`)

Resposta `200 OK`:

```json
{
  "id": 1,
  "codigo": "P01",
  "modelo": "Xiaomi Pro 2",
  "bateria_percentual": 85,
  "em_uso": false,
  "localizacao": "Centro",
  "total_km": 12.5,
  "data_cadastro": "2026-12-04T12:00:00-03:00"
}
```

### Cadastrar patinete (`POST /api/patinetes/`)

Requisição:

```json
{
  "codigo": " p01 ",
  "modelo": "Xiaomi Pro 2",
  "bateria_percentual": 90,
  "em_uso": false,
  "localizacao": "Lagoa",
  "total_km": 0
}
```

Resposta `201 Created`:

```json
{
  "id": 2,
  "codigo": "P01",
  "modelo": "Xiaomi Pro 2",
  "bateria_percentual": 90,
  "em_uso": false,
  "localizacao": "Lagoa",
  "total_km": 0,
  "data_cadastro": "2026-12-04T12:05:00-03:00"
}
```

### Atualizar patinete (`PUT /api/patinetes/1/` e `PATCH /api/patinetes/1/`)

Requisição (`PATCH`):

```json
{
  "localizacao": "Renascença"
}
```

Resposta `200 OK`:

```json
{
  "id": 1,
  "codigo": "P01",
  "modelo": "Xiaomi Pro 2",
  "bateria_percentual": 85,
  "em_uso": false,
  "localizacao": "Renascença",
  "total_km": 12.5,
  "data_cadastro": "2026-12-04T12:00:00-03:00"
}
```

### Remover patinete (`DELETE /api/patinetes/1/`)

Resposta `204 No Content`.

### Resumo (`GET /api/patinetes/resumo/`)

Resposta `200 OK`:

```json
{
  "quantidade_em_uso": 1,
  "media_bateria_em_uso": 78.0
}
```

### Iniciar e finalizar corrida (`POST /api/patinetes/1/iniciar_corrida/` e `POST /api/patinetes/1/finalizar_corrida/`)

Resposta `200 OK` na abertura/encerramento válido, `409 Conflict` quando há conflito de estado/corrida e `404 Not Found` quando o registro não existe.

### Respostas de erro comuns

- `400 Bad Request`: validação falhou (ex.: bateria fora de 0–100, código duplicado ou parâmetro de filtro inválido).
- `404 Not Found`: registro inexistente.
- `409 Conflict`: conflito de regra de negócio na corrida.

## Evidências e testes

A coleção do Postman (`API Patinetes- Testes de Qualidade - Equipe 22.postman_collection`) e o `Relatório_testes.md` estão em `relatorios/`.