# API de autenticacao com Supabase

Atividade pratica para configurar o Supabase, testar os comportamentos de autenticacao com Postman e documentar os resultados.

## 1. Objetivo da atividade

Criar um ambiente de autenticacao com Supabase, executar testes de cadastro, login, usuario autenticado e recuperacao de senha, registrar evidencias e publicar o projeto em um repositorio publico no GitHub.

## 2. Tecnologias utilizadas

- Supabase Auth
- Python 3.11+
- FastAPI
- Uvicorn
- HTTPX
- Postman
- Pytest
- Git/GitHub

## 3. Estrutura do repositorio

```text
app/
  config.py
  main.py
  models.py
  supabase.py
tests/
  test_auth_api.py
postman/
  Supabase-Auth.postman_collection.json
.env.example
requirements.txt
README.md
```

## 4. Configuracao do Supabase

1. Crie uma conta em <https://supabase.com>.
2. Crie um projeto com um nome identificavel, por exemplo `atividade-autenticacao`.
3. Aguarde a conclusao da criacao do projeto.
4. Acesse **Project Settings > API**.
5. Copie:
   - Project URL;
   - chave publica `anon`.
6. Em **Authentication > Providers**, mantenha o provedor Email habilitado.
7. Para esta atividade, crie pelo menos um usuario valido em **Authentication > Users** ou use o endpoint de cadastro.
8. Crie um usuario de testes:
   - email: `teste@example.com`
   - senha: `Senha123!`

> Nao publique a chave `service_role`. Use apenas a chave publica `anon`.

## 5. Executar a API localmente

No PowerShell, dentro da pasta do projeto:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edite o arquivo `.env` e informe a URL e a chave anonima do projeto:

```dotenv
SUPABASE_URL=https://SEU-PROJETO.supabase.co
SUPABASE_ANON_KEY=cole-aqui-a-chave-anon-publica
APP_NAME=API de Autenticacao Supabase
```

Inicie o servidor:

```powershell
uvicorn app.main:app --reload
```

A documentacao interativa sera disponibilizada em:

- Swagger: <http://127.0.0.1:8000/docs>
- Health: <http://127.0.0.1:8000/health>

## 6. Endpoints da API

| Metodo | Endpoint | Descricao |
|---|---|---|
| GET | `/health` | Verifica se a API esta funcionando |
| POST | `/auth/register` | Cria um usuario no Supabase |
| POST | `/auth/login` | Realiza login e recebe tokens |
| GET | `/auth/me` | Consulta o usuario com Bearer token |
| POST | `/auth/recover` | Solicita recuperacao de senha |

Exemplo de cadastro:

```json
{
  "email": "teste@example.com",
  "password": "Senha123!"
}
```

Exemplo de header para `/auth/me`:

```text
Authorization: Bearer SEU_ACCESS_TOKEN
```

## 7. Configuracao do Postman

1. Importe `postman/Supabase-Auth.postman_collection.json`.
2. Na aba Variables da colecao, configure:
   - `base_url`: `http://127.0.0.1:8000`
   - `supabase_url`: URL do projeto Supabase
   - `supabase_anon_key`: chave anonima
   - `test_email`: email de teste
   - `test_password`: senha de teste
3. Execute primeiro a requisicao **Health**.
4. Execute **Registrar usuario**.
5. Execute **Login**; o `access_token` sera salvo automaticamente.
6. Execute **Usuario autenticado**.
7. Execute **Recuperar senha**.
8. Repita os testes na pasta **Supabase direto** para validar diretamente os endpoints do Supabase.

## 8. Plano e registro dos testes

| ID | Cenario | Dados utilizados | Resultado esperado | Resultado obtido | Status | Evidencias |
|---|---|---|---|---|---|---|
| CT-01 | API disponivel | GET `/health` | HTTP 200 e status `ok` | Preencher apos executar | Aprovado/Reprovado | Captura de tela |
| CT-02 | Cadastro valido | Email e senha validos | Usuario criado; HTTP 200/201 | Preencher apos executar | Aprovado/Reprovado | Captura de tela |
| CT-03 | Login valido | Usuario criado | HTTP 200 e access token | Preencher apos executar | Aprovado/Reprovado | Captura de tela |
| CT-04 | Usuario autenticado | Bearer token valido | HTTP 200 e dados do usuario | Preencher apos executar | Aprovado/Reprovado | Captura de tela |
| CT-05 | Recuperacao valida | Email cadastrado | HTTP 200 e requisicao aceita | Preencher apos executar | Aprovado/Reprovado | Captura de tela |
| CT-06 | Cadastro invalido | Senha menor que 6 caracteres | HTTP 422 | Preencher apos executar | Aprovado/Reprovado | Captura de tela |
| CT-07 | Login invalido | Senha incorreta | HTTP 400/401 | Preencher apos executar | Aprovado/Reprovado | Captura de tela |
| CT-08 | Token invalido | Token incorreto ou ausente | HTTP 401 | Preencher apos executar | Aprovado/Reprovado | Captura de tela |

### Casos observados

- Usuarios inexistentes nao devem realizar login.
- Senhas devem atender a regra de tamanho minimo da API.
- Credenciais incorretas devem ser recusadas pelo Supabase.
- Um Bearer token valido e obrigatorio para consultar o usuario.
- Mensagens de recuperacao nao devem confirmar publicamente se um email existe.

## 9. Testes automatizados

Execute:

```powershell
pytest -v
```

Os testes cobrem status da API, cadastro, login, recuperacao e consulta do usuario autenticado.

## 10. Evidencias obrigatorias

Inclua no repositorio ou no README links para capturas que demonstrem:

- projeto criado no Supabase;
- email autenticacao habilitado;
- usuario de testes criado;
- requisicao de registro no Postman;
- requisicao de login no Postman;
- resposta com access token;
- consulta do usuario autenticado;
- recuperacao de senha;
- resultados dos testes e status HTTP;
- suite automatizada executada.

## 11. Publicacao no GitHub

Execute no PowerShell, dentro da pasta do projeto:

```powershell
git init
git add .
git commit -m "Implementa API de autenticacao com Supabase"
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
git push -u origin main
```

O repositorio deve ser publico. Nao adicione `.env` ao Git.

## 12. Entrega

A entrega final deve conter:

- link do repositorio GitHub publico;
- README completo;
- colecao Postman exportada;
- evidencias das execucoes;
- resultados dos testes;
- conclusao dos cenarios positivos e negativos.
