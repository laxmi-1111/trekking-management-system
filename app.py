from flask import Flask, render_template, request, redirect, url_for
from models import db, User, Trek, Booking

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from werkzeug.security import generate_password_hash, check_password_hash

# Create Flask App
app = Flask(__name__)

# Configuration
app.config["SECRET_KEY"] = "trekking_secret_key"

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize Database
db.init_app(app)

# Login Manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ---------------- HOME ----------------

@app.route("/")
def home():
    return render_template("home.html")


# ---------------- REGISTER ----------------

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            return "Email already registered"

        hashed_password = generate_password_hash(password)

        new_user = User(
            name=name,
            email=email,
            password=hashed_password,
            role="user"
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")


# ---------------- LOGIN ----------------

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        if user and check_password_hash(user.password, password):

            login_user(user)

            return redirect(url_for("home"))

        else:
            return "Invalid Email or Password"

    return render_template("login.html")


# ---------------- LOGOUT ----------------

@app.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(url_for("login"))


# ---------------- ADMIN DASHBOARD ----------------

@app.route("/admin")
@login_required
def admin():

    if current_user.role != "admin":
        return "Access Denied"

    total_users = User.query.count()
    total_treks = Trek.query.count()
    total_bookings = Booking.query.count()

    return render_template(
        "admin.html",
        total_users=total_users,
        total_treks=total_treks,
        total_bookings=total_bookings
    )


# ---------------- ADD TREK ----------------

@app.route("/add-trek", methods=["GET", "POST"])
@login_required
def add_trek():

    if current_user.role != "admin":
        return "Access Denied"

    if request.method == "POST":

        name = request.form["name"]
        location = request.form["location"]
        duration = request.form["duration"]
        price = request.form["price"]
        description = request.form["description"]

        trek = Trek(
            name=name,
            location=location,
            duration=duration,
            price=price,
            description=description
        )

        db.session.add(trek)
        db.session.commit()

        return redirect(url_for("view_treks"))

    return render_template("add_trek.html")


# ---------------- VIEW TREKS ----------------

@app.route("/treks")
def view_treks():

    search = request.args.get("search", "")
    location = request.args.get("location", "")
    sort = request.args.get("sort", "")

    query = Trek.query

    # Search by trek name
    if search:
        query = query.filter(
            Trek.name.contains(search)
        )

    # Filter by location
    if location:
        query = query.filter(
            Trek.location == location
        )

    # Sort by price
    if sort == "low":
        query = query.order_by(Trek.price.asc())

    elif sort == "high":
        query = query.order_by(Trek.price.desc())

    treks = query.all()

    # Get all locations
    locations = db.session.query(
        Trek.location
    ).distinct().all()

    locations = [loc[0] for loc in locations]

    return render_template(
        "treks.html",
        treks=treks,
        locations=locations,
        search=search,
        selected_location=location,
        selected_sort=sort
    )
# ---------------- BOOK TREK ----------------
# ---------------- BOOK TREK ----------------

@app.route("/book/<int:trek_id>", methods=["GET", "POST"])
@login_required
def book_trek(trek_id):

    trek = Trek.query.get_or_404(trek_id)

    # Check if user has already booked this trek
    existing_booking = Booking.query.filter_by(
        user_id=current_user.id,
        trek_id=trek_id
    ).first()

    if existing_booking:
        return "You have already booked this trek"

    if request.method == "POST":

        booking_date = request.form["booking_date"]

        booking = Booking(
            user_id=current_user.id,
            trek_id=trek_id,
            booking_date=booking_date
        )

        db.session.add(booking)
        db.session.commit()

        return redirect(url_for("my_bookings"))

    return render_template(
        "book_trek.html",
        trek=trek
    )
# ---------------- VIEW BOOKINGS ----------------

@app.route("/my-bookings")
@login_required
def my_bookings():

    bookings = Booking.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "my_bookings.html",
        bookings=bookings
    )


# ---------------- APPROVE BOOKING ----------------

@app.route("/approve-booking/<int:booking_id>")
@login_required
def approve_booking(booking_id):

    if current_user.role != "admin":
        return "Access Denied"

    booking = Booking.query.get_or_404(booking_id)

    booking.status = "Approved"

    db.session.commit()

    return redirect(url_for("view_bookings"))


# ---------------- CANCEL BOOKING ----------------

@app.route("/cancel-booking/<int:booking_id>")
@login_required
def cancel_booking(booking_id):

    if current_user.role != "admin":
        return "Access Denied"

    booking = Booking.query.get_or_404(booking_id)

    booking.status = "Cancelled"

    db.session.commit()

    return redirect(url_for("view_bookings"))

# ---------------- VIEW ALL BOOKINGS (ADMIN) ----------------

@app.route("/view-bookings")
@login_required
def view_bookings():

    if current_user.role != "admin":
        return "Access Denied"

    bookings = Booking.query.all()

    return render_template(
        "view_bookings.html",
        bookings=bookings
    )



# ---------------- CREATE DATABASE ----------------

with app.app_context():
    db.create_all()
    print("Database created successfully")


# ---------------- RUN APP ----------------

if __name__ == "__main__":
    app.run(debug=True)