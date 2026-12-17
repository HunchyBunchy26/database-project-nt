import os

from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Customer, Car, Booking, Payment
from datetime import date, datetime
from decimal import Decimal, InvalidOperation
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'my-car-rental-secret')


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


# =================================================================================
# CAR MANAGEMENT 
# =================================================================================

@app.route('/cars')
def cars():
    all_cars = Car.query.all()
    return render_template('cars.html', cars=all_cars)


@app.route('/cars/add', methods=['GET', 'POST'])
def add_car():
    if request.method == 'POST':

        make_model = request.form.get('make_model', '').strip()
        registration = request.form.get('registration', '').strip().upper()
        
        try:
            daily_rate = float(request.form.get('daily_rate', ''))
        except ValueError:
            flash('Please enter a valid daily rental rate.', 'error')
            return render_template('add_car.html')
    
        if daily_rate <= 0:
            flash('Daily rental rate must be greater than zero.', 'error')
            return render_template('add_car.html')

        existing_car = Car.query.filter_by(registration=registration).first()

        if existing_car:
            flash('A car with this registration already exists.', 'error')
            return render_template('add_car.html')
    
        availability_status = request.form.get('availability_status')

        new_car = Car(
            make_model=make_model,
            registration=registration,
            daily_rate=daily_rate,
            availability_status=availability_status
        )

        db.session.add(new_car)
        db.session.commit()

        flash('Car added successfully!', 'success')

        return redirect(url_for('cars'))

    return render_template('add_car.html')

@app.route('/cars/edit/<int:car_id>', methods=['GET', 'POST'])
def edit_car(car_id):
    car = Car.query.get_or_404(car_id)
    
    if car.availability_status == 'Rented':
        flash('This car cannot be edited while it is rented out.', 'error')
        return redirect(url_for('cars', _anchor=f'car-{car.car_id}'))

    if request.method == 'POST':

        make_model = request.form.get('make_model', '').strip()
        registration = request.form.get('registration', '').strip().upper()

        try:
            daily_rate = float(request.form.get('daily_rate', ''))
        except ValueError:
            flash('Please enter a valid daily rental rate.', 'error')
            return render_template('edit_car.html', car=car)

        if daily_rate <= 0:
            flash('Daily rental rate must be greater than zero.', 'error')
            return render_template('edit_car.html', car=car)

        existing_car = Car.query.filter(
            Car.registration == registration,
            Car.car_id != car_id
        ).first()

        if existing_car:
            flash('Another car already uses this registration.', 'error')
            return render_template('edit_car.html', car=car)

        car.make_model = make_model
        car.registration = registration
        car.daily_rate = daily_rate
        car.availability_status = request.form.get('availability_status')

        db.session.commit()

        flash('Car details updated successfully!', 'success')

        return redirect(url_for('cars', _anchor=f'car-{car.car_id}'))

    return render_template('edit_car.html', car=car)

@app.route('/cars/delete/<int:car_id>', methods=['POST'])
def delete_car(car_id):
    car = Car.query.get_or_404(car_id)

    if car.availability_status == 'Rented':
        flash('This car cannot be deleted while it is rented out.', 'error')
        return redirect(url_for('cars', _anchor=f'car-{car.car_id}'))

    if car.bookings:
        flash('This car cannot be deleted because it has a booking record.', 'error')
        return redirect(url_for('cars', _anchor=f'car-{car.car_id}'))

    db.session.delete(car)
    db.session.commit()

    flash('Car deleted successfully!', 'success')

    return redirect(url_for('cars'))


# =================================================================================
# CUSTOMER MANAGEMENT 
# =================================================================================

@app.route('/customers')
def customers():
    all_customers = Customer.query.all()
    return render_template('customers.html', customers=all_customers)

@app.route('/customers/add', methods=['GET', 'POST'])
def add_customer():
    if request.method == 'POST':

        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()

        if not first_name or not last_name:
            flash('Please enter the customer first and last name.', 'error')
            return render_template('add_customer.html')

        new_customer = Customer(
            first_name=first_name,
            last_name=last_name,
            email=email or None,
            phone=phone or None,
            address=address or None
        )

        db.session.add(new_customer)
        db.session.commit()

        flash('Customer added successfully!', 'success')

        return redirect(url_for('customers', _anchor=f'customer-{new_customer.customer_id}'))

    return render_template('add_customer.html')

@app.route('/customers/edit/<int:customer_id>', methods=['GET', 'POST'])
def edit_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)

    if request.method == 'POST':

        first_name = request.form.get('first_name', '').strip()
        last_name = request.form.get('last_name', '').strip()
        email = request.form.get('email', '').strip()
        phone = request.form.get('phone', '').strip()
        address = request.form.get('address', '').strip()

        if not first_name or not last_name:
            flash('Please enter the customer first and last name.', 'error')
            return render_template('edit_customer.html', customer=customer)

        customer.first_name = first_name
        customer.last_name = last_name
        customer.email = email or None
        customer.phone = phone or None
        customer.address = address or None

        db.session.commit()

        flash('Customer details updated successfully!', 'success')

        return redirect(url_for(
            'customers',
            _anchor=f'customer-{customer.customer_id}'
        ))

    return render_template('edit_customer.html', customer=customer)

