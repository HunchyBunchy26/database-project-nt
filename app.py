import os

from flask import Flask
from models import db, Customer, Car, Booking, Payment
from sqlalchemy import text
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)


database_url = os.environ.get('DATABASE_URL')

if database_url:
    app.config['SQLALCHEMY_DATABASE_URI'] = database_url
else:
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///neondb.db'

app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db.init_app(app)


@app.route('/')
def home():
    return 'Pick&Go Car Rental'

@app.route('/test-db')
def test_db():
    try:
        with db.engine.connect() as connection:
            result = connection.execute(text('SELECT 1'))
            return f'Database connected! Result: {result.scalar()}'

    except Exception as e:
        return f'Database connection failed: {e}', 500
    
@app.route('/database-info')
def database_info():
    return f'Connected database: {db.engine.url}'