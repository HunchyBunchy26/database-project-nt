from datetime import date

from app import app
from models import db, Car, Customer, Booking, Payment

with app.app_context():
    if Car.query.count() == 0:
    
        cars = [
            Car(
                make_model='Toyota Rav4',
                registration='241-D-12345',
                daily_rate=45.00,
                availability_status='Available'
            ),
            Car(
                make_model='Audi A3',
                registration='241-D-67890',
                daily_rate=60.00,
                availability_status='Available'
            ),
            Car(
                make_model='Audi A6',
                registration='242-D-54321',
                daily_rate=75.00,
                availability_status='Available'
            )
        ]
        db.session.add_all(cars)
        db.session.commit()
    
    if Customer.query.count() == 0:
        customers = [
            Customer(
                first_name='Tony',
                last_name='Murphy',
                email='tony.murphy@example.com',
                phone='0871234567',
                address='Dublin, Ireland'
            ),
            Customer(
                first_name='Eamonn',
                last_name='Kelly',
                email='eamonn.kelly@example.com',
                phone='0862345678',
                address='Cork, Ireland'
            ),
            Customer(
                first_name='Paul',
                last_name='Byrne',
                email='paul.byrne@example.com',
                phone='0853456789',
                address='Galway, Ireland'
            )
        ]
        db.session.add_all(customers)
        db.session.commit()
    
    if Booking.query.count() == 0:
        bookings = [
            Booking(
                customer_id=Customer.query.filter_by(email='tony.murphy@example.com').first().customer_id,
                car_id=Car.query.filter_by(registration='241-D-12345').first().car_id,
                booking_date=date.today(),
                start_date=date(2027, 1, 10),
                end_date=date(2027, 1, 13),
                status='Confirmed'
            ),
            Booking(
                customer_id=Customer.query.filter_by(email='eamonn.kelly@example.com').first().customer_id,
                car_id=Car.query.filter_by(registration='241-D-67890').first().car_id,
                booking_date=date.today(),
                start_date=date(2027, 1, 15),
                end_date=date(2027, 1, 18),
                status='Confirmed'
            ),
            Booking(
                customer_id=Customer.query.filter_by(email='paul.byrne@example.com').first().customer_id,
                car_id=Car.query.filter_by(registration='242-D-54321').first().car_id,
                booking_date=date.today(),
                start_date=date(2027, 1, 20),
                end_date=date(2027, 1, 23),
                status='Confirmed'
            )
        ]
        db.session.add_all(bookings)
        db.session.commit()
    
    if Payment.query.count() == 0:
        payments = [
            Payment(
                booking_id=Booking.query.filter_by(
                    customer_id=Customer.query.filter_by(
                        email='tony.murphy@example.com'
                    ).first().customer_id
                ).first().booking_id,
                payment_date=date.today(),
                amount=135.00,
                payment_method='Card',
                status='Paid'
            ),
            Payment(
                booking_id=Booking.query.filter_by(
                    customer_id=Customer.query.filter_by(
                        email='eamonn.kelly@example.com'
                    ).first().customer_id
                ).first().booking_id,
                payment_date=date.today(),
                amount=180.00,
                payment_method='Cash',
                status='Paid'
            ),
            Payment(
                booking_id=Booking.query.filter_by(
                    customer_id=Customer.query.filter_by(
                        email='paul.byrne@example.com'
                    ).first().customer_id
                ).first().booking_id,
                payment_date=date.today(),
                amount=225.00,
                payment_method='Card',
                status='Paid'
            )
        ]
        db.session.add_all(payments)
        db.session.commit()
    
    