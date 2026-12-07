# backend/routes/doc_routes.py
from flask import Blueprint, request, jsonify, session
from db import get_db_connection

doc_bp = Blueprint("docs", __name__, url_prefix="/api/docs")


@doc_bp.route("", methods=["POST"])
def create_document():
    if "user_id" not in session:
        return jsonify({
            "error": "Ban chua dang nhap! Vui long dang nhap de thuc hien hanh dong nay."
        }), 401

    data = request.get_json()
    if not data:
        return jsonify({"error": "Du lieu gui len phai la dinh dang JSON!"}), 400

    title = data.get("title")
    content = data.get("content")

    if not title or not content:
        return jsonify({
            "error": "Vui long nhap day du tieu de (title) va noi dung (content)"
        }), 400

    user_id = session["user_id"]

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            sql = "INSERT INTO documents (title, content, user_id) VALUES (%s, %s, %s)"
            cursor.execute(sql, (title, content, user_id))
            connection.commit()

            doc_id = cursor.lastrowid

        return jsonify({
            "message": "Tao tai lieu thanh cong!",
            "document": {
                "id": doc_id,
                "title": title,
                "content": content,
                "user_id": user_id
            }
        }), 201

    except Exception as e:
        return jsonify({"error": f"Loi he thong: {str(e)}"}), 500
    finally:
        connection.close()


@doc_bp.route("", methods=["GET"])
def get_documents():
    if "user_id" not in session:
        return jsonify({"error": "Ban chua dang nhap!"}), 401

    user_id = session["user_id"]

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id, title, content, user_id FROM documents WHERE user_id = %s",
                (user_id,)
            )
            documents = cursor.fetchall()

        return jsonify({
            "count": len(documents),
            "documents": documents
        }), 200

    except Exception as e:
        return jsonify({"error": f"Loi he thong: {str(e)}"}), 500
    finally:
        connection.close()


@doc_bp.route("/<int:doc_id>", methods=["GET"])
def get_document_detail(doc_id):
    if "user_id" not in session:
        return jsonify({"error": "Ban chua dang nhap!"}), 401

    user_id = session["user_id"]

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            sql = "SELECT id, title, content, user_id FROM documents WHERE id = %s AND user_id = %s"
            cursor.execute(sql, (doc_id, user_id))
            document = cursor.fetchone()

            if not document:
                return jsonify({
                    "error": "Khong tim thay tai lieu hoac ban khong co quyen truy cap tai lieu nay!"
                }), 404

            return jsonify({
                "document": document
            }), 200

    except Exception as e:
        return jsonify({"error": f"Loi he thong: {str(e)}"}), 500
    finally:
        connection.close()


@doc_bp.route("/<int:doc_id>", methods=["DELETE"])
def delete_document(doc_id):
    if "user_id" not in session:
        return jsonify({"error": "Ban chua dang nhap!"}), 401

    user_id = session["user_id"]

    connection = get_db_connection()
    try:
        with connection.cursor() as cursor:
            check_sql = "SELECT id FROM documents WHERE id = %s AND user_id = %s"
            cursor.execute(check_sql, (doc_id, user_id))
            document = cursor.fetchone()

            if not document:
                return jsonify({
                    "error": "Khong tim thay tai lieu hoac ban khong co quyen xoa tai lieu nay!"
                }), 404

            delete_sql = "DELETE FROM documents WHERE id = %s AND user_id = %s"
            cursor.execute(delete_sql, (doc_id, user_id))
            connection.commit()

        return jsonify({"message": "Xoa tai lieu thanh cong!"}), 200

    except Exception as e:
        return jsonify({"error": f"Loi he thong: {str(e)}"}), 500
    finally:
        connection.close()