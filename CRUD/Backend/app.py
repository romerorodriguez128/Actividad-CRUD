from flask import Flask, jsonify, request
from flask_cors import CORS
import pymysql
import bcrypt
from flasgger import Swagger

app = Flask(__name__)
CORS(app)
swagger = Swagger(app)


def conectar(vhost, vuser, vpass, vdb):
    conn = pymysql.connect(host=vhost, user=vuser, passwd=vpass, db=vdb, charset='utf8mb4')
    return conn


@app.route("/", methods=['GET'])
def consulta_general():
    """
    Consulta general del baúl de contraseñas
    ---
    responses:
    200:
    descrption: lista de registros
    """
    try:
        conn = conectar('localhost', 'root', '', 'gestor_contrasena')
        cur = conn.cursor()
        cur.execute("SELECT * FROM baul")
        datos = cur.fetchall()
        data = []
        for row in datos:
            dato = {'id_baul': row[0], 'Plataforma': row[1], 'usuario': row[2],'clave': row[3]}
            data.append(dato)
        cur.close()
        conn.close()
        return jsonify({'baul':data, 'mensaje': 'baul de contraseñas'})
    except Exception as ex:
        print(ex)
        return jsonify({'mensaje': str(ex)})


@app.route("/consulta_individual/<codigo>",methods=['GET'])
def consulta_individual(codigo):
    """Consulta individual por ID
    ---
    parameter:
    - name: codigo
    in: path
    required: true
    type: integer
    responses:
    200:
    descrption: Registro encontrado
    """
    try: 
        conn = conectar('localhost', 'root', '', 'gestor_contrasena')
        cur = conn.cursor()
        cur.execute(f"SELECT * FROM baul WHERE id_baul = '{codigo}'")
        datos = cur.fetchone()
        cur.close()
        conn.close()
        if datos:
            dato = {'id_baul': datos[0], 'plataforma': datos[1], 'usuario': datos[2], 'clave': datos[3]}
            return jsonify({'baul': dato, 'mensaje': 'registro encontrado'})
    except Exception as ex:
        print(ex)
        return jsonify({'mensaje': 'Error'})


@app.route("/registro/", methods=['POST'])
def registro():
    """
    Registrar nueva contraseña 
    ---
    parameter:
    - name: body
    in: body
    required: true
    schema:
        type: objet
        properties:
            plataforma:
                type: string
            usuario: 
                type: string
            clave:
                type: string     
    responses:
    200:
    descrption: Registro agregado
    """
    try: 
        data = request.get_json()
        plataforma = data['plataforma']
        usuario = data['usuario']
        clave = bcrypt.hashpw(data['clave'].encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        conn = conectar('localhost', 'root', '', 'gestor_contrasena')
        cur = conn.cursor()
        cur.execute("INSERT INTO baul (plataforma, usuario, clave) VALUES (%s, %s, %s)",(plataforma, usuario, clave))
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({'mensaje': 'Registro agregado'})
    except Exception as ex:
        print(ex)
        return jsonify({'mensaje': 'Error'})


@app.route("/eliminar/<codigo>", methods=['DELETE'])
def eliminar(codigo):
    """Eliminar registro por ID
    ---
    parameter:
        - name: codigo
        in: path
        required: true
        type: integer
    responses:
        200:
        descrption: Registro eliminado
    """
    try: 
        conn = conectar('localhost', 'root', '', 'gestor_contrasena')
        cur = conn.cursor()
        cur.execute("DELETE FROM baul WHERE id_baul = %s", (codigo))
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({'mensaje': 'Eliminado'})
    except Exception as ex:
        print(ex)
        return jsonify({'mensaje': 'Error'})    

@app.route("/actualizar/<codigo>", methods=['PUT'])
def actualizar(codigo):
    """
    Actualizar registro por ID
    ---
    parameter:
        - name: codigo
        in: path
        required: true
        type: integer
        - name: body
        in: body
        required: true
        schema:
             type: objet
        properties:
            plataforma:
                type: string
            usuario: 
                type: string
            clave:
                type: string
    responses:
        200:
        descrption: Registro actualizado
    """
    try:
        data = request.get_json()
        plataforma = data['plataforma']
        usuario = data ['usuario']
        clave = bcrypt.hashpw(data['clave'].encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        conn = conectar('localhost', 'root', '', 'gestor_contrasena')
        cur = conn.cursor()
        cur.execute("UPDATE baul SET plataforma = %s, usuario = %s, clave = %s WHERE id_baul = %s", (plataforma, usuario, clave, codigo))
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({'mensaje': 'Registro actualizado'})
    except Exception as ex:
        print(ex)
        return jsonify({'mensaje': 'Error'})  


if __name__ =='__main__':
    app.run(debug=True)