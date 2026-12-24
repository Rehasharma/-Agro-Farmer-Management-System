from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db, get_connection

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

# Create the SQLite database and tables when the app starts.
init_db()


@app.route("/")
def index():
    conn = get_connection()
    farmers = conn.execute(
        "SELECT * FROM farmers ORDER BY farmer_id DESC"
    ).fetchall()
    conn.close()
    return render_template("index.html", farmers=farmers)


@app.route("/add", methods=["GET", "POST"])
def add_farmer():
    if request.method == "POST":
        name = request.form["name"].strip()
        phone = request.form["phone"].strip()
        village = request.form["village"].strip()
        land_acres = request.form["land_acres"].strip()
        crop = request.form["crop"].strip()

        if not name or not village:
            flash("Farmer name and village are required.", "error")
            return render_template("add_farmer.html")

        try:
            land_acres = float(land_acres or 0)
            if land_acres < 0:
                raise ValueError
        except ValueError:
            flash("Land size must be a valid non-negative number.", "error")
            return render_template("add_farmer.html")

        conn = get_connection()
        conn.execute(
            """INSERT INTO farmers (name, phone, village, land_acres, crop)
               VALUES (?, ?, ?, ?, ?)""",
            (name, phone, village, land_acres, crop),
        )
        conn.commit()
        conn.close()

        flash("Farmer record added successfully.", "success")
        return redirect(url_for("index"))

    return render_template("add_farmer.html")


@app.route("/edit/<int:farmer_id>", methods=["GET", "POST"])
def edit_farmer(farmer_id):
    conn = get_connection()
    farmer = conn.execute(
        "SELECT * FROM farmers WHERE farmer_id = ?", (farmer_id,)
    ).fetchone()

    if farmer is None:
        conn.close()
        flash("Farmer record not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        name = request.form["name"].strip()
        phone = request.form["phone"].strip()
        village = request.form["village"].strip()
        land_acres = request.form["land_acres"].strip()
        crop = request.form["crop"].strip()

        try:
            land_acres = float(land_acres or 0)
            if not name or not village or land_acres < 0:
                raise ValueError
        except ValueError:
            conn.close()
            flash("Enter a name, village, and valid land size.", "error")
            return render_template("edit_farmer.html", farmer=farmer)

        conn.execute(
            """UPDATE farmers
               SET name = ?, phone = ?, village = ?, land_acres = ?, crop = ?
               WHERE farmer_id = ?""",
            (name, phone, village, land_acres, crop, farmer_id),
        )
        conn.commit()
        conn.close()
        flash("Farmer record updated.", "success")
        return redirect(url_for("index"))

    conn.close()
    return render_template("edit_farmer.html", farmer=farmer)


@app.route("/delete/<int:farmer_id>", methods=["POST"])
def delete_farmer(farmer_id):
    conn = get_connection()
    conn.execute("DELETE FROM farmers WHERE farmer_id = ?", (farmer_id,))
    conn.commit()
    conn.close()
    flash("Farmer record deleted.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
