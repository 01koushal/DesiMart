import os
from flask import Flask, render_template, redirect, url_for, flash, request, session
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from urllib.parse import urlparse, urljoin
from models import db, User, Product, Category, CartItem, Order, OrderItem
from forms import RegistrationForm, LoginForm, CheckoutForm

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SESSION_SECRET', 'dev-secret-key-change-in-production')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///desimart.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

def is_safe_url(target):
    ref_url = urlparse(request.host_url)
    test_url = urlparse(urljoin(request.host_url, target))
    return test_url.scheme in ('http', 'https') and ref_url.netloc == test_url.netloc

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route('/')
def index():
    featured_products = Product.query.limit(8).all()
    categories = Category.query.all()
    return render_template('index.html', products=featured_products, categories=categories)

@app.route('/products')
def products():
    category_id = request.args.get('category', type=int)
    search_query = request.args.get('search', '')
    
    query = Product.query
    
    if category_id:
        query = query.filter_by(category_id=category_id)
    
    if search_query:
        query = query.filter(Product.name.ilike(f'%{search_query}%'))
    
    all_products = query.all()
    categories = Category.query.all()
    
    return render_template('products.html', products=all_products, categories=categories, 
                         selected_category=category_id, search_query=search_query)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = Product.query.get_or_404(product_id)
    related_products = Product.query.filter_by(category_id=product.category_id).filter(Product.id != product_id).limit(4).all()
    return render_template('product_detail.html', product=product, related_products=related_products)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = RegistrationForm()
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        flash('Account created successfully! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('auth/register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(email=form.email.data).first()
        if user and user.check_password(form.password.data):
            login_user(user)
            flash('Login successful!', 'success')
            next_page = request.args.get('next')
            if next_page and is_safe_url(next_page):
                return redirect(next_page)
            return redirect(url_for('index'))
        else:
            flash('Invalid email or password', 'danger')
    
    return render_template('auth/login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/cart')
@login_required
def cart():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    total = sum(item.product.price * item.quantity for item in cart_items)
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/add_to_cart/<int:product_id>', methods=['POST'])
@login_required
def add_to_cart(product_id):
    product = Product.query.get_or_404(product_id)
    quantity = int(request.form.get('quantity', 1))
    
    cart_item = CartItem.query.filter_by(user_id=current_user.id, product_id=product_id).first()
    
    if cart_item:
        cart_item.quantity += quantity
    else:
        cart_item = CartItem(user_id=current_user.id, product_id=product_id, quantity=quantity)
        db.session.add(cart_item)
    
    db.session.commit()
    flash(f'{product.name} added to cart!', 'success')
    return redirect(request.referrer or url_for('products'))

@app.route('/update_cart/<int:item_id>', methods=['POST'])
@login_required
def update_cart(item_id):
    cart_item = CartItem.query.get_or_404(item_id)
    if cart_item.user_id != current_user.id:
        flash('Unauthorized action', 'danger')
        return redirect(url_for('cart'))
    
    quantity = int(request.form.get('quantity', 1))
    if quantity > 0:
        cart_item.quantity = quantity
        db.session.commit()
        flash('Cart updated!', 'success')
    
    return redirect(url_for('cart'))

@app.route('/remove_from_cart/<int:item_id>')
@login_required
def remove_from_cart(item_id):
    cart_item = CartItem.query.get_or_404(item_id)
    if cart_item.user_id != current_user.id:
        flash('Unauthorized action', 'danger')
        return redirect(url_for('cart'))
    
    db.session.delete(cart_item)
    db.session.commit()
    flash('Item removed from cart', 'info')
    return redirect(url_for('cart'))

@app.route('/checkout', methods=['GET', 'POST'])
@login_required
def checkout():
    cart_items = CartItem.query.filter_by(user_id=current_user.id).all()
    
    if not cart_items:
        flash('Your cart is empty!', 'warning')
        return redirect(url_for('products'))
    
    form = CheckoutForm()
    total = sum(item.product.price * item.quantity for item in cart_items)
    
    if form.validate_on_submit():
        address = f"{form.address_line1.data}, {form.address_line2.data}, {form.city.data}, {form.state.data} - {form.pincode.data}, Phone: {form.phone.data}"
        
        order = Order(user_id=current_user.id, total_amount=total, shipping_address=address, status='confirmed')
        db.session.add(order)
        
        for item in cart_items:
            order_item = OrderItem(order=order, product_id=item.product_id, quantity=item.quantity, price=item.product.price)
            db.session.add(order_item)
            db.session.delete(item)
        
        db.session.commit()
        flash('Order placed successfully!', 'success')
        return redirect(url_for('order_confirmation', order_id=order.id))
    
    return render_template('checkout.html', form=form, cart_items=cart_items, total=total)

@app.route('/order_confirmation/<int:order_id>')
@login_required
def order_confirmation(order_id):
    order = Order.query.get_or_404(order_id)
    if order.user_id != current_user.id:
        flash('Unauthorized access', 'danger')
        return redirect(url_for('index'))
    
    return render_template('order_confirmation.html', order=order)

@app.route('/orders')
@login_required
def orders():
    user_orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template('orders.html', orders=user_orders)

def init_db():
    with app.app_context():
        db.create_all()
        
        if Category.query.count() == 0:
            categories = [
                Category(name='Electronics', description='Latest gadgets and electronics'),
                Category(name='Fashion', description='Trending fashion and clothing'),
                Category(name='Home & Kitchen', description='Home essentials and kitchen items'),
                Category(name='Books', description='Books and stationery'),
                Category(name='Sports', description='Sports and fitness equipment'),
                Category(name='Beauty', description='Beauty and personal care')
            ]
            db.session.bulk_save_objects(categories)
            db.session.commit()
            
            products = [
                Product(name='Samsung Galaxy S23', description='Latest Samsung flagship smartphone with 256GB storage, 8GB RAM, and stunning AMOLED display', price=74999, category_id=1, stock=50, image_url='https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=500'),
                Product(name='Apple MacBook Air M2', description='Powerful and lightweight laptop perfect for work and creativity', price=114900, category_id=1, stock=30, image_url='https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500'),
                Product(name='Sony WH-1000XM5 Headphones', description='Premium noise-cancelling wireless headphones with exceptional sound quality', price=29990, category_id=1, stock=75, image_url='https://images.unsplash.com/photo-1545127398-14699f92334b?w=500'),
                Product(name='Men Cotton Kurta Set', description='Traditional Indian ethnic wear, perfect for festivals and occasions', price=1499, category_id=2, stock=100, image_url='https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?w=500'),
                Product(name='Women Silk Saree', description='Elegant silk saree with beautiful designs and vibrant colors', price=3499, category_id=2, stock=60, image_url='https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=500'),
                Product(name='Prestige Pressure Cooker', description='5L aluminium pressure cooker, essential for every Indian kitchen', price=1899, category_id=3, stock=120, image_url='https://images.unsplash.com/photo-1585515320310-259814833e62?w=500'),
                Product(name='Havells Air Fryer', description='Healthy cooking with 1200W air fryer, 4L capacity', price=4999, category_id=3, stock=40, image_url='https://images.unsplash.com/photo-1585515320310-259814833e62?w=500'),
                Product(name='The Alchemist by Paulo Coelho', description='International bestseller about following your dreams', price=299, category_id=4, stock=200, image_url='https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=500'),
                Product(name='Yoga Mat with Bag', description='Premium non-slip yoga mat with carrying bag', price=799, category_id=5, stock=85, image_url='https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=500'),
                Product(name='Lakme Face Cream', description='Daily moisturizing face cream for glowing skin', price=349, category_id=6, stock=150, image_url='https://images.unsplash.com/photo-1556228720-195a672e8a03?w=500'),
                Product(name='boAt Smartwatch', description='Fitness tracker with heart rate monitor and multiple sports modes', price=2499, category_id=1, stock=90, image_url='https://images.unsplash.com/photo-1579586337278-3befd40fd17a?w=500'),
                Product(name='Woodland Shoes', description='Durable and stylish outdoor shoes for men', price=2999, category_id=2, stock=70, image_url='https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500'),
            ]
            db.session.bulk_save_objects(products)
            db.session.commit()
            
            print('Database initialized with categories and products!')

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
