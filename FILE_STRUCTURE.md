# DesiMart - Complete File Structure Reference

## 📁 Project Files Overview

### Core Application Files

| File | Purpose | Required for Deployment |
|------|---------|------------------------|
| `app.py` | Main Flask application with all routes and initialization | ✅ Yes |
| `models.py` | Database models (User, Product, Category, Cart, Order) | ✅ Yes |
| `forms.py` | WTForm classes for registration, login, checkout | ✅ Yes |
| `config.py` | Configuration settings for dev/production | ✅ Yes |
| `wsgi.py` | WSGI entry point for production servers | ✅ Yes (Production) |

### Deployment Configuration

| File | Purpose | Required for Deployment |
|------|---------|------------------------|
| `requirements.txt` | Python package dependencies | ✅ Yes |
| `Procfile` | Heroku deployment configuration | ⚠️ Heroku only |
| `runtime.txt` | Python version specification | ⚠️ Heroku only |
| `.env.example` | Template for environment variables | 📝 Reference |
| `.env` | Actual environment variables (DO NOT COMMIT) | ✅ Yes (local) |
| `.gitignore` | Files to exclude from Git | ✅ Yes |

### Documentation

| File | Purpose |
|------|---------|
| `README.md` | Project overview and quick start guide |
| `DEPLOYMENT.md` | Comprehensive deployment instructions |
| `SETUP.md` | Local setup and installation guide |
| `FILE_STRUCTURE.md` | This file - complete structure reference |

### Frontend Assets

```
templates/
├── base.html                    # Base template with nav, footer
├── index.html                   # Homepage with featured products
├── products.html                # Product listing with filters
├── product_detail.html          # Individual product page
├── cart.html                    # Shopping cart view
├── checkout.html                # Checkout form
├── order_confirmation.html      # Order success page
├── orders.html                  # Order history
└── auth/
    ├── login.html              # User login page
    └── register.html           # User registration page
```

```
static/
├── css/
│   └── style.css               # Custom CSS styles
├── js/
│   └── main.js                 # JavaScript functionality
└── images/                     # Image assets (optional)
```

## 📋 Dependency List (requirements.txt)

```
Flask==3.1.2                    # Web framework
Flask-Login==0.6.3              # User session management
Flask-SQLAlchemy==3.1.1         # Database ORM
Flask-WTF==1.2.2                # Form handling
WTForms==3.2.1                  # Form validation
email-validator==2.2.0          # Email validation
psycopg2-binary==2.9.10         # PostgreSQL driver
Werkzeug==3.1.3                 # WSGI utilities
gunicorn==23.0.0                # Production WSGI server
python-dotenv==1.0.1            # Environment variable loader
```

## 🗄️ Database Schema

### Tables

1. **users**
   - id, username, email, password_hash, created_at
   - Relationships: cart_items, orders

2. **categories**
   - id, name, description
   - Relationships: products

3. **products**
   - id, name, description, price, image_url, stock, category_id, created_at
   - Relationships: category, cart_items

4. **cart_items**
   - id, user_id, product_id, quantity, added_at
   - Relationships: user, product

5. **orders**
   - id, user_id, total_amount, status, shipping_address, created_at
   - Relationships: user, order_items

6. **order_items**
   - id, order_id, product_id, quantity, price
   - Relationships: order, product

## 🔐 Environment Variables

### Required Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `SECRET_KEY` | Flask secret key for sessions | `your-secret-key-here` |
| `DATABASE_URL` | Database connection string | `postgresql://user:pass@host:5432/db` |
| `FLASK_ENV` | Environment mode | `development` or `production` |

### Optional Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `PORT` | Server port | `5000` |
| `DEBUG` | Debug mode | `False` in production |

## 📝 Git Ignore Rules (.gitignore)

Currently ignoring:
- Python bytecode (`__pycache__/`, `*.pyc`)
- Virtual environments (`venv/`, `.venv/`)
- Database files (`*.db`, `*.sqlite3`)
- Environment files (`.env`)
- System files (`.DS_Store`)
- Build artifacts (`dist/`, `build/`, `*.egg-info/`)
- Test/coverage files (`.pytest_cache/`, `.coverage`)

## 🚀 Deployment Files by Platform

### Heroku
**Required files:**
- `requirements.txt`
- `Procfile`
- `runtime.txt`
- `wsgi.py`

**Commands:**
```bash
heroku create
heroku addons:create heroku-postgresql:mini
git push heroku main
```

### Railway
**Required files:**
- `requirements.txt`
- `wsgi.py`

**Setup:** Connect GitHub repo, auto-deploys on push

### Render
**Required files:**
- `requirements.txt`
- `wsgi.py`

**Build Command:** `pip install -r requirements.txt`
**Start Command:** `gunicorn wsgi:app`

### DigitalOcean App Platform
**Required files:**
- `requirements.txt`
- `wsgi.py`

**Setup:** Connect GitHub, configure via web interface

### VPS (Self-hosted)
**Required files:**
- All application files
- `requirements.txt`
- Nginx config (create separately)
- Systemd service file (create separately)

## 📦 What to Include When Sharing/Deploying

### Minimum Required Files
```
✅ app.py
✅ models.py
✅ forms.py
✅ config.py
✅ wsgi.py
✅ requirements.txt
✅ .gitignore
✅ templates/ (entire folder)
✅ static/ (entire folder)
```

### Recommended Files
```
📝 README.md
📝 DEPLOYMENT.md
📝 SETUP.md
📝 .env.example
📝 Procfile (for Heroku)
📝 runtime.txt (for Heroku)
```

### Never Commit
```
❌ .env (contains secrets)
❌ *.db (database files)
❌ __pycache__/ (Python cache)
❌ venv/ (virtual environment)
❌ *.pyc (compiled Python)
```

## 🔄 Development Workflow

1. **Initial Setup:**
   ```bash
   git clone <repo>
   cd desimart
   pip install -r requirements.txt
   cp .env.example .env
   python app.py
   ```

2. **Making Changes:**
   - Edit code files
   - Test locally
   - Commit changes
   - Push to GitHub

3. **Deploying:**
   - Push to GitHub
   - Deploy to platform
   - Set environment variables
   - Initialize database

## 📊 File Size Reference

| Component | Approximate Size |
|-----------|------------------|
| Python files | ~50 KB total |
| Templates | ~40 KB total |
| Static files | ~20 KB (without images) |
| Dependencies | ~50 MB (installed) |
| Database | Varies with data |

## 🎯 Quick Checklist for Deployment

- [ ] All files committed to Git
- [ ] .env file created (not committed)
- [ ] requirements.txt up to date
- [ ] SECRET_KEY generated
- [ ] Database configured
- [ ] Static files accessible
- [ ] Templates rendering correctly
- [ ] Forms working with CSRF protection
- [ ] User authentication working
- [ ] Cart and checkout functional
- [ ] Production server (gunicorn) tested
- [ ] Environment variables set on platform
- [ ] Database initialized with sample data

## 📞 Support & Documentation

- **Quick Start:** See README.md
- **Setup Guide:** See SETUP.md
- **Deployment:** See DEPLOYMENT.md
- **This Reference:** FILE_STRUCTURE.md

---

**Last Updated:** November 12, 2025
**Version:** 1.0
**License:** Free for learning and personal projects
