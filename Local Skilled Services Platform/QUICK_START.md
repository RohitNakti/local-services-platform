# Quick Start Guide - Local Skilled Services Platform

## 🚀 Immediate Setup (Windows)

1. **Double-click `start_app.bat`** - This will install dependencies and start the app
   
   OR manually run:
   ```bash
   pip install -r requirements.txt
   python app.py
   ```

2. **Open browser**: http://localhost:5000

## 🎯 Demo Flow

### Test as Customer (No login needed)
1. **Home Page**: Search for "Electrician" in "Mumbai"
2. **Search Results**: See Rajesh Kumar (approved provider)
3. **Contact**: Click Call or WhatsApp buttons
4. **Profile**: View detailed provider profile

### Test as Service Provider
1. **Register**: `/register` - Create new provider account
2. **Login**: Use mobile number and password
3. **Dashboard**: See 15-day trial status
4. **Subscribe**: Choose quarterly (₹99) or yearly (₹299) plan

### Test as Admin
1. **Admin Login**: `/admin/login`
   - Username: `admin`
   - Password: `admin123`
2. **Dashboard**: View platform statistics
3. **Manage Providers**: Approve/reject registrations

## 📊 Pre-loaded Demo Data

**Approved Providers:**
- **Rajesh Kumar** (Electrician, Mumbai) - Login: 9876543210 / demo123
- **Priya Sharma** (Plumber, Delhi) - Login: 9876543211 / demo123

**Pending Approval:**
- **Amit Singh** (Carpenter, Bangalore) - Login: 9876543212 / demo123

## 🔑 Key Features Demonstrated

### ✅ Subscription Logic
- 15-day free trial for new providers
- Only approved + (trial active OR subscription active) providers visible
- Quarterly ₹99 / Yearly ₹299 plans

### ✅ Search & Contact
- Filter by service, city, area
- Direct call/WhatsApp contact
- No booking system (direct contact only)

### ✅ Admin Management
- Approve/reject providers
- Monitor trials and subscriptions
- Platform statistics

## 🛠️ Technical Stack
- **Backend**: Python Flask + SQLAlchemy
- **Database**: SQLite (auto-created)
- **Frontend**: HTML + CSS (responsive)
- **Authentication**: Session-based

## 📱 Mobile Responsive
The application works on mobile devices with responsive design.

## 🔧 Troubleshooting

**If Python not found:**
- Install Python from python.org
- Or use Microsoft Store Python

**If dependencies fail:**
- Update pip: `python -m pip install --upgrade pip`
- Install manually: `pip install Flask Flask-SQLAlchemy Werkzeug`

**Database issues:**
- Delete `services_platform.db` file and restart app

## 🎉 Success Indicators

✅ Home page loads with search form
✅ Search returns Rajesh Kumar for "Electrician" + "Mumbai"  
✅ Provider registration creates new account
✅ Admin can approve/reject providers
✅ Subscription plans are clickable and functional
✅ Trial countdown works in provider dashboard

---

**Ready to extend?** Check README.md for detailed documentation and extension ideas!