@app.route('/customers/delete/<int:customer_id>', methods=['POST'])
def delete_customer(customer_id):
    customer = Customer.query.get_or_404(customer_id)

    if customer.bookings:
        flash('This customer cannot be deleted because they have a booking record.', 'error')
        return redirect(url_for(
            'customers',
            _anchor=f'customer-{customer.customer_id}'
        ))

    db.session.delete(customer)
    db.session.commit()

    flash('Customer deleted successfully!', 'success')

    return redirect(url_for('customers'))


# =================================================================================
# BOOKING MANAGEMENT
# =================================================================================

@app.route('/bookings')
def bookings():
    all_bookings = Booking.query.all()
    return render_template('bookings.html', bookings=all_bookings)

@app.route('/bookings/add', methods=['GET', 'POST'])
def add_booking():

    all_customers = Customer.query.all()
    all_cars = Car.query.filter_by(availability_status='Available').all()

    if request.method == 'POST':

        customer_id = int(request.form.get('customer_id'))
        car_id = int(request.form.get('car_id'))
        start_date = request.form.get('start_date')
        end_date = request.form.get('end_date')
        
        
        customer = Customer.query.get(customer_id)
        car = Car.query.get(car_id)

        if not customer:
            flash('Please select a valid customer.', 'error')
            return redirect(url_for('add_booking'))

        if not car or car.availability_status != 'Available':
            flash('Please select a car that is currently available.', 'error')
            return redirect(url_for('add_booking'))
        
        
        start_date = datetime.strptime(start_date, '%Y-%m-%d').date()
        end_date = datetime.strptime(end_date, '%Y-%m-%d').date()        
        

        if start_date < date.today():
            flash('Rental start date cannot be in the past.', 'error')
            return render_template(
                'add_booking.html',
                customers=all_customers,
                cars=all_cars
            )

        if end_date <= start_date:
            flash('Rental end date must be after the start date.', 'error')
            return render_template(
                'add_booking.html',
                customers=all_customers,
                cars=all_cars
            )
            
        overlapping_booking = Booking.query.filter(
            Booking.car_id == car_id,
            Booking.status.in_([
                'Requested',
                'Awaiting Payment',
                'Confirmed',
                'Active'
            ]),
            Booking.start_date < end_date,
            Booking.end_date > start_date
        ).first()

        if overlapping_booking:
            flash('This car is already booked for some or all of these dates.', 'error')
            return render_template(
                'add_booking.html',
                customers=all_customers,
                cars=all_cars
            )

        new_booking = Booking(
            customer_id=customer_id,
            car_id=car_id,
            booking_date=date.today(),
            start_date=start_date,
            end_date=end_date,
            status='Awaiting Payment'
        )

        db.session.add(new_booking)
        db.session.commit()

        flash('Booking created successfully!', 'success')

        return redirect(url_for(
            'bookings',
            _anchor=f'booking-{new_booking.booking_id}'
        ))

    return render_template(
        'add_booking.html',
        customers=all_customers,
        cars=all_cars
    )
    
@app.route('/bookings/edit/<int:booking_id>', methods=['GET', 'POST'])
def edit_booking(booking_id):

    booking = Booking.query.get_or_404(booking_id)

    if booking.status not in ['Requested', 'Awaiting Payment']:
        flash('Only requested or confirmed bookings can be edited.', 'error')
        return redirect(url_for(
            'bookings',
            _anchor=f'booking-{booking.booking_id}'
        ))

    all_customers = Customer.query.all()

    all_cars = Car.query.filter(
        (Car.availability_status == 'Available') |
        (Car.car_id == booking.car_id)
    ).all()

    if request.method == 'POST':

        customer_id = request.form.get('customer_id', type=int)
        car_id = request.form.get('car_id', type=int)

        customer = db.session.get(Customer, customer_id)
        car = db.session.get(Car, car_id)

        if not customer:
            flash('Please select a valid customer.', 'error')
            return redirect(url_for('edit_booking', booking_id=booking_id))

        if not car or (car.availability_status != 'Available'
                       and car.car_id != booking.car_id):
            flash('Please select a car that is currently available.', 'error')
            return redirect(url_for('edit_booking', booking_id=booking_id))

        try:
            start_date = datetime.strptime(
                request.form.get('start_date', ''),
                '%Y-%m-%d'
            ).date()

            end_date = datetime.strptime(
                request.form.get('end_date', ''),
                '%Y-%m-%d'
            ).date()

        except ValueError:
            flash('Please enter valid rental dates.', 'error')
            return redirect(url_for('edit_booking', booking_id=booking_id))

        if start_date < date.today():
            flash('Rental start date cannot be in the past.', 'error')
            return redirect(url_for('edit_booking', booking_id=booking_id))

        if end_date <= start_date:
            flash('Rental end date must be after the start date.', 'error')
            return redirect(url_for('edit_booking', booking_id=booking_id))

        overlapping_booking = Booking.query.filter(
            Booking.car_id == car_id,
            Booking.booking_id != booking.booking_id,
            Booking.status.in_([
                'Requested',
                'Awaiting Payment',
                'Confirmed',
                'Active'
            ]),
            Booking.start_date < end_date,
            Booking.end_date > start_date
        ).first()

        if overlapping_booking:
            flash('This car is already booked for some or all of these dates.', 'error')
            return redirect(url_for('edit_booking', booking_id=booking_id))

        booking.customer_id = customer_id
        booking.car_id = car_id
        booking.start_date = start_date
        booking.end_date = end_date

        db.session.commit()

        flash('Booking updated successfully!', 'success')

        return redirect(url_for(
            'bookings',
            _anchor=f'booking-{booking.booking_id}'
        ))

    return render_template(
        'edit_booking.html',
        booking=booking,
        customers=all_customers,
        cars=all_cars
    )
    
