Relatório de Qualidade e Testes — API de Patinetes

Projeto: API de Aluguel de Patinetes
Equipe: 22
Área: Qualidade e Testes
Ferramenta: Postman
Data: 04/12/2026

1. Objetivo
Verificar o funcionamento da API de aluguel de patinetes, realizando testes nas requisições HTTP, operações de cadastro, consulta, atualização, exclusão, filtros e validações.

2. Ambiente de testes

- Ferramenta utilizada: Postman
- Framework: Django REST Framework
- Servidor local: "http://127.0.0.1:8000/"

3. Testes realizados

Teste| Método| Endpoint| Resultado
Listar patinetes| GET| "/api/patinetes/"| 200 OK
Consultar resumo| GET| "/api/patinetes/resumo/"| 200 OK
Cadastrar patinete| POST| "/api/patinetes/"| 201 Created
Cadastrar código duplicado| POST| "/api/patinetes/"| 400 Bad Request
Buscar por ID| GET| "/api/patinetes/2/"| Testado
Filtrar disponíveis| GET| "/api/patinetes/?em_uso=false"| Testado
Filtrar por bateria| GET| "/api/patinetes/?bateria_minima=50"| Testado
Atualizar parcialmente| PATCH| "/api/patinetes/1/"| 200 OK
Iniciar corrida| POST| "/api/patinetes/2/iniciar_corrida/"| 409 Conflict em tentativa posterior
Excluir patinete| DELETE| "/api/patinetes/2/"| 204 No Content
Atualizar completamente| PUT| "/api/patinetes/1/"| 200 OK
Buscar ID inexistente| GET| "/api/patinetes/9999/"| 404 Not Found
Método não permitido| DELETE| "/api/patinetes/resumo/"| 405 Method Not Allowed
Cadastrar bateria inválida| POST| "/api/patinetes/"| 400 Bad Request

4. Validações verificadas

Durante os testes, foram verificadas as seguintes validações:
- Impedimento de cadastro com código duplicado.
- Limite de percentual de bateria entre 0 e 100.
- Verificação da existência do patinete solicitado.
- Verificação do estado de uso do patinete.
- Verificação da bateria mínima para iniciar uma corrida.
- Restrição de métodos HTTP não permitidos.

5. Problemas e respostas encontrados

Durante os testes, foram observadas respostas de erro que representam situações previstas pela API:
- 400 Bad Request: cadastro com código duplicado ou bateria inválida.
- 404 Not Found: tentativa de acessar um patinete inexistente.
- 405 Method Not Allowed: utilização de método HTTP não permitido.
- 409 Conflict: tentativa de iniciar corrida em situação de conflito com o estado do patinete.
Essas respostas foram analisadas para verificar o comportamento das validações.

6. Conclusão

Os testes permitiram avaliar as principais funcionalidades da API de aluguel de patinetes, incluindo operações CRUD, filtros, ações específicas e validações.
O Postman foi utilizado para executar as requisições e verificar os códigos de resposta, contribuindo para a identificação de comportamentos esperados e possíveis problemas.

