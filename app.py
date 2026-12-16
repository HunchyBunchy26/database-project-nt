import os

from flask import Flask, render_template
from models import db, Customer, Car, Booking, Payment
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
    return render_template('index.html')

@app.route('/cars')
def cars():
    all_cars = Car.query.all()
    return render_template('cars.html', cars=all_cars)