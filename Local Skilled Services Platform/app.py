from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'demo-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///services_platform.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Models
class Provider(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    mobile = db.Column(db.String(15), nullable=False, unique=True)
    email = db.Column(db.String(100))
    password_hash = db.Column(db.String(200), nullable=False)
    service_category = db.Column(db.String(50), nullable=False)
    sub_services = db.Column(db.Text)
    experience = db.Column(db.Integer, nullable=False)
    city = db.Column(db.String(50), nullable=False)
    area = db.Column(db.String(50), nullable=False)
    pincode = db.Column(db.String(10), nullable=False)
    contact_preference = db.Column(db.String(20), nullable=False)
    is_approved = db.Column(db.Boolean, default=False)
    trial_start = db.Column(db.DateTime, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Subscription(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    provider_id = db.Column(db.Integer, db.ForeignKey('provider.id'), nullable=False)
    plan_type = db.Column(db.String(20), nullable=False)  # quarterly, yearly
    start_date = db.Column(db.DateTime, nullable=False)
    end_date = db.Column(db.DateTime, nullable=False)
    amount = db.Column(db.Integer, nullable=False)
    is_active = db.Column(db.Boolean, default=True)

class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)

# Helper functions
def is_provider_visible(provider):
    """Check if provider should be visible in search results"""
    if not provider.is_approved:
        return False
    
    # Check trial period (15 days)
    trial_end = provider.trial_start + timedelta(days=15)
    if datetime.utcnow() <= trial_end:
        return True
    
    # Check active subscription
    active_sub = Subscription.query.filter_by(
        provider_id=provider.id, 
        is_active=True
    ).filter(Subscription.end_date > datetime.utcnow()).first()
    
    return active_sub is not None

# Routes
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/search')
def search():
    service = request.args.get('service', '')
    city = request.args.get('city', '')
    area = request.args.get('area', '')
    
    query = Provider.query
    
    if service:
        query = query.filter(Provider.service_category.contains(service))
    if city:
        query = query.filter(Provider.city.contains(city))
    if area:
        query = query.filter(Provider.area.contains(area))
    
    all_providers = query.all()
    visible_providers = [p for p in all_providers if is_provider_visible(p)]
    
    return render_template('search.html', providers=visible_providers, 
                         service=service, city=city, area=area)

@app.route('/provider/<int:id>')
def provider_profile(id):
    provider = Provider.query.get_or_404(id)
    if not is_provider_visible(provider):
        flash('Provider not available')
        return redirect(url_for('home'))
    return render_template('provider_profile.html', provider=provider)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        # Create new provider
        provider = Provider(
            full_name=request.form['full_name'],
            mobile=request.form['mobile'],
            email=request.form.get('email', ''),
            password_hash=generate_password_hash(request.form['password']),
            service_category=request.form['service_category'],
            sub_services=request.form['sub_services'],
            experience=int(request.form['experience']),
            city=request.form['city'],
            area=request.form['area'],
            pincode=request.form['pincode'],
            contact_preference=request.form['contact_preference']
        )
        
        try:
            db.session.add(provider)
            db.session.commit()
            flash('Registration successful! Your 15-day trial has started.')
            return redirect(url_for('login'))
        except:
            flash('Mobile number already exists')
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        mobile = request.form['mobile']
        password = request.form['password']
        
        provider = Provider.query.filter_by(mobile=mobile).first()
        
        if provider and check_password_hash(provider.password_hash, password):
            session['provider_id'] = provider.id
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials')
    
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'provider_id' not in session:
        return redirect(url_for('login'))
    
    provider = Provider.query.get(session['provider_id'])
    
    # Calculate trial status
    trial_end = provider.trial_start + timedelta(days=15)
    trial_days_left = (trial_end - datetime.utcnow()).days
    
    # Check active subscription
    active_sub = Subscription.query.filter_by(
        provider_id=provider.id, 
        is_active=True
    ).filter(Subscription.end_date > datetime.utcnow()).first()
    
    return render_template('dashboard.html', provider=provider, 
                         trial_days_left=trial_days_left, active_sub=active_sub)

@app.route('/subscription')
def subscription():
    if 'provider_id' not in session:
        return redirect(url_for('login'))
    return render_template('subscription.html')

@app.route('/subscribe/<plan>')
def subscribe(plan):
    if 'provider_id' not in session:
        return redirect(url_for('login'))
    
    provider_id = session['provider_id']
    
    # Mock subscription activation
    if plan == 'quarterly':
        amount = 99
        months = 3
    elif plan == 'yearly':
        amount = 299
        months = 12
    else:
        flash('Invalid plan')
        return redirect(url_for('subscription'))
    
    start_date = datetime.utcnow()
    end_date = start_date + timedelta(days=30 * months)
    
    subscription = Subscription(
        provider_id=provider_id,
        plan_type=plan,
        start_date=start_date,
        end_date=end_date,
        amount=amount
    )
    
    db.session.add(subscription)
    db.session.commit()
    
    flash(f'{plan.title()} subscription activated successfully!')
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    session.pop('provider_id', None)
    session.pop('admin_id', None)
    return redirect(url_for('home'))

# Admin routes
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        admin = Admin.query.filter_by(username=username).first()
        
        if admin and check_password_hash(admin.password_hash, password):
            session['admin_id'] = admin.id
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid admin credentials')
    
    return render_template('admin_login.html')

@app.route('/admin/dashboard')
def admin_dashboard():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    total_providers = Provider.query.count()
    pending_approval = Provider.query.filter_by(is_approved=False).count()
    active_subscriptions = Subscription.query.filter_by(is_active=True).count()
    
    return render_template('admin_dashboard.html', 
                         total_providers=total_providers,
                         pending_approval=pending_approval,
                         active_subscriptions=active_subscriptions)

@app.route('/admin/providers')
def admin_providers():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    providers = Provider.query.all()
    return render_template('admin_providers.html', providers=providers)

@app.route('/admin/approve/<int:id>')
def approve_provider(id):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    provider = Provider.query.get_or_404(id)
    provider.is_approved = True
    db.session.commit()
    
    flash('Provider approved successfully')
    return redirect(url_for('admin_providers'))

@app.route('/admin/reject/<int:id>')
def reject_provider(id):
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    
    provider = Provider.query.get_or_404(id)
    provider.is_approved = False
    db.session.commit()
    
    flash('Provider rejected')
    return redirect(url_for('admin_providers'))



if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Create default admin
        if not Admin.query.filter_by(username='admin').first():
            admin = Admin(
                username='admin',
                password_hash=generate_password_hash('admin123')
            )
            db.session.add(admin)
            db.session.commit()
        
        # Add sample providers for demo
        if Provider.query.count() == 0:
            sample_providers = [
                {
                    'full_name': 'Rajesh Kumar',
                    'mobile': '9876543210',
                    'email': 'rajesh@example.com',
                    'password_hash': generate_password_hash('demo123'),
                    'service_category': 'Electrician',
                    'sub_services': 'Wiring, Fan installation, Switch repair',
                    'experience': 8,
                    'city': 'Mumbai',
                    'area': 'Andheri',
                    'pincode': '400058',
                    'contact_preference': 'Both',
                    'is_approved': True
                },
                {
                    'full_name': 'Priya Sharma',
                    'mobile': '9876543211',
                    'email': 'priya@example.com',
                    'password_hash': generate_password_hash('demo123'),
                    'service_category': 'Plumber',
                    'sub_services': 'Pipe repair, Bathroom fitting, Water heater',
                    'experience': 5,
                    'city': 'Delhi',
                    'area': 'Lajpat Nagar',
                    'pincode': '110024',
                    'contact_preference': 'WhatsApp',
                    'is_approved': True
                },
                {
                    'full_name': 'Amit Singh',
                    'mobile': '9876543212',
                    'email': '',
                    'password_hash': generate_password_hash('demo123'),
                    'service_category': 'Carpenter',
                    'sub_services': 'Furniture repair, Door fitting, Custom woodwork',
                    'experience': 12,
                    'city': 'Bangalore',
                    'area': 'Koramangala',
                    'pincode': '560034',
                    'contact_preference': 'Call',
                    'is_approved': False  # Pending approval for demo
                }
            ]
            
            for provider_data in sample_providers:
                provider = Provider(**provider_data)
                db.session.add(provider)
            
            db.session.commit()
            print("Sample data created successfully!")
    
    print("Starting Local Skilled Services Platform...")
    print("Open your browser and go to: http://localhost:5000")
    print("Admin credentials: admin / admin123")
    app.run(debug=True)