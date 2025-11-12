# DesiMart - Setup & Installation Guide

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- PostgreSQL (for production) or SQLite (for development)
- Git

## Installation Steps

### 1. Clone the Repository

```bash
git clone <your-repository-url>
cd desimart
```

### 2. Create Virtual Environment (Recommended)

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install all required packages:
- Flask (web framework)
- Flask-Login (user session management)
- Flask-SQLAlchemy (database ORM)
- Flask-WTF (form handling)
- WTForms (form validation)
- email-validator (email validation)
- psycopg2-binary (PostgreSQL adapter)
- gunicorn (production server)
- python-dotenv (environment variables)

### 4. Configure Environment Variables

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```env
SECRET_KEY=your-generated-secret-key-here
DATABASE_URL=sqlite:///desimart.db
FLASK_ENV=development
```

**Generate a secure SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

### 5. Database Setup

#### Option A: SQLite (Development)

SQLite is used by default. Just run the app and it will create the database automatically:

```bash
python app.py
```

#### Option B: PostgreSQL (Production)

1. **Install PostgreSQL:**
   - **Ubuntu/Debian:** `sudo apt install postgresql postgresql-contrib`
   - **Mac:** `brew install postgresql`
   - **Windows:** Download from postgresql.org

2. **Create Database:**
   ```bash
   sudo -u postgres psql
   CREATE DATABASE desimart;
   CREATE USER desimart_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE desimart TO desimart_user;
   \q
   ```

3. **Update `.env` file:**
   ```env
   DATABASE_URL=postgresql://desimart_user:your_password@localhost:5432/desimart
   ```

### 6. Run the Application

**Development Mode:**
```bash
python app.py
```

The app will:
- Initialize the database
- Create sample categories and products
- Start the development server on `http://localhost:5000`

**Production Mode (with Gunicorn):**
```bash
gunicorn --bind 0.0.0.0:8000 wsgi:app
```

### 7. Access the Application

Open your browser and navigate to:
- Development: `http://localhost:5000`
- Production: `http://your-server-ip:8000`

## Initial Test

1. **Register a new account:**
   - Go to `/register`
   - Create a test account

2. **Browse products:**
   - Click on "Products" in the navigation
   - Filter by category or search

3. **Test shopping cart:**
   - Add products to cart
   - Update quantities
   - Proceed to checkout

4. **Complete an order:**
   - Fill in shipping information
   - Place order
   - View order confirmation

## File Structure Overview

```
desimart/
├── Core Application Files
│   ├── app.py              # Main application (routes, init)
│   ├── models.py           # Database models
│   ├── forms.py            # Form definitions
│   ├── config.py           # Configuration
│   └── wsgi.py             # Production entry point
│
├── Configuration Files
│   ├── requirements.txt    # Python dependencies
│   ├── Procfile           # Heroku configuration
│   ├── runtime.txt        # Python version
│   ├── .env.example       # Environment template
│   └── .gitignore         # Git ignore rules
│
├── Documentation
│   ├── README.md          # Project overview
│   ├── DEPLOYMENT.md      # Deployment guide
│   └── SETUP.md           # This file
│
├── Frontend
│   ├── templates/         # HTML templates
│   └── static/           # CSS, JS, images
│
└── Database
    └── desimart.db       # SQLite database (auto-generated)
```

## Common Issues & Solutions

### Issue: ModuleNotFoundError

**Solution:** Make sure virtual environment is activated and dependencies are installed:
```bash
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### Issue: Database connection error

**Solution:** Check your DATABASE_URL in `.env` file. For development, use SQLite:
```env
DATABASE_URL=sqlite:///desimart.db
```

### Issue: Port already in use

**Solution:** Either stop the process using port 5000 or change the port in `app.py`:
```python
app.run(host='0.0.0.0', port=8000, debug=True)
```

### Issue: Permission denied when accessing database

**Solution:** Make sure the directory is writable:
```bash
chmod 755 .
```

### Issue: Forms not working / CSRF token missing

**Solution:** Make sure SECRET_KEY is set in your environment or `.env` file.

## Development Tips

### Hot Reloading

The app runs in debug mode by default, so changes to Python files will automatically reload the server.

### Database Reset

To reset the database and reload sample data:

```bash
# For SQLite
rm desimart.db
python app.py

# For PostgreSQL
sudo -u postgres psql
DROP DATABASE desimart;
CREATE DATABASE desimart;
\q
python app.py
```

### Adding New Products

Edit the `init_db()` function in `app.py` to add more products to the initial data.

### Customization

- **Styles:** Edit `static/css/style.css`
- **Templates:** Modify files in `templates/`
- **Routes:** Add new routes in `app.py`
- **Models:** Update database models in `models.py`

## Next Steps

1. ✅ Install and run locally
2. ✅ Test all features
3. ✅ Customize for your needs
4. ✅ Deploy to production (see DEPLOYMENT.md)
5. ✅ Set up domain and SSL
6. ✅ Configure backups

## Support

For deployment help, see [DEPLOYMENT.md](DEPLOYMENT.md)

For project overview, see [README.md](README.md)

## Security Checklist

Before deploying to production:

- [ ] Set strong SECRET_KEY
- [ ] Use PostgreSQL instead of SQLite
- [ ] Set FLASK_ENV=production
- [ ] Enable HTTPS/SSL
- [ ] Configure CORS properly
- [ ] Set up database backups
- [ ] Review and update .gitignore
- [ ] Never commit .env file
- [ ] Use environment variables for secrets
