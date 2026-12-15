import sqlite3
from pathlib import Path

import click
from flask import current_app, g
from flask.cli import with_appcontext

#conectar ao banco de dados
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row #pra forçar o sqlite retornar dicionários
    return g.db #essa linha retorna o banco de dados, que é um objeto do tipo sqlite3.Connection

#fechar o banco de dados
def close_db(error=None): #essa linha diz que o parâmetro error é opcional, caso não seja passado, ele será None
    db = g.pop("db", None) #essa linha diz que o banco de dados será removido do objeto g, e se não existir, será None

    if db is not None: 
        db.close()

#executar as DDL
@click.command("init-db")
@with_appcontext
def init_db_command():
    schema = Path(__file__).with_name("schema.sql").read_text() #essa linha lê o arquivo schema.sql e retorna o conteúdo como uma string
    #conecta no db
    db = get_db()

    #executa o conteudo do schema.sql
    db.executescript(schema) 
    db.commit() 

def init_app(app):
    app.teardown_appcontext(close_db) 
    app.cli.add_command(init_db_command) #adicionar comando para que seja possivel iniciar o bd pelo cli

 