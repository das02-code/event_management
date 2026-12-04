from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import (db, Company, Category, Customer, Booking, Venue, Service,
                    ServiceBooking, Staff, Supplier, Equipment, Payment,
                    Expense, Invoice, User)
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from functools import wraps
import os

app = Flask(__name__)
app.secret_key = "event_secret_key_change_me"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///event_management.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# ---------- Login required decorator ----------
def login_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return wrap

# ---------- LOGIN ----------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['user_type'] = user.user_type
            return redirect(url_for('dashboard'))
        flash("Invalid credentials!", "danger")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ---------- DASHBOARD ----------
@app.route('/')
@login_required
def dashboard():
    stats = {
        'bookings': Booking.query.count(),
        'customers': Customer.query.count(),
        'services': Service.query.count(),
        'venues': Venue.query.count(),
        'payments': Payment.query.count(),
        'expenses': Expense.query.count(),
        'staff': Staff.query.count(),
        'equipment': Equipment.query.count(),
    }
    recent_bookings = Booking.query.order_by(Booking.id.desc()).limit(5).all()
    return render_template('dashboard.html', stats=stats, recent=recent_bookings)

# ---------- GENERIC CRUD HELPER ----------
def crud_routes(model, template, fields, title):
    """Dynamic CRUD for simple tables"""
    pass  # We'll write explicit routes for clarity

# ---------- COMPANY ----------
@app.route('/companies', methods=['GET', 'POST'])
@login_required
def companies():
    if request.method == 'POST':
        c = Company(
            name=request.form['name'], owner=request.form['owner'],
            address=request.form['address'], contact=request.form['contact'],
            email=request.form['email'], gstin=request.form['gstin'],
            logo=request.form['logo']
        )
        db.session.add(c); db.session.commit()
        flash("Company added!", "success")
    items = Company.query.all()
    return render_template('companies.html', items=items)

@app.route('/companies/delete/<int:id>')
@login_required
def delete_company(id):
    db.session.delete(Company.query.get(id)); db.session.commit()
    return redirect(url_for('companies'))

# ---------- CATEGORY ----------
@app.route('/categories', methods=['GET', 'POST'])
@login_required
def categories():
    if request.method == 'POST':
        db.session.add(Category(name=request.form['name'], description=request.form['description']))
        db.session.commit()
        flash("Category added!", "success")
    return render_template('categories.html', items=Category.query.all())

@app.route('/categories/delete/<int:id>')
@login_required
def delete_category(id):
    db.session.delete(Category.query.get(id)); db.session.commit()
    return redirect(url_for('categories'))

# ---------- CUSTOMER ----------
@app.route('/customers', methods=['GET', 'POST'])
@login_required
def customers():
    if request.method == 'POST':
        db.session.add(Customer(
            name=request.form['name'], address=request.form['address'],
            mobile=request.form['mobile'], email=request.form['email'],
            alt_contact=request.form['alt_contact'], gstin=request.form['gstin']
        ))
        db.session.commit()
        flash("Customer added!", "success")
    return render_template('customers.html', items=Customer.query.all())

@app.route('/customers/delete/<int:id>')
@login_required
def delete_customer(id):
    db.session.delete(Customer.query.get(id)); db.session.commit()
    return redirect(url_for('customers'))

# ---------- BOOKING ----------
@app.route('/bookings', methods=['GET', 'POST'])
@login_required
def bookings():
    if request.method == 'POST':
        b = Booking(
            customer_id=int(request.form['customer_id']),
            event_name=request.form['event_name'],
            category_id=int(request.form['category_id']),
            event_date=datetime.strptime(request.form['event_date'], '%Y-%m-%d').date(),
            start_time=request.form['start_time'],
            end_time=request.form['end_time'],
            guests=int(request.form['guests']),
            venue_name=request.form['venue_name'],
            event_address=request.form['event_address'],
            description=request.form['description'],
            status=request.form['status']
        )
        db.session.add(b); db.session.commit()
        flash("Booking created!", "success")
    return render_template('bookings.html', items=Booking.query.all(),
                           customers=Customer.query.all(),
                           categories=Category.query.all())

