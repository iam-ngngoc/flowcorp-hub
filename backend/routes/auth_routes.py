from flask import Blueprint, request, jsonify
from db import get_db_connection
from werkzeug.security import generate_password_hash
from flask import session

# Initialize blueprint for group of routes authen
auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Du lieu gui len phai la dinh dang JSON"}), 400

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Vui long nhap day du username va password!"}), 400

    hashed_password = generate_password_hash(password)

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT id FROM users WHERE username = %s", (username,))
            existing_user = cursor.fetchone()

            if existing_user:
                return jsonify({"error": "Tai khoan nay da ton tai trong he thong!"}), 400

            sql = "INSERT INTO users (username, password, role) VALUES (%s, %s, %s)"
            cursor.execute(sql, (username, hashed_password, "user"))
            connection.commit()

        return jsonify({"message": "Dang ky tai khoan thanh cong!"}), 201
    except Exception as e:
        return jsonify({"error": f"Loi he thong: {str(e)}"}), 500
    finally:
        connection.close()

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Du lieu gui len phai la dinh dang JSON!"}), 400

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"error": "Vui long nhap du username va password"}), 400

    connection = get_db_connection()
    try: 
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
            user = cursor.fetchone()

            from werkzeug.security import check_password_hash
            if not user or not check_password_hash(user["password"], password):
                return jsonify({"error": "Ten dang nhap hoac mat khau khong chinh xac!"}), 401

            session["user_id"] = user["id"]
            session["username"] = user["username"]
            session["role"] = user["role"]

            return jsonify({
                "message": "Dang nhap thanh cong!",
                "user": {
                    "id": user["id"], 
                    "username": user["username"], 
                    "role": user["role"]
                }
            }), 200
    except Exception as e:
        return jsonify({"error": f"Loi he thong: {str(e)}"}), 500
    finally:
        connection.close()

@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return jsonify({"message": "Dang xuat thanh cong!"}), 200

