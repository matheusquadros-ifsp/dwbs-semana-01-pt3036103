# A very simple Flask Hello World app for you to get started with...
from flask import Flask, request, make_response, redirect, abort

app = Flask(__name__)


# https://matheusquadros.pythonanywhere.com/
# Root. Bem simples, HTML cru, só com h1 e h2.
# Primeira atividade da disciplina PTBDSWS (Desenvolvimento Web Servidor).
@app.route('/')
def hello_world():
    return '<h1>Hello World!</h1><h2>Disciplina PTBDSWS</h2>'


# https://matheusquadros.pythonanywhere.com/user/<name>
# Recebe /Nome como parâmetro na URL e devolve Hello, Nome!
@app.route('/user/<name>')
def user(name):
    return '<h1>Hello, {}!</h1>'.format(name)


# https://matheusquadros.pythonanywhere.com/contextorequisicao
# Mostra o User-Agent do navegador, obtido a partir do contexto da requisição.
@app.route('/contextorequisicao')
def contexto_requisicao():
    user_agent = request.headers.get('User-Agent')
    return '<p>Your browser is {}.</p>'.format(user_agent)


# https://matheusquadros.pythonanywhere.com/codigostatusdiferente
# Retorna um <p> com Bad request, alterando o código de status HTTP para 400.
@app.route('/codigostatusdiferente')
def codigo_status_diferente():
    return '<p>Bad request</p>', 400


# https://matheusquadros.pythonanywhere.com/objetoresposta
# Cria explicitamente um objeto de resposta e adiciona um cookie a ele.
@app.route('/objetoresposta')
def objeto_resposta():
    resp = make_response('<h1>This document carries a cookie!</h1>')
    resp.set_cookie('answer', '42')
    return resp


# https://matheusquadros.pythonanywhere.com/redirecionamento
# Redireciona o usuário para o site do IFSP.
@app.route('/redirecionamento')
def redirecionamento():
    return redirect('https://ptb.ifsp.edu.br/')


# https://matheusquadros.pythonanywhere.com/abortar
# Aborta a requisição com o código 404, exibindo a página padrão de erro do Flask:
# "Not Found" / "The requested URL was not found on the server. If you entered
# the URL manually please check your spelling and try again."
@app.route('/abortar')
def abortar():
    abort(404)
