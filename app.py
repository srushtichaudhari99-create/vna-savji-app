from flask import Flask, render_template, request, redirect
import urllib.parse
import os
from werkzeug.utils import secure_filename
import json

app = Flask(__name__)

# -----------------------------------------------------
# 🚨 MASTER RESTAURANT SWITCH 🚨
RESTAURANT_OPEN = True  
# -----------------------------------------------------

# Ensure there is a folder to save payment screenshots
os.makedirs('static/uploads', exist_ok=True)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/menu')
def menu():
    menu_categories = {
        "Thali": [
            {"name": "Chicken Thali", "price": 470, "desc": "Chicken Masala [Half]+Dry Chicken [Half]+1 Boiled Egg+3 Chapati+Rice [Subject to Availability]"},
            {"name": "Mini Chicken Thali", "price": 315, "desc": "Chicken Masala [2 Pieces]+2 Chapati+Plain Rice"},
            {"name": "Mini Mutton Thali", "price": 360, "desc": "Keema Unde [2 Pieces]+2 Chapati+Plain Rice"},
            {"name": "Mutton Thali", "price": 510, "desc": "Mutton Masala [2 Pieces]+Dry Keema Unde [2 Pieces]+3 Chapati+Single Boiled+Biryani Rice"}
        ],
        "Tandoori Veg Starters": [
            {"name": "Paneer Pahadi Kebab", "price": 360, "desc": "Vegetarian"},
            {"name": "Paneer Tikka Kebab", "price": 360, "desc": "Vegetarian"}
        ],
        "Savajis Special Starters": [
            {"name": "Chicken Dry", "price": 300, "desc": "1 Plate [4 Pieces]"},
            {"name": "Green Chicken Dry", "price": 320, "desc": "1 Plate [4 Pieces]"},
            {"name": "Green Mutton Dry", "price": 350, "desc": "1 Plate [4 Pieces]"},
            {"name": "Kaleji Dry", "price": 340, "desc": "1 Plate [4 Pieces]"},
            {"name": "Keema Unde Dry", "price": 340, "desc": "[Mutton Preparation] 1 Plate [4 Pieces]"},
            {"name": "Khari Boti", "price": 340, "desc": "1 Plate"},
            {"name": "Mutton Achar", "price": 350, "desc": "1 Plate"},
            {"name": "Mutton Dry", "price": 340, "desc": "1 Plate [4 Pieces]"}
        ],
        "Tandoori Non Veg Starters": [
            {"name": "Chicken Pahadi Kabab", "price": 380, "desc": ""},
            {"name": "Chicken Reshmi Kabab", "price": 380, "desc": ""},
            {"name": "Chicken Tandoori", "price": 380, "desc": ""},
            {"name": "Chicken Tikka Kabab", "price": 380, "desc": ""},
            {"name": "Tandoori Chicken Leg Piece", "price": 200, "desc": ""}
        ],
        "Savji Main Course": [
            {"name": "Chicken Handi [10 Pieces]", "price": 700, "desc": ""},
            {"name": "Chicken Masala", "price": 300, "desc": "1 Plate[4 Pcs + 500 Ml Gravy]"},
            {"name": "Green Chicken Masala", "price": 320, "desc": "1 Plate [4 Pcs + 500 Ml Gravy]"},
            {"name": "Green Mutton", "price": 350, "desc": "1 Plate [4 Pcs + 500 Ml Gravy]"},
            {"name": "Jigari Masala [1 Plate]", "price": 310, "desc": "Made of mutton"},
            {"name": "Kaleji Masala", "price": 340, "desc": "1 Plate [ 4 Pcs + 500 Ml]"},
            {"name": "Keema Masala", "price": 340, "desc": "Mutton Preparation 1 Plate [500 ml]"},
            {"name": "Keema Unde", "price": 340, "desc": "1 Plate [4 Pcs + 500 Ml Gravy"},
            {"name": "Methi Keema Masala", "price": 340, "desc": "Mutton Preparation 1 Plate [ 500 ml]"},
            {"name": "Mutton Handi [10 Pieces]", "price": 840, "desc": ""},
            {"name": "Mutton Masala", "price": 340, "desc": "1 Plate [ 4 Pcs + 500 Ml]"},
            {"name": "Sangam Savji [1 Plate]", "price": 460, "desc": ""}
        ],
        "Veg Main Course": [
            {"name": "Dal Fry", "price": 200, "desc": "Vegetarian"},
            {"name": "Dal Tadka", "price": 220, "desc": "Vegetarian"},
            {"name": "Kaju Curry", "price": 280, "desc": "Vegetarian"},
            {"name": "Kaju Masala", "price": 290, "desc": "Vegetarian"},
            {"name": "Paneer Butter Masala(Sweet)", "price": 320, "desc": "Vegetarian"},
            {"name": "Paneer Handi", "price": 320, "desc": "Vegetarian"},
            {"name": "Paneer Kaju Masala", "price": 320, "desc": "Vegetarian"},
            {"name": "Paneer Masala", "price": 270, "desc": "Vegetarian"},
            {"name": "Paneer Matar Masala", "price": 260, "desc": "Vegetarian"},
            {"name": "Paneer Pasanda", "price": 360, "desc": "Vegetarian"},
            {"name": "Paneer Rajwadi", "price": 350, "desc": "Vegetarian"},
            {"name": "Paneer Tikka Masala", "price": 280, "desc": "Vegetarian"},
            {"name": "Savajis Special Veg Keema", "price": 250, "desc": "Vegetarian"},
            {"name": "Sev Bhaji", "price": 220, "desc": "Vegetarian"},
            {"name": "Shenga Bhaji", "price": 220, "desc": "Vegetarian"},
            {"name": "Tomato Bhaji", "price": 220, "desc": "Vegetarian"}
        ],
        "Egg Main Course": [
            {"name": "Boiled Egg [2 Eggs]", "price": 60, "desc": ""},
            {"name": "Egg Bhurji", "price": 120, "desc": ""},
            {"name": "Egg Curry (In Nonveg Grevy)", "price": 180, "desc": ""},
            {"name": "Egg Masala", "price": 200, "desc": ""},
            {"name": "Egg Omelette", "price": 115, "desc": ""}
        ],
        "Breads": [
            {"name": "Biscuit Bhakri", "price": 30, "desc": "Vegetarian"},
            {"name": "Butter Chapati", "price": 45, "desc": "Vegetarian"},
            {"name": "Butter Kulcha", "price": 70, "desc": "Vegetarian"},
            {"name": "Butter Naan", "price": 70, "desc": "Vegetarian"},
            {"name": "Chapati", "price": 30, "desc": "Vegetarian"},
            {"name": "Charkhi Chapati", "price": 45, "desc": "Vegetarian"},
            {"name": "Garlic Butter Naan", "price": 75, "desc": "Vegetarian"},
            {"name": "Plain Naan", "price": 60, "desc": "Vegetarian"},
            {"name": "Tandoori Butter Roti", "price": 45, "desc": "Vegetarian"},
            {"name": "Tandoori Roti", "price": 40, "desc": "Vegetarian"},
            {"name": "Jowar Bhakri", "price": 40, "desc": "Vegetarian"}
        ],
        "Biryani": [
            {"name": "Mutton Dum Biryani", "price": 230, "desc": ""},
            {"name": "Veg Biryani", "price": 250, "desc": "Vegetarian"},
            {"name": "Chicken Dum Biryani", "price": 200, "desc": "Experience the aromatic and fragrant chicken dum biryani. Fragrant basmati rice layered with tender chicken and aromatic spices, slow cooked to perfection."},
            {"name": "Egg Biryani(In Nonveg Rice)", "price": 180, "desc": ""}
        ],
        "Non Veg Noodles": [
            {"name": "Chicken Hakka Noodles", "price": 310, "desc": ""},
            {"name": "Chicken Manchurian Noodles", "price": 330, "desc": ""},
            {"name": "Chicken Schezwan Noodles", "price": 320, "desc": ""}
        ],
        "Mineral Water": [
            {"name": "Mineral Water [1 Litre]", "price": 30, "desc": "Vegetarian"}
        ],
        "Non Veg Soups": [
            {"name": "Chicken Manchow Soup", "price": 210, "desc": ""},
            {"name": "Chicken Noodles Soup", "price": 210, "desc": ""}
        ],
        "Veg Soups": [
            {"name": "Noodles Soup", "price": 190, "desc": "Vegetarian"},
            {"name": "Tomato Soup", "price": 190, "desc": "Vegetarian"},
            {"name": "Veg Manchow Soup", "price": 190, "desc": "Vegetarian"}
        ],
        "Chinese Veg Starters": [
            {"name": "Veg Manchurian", "price": 260, "desc": "Vegetarian"},
            {"name": "Veg Paneer 65", "price": 320, "desc": "Vegetarian"},
            {"name": "Veg Paneer Manchurian", "price": 320, "desc": "Vegetarian"},
            {"name": "Veg Schezwan Manchurian", "price": 280, "desc": "Vegetarian"}
        ],
        "Chinese Non Veg Starters": [
            {"name": "Chicken 65", "price": 320, "desc": ""},
            {"name": "Chicken Chilli", "price": 320, "desc": ""},
            {"name": "Chicken Lollipop Oil Fry", "price": 320, "desc": ""},
            {"name": "Chicken Manchurian", "price": 320, "desc": ""},
            {"name": "Chicken Schezwan Manchurian", "price": 340, "desc": ""}
        ],
        "Rice": [
            {"name": "Dal Khichdi (Butter)", "price": 250, "desc": "Vegetarian"},
            {"name": "Dal Khichdi (Tadka)", "price": 240, "desc": "Vegetarian"},
            {"name": "Jeera Rice", "price": 120, "desc": "Vegetarian"},
            {"name": "Plain Rice", "price": 100, "desc": "Vegetarian"}
        ],
        "Non Veg Fried Rice": [
            {"name": "Chicken Fried Rice", "price": 300, "desc": ""},
            {"name": "Chicken Schezwan Fried Rice", "price": 310, "desc": ""},
            {"name": "Egg Fried Rice", "price": 280, "desc": ""}
        ],
        "Veg Noodles": [
            {"name": "Veg Hakka Noodles", "price": 240, "desc": "Vegetarian"},
            {"name": "Veg Manchurian Ball Noodles", "price": 270, "desc": "Vegetarian"},
            {"name": "Veg Paneer Noodles", "price": 280, "desc": "Vegetarian"},
            {"name": "Veg Schezwan Noodles", "price": 250, "desc": "Vegetarian"}
        ],
        "Veg Fried Rice": [
            {"name": "Veg Fried Rice", "price": 240, "desc": "Vegetarian"},
            {"name": "Veg Manchurian Ball Fried Rice", "price": 290, "desc": "Vegetarian"},
            {"name": "Veg Paneer Fried Rice", "price": 300, "desc": "Vegetarian"},
            {"name": "Veg Schezwan Fried Rice", "price": 250, "desc": "Vegetarian"}
        ]
    }
    
    return render_template('menu.html', menu_data=menu_categories, is_open=RESTAURANT_OPEN)

