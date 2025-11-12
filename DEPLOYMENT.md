# DesiMart - Deployment Guide

## Project Structure

```
desimart/
├── app.py                 # Main Flask application
├── models.py             # Database models
├── forms.py              # WTForms for user input
├── config.py             # Configuration settings
├── wsgi.py               # WSGI entry point
├── requirements.txt      # Python dependencies
├── Procfile              # For Heroku deployment
├── runtime.txt           # Python version
├── .env.example          # Environment variables template
├── .gitignore           # Git ignore file
├── static/              # Static files (CSS, JS, images)
│   ├── css/
│   ├── js/
│   └── images/
└── templates/           # HTML templates
    ├── auth/
    ├── base.html
    ├── cart.html
    ├── checkout.html
    ├── index.html
    ├── order_confirmation.html
    ├── orders.html
    ├── product_detail.html
    └── products.html
```

## Local Development Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd desimart
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
# Edit .env with your configuration
```

### 5. Run the application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Deployment Options

### Option 1: Heroku Deployment

1. **Install Heroku CLI**
   ```bash
   # Visit https://devcenter.heroku.com/articles/heroku-cli
   ```

2. **Login to Heroku**
   ```bash
   heroku login
   ```

3. **Create Heroku app**
   ```bash
   heroku create your-app-name
   ```

4. **Add PostgreSQL database**
   ```bash
   heroku addons:create heroku-postgresql:mini
   ```

5. **Set environment variables**
   ```bash
   heroku config:set SECRET_KEY=your-secret-key-here
   heroku config:set FLASK_ENV=production
   ```

6. **Deploy**
   ```bash
   git push heroku main
   ```

7. **Initialize database**
   ```bash
   heroku run python app.py
   ```

### Option 2: Railway Deployment

1. Visit [Railway.app](https://railway.app)
2. Click "New Project" → "Deploy from GitHub repo"
3. Select your repository
4. Add PostgreSQL database from Railway's marketplace
5. Set environment variables in Railway dashboard:
   - `SECRET_KEY`
   - `DATABASE_URL` (auto-set by Railway)
6. Deploy automatically on push

### Option 3: Render Deployment

1. Visit [Render.com](https://render.com)
2. Create new Web Service
3. Connect your GitHub repository
4. Configure:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn wsgi:app`
5. Add PostgreSQL database
6. Set environment variables
7. Deploy

### Option 4: DigitalOcean App Platform

1. Visit DigitalOcean App Platform
2. Create new app from GitHub
3. Add managed PostgreSQL database
4. Configure environment variables
5. Deploy

### Option 5: Traditional VPS (Ubuntu)

1. **Update system**
   ```bash
   sudo apt update && sudo apt upgrade -y
   ```

2. **Install dependencies**
   ```bash
   sudo apt install python3-pip python3-venv nginx postgresql -y
   ```

3. **Clone and setup**
   ```bash
   git clone <your-repo>
   cd desimart
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Configure PostgreSQL**
   ```bash
   sudo -u postgres psql
   CREATE DATABASE desimart;
   CREATE USER desimart_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE desimart TO desimart_user;
   \q
   ```

5. **Set environment variables**
   ```bash
   nano .env
   # Add your configuration
   ```

6. **Configure Gunicorn with systemd**
   ```bash
   sudo nano /etc/systemd/system/desimart.service
   ```
   
   Add:
   ```ini
   [Unit]
   Description=DesiMart Flask App
   After=network.target

   [Service]
   User=your-username
   WorkingDirectory=/path/to/desimart
   Environment="PATH=/path/to/desimart/venv/bin"
   ExecStart=/path/to/desimart/venv/bin/gunicorn --workers 3 --bind 0.0.0.0:8000 wsgi:app

   [Install]
   WantedBy=multi-user.target
   ```

7. **Start service**
   ```bash
   sudo systemctl start desimart
   sudo systemctl enable desimart
   ```

8. **Configure Nginx**
   ```bash
   sudo nano /etc/nginx/sites-available/desimart
   ```
   
   Add:
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;

       location / {
           proxy_pass http://127.0.0.1:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
           proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
       }

       location /static {
           alias /path/to/desimart/static;
       }
   }
   ```

9. **Enable site**
   ```bash
   sudo ln -s /etc/nginx/sites-available/desimart /etc/nginx/sites-enabled
   sudo nginx -t
   sudo systemctl restart nginx
   ```

## Environment Variables

Required environment variables:
- `SECRET_KEY`: Flask secret key for sessions
- `DATABASE_URL`: PostgreSQL connection string
- `FLASK_ENV`: Set to 'production' for deployment

## Database Migration

For production, it's recommended to use Flask-Migrate:

```bash
pip install Flask-Migrate
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

## Security Checklist

- [ ] Change SECRET_KEY to a strong random value
- [ ] Use PostgreSQL in production (not SQLite)
- [ ] Set FLASK_ENV=production
- [ ] Enable HTTPS/SSL
- [ ] Set secure cookie flags
- [ ] Configure CORS if needed
- [ ] Set up database backups
- [ ] Configure logging
- [ ] Set up monitoring

## Support

For issues or questions, please check the documentation or contact support.
