# Local Skilled Services Platform

A Python Flask-based prototype web application demonstrating how a Local Skilled Services Platform works.

## Features

### For Service Providers
- Register with professional details
- Get 15 days free trial
- Subscribe to stay visible after trial
- Dashboard to manage profile and subscription

### For Customers
- Search services by category, city, and area
- View provider profiles
- Contact providers directly (Call/WhatsApp)
- No registration required

### For Admins
- Approve/reject provider registrations
- Monitor subscriptions and trials
- View platform statistics

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```bash
   python app.py
   ```

3. **Access the Application**
   - Open browser and go to: `http://localhost:5000`

## Default Admin Credentials
- Username: `admin`
- Password: `admin123`

## User Flow Demo

### 1. Provider Registration
1. Go to `/register`
2. Fill in professional details
3. Get 15-day free trial automatically
4. Wait for admin approval

### 2. Customer Search
1. Go to home page `/`
2. Search by service type, city, or area
3. View provider profiles
4. Contact providers directly

### 3. Subscription Management
1. Provider logs in to dashboard
2. Monitor trial days remaining
3. Subscribe to quarterly (₹99) or yearly (₹299) plans
4. Stay visible in search results

### 4. Admin Management
1. Login to admin panel
2. Approve/reject new providers
3. Monitor platform statistics

## Key Business Logic

### Subscription Rules
- **Free Trial**: 15 days from registration
- **Quarterly Plan**: ₹99 for 3 months
- **Yearly Plan**: ₹299 for 12 months (best value)

### Visibility Logic
Providers are visible in search results only if:
1. Account is approved by admin
2. Either trial is active OR subscription is active

### Contact Methods
- **Call**: Shows phone number
- **WhatsApp**: Opens WhatsApp web with provider's number
- No booking or payment system (direct contact only)

## Database Schema

### Provider Table
- Personal details (name, mobile, email)
- Service information (category, sub-services, experience)
- Location (city, area, pincode)
- Account status (approved, trial_start)

### Subscription Table
- Provider reference
- Plan type (quarterly/yearly)
- Start and end dates
- Amount and status

### Admin Table
- Username and password for admin access

## File Structure
```
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/            # HTML templates
│   ├── base.html         # Base template with CSS
│   ├── home.html         # Home page with search
│   ├── search.html       # Search results
│   ├── provider_profile.html
│   ├── register.html     # Provider registration
│   ├── login.html        # Provider login
│   ├── dashboard.html    # Provider dashboard
│   ├── subscription.html # Subscription plans
│   ├── admin_login.html
│   ├── admin_dashboard.html
│   └── admin_providers.html
└── services_platform.db  # SQLite database (created automatically)
```

## Demo Notes

- This is a functional prototype, not production-ready
- Uses SQLite for simplicity
- No real payment gateway (mock subscription activation)
- Basic HTML/CSS styling
- All subscription logic is date-based
- Admin can manually approve providers

## Extension Ideas

- Add payment gateway integration
- Implement provider ratings and reviews
- Add service booking system
- Include provider photos and portfolios
- Add email notifications
- Implement advanced search filters
- Add mobile app support