@app.route('/bookings/delete/<int:id>')
@login_required
def delete_booking(id):
    db.session.delete(Booking.query.get(id)); db.session.commit()
    return redirect(url_for('bookings'))

# ---------- VENUE ----------
@app.route('/venues', methods=['GET', 'POST'])
@login_required
def venues():
    if request.method == 'POST':
        db.session.add(Venue(
            name=request.form['name'], venue_type=request.form['venue_type'],
            address=request.form['address'], contact_person=request.form['contact_person'],
            mobile=request.form['mobile'], capacity=int(request.form['capacity']),
            rental=float(request.form['rental']), availability=request.form['availability']
        ))
        db.session.commit()
        flash("Venue added!", "success")
    return render_template('venues.html', items=Venue.query.all())

@app.route('/venues/delete/<int:id>')
@login_required
def delete_venue(id):
    db.session.delete(Venue.query.get(id)); db.session.commit()
    return redirect(url_for('venues'))

# ---------- SERVICE ----------
@app.route('/services', methods=['GET', 'POST'])
@login_required
def services():
    if request.method == 'POST':
        db.session.add(Service(
            name=request.form['name'], category=request.form['category'],
            description=request.form['description'], unit=request.form['unit'],
            rate=float(request.form['rate']), gst=float(request.form['gst']),
            availability=request.form['availability']
        ))
        db.session.commit()
        flash("Service added!", "success")
    return render_template('services.html', items=Service.query.all())

@app.route('/services/delete/<int:id>')
@login_required
def delete_service(id):
    db.session.delete(Service.query.get(id)); db.session.commit()
    return redirect(url_for('services'))

# ---------- SERVICE BOOKING ----------
@app.route('/service_bookings', methods=['GET', 'POST'])
@login_required
def service_bookings():
    if request.method == 'POST':
        qty = int(request.form['quantity'])
        rate = float(request.form['rate'])
        discount = float(request.form['discount'])
        gst_pct = float(request.form['gst'])
        subtotal = qty * rate - discount
        total = subtotal + subtotal * gst_pct / 100
        db.session.add(ServiceBooking(
            booking_id=int(request.form['booking_id']),
            service_id=int(request.form['service_id']),
            quantity=qty, rate=rate, discount=discount,
            gst=gst_pct, total=total
        ))
        db.session.commit()
        flash("Service booking added!", "success")
    return render_template('service_bookings.html',
                           items=ServiceBooking.query.all(),
                           bookings=Booking.query.all(),
                           services=Service.query.all())

@app.route('/service_bookings/delete/<int:id>')
@login_required
def delete_service_booking(id):
    db.session.delete(ServiceBooking.query.get(id)); db.session.commit()
    return redirect(url_for('service_bookings'))

# ---------- STAFF ----------
@app.route('/staff', methods=['GET', 'POST'])
@login_required
def staff():
    if request.method == 'POST':
        db.session.add(Staff(
            name=request.form['name'], designation=request.form['designation'],
            mobile=request.form['mobile'], address=request.form['address'],
            joining_date=datetime.strptime(request.form['joining_date'], '%Y-%m-%d').date(),
            salary=float(request.form['salary']),
            availability=request.form['availability']
        ))
        db.session.commit()
        flash("Staff added!", "success")
    return render_template('staff.html', items=Staff.query.all())

@app.route('/staff/delete/<int:id>')
@login_required
def delete_staff(id):
    db.session.delete(Staff.query.get(id)); db.session.commit()
    return redirect(url_for('staff'))

# ---------- SUPPLIER ----------
@app.route('/suppliers', methods=['GET', 'POST'])
@login_required
def suppliers():
    if request.method == 'POST':
        db.session.add(Supplier(
            name=request.form['name'], company_name=request.form['company_name'],
            address=request.form['address'], mobile=request.form['mobile'],
            email=request.form['email'], gstin=request.form['gstin'],
            supplier_type=request.form['supplier_type']
        ))
        db.session.commit()
        flash("Supplier added!", "success")
    return render_template('suppliers.html', items=Supplier.query.all())