# 🚨 NEW: This route flips the switch when you click the button 🚨
@app.route('/toggle')
def toggle():
    global RESTAURANT_OPEN
    RESTAURANT_OPEN = not RESTAURANT_OPEN
    return redirect('/menu')

@app.route('/checkout')
def checkout():
    amount = request.args.get('amount', '0')
    
    upi_id = "your_actual_upi_id@bank" 
    business_name = "V.N.A Savji"
    
    upi_url = f"upi://pay?pa={upi_id}&pn={urllib.parse.quote(business_name)}&am={amount}&cu=INR"
    qr_image_url = f"https://api.qrserver.com/v1/create-qr-code/?size=250x250&data={urllib.parse.quote(upi_url)}"
    
    return render_template('checkout.html', amount=amount, qr_image_url=qr_image_url)

@app.route('/success', methods=['POST'])
def success():
    name = request.form.get('customer_name', 'Unknown')
    phone = request.form.get('customer_phone', 'Unknown')
    address = request.form.get('customer_address', 'Unknown')
    txn_id = request.form.get('transaction_id', 'Unknown')
    cart_json = request.form.get('cart_data', '{}')
    
    screenshot = request.files.get('payment_screenshot')
    if screenshot:
        filename = secure_filename(screenshot.filename)
        screenshot.save(os.path.join('static/uploads', filename))
    
    cart = json.loads(cart_json)
    order_text = ""
    for item, details in cart.items():
        order_text += f"▪️ {details['qty']}x {item}\n"

    whatsapp_msg = (
        f"🔔 *NEW ORDER - V.N.A SAVJI* 🔔\n\n"
        f"👤 *Name:* {name}\n"
        f"📞 *Phone:* {phone}\n"
        f"🏠 *Address:* {address}\n\n"
        f"🍲 *ORDER DETAILS:*\n{order_text}\n"
        f"💰 *Transaction ID:* {txn_id}\n\n"
        f"_(Customer: Please attach your payment screenshot to this message and hit send!)_"
    )
    
    encoded_msg = urllib.parse.quote(whatsapp_msg)
    wa_link = f"https://wa.me/918668533766?text={encoded_msg}"
    
    return render_template('success.html', wa_link=wa_link)

if __name__ == '__main__':
    app.run(debug=True)