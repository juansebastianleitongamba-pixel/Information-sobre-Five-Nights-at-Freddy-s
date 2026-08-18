from flask import Flask, render_template, request, jsonify
import os
from datetime import date
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

MYSQL_CONFIG = {
    "host": os.getenv("MYSQL_HOST", "localhost"),
    "user": os.getenv("MYSQL_USER", "fnaf"),
    "password": os.getenv("MYSQL_PASSWORD", "fnaf1234"),
    "database": os.getenv("MYSQL_DATABASE", "fnaf_db"),
}


def get_db_connection():
    try:
        return mysql.connector.connect(**MYSQL_CONFIG)
    except Error as error:
        print(f"Error de conexión MySQL: {error}")
        raise


@app.route("/")
def index():
    return render_template("historia.html")


@app.route("/historia")
def historia():
    return render_template("historia.html")


@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        try:
            data = request.get_json(silent=True) or {}
            nombre = data.get("nombre")
            email = data.get("email")
            numero = data.get("numero")
            fecha_nacimiento = data.get("fecha_nacimiento")
            ciudad = data.get("ciudad")
            pais = data.get("pais")

            if not nombre or not email or not numero or not fecha_nacimiento:
                return jsonify({
                    "success": False,
                    "message": "Completa nombre, correo, teléfono y fecha de nacimiento."
                }), 400

            try:
                fecha_nacimiento = date.fromisoformat(fecha_nacimiento)
            except (TypeError, ValueError):
                return jsonify({
                    "success": False,
                    "message": "La fecha de nacimiento no es válida."
                }), 400

            if fecha_nacimiento >= date.today():
                return jsonify({
                    "success": False,
                    "message": "La fecha de nacimiento debe ser anterior a hoy."
                }), 400

            connection = get_db_connection()
            try:
                cursor = connection.cursor()
                query = """
                INSERT INTO usuarios_registro (nombre, email, numero, fecha_nacimiento, ciudad, pais)
                VALUES (%s, %s, %s, %s, %s, %s)
                """
                cursor.execute(query, (nombre, email, numero, fecha_nacimiento, ciudad, pais))
                connection.commit()
                return jsonify({"success": True, "message": "Registro exitoso"}), 201
            except Error as error:
                if error.errno == 1045:
                    message = "MySQL rechazó las credenciales. Revisa MYSQL_USER y MYSQL_PASSWORD."
                else:
                    message = f"Error de base de datos: {error}"
                return jsonify({"success": False, "message": message}), 400
            finally:
                connection.close()
        except Error as error:
            if error.errno == 1045:
                message = "MySQL rechazó las credenciales. Revisa MYSQL_USER y MYSQL_PASSWORD."
            else:
                message = f"Error de conexión a MySQL: {error}"
            return jsonify({"success": False, "database_error": True, "message": message}), 500
        except Exception as error:
            return jsonify({"success": False, "message": f"Error: {error}"}), 500
    
    return render_template("registro.html")


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
