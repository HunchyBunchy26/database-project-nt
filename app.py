import os

from flask import Flask

from models import db

app = Flask(__name__)  # Debug mode is on when started with `flask run --debug`

if app.debug:
    # Locally, fall back to a SQLite file in the instance/ folder
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///books.db')
else:
    # When deployed, the database must be set explicitly
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ['DATABASE_URL']

db.init_app(app)  # Connect the SQLAlchemy db object with the Flask app


@app.route('/')
def home():
    return 'Database connected'