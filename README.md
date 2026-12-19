### Pick&Go Car Rentals

## Project Overview

Pick&Go Car Rentals is a database-driven web application developed to manage the daily operations of a car rental business.

The application allows users to manage vehicles and customer records, create and manage bookings, and record customer payments. It provides a simple and user-friendly interface for accessing and maintaining rental information.

The project was developed using Python, Flask, PostgreSQL, SQLAlchemy, HTML and CSS, with the aim of demonstrating database design, CRUD operations and the integration of a relational database with a Flask web application.


## Features

# Vehicle Management

* View all registered vehicles.
* Add new vehicles.
* Edit existing vehicle details.
* Delete vehicles, subject to booking restrictions.
* Track vehicle availability, including Available and Rented statuses.

# Customer Management

* View customer records.
* Add new customers.
* Edit customer information.
* Delete customers, subject to existing booking restrictions.

# Booking Management

* Create new customer bookings.
* Select available vehicles and registered customers.
* Validate rental dates and prevent overlapping bookings.
* Record payments before confirming bookings.
* Record vehicle collection and return dates.
* Track booking statuses: Awaiting Payment, Confirmed, Active, Completed and Cancelled.

# Payment Management

* Record customer payments against bookings.
* Automatically calculate rental costs based on the vehicle's daily rate and rental duration.
* View recorded payment details.
* Store payment date, amount, payment method and status.

# User Interface

* Responsive layout for desktop and mobile devices.
* Consistent navigation and styling.
* Feedback messages for successful actions and validation errors.


## Technologies Used

* Technology
* Purpose
* Python
* Main programming language
* Flask
* Web application framework
* PostgreSQL
* Relational database
* SQLAlchemy
* Database management and ORM
* HTML5
* Web page structure
* CSS3
* Styling and responsive layout
* Jinja2
* Dynamic HTML templates
* Render
* Application hosting and deployment
* Git & GitHub
* Version control and source code management


## Database Design

The application uses a relational database consisting of four main tables:

* Cars – Stores vehicle information, including make, model, registration, daily rental rate and availability status.

* Customers – Stores customer details.

* Bookings – Stores rental booking information, including the customer, vehicle, booking dates, collection date, return date and booking status.

* Payments – Stores payment information associated with each booking, including payment date, amount, payment method and payment status.

# Database Relationships

* One customer can have multiple bookings.
* One car can be associated with multiple bookings over time.
* Each booking belongs to one customer and one car.
* Each booking can have an associated payment record.

Primary keys uniquely identify records, while foreign keys establish relationships between the tables and maintain referential integrity.


## Project Structure

database-project
* __pycache
* .venv
* instance
    * neondb.db
* static
    * css
        * style.css
    * js
        * script.js
* templates
    * add_booking.html
    * add_car.html
    * add_customer.html
    * add_payment.html
    * base.html
    * bookings.html
    * cars.html
    * customers.html
    * edit_booking.html
    * edit_car.html
    * edit_customer.html
    * index.html
    * payments.html
* .env
* .gitignore
* app.py
* db.py
* models.py
* pyproject.toml
* README.md
* requirements.txt
* seed.py
* uv.lock


## Installation and Setup

# Prerequisites

Before running the application, ensure that the following are installed:

* Python 3
* pip
* Git
* PostgreSQL

# Setup Instructions

1. Clone the project repository:

    git clone https://github.com/HunchyBunchy26/database-project-nt.git 

2. Navigate into the project folder:

    cd PickGo

3. Create and activate a virtual environment:

    python -m venv venv

4. Install the required dependencies:

    pip install -r requirements.txt

5. Configure the required environment variables, including the database connection URL and Flask secret key.

6. Run the Flask application:

    flask run

7. Open the application in your browser at:

    http://127.0.0.1:5000



## Deployment

The Pick&Go Car Rentals application is deployed using Render, which hosts the Flask web application.

The application is designed to use Neon as its hosted PostgreSQL database provider. Neon provides the PostgreSQL database used to store and manage the application's data.

The database connection is configured through the DATABASE_URL environment variable, allowing the application to connect to the hosted database without exposing credentials in the source code.

For deployment, the application dependencies are listed in requirements.txt, allowing Render to install the required Python packages.

# Deployment Considerations

* Render is used to host the Flask web application.
* Neon provides the hosted PostgreSQL database.
* Environment variables are used to store sensitive configuration values.
* Database credentials are not hardcoded into the application.
* SQLAlchemy manages database interactions.
* The database connection must be correctly configured in the hosting environment.
* The deployed application should be tested to ensure that data is stored and retrieved correctly.


# Code Quality and Best Practices

The application was developed with an emphasis on readability, organisation and maintainability.
* Flask routes are organised into logical sections according to application functionality.
* Database models are defined separately in models.py.
* SQLAlchemy is used for database queries and interactions.
* Input validation is implemented to prevent invalid or inconsistent data.
* Database relationships are managed using primary and foreign keys.
* Reusable HTML templates and shared CSS styling help maintain a consistent user interface.
* Environment variables are used to manage sensitive configuration settings.
* Git and GitHub are used for version control throughout development.


## Testing

The application was tested throughout development to ensure that its main features worked as expected.

# Testing included:

* Creating, viewing, editing and deleting vehicle records.
* Creating, viewing, editing and deleting customer records.
* Creating bookings and validating rental dates.
* Preventing overlapping bookings for the same vehicle.
* Recording payments and automatically calculating rental costs.
* Updating booking statuses when vehicles are collected, returned or bookings are cancelled.
* Checking restrictions on editing and deleting records.
* Testing navigation, form validation and feedback messages.
* Checking the application's layout on desktop and mobile devices.
* The application was also deployed to Render and tested through its hosted web address.


## Project Links

* Live Application: https://database-project-nt.onrender.com

* GitHub Repository: https://github.com/HunchyBunchy26/database-project-nt.git

## Developer Notes

This Project was built with an assistance of previous online and self-paces video classes in Database Module. Additional assistance was also explored using AI which provides a detailed explanation and examples for extended knowledge.