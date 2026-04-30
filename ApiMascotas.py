import pyodbc
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_connection():
    DB = 'DB_PETSHOP'
    conn = pyodbc.connect(
        'DRIVER={SQL Server};SERVER=localhost;DATABASE=' + DB + ';UID=sa;PWD=GTCI2026'
    )
    return conn

@app.route('/mi-primer-api', methods=['GET'])
def mi_primer_api():
    return jsonify({"mensaje": "API de PetShop funcionando 🐶🐱"})

# 🔥 NUEVO ENDPOINT PARA MASCOTAS
@app.route('/mascotas', methods=['GET'])
def get_mascotas():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        # 👇 Aquí cambiaste el SP
        cursor.execute("EXEC SP_GET_MASCOTAS")

        columns = [column[0] for column in cursor.description]

        rows = []
        for row in cursor.fetchall():
            rows.append(dict(zip(columns, row)))

        cursor.close()
        conn.close()

        return jsonify(rows)

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)