@app.route('/suppliers/delete/<int:id>')
@login_required
def delete_supplier(id):
    db.session.delete(Supplier.query.get(id)); db.session.commit()
    return redirect(url_for('suppliers'))

# ---------- EQUIPMENT ----------
@app.route('/equipment', methods=['GET', 'POST'])
@login_required
def equipment():
    if request.method == 'POST':
        db.session.add(Equipment(
            name=request.form['name'], category=request.form['category'],
            quantity=int(request.form['quantity']),
            rent_per_day=float(request.form['rent_per_day']),
            available_qty=int(request.form['available_qty']),
            condition=request.form['condition'], remarks=request.form['remarks']
        ))
        db.session.commit()
        flash("Equipment added!", "success")
    return render_template('equipment.html', items=Equipment.query.all())

@app.route('/equipment/delete/<int:id>')
@login_required
def delete_equipment(id):
    db.session.delete(Equipment.query.get(id)); db.session.commit()
    return redirect(url_for('equipment'))

# ---------- PAYMENT ----------
@app.route('/payments', methods=['GET', 'POST'])
@login_required
def payments():
    if request.method == 'POST':
        total = float(request.form['total_amount'])
        paid = float(request.form['paid'])
        db.session.add(Payment(
            booking_id=int(request.form['booking_id']),
            customer_name=request.form['customer_name'],
            payment_date=datetime.strptime(request.form['payment_date'], '%Y-%m-%d').date(),
            total_amount=total,
            advance=float(request.form['advance']),
            paid=paid,
            due=total - paid,
            mode=request.form['mode'],
            transaction_id=request.form['transaction_id'],
            status=request.form['status']
        ))
        db.session.commit()
        flash("Payment recorded!", "success")
    return render_template('payments.html',
                           items=Payment.query.all(),
                           bookings=Booking.query.all())

@app.route('/payments/delete/<int:id>')
@login_required
def delete_payment(id):
    db.session.delete(Payment.query.get(id)); db.session.commit()
    return redirect(url_for('payments'))

# ---------- EXPENSE ----------
@app.route('/expenses', methods=['GET', 'POST'])
@login_required
def expenses():
    if request.method == 'POST':
        db.session.add(Expense(
            booking_id=int(request.form['booking_id']),
            expense_date=datetime.strptime(request.form['expense_date'], '%Y-%m-%d').date(),
            category=request.form['category'],
            description=request.form['description'],
            amount=float(request.form['amount']),
            mode=request.form['mode'],
            remarks=request.form['remarks']
        ))
        db.session.commit()
        flash("Expense recorded!", "success")
    return render_template('expenses.html',
                           items=Expense.query.all(),
                           bookings=Booking.query.all())

@app.route('/expenses/delete/<int:id>')
@login_required
def delete_expense(id):
    db.session.delete(Expense.query.get(id)); db.session.commit()
    return redirect(url_for('expenses'))

# ---------- INVOICE ----------
@app.route('/invoices', methods=['GET', 'POST'])
@login_required
def invoices():
    if request.method == 'POST':
        grand = (float(request.form['service_charges']) +
                 float(request.form['venue_charges']) +
                 float(request.form['equipment_charges']) +
                 float(request.form['gst']) -
                 float(request.form['discount']))
        paid = float(request.form['paid'])
        inv_no = "INV-" + datetime.now().strftime("%Y%m%d%H%M%S")
        db.session.add(Invoice(
            invoice_no=inv_no,
            invoice_date=datetime.strptime(request.form['invoice_date'], '%Y-%m-%d').date(),
            booking_id=int(request.form['booking_id']),
            customer_name=request.form['customer_name'],
            event_name=request.form['event_name'],
            service_charges=float(request.form['service_charges']),
            venue_charges=float(request.form['venue_charges']),
            equipment_charges=float(request.form['equipment_charges']),
            discount=float(request.form['discount']),
            gst=float(request.form['gst']),
            grand_total=grand,
            paid=paid,
            due=grand - paid
        ))
        db.session.commit()
        flash(f"Invoice {inv_no} generated!", "success")
    return render_template('invoices.html',
                           items=Invoice.query.all(),
                           bookings=Booking.query.all())

