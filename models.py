from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# 1. Company
class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    owner = db.Column(db.String(100))
    address = db.Column(db.Text)
    contact = db.Column(db.String(20))
    email = db.Column(db.String(100)) 
    gstin = db.Column(db.String(20))
    logo = db.Column(db.String(255))

# 2. Event Category
class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)

# 3. Customer
class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    address = db.Column(db.Text)
    mobile = db.Column(db.String(20))
    email = db.Column(db.String(100))
    alt_contact = db.Column(db.String(20))
    gstin = db.Column(db.String(20))

# 4. Booking
class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_date = db.Column(db.Date, default=datetime.utcnow)
    customer_id = db.Column(db.Integer, db.ForeignKey('customer.id'))
    event_name = db.Column(db.String(150))
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'))
    event_date = db.Column(db.Date)
    start_time = db.Column(db.String(20))
    end_time = db.Column(db.String(20))
    guests = db.Column(db.Integer)
    venue_name = db.Column(db.String(150))
    event_address = db.Column(db.Text)
    description = db.Column(db.Text)
    status = db.Column(db.String(50), default='Pending')

    customer = db.relationship('Customer')
    category = db.relationship('Category')

# 5. Venue
class Venue(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    venue_type = db.Column(db.String(80))
    address = db.Column(db.Text)
    contact_person = db.Column(db.String(100))
    mobile = db.Column(db.String(20))
    capacity = db.Column(db.Integer)
    rental = db.Column(db.Float)
    availability = db.Column(db.String(50), default='Available')

# 6. Service
class Service(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(100))
    description = db.Column(db.Text)
    unit = db.Column(db.String(30))
    rate = db.Column(db.Float)
    gst = db.Column(db.Float, default=18)
    availability = db.Column(db.String(50), default='Available')

# 7. Event Service Booking
class ServiceBooking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('booking.id'))
    service_id = db.Column(db.Integer, db.ForeignKey('service.id'))
    quantity = db.Column(db.Integer, default=1)
    rate = db.Column(db.Float)
    discount = db.Column(db.Float, default=0)
    gst = db.Column(db.Float, default=0)
    total = db.Column(db.Float)

    service = db.relationship('Service')

# 8. Staff
class Staff(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    designation = db.Column(db.String(80))
    mobile = db.Column(db.String(20))
    address = db.Column(db.Text)
    joining_date = db.Column(db.Date)
    salary = db.Column(db.Float)
    availability = db.Column(db.String(50), default='Available')

# 9. Supplier
class Supplier(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    company_name = db.Column(db.String(150))
    address = db.Column(db.Text)
    mobile = db.Column(db.String(20))
    email = db.Column(db.String(100))
    gstin = db.Column(db.String(20))
    supplier_type = db.Column(db.String(80))

# 10. Equipment
class Equipment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(80))
    quantity = db.Column(db.Integer)
    rent_per_day = db.Column(db.Float)
    available_qty = db.Column(db.Integer)
    condition = db.Column(db.String(50))
    remarks = db.Column(db.Text)

# 11. Payment
class Payment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('booking.id'))
    customer_name = db.Column(db.String(100))
    payment_date = db.Column(db.Date, default=datetime.utcnow)
    total_amount = db.Column(db.Float)
    advance = db.Column(db.Float, default=0)
    paid = db.Column(db.Float, default=0)
    due = db.Column(db.Float, default=0)
    mode = db.Column(db.String(30))
    transaction_id = db.Column(db.String(100))
    status = db.Column(db.String(30), default='Pending')

# 12. Expense
class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    booking_id = db.Column(db.Integer, db.ForeignKey('booking.id'))
    expense_date = db.Column(db.Date, default=datetime.utcnow)
    category = db.Column(db.String(80))
    description = db.Column(db.Text)
    amount = db.Column(db.Float)
    mode = db.Column(db.String(30))
    remarks = db.Column(db.Text)

# 13. Invoice
class Invoice(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    invoice_no = db.Column(db.String(50), unique=True)
    invoice_date = db.Column(db.Date, default=datetime.utcnow)
    booking_id = db.Column(db.Integer, db.ForeignKey('booking.id'))
    customer_name = db.Column(db.String(100))
    event_name = db.Column(db.String(150))
    service_charges = db.Column(db.Float, default=0)
    venue_charges = db.Column(db.Float, default=0)
    equipment_charges = db.Column(db.Float, default=0)
    discount = db.Column(db.Float, default=0)
    gst = db.Column(db.Float, default=0)
    grand_total = db.Column(db.Float, default=0)
    paid = db.Column(db.Float, default=0)
    due = db.Column(db.Float, default=0)

# 14. User
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    user_type = db.Column(db.String(30), default='Staff')
    status = db.Column(db.String(30), default='Active')