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