@app.route('/invoices/delete/<int:id>')
@login_required
def delete_invoice(id):
    db.session.delete(Invoice.query.get(id)); db.session.commit()
    return redirect(url_for('invoices'))

# ---------- USERS ----------
@app.route('/users', methods=['GET', 'POST'])
@login_required
def users():
    if session.get('user_type') != 'Admin':
        flash("Only Admin can manage users!", "danger")
        return redirect(url_for('dashboard'))
    if request.method == 'POST':
        db.session.add(User(
            username=request.form['username'],
            password=generate_password_hash(request.form['password']),
            user_type=request.form['user_type'],
            status=request.form['status']
        ))
        db.session.commit()
        flash("User created!", "success")
    return render_template('users.html', items=User.query.all())

@app.route('/users/delete/<int:id>')
@login_required
def delete_user(id):
    db.session.delete(User.query.get(id)); db.session.commit()
    return redirect(url_for('users'))

# ---------- REPORTS ----------
@app.route('/reports')
@login_required
def reports():
    return render_template('reports.html')

@app.route('/reports/daily')
@login_required
def daily_report():
    today = datetime.utcnow().date()
    items = Booking.query.filter_by(booking_date=today).all()
    return render_template('report_list.html', title="Daily Booking Report", items=items, type='booking')

@app.route('/reports/monthly')
@login_required
def monthly_report():
    now = datetime.utcnow()
    items = Booking.query.filter(
        db.extract('month', Booking.booking_date) == now.month,
        db.extract('year', Booking.booking_date) == now.year
    ).all()
    return render_template('report_list.html', title="Monthly Booking Report", items=items, type='booking')

@app.route('/reports/customers')
@login_required
def customer_report():
    return render_template('report_list.html', title="Customer Report",
                           items=Customer.query.all(), type='customer')

@app.route('/reports/venue')
@login_required
def venue_report():
    return render_template('report_list.html', title="Venue Report",
                           items=Venue.query.all(), type='venue')

@app.route('/reports/services')
@login_required
def service_report():
    return render_template('report_list.html', title="Service Report",
                           items=ServiceBooking.query.all(), type='service_booking')

@app.route('/reports/staff')
@login_required
def staff_report():
    return render_template('report_list.html', title="Staff Report",
                           items=Staff.query.all(), type='staff')

@app.route('/reports/suppliers')
@login_required
def supplier_report():
    return render_template('report_list.html', title="Supplier Report",
                           items=Supplier.query.all(), type='supplier')

@app.route('/reports/payments')
@login_required
def payment_report():
    return render_template('report_list.html', title="Payment Report",
                           items=Payment.query.all(), type='payment')

@app.route('/reports/due')
@login_required
def due_report():
    items = Payment.query.filter(Payment.due > 0).all()
    return render_template('report_list.html', title="Due Payment Report",
                           items=items, type='payment')

@app.route('/reports/expenses')
@login_required
def expense_report():
    return render_template('report_list.html', title="Expense Report",
                           items=Expense.query.all(), type='expense')

@app.route('/reports/profit_loss')
@login_required
def profit_loss_report():
    total_income = db.session.query(db.func.sum(Invoice.grand_total)).scalar() or 0
    total_expense = db.session.query(db.func.sum(Expense.amount)).scalar() or 0
    profit = total_income - total_expense
    return render_template('profit_loss.html',
                           income=total_income,
                           expense=total_expense,
                           profit=profit)

# ---------- INIT DB ----------
def init_db():
    with app.app_context():
        db.create_all()
        if not User.query.first():
            db.session.add(User(
                username='admin',
                password=generate_password_hash('admin123'),
                user_type='Admin',
                status='Active'
            ))
            db.session.commit()
            print("✅ Default admin: admin / admin123")

if __name__ == '__main__':
    init_db()
    app.run(debug=True)