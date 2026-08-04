# Desenvolvimento web com flask

Aplicação Flask desenvolvida para a atividade da disciplina PTBDSWS (Desenvolvimento Web Servidor),
hospedada em [matheusquadros.pythonanywhere.com](https://matheusquadros.pythonanywhere.com/), seguindo
o modelo de referência [teixeif.pythonanywhere.com](https://teixeif.pythonanywhere.com/).

## Rotas implementadas (`hello.py`)

| Rota | Descrição |
|---|---|
| `/` | Hello World! + h2 "Disciplina PTBDSWS", HTML cru |
| `/user/<name>` | Recebe o nome como parâmetro na URL e devolve `Hello, <name>!` |
| `/contextorequisicao` | Exibe o User-Agent do navegador (contexto da requisição) |
| `/codigostatusdiferente` | Retorna `<p>Bad request</p>` com status HTTP 400 |
| `/objetoresposta` | Retorna `<h1>This document carries a cookie!</h1>` e envia um cookie |
| `/redirecionamento` | Redireciona para https://ptb.ifsp.edu.br/ |
| `/abortar` | Aborta a requisição com 404 (página padrão "Not Found" do Flask) |

## Dependências

Nenhuma dependência extra além do Flask, que já consta no seu `pip freeze` do virtualenv do
PythonAnywhere. Não é necessário `pip install` de nada além disso.

## Deploy no PythonAnywhere

1. Faça upload/clone deste repositório no diretório do seu projeto no PythonAnywhere (via `change_repo.sh`
   ou `git clone`).
2. No console Bash do PythonAnywhere, dentro da pasta do projeto:
   ```bash
   chmod 777 change_repo.sh
   ./change_repo.sh <URL_DO_SEU_REPOSITORIO_GITHUB>
   ```
   Isso remove o `origin` atual, adiciona o novo, faz `fetch`, `reset --hard origin/main`,
   configura o upstream e dá `pull`.
3. Garanta que o arquivo WSGI da sua Web App (aba **Web** > **WSGI configuration file**) aponte
   para o `hello.py` deste repositório, por exemplo:
   ```python
   import sys
   path = '/home/matheusquadros/mysite'  # ajuste para o caminho real do seu projeto
   if path not in sys.path:
       sys.path.append(path)

   from hello import app as application
   ```
4. Clique em **Reload** na aba **Web** do PythonAnywhere para aplicar as mudanças.

## Arquivos

- `hello.py` — aplicação Flask com todas as rotas da atividade.
- `flask_app.py` — arquivo padrão gerado pelo PythonAnywhere (não usado pela atividade, mantido por
  compatibilidade com o template inicial).
- `change_repo.sh` — script para trocar o remoto `origin` e sincronizar o projeto local do
  PythonAnywhere com o repositório do GitHub.
- `.gitignore` — ignora arquivos `.pyc`, `__pycache__/` e `venv/`.
