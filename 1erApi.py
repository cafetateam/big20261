import pyodbc
from flask import Flask, jsonify

app = Flask(__name__)

def ConectarSqlServer(servidor,usuario,password,basededatos):
    try:

        #servidor = 'RPPMLIN03'  # Nombre del servidor SQL con el cual se hará la conexión
        #bddatos = 'cafetaz'  # Nombre de la base de datos SQL
        #usuario = 'sa' # Nombre del usuario de SQL
        #clave = 'root'  # Contraseña del usuario de SQL

        conexion = f'DRIVER={{SQL Server}};SERVER={servidor};DATABASE={basededatos};UID={usuario};PWD={password}'

        conn = pyodbc.connect(conexion)

        return conn    
    except Exception as e:
        print(e)        

def get_db_connection():
    DB = 'CAFETAX'
    conn = pyodbc.connect('DRIVER={SQL Server};SERVER=localhost;DATABASE='+DB+';UID=sa;PWD=GTCI2026')    
    return conn

@app.route('/mi-primer-api', methods=['GET'])
def mi_primer_api():
    return jsonify({"mensaje": "¡Hola! Esta es mi primer API con Flask."})

@app.route('/cafetax', methods=['GET'])
def get_cafetax():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("execute SP_GET_ENCUESTAS")

        # Obtener nombres de columnas
        columns = [column[0] for column in cursor.description]

        # Convertir filas a lista de diccionarios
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