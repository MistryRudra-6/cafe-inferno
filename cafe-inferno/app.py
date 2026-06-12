import streamlit as st
import pandas as pd
import sqlite3
import json
import os
import base64
from datetime import datetime, date

# --- Page Configurations ---
st.set_page_config(
    page_title="Cafe Inferno by Rudra",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Base64 Image Caching Helper ---
@st.cache_data
def get_image_base64(path):
    try:
        with open(path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode('utf-8')
    except Exception:
        return ""

def get_image_source(image_path_or_url):
    if not image_path_or_url:
        return ""
    if image_path_or_url.startswith("http"):
        return image_path_or_url
    else:
        img_base64 = get_image_base64(image_path_or_url)
        return f"data:image/png;base64,{img_base64}" if img_base64 else ""



# Load Custom Stylesheet
styles_path = os.path.join(os.path.dirname(__file__), "styles.css")
if os.path.exists(styles_path):
    with open(styles_path, "r") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# --- SQLite Database Helper ---
DB_PATH = "cafe_database.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    # 1. Bookings table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            phone TEXT NOT NULL,
            guests INTEGER NOT NULL,
            booking_date TEXT NOT NULL,
            booking_time TEXT NOT NULL,
            area TEXT NOT NULL,
            notes TEXT,
            timestamp TEXT NOT NULL
        )
    """)
    # 2. Orders table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cart_items TEXT NOT NULL,
            delivery_mode TEXT NOT NULL,
            extra_details TEXT,
            payment_method TEXT NOT NULL,
            total_paid REAL NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    # 3. Reviews table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            rating INTEGER NOT NULL,
            review_text TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
    """)
    conn.commit()

    # Seed default reviews
    cursor.execute("SELECT COUNT(*) FROM reviews")
    if cursor.fetchone()[0] == 0:
        default_reviews = [
            ("Rudra Patel", 5, "Absolutely spectacular vibes! The Inferno Flambé Cappuccino is a literal showstopper. Highly recommend the cozy rain sounds while sipping!", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            ("Kavya Shah", 5, "The Diablo Inferno Pizza was cooked to perfection. The spice kicks in exactly where it needs to. Best cozy cafe in town!", datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
            ("Aarav Mehta", 4, "Loved the Biscoff Tiramisu, it melts in your mouth. 'Thakar Kare E Thik' quote adds a beautiful, grounded Gujarati heritage feel to the modern layout.", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        ]
        cursor.executemany("INSERT INTO reviews (name, rating, review_text, timestamp) VALUES (?, ?, ?, ?)", default_reviews)
        conn.commit()
    conn.close()

init_db()

# --- Load Database Data ---
def save_booking(name, email, phone, guests, b_date, b_time, area, notes):
    conn = get_connection()
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO bookings (name, email, phone, guests, booking_date, booking_time, area, notes, timestamp)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, email, phone, guests, str(b_date), str(b_time), area, notes, timestamp))
    conn.commit()
    conn.close()

def save_order(cart_json, mode, details, pay_method, total):
    conn = get_connection()
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO orders (cart_items, delivery_mode, extra_details, payment_method, total_paid, timestamp)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (cart_json, mode, details, pay_method, total, timestamp))
    conn.commit()
    conn.close()

def save_review(name, rating, text):
    conn = get_connection()
    cursor = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("""
        INSERT INTO reviews (name, rating, review_text, timestamp)
        VALUES (?, ?, ?, ?)
    """, (name, rating, text, timestamp))
    conn.commit()
    conn.close()

def get_reviews_list():
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM reviews ORDER BY timestamp DESC", conn)
    conn.close()
    return df

# --- Initialize Session State Cart ---
if "cart" not in st.session_state:
    st.session_state.cart = []

