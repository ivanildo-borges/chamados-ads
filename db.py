import sqlite3
from pathlib import Path
import click
from flask import current_app, g
from flask.cli import with_appcontext

# Conectar banco de dados
def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db

# fechar o banco de dados
def close_db(error=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

# executar as DDLs do banco de dados
@click.command("init_db")
@with_appcontext
def init_db_command():
    """
        Inicializar o banco de dados.
    """
    schema = Path(__file__).with_name("schema.sql").read_text()
    db = get_db() # conecta ao db
    db.executescript(schema) # executa o conteúdo do schema.sql
    db.commit() # persiste as alterações no banco de dados

# adicionar comando init-db ao CLI do Flask
def init_app(app):
    app.teardown_appcontext(close_db) # fecha o banco de dados ao final da requisição
    app.cli.add_command(init_db_command) # adiciona um comando (init-db) para que seja possível inicializar o bd pelo CLI