@app.route('/bookings/confirm/<int:booking_id>', methods=['POST'])
def confirm_booking(booking_id):

    booking = Booking.query.get_or_404(booking_id)

    if booking.status != 'Requested':
        flash('Only requested bookings can be confirmed.', 'error')
        return redirect(url_for('bookings'))

    booking.status = 'Confirmed'

    db.session.commit()

    flash('Booking confirmed successfully!', 'success')

    return redirect(url_for(
        'bookings',
        _anchor=f'booking-{booking.booking_id}'
    ))
    
@app.route('/bookings/start/<int:booking_id>', methods=['POST'])
def start_booking(booking_id):

    booking = Booking.query.get_or_404(booking_id)

    if booking.status != 'Confirmed':
        flash('Only confirmed bookings can be marked as collected.', 'error')
        return redirect(url_for('bookings'))

    booking.status = 'Active'
    booking.collection_date = date.today()
    booking.car.availability_status = 'Rented'

    db.session.commit()

    flash('Vehicle collection recorded successfully!', 'success')

    return redirect(url_for(
        'bookings',
        _anchor=f'booking-{booking.booking_id}'
    ))
    
@app.route('/bookings/complete/<int:booking_id>', methods=['POST'])
def complete_booking(booking_id):

    booking = Booking.query.get_or_404(booking_id)

    if booking.status != 'Active':
        flash('Only active bookings can be marked as returned.', 'error')
        return redirect(url_for('bookings'))

    booking.status = 'Completed'
    booking.actual_return_date = date.today()
    booking.car.availability_status = 'Available'

    db.session.commit()

    flash('Vehicle return recorded successfully!', 'success')

    return redirect(url_for(
        'bookings',
        _anchor=f'booking-{booking.booking_id}'
    ))
    
@app.route('/bookings/cancel/<int:booking_id>', methods=['POST'])
def cancel_booking(booking_id):

    booking = Booking.query.get_or_404(booking_id)

    if booking.status not in ['Requested', 'Awaiting Payment']:
        flash('Only requested or confirmed bookings can be cancelled.', 'error')
        return redirect(url_for('bookings'))

    booking.status = 'Cancelled'

    db.session.commit()

    flash('Booking cancelled successfully!', 'success')

    return redirect(url_for(
        'bookings',
        _anchor=f'booking-{booking.booking_id}'
    ))
    
@app.route('/payments/add/<int:booking_id>', methods=['GET', 'POST'])
def record_payment(booking_id):

    booking = Booking.query.get_or_404(booking_id)

    if booking.status != 'Awaiting Payment':
        flash('Payment can only be recorded for bookings awaiting payment.', 'error')
        return redirect(url_for('bookings'))

    if booking.payments:
        flash('A payment has already been recorded for this booking.', 'error')
        return redirect(url_for('bookings'))

    if request.method == 'POST':

        payment_date = date.today()
        rental_days = (booking.end_date - booking.start_date).days
        amount = Decimal(str(booking.car.daily_rate)) * rental_days

        new_payment = Payment(
            booking_id=booking.booking_id,
            payment_date=payment_date,
            amount=amount,
            payment_method='Card',
            status='Paid'
        )

        booking.status = 'Confirmed'

        db.session.add(new_payment)
        db.session.commit()

        flash('Payment recorded and booking confirmed successfully!', 'success')

        return redirect(url_for(
            'bookings',
            _anchor=f'booking-{booking.booking_id}'
        ))

    return render_template(
        'add_payment.html',
        booking=booking
    )
    
    
# =================================================================================
# PAYMENT MANAGEMENT
# =================================================================================

@app.route('/payments')
def payments():

    all_payments = Payment.query.all()

    return render_template(
        'payments.html',
        payments=all_payments
    )
