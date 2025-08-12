from flask import Flask, render_template, request, redirect, url_for, flash
import csv
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-to-a-random-secret"

CSV_PATH = Path(__file__).parent / "messages.csv"

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        flash("Please fill in all fields.", "error")
        return redirect(url_for("index") + "#contact")

    CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    write_header = not CSV_PATH.exists()
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if write_header:
            writer.writerow(["name", "email", "message"])
        writer.writerow([name, email, message])

    flash("Thanks for your message! I'll get back to you soon.", "success")
    return redirect(url_for("index") + "#contact")

if __name__ == "__main__":
    app.run(debug=True)
