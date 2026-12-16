from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Customer(db.Model):
    __tablename__ = 'customers'

    customer_id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(30), nullable=False)
    last_name = db.Column(db.String(30), nullable=False)
    email = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    address = db.Column(db.String(255))
    bookings = db.relationship('Booking', backref='customer', lazy=True)
    
class Car(db.Model):
    __tablename__ = 'cars'

    car_id = db.Column(db.Integer, primary_key=True)
    make_model = db.Column(db.String(60), nullable=False)
    registration = db.Column(db.String, unique=True, nullable=False)
    daily_rate = db.Column(db.Numeric(8, 2), nullable=False)
    availability_status = db.Column(db.String, nullable=False)
    bookings = db.relationship('Booking', backref='car', lazy=True)
    
class Booking(db.Model):
    __tablename__ = 'bookings'

    booking_id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(
        db.Integer,
        db.ForeignKey('customers.customer_id'),
        nullable=False
    )
    car_id = db.Column(
        db.Integer,
        db.ForeignKey('cars.car_id'),
        nullable=False
    )
    booking_date = db.Column(db.Date, nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    collection_date = db.Column(db.Date)
    actual_return_date = db.Column(db.Date)
    status = db.Column(db.String(20), nullable=False)
    payments = db.relationship('Payment', backref='booking', lazy=True)
    
class Payment(db.Model):
    __tablename__ = 'payments'

    payment_id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(
        db.Integer,
        db.ForeignKey('bookings.booking_id'),
        nullable=False
    )
    payment_date = db.Column(db.Date, nullable=False)
    amount = db.Column(db.Numeric(8, 2), nullable=False)
    payment_method = db.Column(db.String(30), nullable=False)
    status = db.Column(db.String(20), nullable=False)
