from flask import Flask, render_template, request, redirect
import sqlite3
from urllib.parse import quote

app = Flask(__name__)

# Database Create
def create_table():
    conn = sqlite3.connect("bookings.db")

    conn.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            phone TEXT,
            date TEXT,
            guests INTEGER,
            menu TEXT,
            address TEXT,
            message TEXT
        )
    """)

    conn.commit()
    conn.close()


# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# Menu Page
@app.route('/menu')
def menu():
    return render_template('menu.html')


# Booking Page
@app.route('/booking', methods=['GET', 'POST'])
def booking():

    if request.method == 'POST':

        name = request.form.get('name', '')
        phone = request.form.get('phone', '')
        date = request.form.get('date', '')
        guests = request.form.get('guests', 0)
        menu_name = request.form.get('menu', '')
        address = request.form.get('address', '')
        message = request.form.get('message', '')

        # Save Booking in Database
        conn = sqlite3.connect("bookings.db")

        conn.execute("""
            INSERT INTO bookings
            (name, phone, date, guests, menu, address, message)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, phone, date, guests, menu_name,
              address, message))

        conn.commit()
        conn.close()

        # WhatsApp Notification
        whatsapp_message = f"""
New Catering Booking

Name: {name}
Phone: {phone}
Date: {date}
Guests: {guests}
Menu: {menu_name}
Address: {address}
Message: {message}
"""

        whatsapp_url = "https://wa.me/919657230744?text=" + quote(whatsapp_message)

        return redirect(whatsapp_url)

    return render_template('booking.html')
# Admin Dashboard
@app.route('/admin')
def admin():

    conn = sqlite3.connect("bookings.db")
    conn.row_factory = sqlite3.Row

    bookings = conn.execute(
        "SELECT * FROM bookings ORDER BY id DESC"
    ).fetchall()

    total_bookings = len(bookings)

    conn.close()

    return render_template(
        'admin.html',
        bookings=bookings,
        total_bookings=total_bookings
    )


# Contact Page
@app.route('/contact')
def contact():
    return render_template('contact.html')


# Run Application
if __name__ == '__main__':
    create_table()
    app.run(debug=True)
# Contact Page
@app.route('/contact')
def contact():
    return render_template('contact.html')


# Run Application
if __name__ == '__main__':
    create_table()
    app.run(debug=True)