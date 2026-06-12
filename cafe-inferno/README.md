# 🔥 Cafe Inferno by Rudra (Streamlit Web App)

Welcome! This is a visually stunning and highly interactive **Cafe Inferno by Rudra** web application built entirely using **Python** and **Streamlit**.

The website features an amber fireside theme with custom CSS styling, custom Google fonts, ambient audio controllers (cozy hearth fire & rain soundscapes), and serves specialty coffees, ceremonial matchas, and wood-fired pizzas.

---

## 🌟 Key Features

1. **🔥 Fireside Aesthetic Theme**: Glow animations, card translations, hover transitions, and dark charcoal backgrounds styled via `styles.css`.
2. **🍵 Matcha, Coffee, & Pizza Spotlights**: Elegant visual highlight cards showcasing signature items.
3. **🍕 25-Item Custom Menu Grid**:
   - Organised tabs: Coffees, Matchas, Pizzas, Burgers, and Desserts & Sides.
   - Pricing ranges from 200 INR to 750 INR.
   - Dynamic real-time picture cards with image asset previews.
4. **⚙️ Deep Item Customization**:
   - Click `+` under any menu card to open an interactive customization panel.
   - Select Size (Regular/Large), Milk options (Oat, Almond, Whole), or Pizza Toppings (Extra cheese, jalapenos, olives).
   - Includes a **customization requirements textbox** where users can type specific instructions directly to owner Rudra Mistry.
5. **🛒 View Cart Drawer & Smart Up-selling**:
   - Reviews customizations, quantities, custom instructions, taxes (18% GST), and total costs.
   - **Dish Suggestions**: An automated upselling recommendation block (e.g. suggests adding a Ceremonial Uji Matcha Latte when you have a Pizza in your cart).
6. **📅 Table Reservations & Logistics**:
   - Dedicated table booking calendar form specifying guest count, date, time, seating zone (Indoor, Hearthside, Rooftop), and special requirements.
   - Delivery Mode checkout selector (Home Delivery to Ahmedabad Vandematram, Takeaway, or Dine-in at Table).
   - Owner contact details updated to **Rudra Mistry** (`rudramistry@cafeinferno.com`).
7. **💳 Simple Payments**: Toggle checkout payment modes (UPI, Card, Net Banking, or cash/pay-at-counter).
8. **✍️ Guestbook Reviews & Ratings**: Submit star ratings (1-5) and written feedback, stored in a local SQLite database and loaded on startup.
9. **📂 Manager Console**: Admin tab to inspect all database reservations and order transactions.

---

## 🛠️ Installation & Execution

### Step 1: Open the Project Directory
Navigate to the project directory:
```powershell
cd "C:\Users\Vishwa.000\.gemini\antigravity\scratch\cafe-inferno"
```

### Step 2: Install Python Dependencies
Install required packages:
```powershell
pip install -r requirements.txt
```

### Step 3: Run the Web App
Launch the Streamlit server:
```powershell
streamlit run app.py
```
Open `http://localhost:8501` in your web browser.

---

## 🗃️ Local Databases
All data submitted by users is saved by the app in a local SQLite database file in the project folder:
- `cafe_database.db`: Holds bookings, orders/queries, and reviews tables.
