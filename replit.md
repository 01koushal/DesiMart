# DesiMart E-commerce Platform

## Overview
A complete Indian-themed e-commerce platform built with Flask. Features user authentication, product catalog, shopping cart, checkout, and order management. Designed for beginners with clean, well-organized code structure.

## Project Architecture

### Tech Stack
- **Backend**: Flask with SQLAlchemy ORM
- **Database**: PostgreSQL (via Replit integration)
- **Frontend**: Bootstrap 5 + Custom CSS
- **Authentication**: Flask-Login with password hashing
- **Forms**: Flask-WTF with CSRF protection

### File Structure
- `app.py`: Main application with all routes and business logic
- `models.py`: Database models (User, Product, Category, Cart, Order)
- `forms.py`: Form classes with validation
- `templates/`: Jinja2 HTML templates with base template inheritance
- `static/`: CSS and JavaScript files

### Database Schema
- **users**: User accounts with authentication
- **categories**: Product categories
- **products**: Product catalog with pricing and inventory
- **cart_items**: Shopping cart functionality
- **orders**: Order records with shipping info
- **order_items**: Order line items

## Recent Changes (Nov 12, 2025)
- Created complete e-commerce platform from scratch
- Implemented user authentication with secure password hashing
- Built product catalog with 6 categories and 12 sample products
- Added shopping cart and checkout functionality
- Implemented order history and confirmation pages
- Designed responsive UI with Indian color theme (orange/green gradients)
- Fixed security vulnerability: Added URL validation for login redirects
- Added SQLite fallback for database configuration

## Key Features
1. User registration and login
2. Product browsing with category filtering
3. Product search functionality
4. Shopping cart (add, update, remove items)
5. Checkout with shipping address form
6. Order confirmation and history
7. Responsive design for mobile/desktop
8. Indian e-commerce aesthetic (₹ currency, Indian products)

## Environment Variables
- `DATABASE_URL`: PostgreSQL connection (auto-configured)
- `SESSION_SECRET`: Flask session secret (auto-configured)

## Deployment
The project is configured for Replit deployment:
- Workflow: `flask-server` runs on port 5000
- Database: PostgreSQL via Replit integration
- Ready to publish with one click

## For Future Development
- Payment gateway integration (Stripe/Razorpay)
- Admin panel for product management
- User profile and address book
- Product reviews and ratings
- Wishlist functionality
- Email notifications
- Product recommendations
