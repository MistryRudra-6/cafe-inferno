from flask import Flask, request, jsonify, send_from_directory
import os
import json
from datetime import datetime

app = Flask(__name__, static_folder='.', static_url_path='')

BOOKINGS_FILE = "bookings.json"
QUERIES_FILE = "queries.json"
REVIEWS_FILE = "reviews.json"

def init_json_file(filename, default_data=[]):
    """Creates a JSON database file with default data if it doesn't exist."""
    if not os.path.exists(filename):
        with open(filename, 'w') as f:
            json.dump(default_data, f, indent=4)

# Initialize database files
init_json_file(BOOKINGS_FILE)
init_json_file(QUERIES_FILE)

DEFAULT_REVIEWS = [
    {
        "name": "Rudra Patel",
        "rating": 5,
        "text": "Absolutely spectacular vibes! The Inferno Flambé Cappuccino is a literal showstopper. Highly recommend the cozy rain sounds while sipping!"
    },
    {
        "name": "Kavya Shah",
        "rating": 5,
        "text": "The Diablo Inferno Pizza was cooked to perfection. The spice kicks in exactly where it needs to. Best cozy cafe in town!"
    },
    {
        "name": "Aarav Mehta",
        "rating": 4,
        "text": "Loved the Biscoff Tiramisu, it melts in your mouth. 'Thakar Kare E Thik' quote adds a beautiful, grounded Gujarati heritage feel to the modern layout."
    }
]
init_json_file(REVIEWS_FILE, DEFAULT_REVIEWS)

@app.route('/')
def index():
    """Serves the main frontend index.html."""
    return send_from_directory('.', 'index.html')

# --- API Endpoints ---

@app.route('/api/book', methods=['POST'])
def book_table():
    """Handles table reservation submissions."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400
            
        name = data.get("name")
        email = data.get("email")
        phone = data.get("phone")
        date_str = data.get("date")
        time_str = data.get("time")
        guests = data.get("guests")
        area = data.get("area")
        
        if not all([name, email, phone, date_str, time_str, guests, area]):
            return jsonify({"error": "Missing required booking details"}), 400
            
        booking_entry = {
            "id": datetime.now().strftime("%Y%m%d%H%M%S"),
            "name": name,
            "email": email,
            "phone": phone,
            "date": date_str,
            "time": time_str,
            "guests": int(guests),
            "area": area,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Save to bookings.json
        with open(BOOKINGS_FILE, 'r+') as f:
            bookings = json.load(f)
            bookings.append(booking_entry)
            f.seek(0)
            json.dump(bookings, f, indent=4)
            f.truncate()
            
        return jsonify({"success": True, "message": "Table booked successfully!", "booking_id": booking_entry["id"]})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/query', methods=['POST'])
def submit_query():
    """Handles contact and customized catering inquiries."""
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400
            
        name = data.get("name")
        email = data.get("email")
        subject = data.get("subject")
        message = data.get("message")
        
        # Optional fields from order customizations
        custom_items = data.get("custom_items")
        delivery_mode = data.get("delivery_mode")
        total_paid = data.get("total_paid")
        payment_method = data.get("payment_method")
        
        if not all([name, email, subject, message]):
            return jsonify({"error": "Missing required query details"}), 400
            
        query_entry = {
            "id": datetime.now().strftime("%Y%m%d%H%M%S"),
            "name": name,
            "email": email,
            "subject": subject,
            "message": message,
            "custom_items": custom_items,
            "delivery_mode": delivery_mode,
            "total_paid": total_paid,
            "payment_method": payment_method,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Save to queries.json
        with open(QUERIES_FILE, 'r+') as f:
            queries = json.load(f)
            queries.append(query_entry)
            f.seek(0)
            json.dump(queries, f, indent=4)
            f.truncate()
            
        return jsonify({"success": True, "message": "Query logged successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/api/review', methods=['GET', 'POST'])
def handle_reviews():
    """Processes getting or adding reviews."""
    if request.method == 'GET':
        try:
            with open(REVIEWS_FILE, 'r') as f:
                reviews = json.load(f)
            return jsonify(reviews)
        except Exception as e:
            return jsonify({"error": str(e)}), 500
            
    elif request.method == 'POST':
        try:
            data = request.get_json()
            if not data:
                return jsonify({"error": "No data provided"}), 400
                
            name = data.get("name")
            rating = data.get("rating")
            text = data.get("text")
            
            if not all([name, rating, text]):
                return jsonify({"error": "Missing review parameters"}), 400
                
            review_entry = {
                "name": name,
                "rating": int(rating),
                "text": text
            }
            
            with open(REVIEWS_FILE, 'r+') as f:
                reviews = json.load(f)
                reviews.append(review_entry)
                f.seek(0)
                json.dump(reviews, f, indent=4)
                f.truncate()
                
            return jsonify({"success": True, "message": "Review added!"})
        except Exception as e:
            return jsonify({"error": str(e)}), 500

# Catch-all to serve static files (like style.css, app.js, images)
@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

if __name__ == '__main__':
    print("Cafe Inferno Flask Server starting at http://localhost:5000")
    app.run(debug=True, port=5000)
