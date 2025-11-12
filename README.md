# DesiMart - Indian E-commerce Platform

A complete, functional e-commerce website built with Flask, featuring user authentication, product browsing, shopping cart, and checkout functionality with an aesthetic Indian design theme.

## Features

- **User Authentication**: Secure registration and login with password hashing
- **Product Catalog**: Browse products by category with search functionality
- **Shopping Cart**: Add, update, and remove items from cart
- **Checkout**: Complete order placement with shipping address
- **Order History**: View past orders and their details
- **Responsive Design**: Mobile-friendly interface with Indian e-commerce aesthetics
- **Database**: PostgreSQL database with proper relationships

## Project Structure

```
desimart/
├── app.py                  # Main Flask application with all routes
├── models.py              # Database models (User, Product, Cart, Order)
├── forms.py               # Form classes with validation
├── config.py              # Configuration settings
├── wsgi.py                # WSGI entry point for production
├── requirements.txt       # Python dependencies
├── Procfile               # For Heroku deployment
├── runtime.txt            # Python version specification
├── .env.example           # Environment variables template
├── .gitignore            # Git ignore file
├── README.md             # This file
├── DEPLOYMENT.md         # Detailed deployment guide
├── templates/            # HTML templates
│   ├── base.html        # Base template with navigation
│   ├── index.html       # Home page
│   ├── products.html    # Product listing
│   ├── product_detail.html  # Product details
│   ├── cart.html        # Shopping cart
│   ├── checkout.html    # Checkout page
│   ├── orders.html      # Order history
│   ├── order_confirmation.html  # Order success
│   └── auth/            # Authentication templates
│       ├── login.html
│       └── register.html
└── static/              # Static files
    ├── css/
    │   └── style.css   # Custom styles
    ├── js/
    │   └── main.js     # JavaScript for interactivity
    └── images/          # Image assets
```

## How It Works

### Database Models

1. **User**: Stores user accounts with hashed passwords
2. **Category**: Product categories (Electronics, Fashion, etc.)
3. **Product**: Product information including price, stock, images
4. **CartItem**: Items in user's shopping cart
5. **Order**: Completed orders with shipping details
6. **OrderItem**: Individual products in each order

### Main Routes

- `/` - Home page with featured products
- `/products` - Browse all products with category filtering
- `/product/<id>` - View product details
- `/register` - Create new account
- `/login` - User login
- `/cart` - View shopping cart
- `/checkout` - Complete purchase
- `/orders` - View order history

## Quick Start

### Local Development

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd desimart
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables** (optional for development)
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

4. **Run the application**
   ```bash
   python app.py
   ```
   
   The app will be available at `http://localhost:5000`

### On Replit

The application is already configured to run on Replit:

1. Click the **Run** button at the top
2. The database will be automatically initialized with sample products
3. Access the website through the webview

## Deployment

See [DEPLOYMENT.md](DEPLOYMENT.md) for comprehensive deployment instructions including:

- Heroku
- Railway
- Render
- DigitalOcean App Platform
- Traditional VPS (Ubuntu/Nginx)

### Quick Deploy Options

**Heroku**:
```bash
heroku create your-app-name
heroku addons:create heroku-postgresql:mini
git push heroku main
```

**Railway**: Connect GitHub repo and deploy automatically

**Render**: Connect repo, set build command to `pip install -r requirements.txt` and start command to `gunicorn wsgi:app`

**Security Note**: Always set a strong `SECRET_KEY` environment variable in production. Generate one using:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

## Default Data

The application comes pre-loaded with:
- 6 product categories
- 12 sample Indian products with images
- Pricing in Indian Rupees (₹)

## Technologies Used

- **Backend**: Flask, Flask-Login, Flask-SQLAlchemy, Flask-WTF
- **Database**: PostgreSQL
- **Frontend**: Bootstrap 5, Custom CSS, JavaScript
- **Security**: Password hashing, CSRF protection, secure redirects

## For Beginners

### Adding New Products

Edit the `init_db()` function in `app.py` to add more products to the database.

### Customizing Styles

Modify `static/css/style.css` to change colors, fonts, and layout.

### Adding Features

The code is well-commented and organized. Each route handles one specific function, making it easy to understand and extend.

## Support

This is a learning project designed to be easy to understand and modify. Feel free to experiment and add new features!

## License

Free to use for learning and personal projects.
