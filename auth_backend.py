from flask import Flask, request, jsonify, session
from flask_cors import CORS
import mysql.connector
from flask_bcrypt import Bcrypt
from flask_session import Session
import secrets

app = Flask(__name__)
# Restrict CORS to frontend origin
CORS(app, origins=["http://127.0.0.1:5500"], supports_credentials=True)

# -----------------------------
# Session configuration
# -----------------------------
app.secret_key = "a8d9f7s6d5f4s3d2f1g0h9j8k7l6"
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

bcrypt = Bcrypt(app)

# -----------------------------
# MySQL Connection
# -----------------------------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Rahulnavi26@",  # Make sure this matches your local MySQL
    database="farming_ai"
)
cursor = db.cursor(dictionary=True)

# -----------------------------
# USER REGISTER
# -----------------------------
@app.route("/api/register", methods=["POST"])
def register():
    data = request.json

    sql = """
        INSERT INTO users 
        (first_name, middle_name, last_name, email, phone, dob, age,
         location, state, land_size, current_crop, password)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """
    hashed_pw = bcrypt.generate_password_hash(data["password"]).decode("utf8")
    values = (
        data["first_name"], data["middle_name"], data["last_name"], data["email"],
        data["phone"], data["dob"], data["age"], data["location"],
        data["state"], data["land_size"], data["current_crop"], hashed_pw
    )

    try:
        cursor.execute(sql, values)
        db.commit()
        session["userid"] = cursor.lastrowid
        session["email"] = data["email"]
        return jsonify({
            "success": True,
            "message": "Account created!",
            "user": {"first_name": data["first_name"], "email": data["email"]}
        })
    except mysql.connector.Error as err:
        return jsonify({"success": False, "message": str(err)})

# -----------------------------
# USER LOGIN
# -----------------------------
@app.route("/api/login", methods=["POST"])
def login():
    data = request.json
    cursor.execute("SELECT * FROM users WHERE email=%s", (data["email"],))
    user = cursor.fetchone()
    if not user:
        return jsonify({"success": False, "message": "Email not found"})
    if not bcrypt.check_password_hash(user["password"], data["password"]):
        return jsonify({"success": False, "message": "Incorrect password"})

    session["userid"] = user["id"]
    session["email"] = user["email"]
    return jsonify({
        "success": True,
        "message": "Login successful",
        "user": {"first_name": user["first_name"], "email": user["email"]}
    })

# -----------------------------
# CHECK SESSION
# -----------------------------
@app.route("/check-session")
def check_session():
    if "userid" in session:
        cursor.execute("SELECT first_name,email FROM users WHERE id=%s", (session["userid"],))
        user = cursor.fetchone()
        if user:
            return jsonify({"logged_in": True, "user": user})
    return jsonify({"logged_in": False})

# -----------------------------
# LOGOUT
# -----------------------------
@app.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"success": True})

# -----------------------------
# SAVE HISTORY
# -----------------------------
@app.route("/save-history", methods=["POST"])
def save_history():
    if "userid" not in session:
        return jsonify({"success": False, "message": "Not logged in"})

    data = request.json
    sql = "INSERT INTO history (user_id, disease, confidence) VALUES (%s,%s,%s)"
    try:
        cursor.execute(sql, (session["userid"], data["disease"], data["confidence"]))
        db.commit()
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)})

# -----------------------------
# LOAD HISTORY
# -----------------------------
@app.route("/history")
def history():
    if "userid" not in session:
        return jsonify({"success": False, "message": "Not logged in"})

    limit = request.args.get("limit", default=10, type=int)
    cursor.execute("SELECT * FROM history WHERE user_id=%s ORDER BY created_at DESC LIMIT %s", 
                   (session["userid"], limit))
    rows = cursor.fetchall()
    return jsonify({"success": True, "history": rows, "count": len(rows)})

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_message = data.get("message", "")
    language = data.get("language", "en")
    
    # Example response - you can integrate AI or ML model later
    response_text = f"You said: {user_message} (language: {language})"
    
    return jsonify({"success": True, "response": response_text})


# -----------------------------
# Run server
# -----------------------------
if __name__ == "__main__":
    print("🔥 Auth backend running at http://localhost:8000")
    app.run(port=8000, debug=True)