# --- Menu Items Database (25 Items, 200 - 750 INR) ---
MENU_DATA = [
    # COFFEES
    {"id": "c1", "title": "Inferno Flambé Cappuccino", "category": "Coffees", "price": 280, "desc": "Double espresso pull with steamed milk, topped with a caramelized brown sugar crust ignited table-side.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1541167760496-1628856ab772?q=80&w=600&auto=format&fit=crop"},
    {"id": "c2", "title": "Spiced Amber Latte", "category": "Coffees", "price": 260, "desc": "Rich espresso blended with velvety textured milk, infused with cinnamon, green cardamom, and organic maple syrup.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1509042239860-f550ce710b93?q=80&w=600&auto=format&fit=crop"},
    {"id": "c3", "title": "Hazelnut Charcoal Brew", "category": "Coffees", "price": 290, "desc": "Slow-dripped cold brew coffee blended with activated coconut charcoal and sweet roasted hazelnut syrup.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1517701550927-30cf4ba1dba5?q=80&w=600&auto=format&fit=crop"},
    {"id": "c4", "title": "Classic Irish Roast", "category": "Coffees", "price": 320, "desc": "Dark roast espresso, non-alcoholic Irish cream infusion, topped with a thick layer of cold-whipped heavy cream.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?q=80&w=600&auto=format&fit=crop"},
    {"id": "c5", "title": "Cocoa Smoked Mocha", "category": "Coffees", "price": 300, "desc": "Espresso infused with dark cocoa powder smoked over oak chips, steamed milk, and dark chocolate curls.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1578314675249-a6910f80cc4e?q=80&w=600&auto=format&fit=crop"},
    {"id": "c6", "title": "Rosemary Espresso Tonic", "category": "Coffees", "price": 270, "desc": "A refreshing iced blend of single-origin espresso, premium tonic water, and a charred sprig of fresh rosemary.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1553909489-cd47e0907980?q=80&w=600&auto=format&fit=crop"},
    
    # MATCHAS
    {"id": "m1", "title": "Ceremonial Uji Matcha Latte", "category": "Matchas", "price": 350, "desc": "Stone-ground premium Uji matcha whisked to perfect frothiness, served with sweet steamed milk.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1536256263959-770b48d82b0a?q=80&w=600&auto=format&fit=crop"},
    {"id": "m2", "title": "Lavender Sweet Honey Matcha", "category": "Matchas", "price": 380, "desc": "Vibrant green matcha whisked with lavender-infused honey and almond milk over ice.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1515694590185-73647ba02c10?q=80&w=600&auto=format&fit=crop"},
    {"id": "m3", "title": "Iced Coconut Matcha Sparkler", "category": "Matchas", "price": 390, "desc": "A layering of coconut water, cold whisked matcha, and sparkling club soda with lime.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1513558161293-cdaf765ed2fd?q=80&w=600&auto=format&fit=crop"},
    {"id": "m4", "title": "Charcoal Swirl Matcha", "category": "Matchas", "price": 420, "desc": "Beautiful swirling layers of activated charcoal espresso syrup, traditional matcha, and oat milk.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1576092768241-dec231879fc3?q=80&w=600&auto=format&fit=crop"},
    {"id": "m5", "title": "Matcha Affogato Float", "category": "Matchas", "price": 450, "desc": "A thick scoop of madagascar vanilla ice cream drowned in a hot double-whisk of ceremonial matcha.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1563805042-7684c019e1cb?q=80&w=600&auto=format&fit=crop"},

    # PIZZAS
    {"id": "p1", "title": "Diablo Inferno Pizza", "category": "Pizzas", "price": 590, "desc": "Spicy house marinara, melted mozzarella, peri-peri chunks, jalapenos, and a finishing drizzle of hot honey.", "veg": True, "spicy": True, "image": "https://images.unsplash.com/photo-1513104890138-7c749659a591?q=80&w=600&auto=format&fit=crop"},
    {"id": "p2", "title": "Rustic Truffle Mushroom Pizza", "category": "Pizzas", "price": 650, "desc": "Creamy garlic sauce base, forest shiitake, button mushrooms, fresh mozzarella, finished with white truffle oil.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1604068549290-dea0e4a305ca?q=80&w=600&auto=format&fit=crop"},
    {"id": "p3", "title": "Margherita Supreme", "category": "Pizzas", "price": 480, "desc": "Classic slow-cooked heirloom tomato pomodoro, fresh buffalo mozzarella, hand-torn basil leaves, extra virgin olive oil.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?q=80&w=600&auto=format&fit=crop"},
    {"id": "p4", "title": "Garden Pesto Feta Pizza", "category": "Pizzas", "price": 520, "desc": "Herby basil pesto, flame-roasted bell peppers, red onions, kalamata olives, topped with crumbled high-grade feta.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1593560708920-61dd98c46a4e?q=80&w=600&auto=format&fit=crop"},
    {"id": "p5", "title": "Smoky Tandoori Paneer Pizza", "category": "Pizzas", "price": 560, "desc": "Tandoori marinated paneer cubes, smoky molasses barbecue sauce, red onions, bell peppers, mozzarella cheese.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?q=80&w=600&auto=format&fit=crop"},
    {"id": "p6", "title": "Four-Cheese Campfire Pizza", "category": "Pizzas", "price": 620, "desc": "Stone-baked crust loaded with a decadent blend of mozzarella, sharp cheddar, creamy gorgonzola, and aged parmesan.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1573821663912-569905455b1c?q=80&w=600&auto=format&fit=crop"},
    {"id": "p7", "title": "Spicy Peri-Peri Volcano Pizza", "category": "Pizzas", "price": 680, "desc": "A fiery combination of red hot ghost pepper sauce, spiked bell peppers, red jalapenos, onion rings, and peri-peri drizzle.", "veg": True, "spicy": True, "image": "https://images.unsplash.com/photo-1628840042765-356cda07504e?q=80&w=600&auto=format&fit=crop"},

    # BURGERS
    {"id": "b1", "title": "Inferno Smoked Cheese Burger", "category": "Burgers", "price": 380, "desc": "Handmade spiced vegetable patty, smoked cheddar, house burger sauce, inside a charcoal toasted brioche bun.", "veg": True, "spicy": True, "image": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?q=80&w=600&auto=format&fit=crop"},
    {"id": "b2", "title": "Crispy Portobello Melt Burger", "category": "Burgers", "price": 420, "desc": "Panko-crusted whole portobello mushroom stuffed with swiss cheese, garlic aioli, lettuce, and sliced tomato.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1550547660-d9450f859349?q=80&w=600&auto=format&fit=crop"},
    {"id": "b3", "title": "Avocado Crunch Brioche Burger", "category": "Burgers", "price": 460, "desc": "Crispy mixed bean patty, chunky fresh avocado mash, spicy chipotle spread, and crunchy pickled cucumber pickles.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1586190848861-99aa4a171e90?q=80&w=600&auto=format&fit=crop"},
    {"id": "b4", "title": "Spicy Sriracha Paneer Burger", "category": "Burgers", "price": 390, "desc": "Crispy fried cottage cheese slab tossed in zesty sriracha sauce, sesame coleslaw, and fresh green lettuce.", "veg": True, "spicy": True, "image": "https://images.unsplash.com/photo-1521305916504-4a1121188589?q=80&w=600&auto=format&fit=crop"},

    # DESSERTS & SIDES
    {"id": "d1", "title": "Sizzling Skillet Brownie", "category": "Desserts & Sides", "price": 390, "desc": "Rich walnut chocolate brownie served on a hot iron skillet with bubbling chocolate fudge sauce and vanilla gelato.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?q=80&w=600&auto=format&fit=crop"},
    {"id": "d2", "title": "Lotus Biscoff Tiramisu", "category": "Desserts & Sides", "price": 420, "desc": "A cozy twist on tiramisu using Biscoff cookie butter, espresso-soaked ladyfingers, and mascarpone cream.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?q=80&w=600&auto=format&fit=crop"},
    {"id": "d3", "title": "Wood-Fired Garlic Dough Knots", "category": "Desserts & Sides", "price": 250, "desc": "Twisted pizza dough knots baked in the fire brick oven, brushed with herb garlic butter, served with hot marinara.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1608897013039-887f21d8c804?q=80&w=600&auto=format&fit=crop"},
    {"id": "d4", "title": "Smoked Paprika Cheese Fries", "category": "Desserts & Sides", "price": 290, "desc": "Crispy golden potato fries seasoned with smoked paprika and smothered in our hot-melt cheddar cheese sauce.", "veg": True, "spicy": False, "image": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?q=80&w=600&auto=format&fit=crop"}
]


# --- Sidebar ---
with st.sidebar:
    st.markdown("<span class='brand-text'>Cafe Inferno</span>", unsafe_allow_html=True)
    st.markdown("<span class='by-text'>by Rudra</span>", unsafe_allow_html=True)
    
    # Gujarati quote card
    st.markdown("""
    <div class="gujarati-quote-card">
        <div class="guj-text">"ઠાકર કરે એ ઠીક"</div>
        <div class="guj-trans">"Thakar Kare E Thik"</div>
        <div class="guj-sub">— Trust the journey, embrace the warmth —</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    
    # Soundscape Audio Player
    st.markdown("""
    <div style="background-color: #F4EBE1; border-radius: 12px; padding: 15px; border: 1px solid rgba(214, 110, 58, 0.2); margin-bottom: 20px; box-shadow: 0 4px 15px rgba(74, 59, 50, 0.03);">
        <p style="margin:0 0 8px 0; font-size:13px; color:#8C3B1A; font-weight: 600; font-family:'Outfit', sans-serif;">🔊 Ambient Cafe Soundscape</p>
        <audio controls loop style="width: 100%; height: 32px;">
            <source src="https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3" type="audio/mp3">
            Your browser does not support the audio element.
        </audio>
    </div>
    """, unsafe_allow_html=True)

    # Contact card
    st.markdown("### 👤 Cafe Info")
    st.markdown("""
    **Owner**: Rudra Mistry
    
    📧 **rudramistry@cafeinferno.com**
    
    📞 **+91 98765 43210**
    """)
    st.markdown("---")
    # Location
    st.markdown("### 📍 Location")
    st.markdown("""
    Vandematram Road, Gota, Ahmedabad, Gujarat (Near Vandematram Railway Crossing)
    """)

# --- Top Banner ---
st.markdown("""
<div class='disclaimer-banner'>
    <strong>🔥 Ambience Notice:</strong> Savor our charcoal-fired pizzas, ceremonial matcha brews, and wood-roasted lattes next to our brick oven sparks.
</div>
""", unsafe_allow_html=True)

st.title("🔥 Cafe Inferno by Rudra")
st.markdown("Experience culinary sparks: specialty coffees, stone-ground matchas, and wood-fired gourmet pizzas.")

# Tabs
tab_menu, tab_cart, tab_booking, tab_guestbook, tab_manager = st.tabs([
    "🍕 Hearth Menu", 
    "🛒 View Cart", 
    "📅 Book a Table", 
    "✍️ Guestbook Reviews", 
    "📂 Manager Console"
])

# ================= TAB 1: HEARTH MENU =================
with tab_menu:
    st.markdown("### ✨ Chef's Signature Spotlights")
    st.markdown("Our absolute favorites, handcrafted to ignite your culinary passion.")
    
    # 5 main spotlight items
    spotlight_ids = ["c1", "m1", "p1", "b1", "d1"]
    spotlight_items = [item for item in MENU_DATA if item["id"] in spotlight_ids]
    
    # Render Spotlight Grid (5 Columns)
    spot_cols = st.columns(len(spotlight_items))
    for idx, item in enumerate(spotlight_items):
        with spot_cols[idx]:
            img_src = get_image_source(item["image"])
            img_html = f'<div class="menu-card-img-wrap"><img class="menu-card-img" src="{img_src}" alt="{item["title"]}"></div>' if img_src else ""
            
            badge_type = "Veg" if item["veg"] else "Non-Veg"
            spicy_label = " 🔥 Spicy" if item["spicy"] else ""
            badge_class = "veg-spicy" if item["spicy"] else "veg"
            
            card_html = f"""
            <div class="menu-card spotlight-menu-card">
                {img_html}
                <div class="menu-card-content">
                    <span class="menu-badge" style="background-color: #F6EDE4; color: #8C3B1A; border: 1px solid rgba(140, 59, 26, 0.2);">⭐ Spotlight</span>
                    <span class="menu-badge {badge_class}">{badge_type}{spicy_label}</span>
                    <h4 class="menu-card-title">{item['title']}</h4>
                    <p class="menu-card-desc">{item['desc']}</p>
                    <div class="menu-card-footer">
                        <span class="menu-card-price">₹{item['price']}</span>
                    </div>
                </div>
            </div>
            """.replace("\n", " ")
            st.markdown(card_html, unsafe_allow_html=True)
            
            # Customization expander
            with st.expander("🛠️ Customize & Add"):
                size = st.radio("Size Option", ["Regular", "Large (+₹50)"], key=f"spot_size_{item['id']}")
                
                milk = None
                if item["category"] in ["Coffees", "Matchas"]:
                    milk = st.selectbox("Milk Preference", ["Whole Milk", "Almond Milk (+₹40)", "Oat Milk (+₹50)"], key=f"spot_milk_{item['id']}")
                    
                toppings = []
                if item["category"] == "Pizzas":
                    toppings = st.multiselect("Extra Toppings", ["Extra Cheese (+₹60)", "Spicy Jalapenos (+₹30)", "Smoked Olives (+₹30)"], key=f"spot_tops_{item['id']}")
                    
                notes = st.text_input("Special Requirements / Customs", placeholder="e.g. less sugar, extra hot...", key=f"spot_notes_{item['id']}")
                
                if st.button("Add to Order Stack", key=f"spot_add_{item['id']}", use_container_width=True):
                    # Calculate pricing modifications
                    final_price = item["price"]
                    custom_tags = []
                    
                    if "Large" in size:
                        final_price += 50
                        custom_tags.append("Large")
                    else:
                        custom_tags.append("Regular")
                        
                    if milk:
                        if "Almond" in milk:
                            final_price += 40
                            custom_tags.append("Almond Milk")
                        elif "Oat" in milk:
                            final_price += 50
                            custom_tags.append("Oat Milk")
                        else:
                            custom_tags.append("Whole Milk")
                            
                    if toppings:
                        for top in toppings:
                            if "Cheese" in top:
                                final_price += 60
                                custom_tags.append("Extra Cheese")
                            elif "Jalapenos" in top:
                                final_price += 30
                                custom_tags.append("Jalapenos")
                            elif "Olives" in top:
                                final_price += 30
                                custom_tags.append("Olives")

                    # Create unique key
                    instance_id = f"{item['id']}_spot_{size}_{milk or ''}_{'_'.join(toppings)}_{notes[:10]}"
                    
                    cart_item = {
                        "instance_id": instance_id,
                        "id": item["id"],
                        "title": item["title"],
                        "price": final_price,
                        "category": item["category"],
                        "custom_tags": custom_tags,
                        "notes": notes.strip(),
                        "quantity": 1
                    }
                    
                    # Add to cart session state
                    existing = next((i for i in st.session_state.cart if i["instance_id"] == cart_item["instance_id"]), None)
                    if existing:
                        existing["quantity"] += 1
                    else:
                        st.session_state.cart.append(cart_item)
                        
                    st.toast(f"Added {item['title']} to your hearth order!", icon="🍕")
                    st.rerun()

    st.markdown("---")
    st.markdown("### 🍕 Browse Menu Categories")
    st.markdown("Select a category below to browse the full menu and order.")
    
    # Category Filter Selector
    categories = ["All Specialties", "Coffees", "Matchas", "Pizzas", "Burgers", "Desserts & Sides"]
    selected_cat = st.segmented_control("Select Category", categories, default="All Specialties")
    
    # Filter menu items
    if selected_cat == "All Specialties":
        filtered_menu = MENU_DATA
    else:
        filtered_menu = [item for item in MENU_DATA if item["category"] == selected_cat]

    # Grid Display (3 Columns)
    cols_per_row = 3
    rows = [filtered_menu[i:i + cols_per_row] for i in range(0, len(filtered_menu), cols_per_row)]
    
    for row in rows:
        grid_cols = st.columns(cols_per_row)
        for idx, item in enumerate(row):
            with grid_cols[idx]:
                img_src = get_image_source(item["image"])
                img_html = f'<div class="menu-card-img-wrap"><img class="menu-card-img" src="{img_src}" alt="{item["title"]}"></div>' if img_src else ""
                
                # Check labels
                badge_type = "Veg" if item["veg"] else "Non-Veg"
                spicy_label = " 🔥 Spicy" if item["spicy"] else ""
                badge_class = "veg-spicy" if item["spicy"] else "veg"
                
                card_html = f"""
                <div class="menu-card">
                    {img_html}
                    <div class="menu-card-content">
                        <span class="menu-badge {badge_class}">{badge_type}{spicy_label}</span>
                        <h4 class="menu-card-title">{item['title']}</h4>
                        <p class="menu-card-desc">{item['desc']}</p>
                        <div class="menu-card-footer">
                            <span class="menu-card-price">₹{item['price']}</span>
                        </div>
                    </div>
                </div>
                """.replace("\n", " ")
                st.markdown(card_html, unsafe_allow_html=True)
                
                # Customization expander
                with st.expander("🛠️ Customize & Add to Stack"):
                    size = st.radio("Size Option", ["Regular", "Large (+₹50)"], key=f"size_{item['id']}")
                    
                    milk = None
                    if item["category"] in ["Coffees", "Matchas"]:
                        milk = st.selectbox("Milk Preference", ["Whole Milk", "Almond Milk (+₹40)", "Oat Milk (+₹50)"], key=f"milk_{item['id']}")
                        
                    toppings = []
                    if item["category"] == "Pizzas":
                        toppings = st.multiselect("Extra Toppings", ["Extra Cheese (+₹60)", "Spicy Jalapenos (+₹30)", "Smoked Olives (+₹30)"], key=f"tops_{item['id']}")
                        
                    notes = st.text_input("Special Requirements / Customs", placeholder="e.g. less sugar, extra hot, double shot, extra spicy...", key=f"notes_{item['id']}")
                    
                    if st.button("Add to Order Stack", key=f"add_{item['id']}", use_container_width=True):
                        # Calculate pricing modifications
                        final_price = item["price"]
                        custom_tags = []
                        
                        if "Large" in size:
                            final_price += 50
                            custom_tags.append("Large")
                        else:
                            custom_tags.append("Regular")
                            
                        if milk:
                            if "Almond" in milk:
                                final_price += 40
                                custom_tags.append("Almond Milk")
                            elif "Oat" in milk:
                                final_price += 50
                                custom_tags.append("Oat Milk")
                            else:
                                custom_tags.append("Whole Milk")
                                
                        if toppings:
                            for top in toppings:
                                if "Cheese" in top:
                                    final_price += 60
                                    custom_tags.append("Extra Cheese")
                                elif "Jalapenos" in top:
                                    final_price += 30
                                    custom_tags.append("Jalapenos")
                                elif "Olives" in top:
                                    final_price += 30
                                    custom_tags.append("Olives")

                        # Create unique key
                        instance_id = f"{item['id']}_{size}_{milk or ''}_{'_'.join(toppings)}_{notes[:10]}"
                        
                        cart_item = {
                            "instance_id": instance_id,
                            "id": item["id"],
                            "title": item["title"],
                            "price": final_price,
                            "category": item["category"],
                            "custom_tags": custom_tags,
                            "notes": notes.strip(),
                            "quantity": 1
                        }
                        
                        # Add to cart session state
                        existing = next((i for i in st.session_state.cart if i["instance_id"] == cart_item["instance_id"]), None)
                        if existing:
                            existing["quantity"] += 1
                        else:
                            st.session_state.cart.append(cart_item)
                            
                        st.toast(f"Added {item['title']} to your hearth order!", icon="🍕")
                        st.rerun()

# ================= TAB 2: VIEW CART & CHECKOUT =================
with tab_cart:
    st.markdown("### 🛒 Order Checkout Stack")
    
    if not st.session_state.cart:
        st.info("Your order stack is empty. Add items from the menu to ignite the fire!")
    else:
        col_list, col_checkout = st.columns([3, 2])
        
        # 1. Cart Items List
        with col_list:
            st.markdown("#### Items in your Stack")
            subtotal = 0
            
            # Draw items
            for idx, c_item in enumerate(st.session_state.cart):
                item_total = c_item["price"] * c_item["quantity"]
                subtotal += item_total
                
                custom_desc = " | ".join(c_item["custom_tags"])
                notes_desc = f"Request: \"{c_item['notes']}\"" if c_item["notes"] else ""
                
                # HTML Card
                cart_html = f"""
                <div class="cart-summary-item">
                    <div style="display:flex; justify-content:space-between;">
                        <span class="cart-summary-title">{c_item['title']} (x{c_item['quantity']})</span>
                        <span style="font-weight:700; color:#8C3B1A;">₹{item_total:,}</span>
                    </div>
                    <div class="cart-summary-mods">{custom_desc}</div>
                    {f'<div class="cart-summary-notes">🔥 {notes_desc}</div>' if notes_desc else ''}
                </div>
                """.replace("\n", " ")
                st.markdown(cart_html, unsafe_allow_html=True)
                
                # Delete Item button
                if st.button("Delete Item", key=f"del_cart_{idx}"):
                    st.session_state.cart.pop(idx)
                    st.rerun()
                    
            # Upselling suggestions logic
            st.markdown("---")
            has_pizza = any(i["category"] == "Pizzas" for i in st.session_state.cart)
            has_drink = any(i["category"] in ["Coffees", "Matchas"] for i in st.session_state.cart)
            has_dessert = any(i["category"] == "Desserts & Sides" for i in st.session_state.cart)
            
            if has_pizza and not has_drink:
                st.markdown("""
                <div class="suggest-box">
                    <strong>🍕 Chef's Recommendation:</strong> Pair your stone-baked pizza with our signature **Ceremonial Uji Matcha Latte** for a fresh green boost!
                </div>
                """, unsafe_allow_html=True)
                if st.button("Add Ceremonial Matcha Latte to Cart (₹350)"):
                    matcha_item = next(i for i in MENU_DATA if i["id"] == "m1")
                    st.session_state.cart.append({
                        "instance_id": "m1_Regular_WholeMilk__",
                        "id": "m1",
                        "title": matcha_item["title"],
                        "price": 350,
                        "category": "Matchas",
                        "custom_tags": ["Regular", "Whole Milk"],
                        "notes": "",
                        "quantity": 1
                    })
                    st.rerun()
            elif has_drink and not has_dessert:
                st.markdown("""
                <div class="suggest-box">
                    <strong>☕ Sweeten your stack:</strong> Match your smoked coffee with our skillet dessert **Sizzling Skillet Brownie** for a velvety finish!
                </div>
                """, unsafe_allow_html=True)
                if st.button("Add Sizzling Skillet Brownie to Cart (₹390)"):
                    brownie_item = next(i for i in MENU_DATA if i["id"] == "d1")
                    st.session_state.cart.append({
                        "instance_id": "d1_Regular___",
                        "id": "d1",
                        "title": brownie_item["title"],
                        "price": 390,
                        "category": "Desserts & Sides",
                        "custom_tags": ["Regular"],
                        "notes": "",
                        "quantity": 1
                    })
                    st.rerun()

        # 2. Checkout Panel & Payment options
        with col_checkout:
            st.markdown("#### Checkout Configuration")
            
            # Select Delivery mode
            delivery_mode = st.selectbox("Select Delivery Mode", ["Dine-in (Table Service)", "Takeaway (Self Pickup)", "Home Delivery"])
            
            extra_details = ""
            if "Dine-in" in delivery_mode:
                extra_details = st.text_input("Enter Table Number", placeholder="e.g. Table 4")
            elif "Home Delivery" in delivery_mode:
                extra_details = st.text_area("Enter Delivery Address (Ahmedabad Vandematram only)", placeholder="e.g. A-402, Gota Vandematram Heights, Ahmedabad")
                
            # Select Payment modes
            payment_method = st.selectbox("Select Payment Mode", ["UPI (GooglePay/PhonePe)", "Credit / Debit Card", "Net Banking", "Pay at Counter / COD"])
            
            # Render payment details
            if "UPI" in payment_method:
                st.text_input("Enter UPI ID Address", placeholder="username@upi")
            elif "Card" in payment_method:
                st.text_input("Card Number", placeholder="XXXX XXXX XXXX XXXX")
                st.text_input("Expiry & CVV", placeholder="MM/YY | XXX")
            elif "Net Banking" in payment_method:
                st.selectbox("Choose Bank", ["SBI", "HDFC", "ICICI", "Axis"])

            # Cost Summary
            gst = int(subtotal * 0.18)
            grand_total = subtotal + gst
            
            st.markdown("---")
            st.markdown(f"**Subtotal**: ₹{subtotal:,}")
            st.markdown(f"**GST (18%)**: ₹{gst:,}")
            st.markdown(f"### Grand Total: **₹{grand_total:,}**")
            
            if st.button("Ignite Order & Pay", use_container_width=True):
                if "Dine-in" in delivery_mode and not extra_details.strip():
                    st.error("Please enter a Table Number for dine-in.")
                elif "Home Delivery" in delivery_mode and not extra_details.strip():
                    st.error("Please enter a delivery address.")
                else:
                    # Save order to DB
                    cart_json = json.dumps(st.session_state.cart)
                    save_order(cart_json, delivery_mode, extra_details, payment_method, grand_total)
                    
                    st.session_state.checkout_success = {
                        "mode": delivery_mode,
                        "details": extra_details,
                        "payment": payment_method,
                        "total": grand_total,
                        "invoice": f"INF-{datetime.now().strftime('%Y%M%S')}"
                    }
                    
                    # Clear cart
                    st.session_state.cart = []
                    st.success("Order Placed Successfully!")
                    st.rerun()
                    
        # Success invoice receipt card
        if "checkout_success" in st.session_state:
            st.markdown("---")
            rec = st.session_state.checkout_success
            st.markdown(f"""
            <div style="border: 2px dashed #8C3B1A; padding: 25px; border-radius: 12px; background-color: #F4EBE1; max-width: 600px; margin: 20px auto; box-shadow: 0 4px 25px rgba(74,59,50,0.06); color:#4A3B32;">
                <h3 style="color: #8C3B1A; text-align: center; margin-top:0; font-family:'Playfair Display', serif;">🎫 Cafe Inferno Receipt</h3>
                <p style="text-align: center; color: #8A7669; font-size:12px;">Invoice No: {rec['invoice']}</p>
                <hr style="border: 1px dashed rgba(140,59,26,0.2);">
                <p><strong>Service Mode</strong>: {rec['mode']}</p>
                <p><strong>Logistics Info</strong>: {rec['details'] if rec['details'] else 'N/A'}</p>
                <p><strong>Payment Gateway</strong>: {rec['payment']}</p>
                <h4 style="text-align: right; color:#8C3B1A; font-size: 20px; margin-bottom: 0;">Total Paid: ₹{rec['total']:,}</h4>
                <div style="background-color:#FAF6F0; border-radius: 4px; padding: 10px; color:#8C3B1A; font-weight:600; text-align:center; margin-top: 20px; border: 1px solid rgba(140,59,26,0.1);">
                    🔥 Hearth Fire Stoke Active - Order in Kitchen!
                </div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Close Invoice"):
                del st.session_state.checkout_success
                st.rerun()

# ================= TAB 3: BOOK A TABLE =================
with tab_booking:
    st.markdown("### 📅 Hearth Table Reservations")
    st.markdown("Secure your cozy fireside corner next to our stone brick hearth.")
    
    with st.form("form_table_booking", clear_on_submit=True):
        b_col1, b_col2 = st.columns(2)
        with b_col1:
            b_name = st.text_input("Your Name")
            b_email = st.text_input("Email Address")
            b_phone = st.text_input("Phone Number")
        with b_col2:
            b_guests = st.number_input("Number of Guests", min_value=1, max_value=20, value=2, step=1)
            b_date = st.date_input("Select Date", min_value=date.today())
            b_time = st.selectbox("Select Time Slot", [
                "11:00 AM", "12:30 PM", "2:00 PM", "3:30 PM", "5:00 PM",
                "6:30 PM", "8:00 PM", "9:30 PM", "10:30 PM"
            ])
            
        b_area = st.selectbox("Seating Zone Preference", [
            "Indoor Cozy Fireside Lounge", 
            "Right Next to the Stone Hearth", 
            "Rooftop Sky Lounge (Starry Views)"
        ])
        
        b_notes = st.text_area("Specific Requirements / Customizations", placeholder="E.g. birthday decoration request, high chair for children, spice level constraints, etc.")
        
        b_submitted = st.form_submit_button("Confirm Table Reservation")
        
        if b_submitted:
            if not b_name.strip() or not b_phone.strip():
                st.error("Name and Phone Number are required.")
            else:
                save_booking(b_name, b_email, b_phone, b_guests, b_date, b_time, b_area, b_notes)
                st.success("Table reservation confirmed! We will contact you soon.")
                st.balloons()
                st.rerun()

# ================= TAB 4: GUESTBOOK REVIEWS =================
with tab_guestbook:
    st.markdown("### ✍️ Inferno Guestbook")
    st.markdown("Share your cozy experience with us and read what other patrons say.")
    
    rev_col1, rev_col2 = st.columns([1, 1])
    
    with rev_col1:
        st.markdown("#### Leave Your Spark")
        with st.form("form_add_review", clear_on_submit=True):
            r_name = st.text_input("Name", placeholder="e.g. Rudra Patel")
            r_rating = st.slider("Rating (Stars)", 1, 5, 5)
            r_text = st.text_area("Your Experience", placeholder="Tell us about the coffee, matchas, pizzas, or the vibes...")
            
            r_submitted = st.form_submit_button("Publish Review")
            if r_submitted:
                if not r_name.strip() or not r_text.strip():
                    st.error("Name and Review Text are required.")
                else:
                    save_review(r_name, r_rating, r_text)
                    st.success("Review published! Thank you.")
                    st.rerun()
                    
    with rev_col2:
        st.markdown("#### Recent Sparks Feed")
        df_reviews = get_reviews_list()
        
        if df_reviews.empty:
            st.info("No reviews logged yet.")
        else:
            for idx, row in df_reviews.iterrows():
                stars = "★" * row["rating"] + "☆" * (5 - row["rating"])
                review_html = f"""
                <div class="review-item-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <span class="review-item-author">{row['name']}</span>
                        <span style="color:#ffb700; font-weight:700;">{stars}</span>
                    </div>
                    <div class="review-item-text">"{row['review_text']}"</div>
                    <div style="font-size:10px; color:#a89f98; text-align:right; margin-top:8px;">{row['timestamp']}</div>
                </div>
                """.replace("\n", " ")
                st.markdown(review_html, unsafe_allow_html=True)

# ================= TAB 5: MANAGER CONSOLE =================
with tab_manager:
    st.markdown("### 📂 Administrative Console")
    st.markdown("View all bookings, transactions, and custom requests logged in the SQLite database.")
    
    conn = get_connection()
    df_bookings = pd.read_sql_query("SELECT * FROM bookings ORDER BY timestamp DESC", conn)
    df_orders = pd.read_sql_query("SELECT * FROM orders ORDER BY timestamp DESC", conn)
    conn.close()
    
    m_tab1, m_tab2 = st.tabs(["📅 Table Reservations", "🛒 Checkout Orders Logs"])
    
    with m_tab1:
        if df_bookings.empty:
            st.info("No table reservations logged in database.")
        else:
            st.dataframe(df_bookings, use_container_width=True)
            
    with m_tab2:
        if df_orders.empty:
            st.info("No checkout orders logged in database.")
        else:
            # Format order cart display for readability
            df_display = df_orders.copy()
            st.dataframe(df_display, use_container_width=True)
