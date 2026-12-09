import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template
from flask_mysqldb import MySQL
from flask_jwt_extended import JWTManager, create_access_token, jwt_required

load_dotenv(override=True)

app = Flask(__name__)
# Conexion a la BD
app.config['MYSQL_HOST'] = os.environ['DB_HOST']
app.config['MYSQL_USER']= os.environ['DB_USER']
app.config['MYSQL_PASSWORD'] = os.environ['DB_PASSWORD']
app.config['MYSQL_DB'] = os.environ['DB_NAME']
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

mysql = MySQL(app)

@app.route('/')
def inicio():
    #return f"Conexion  BD biblioteca funcionando!!!!"
    return jsonify({"mensaje":"API Biblioteca funcionando"})

# GET /api/cosecha/
@app.route('/api/cosecha/', methods = ['GET'])
def listar_cosechas():
    cursor = mysql.connection.cursor()
    sql = "SELECT * FROM cosecha"
    cursor.execute(sql)
    cosecha = cursor.fetchall()
    cursor.close()
    return jsonify(cosecha)

#GET /api/cosecha/<id_cosecha>
@app.route('/api/cosecha/<int:id_cosecha>', methods = ['GET'])
def listar_cosecha(id_cosecha):
    cursor = mysql.connection.cursor()
    sql = "SELECT * FROM cosecha WHERE id_cosecha = %s"
    cursor.execute(sql,(id_cosecha,))
    cosecha = cursor.fetchone()
    cursor.close()

    if cosecha is None:
        return jsonify({"error": "cosecha no encontrado"}), 404
    return jsonify(cosecha)

# POST /api/cosecha   para registrar una cosecha
@app.route('/api/cosecha', methods=['POST'])
def registrar_cosecha():  
    datos = request.get_json(silent=True)

    fecha_cosechada = datos.get('fecha_cosechada')
    cantidad_cosechada = datos.get('cantidad_cosechada')
    unidad = datos.get('unidad')
    observaciones = datos.get('observaciones')
    
    cursor = mysql.connection.cursor()
    sql = "INSERT INTO cosecha (fecha_cosechada, cantidad_cosechada, unidad, observaciones) VALUES (%s, %s, %s, %s)"
    cursor.execute(sql, (fecha_cosechada, cantidad_cosechada, unidad, observaciones))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje":"cosecha registrada"}),201

# PUT modificar un cosecha con id
# PUT /api/libros/<id_cosecha>
@app.route('/api/cosecha/<int:id_cosecha>', methods = ['PUT'])
def modificar_cosecha(id_cosecha):
    datos = request.get_json(silent=True)

    fecha_cosechada = datos.get('fecha_cosechada')
    cantidad_cosechada = datos.get('cantidad_cosechada')
    unidad = datos.get('unidad')
    observaciones = datos.get('observaciones')

    cursor = mysql.connection.cursor()
    sql = "UPDATE cosecha SET fecha_cosechada = %s, cantidad_cosechada = %s, unidad = %s, observaciones = %s WHERE id = %s"
    cursor.execute(sql, (fecha_cosechada, cantidad_cosechada, unidad, observaciones, id))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje": "cosecha modificada", "id": id_cosecha}),200

# DELETE /api/cosecha/id
@app.route('/api/libros/<int:id_cosecha>', methods = ['DELETE'])
def eliminar_libro(id_cosecha):
    """#verificar si el libro tiene prestamos
    sql = "SELECT count(*) as total FROM prestamos WHERE libro_id = %s"
    cursor = mysql.connection.cursor()
    cursor.execute(sql, (id,))

    resultado = cursor.fetchone()
    if resultado['total'] > 0:
        return jsonify({"error": "no se puede eliminar la cosecha"}),400"""

    cursor = mysql.connection.cursor() #
    sql = "DELETE FROM cosecha WHERE id = %s"
    cursor.execute(sql, (id,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "cosecha eliminada", "id":id_cosecha}),200


# GET /api/cultivo/
@app.route('/api/cultivo/', methods = ['GET'])
def listar_cultivos():
    cursor = mysql.connection.cursor()
    sql = "SELECT * FROM cultivo"
    cursor.execute(sql)
    cultivo = cursor.fetchall()
    cursor.close()
    return jsonify(cultivo)


# POST /api/cultivo   para registrar una cultivo
@app.route('/api/cultivo', methods=['POST'])
def registrar_cultivo():  
    datos = request.get_json(silent=True)

    nombre = datos.get('nombre')
    descripcion = datos.get('descripcion')
    temporada = datos.get('unidad')
    
    cursor = mysql.connection.cursor()
    sql = "INSERT INTO cosecha (nombre, descripcion, temporada) VALUES (%s, %s, %s)"
    cursor.execute(sql, (nombre, descripcion, temporada))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje":"cultivo registrado"}),201

# PUT modificar un cultivo con id
# PUT /api/libros/<id_cultivo>
@app.route('/api/cultivo/<int:id_cultivo>', methods = ['PUT'])
def modificar_cultivo(id_cultivo):
    datos = request.get_json(silent=True)

    nombre = datos.get('nombre')
    descripcion = datos.get('descripcion')
    temporada = datos.get('unidad')

    cursor = mysql.connection.cursor()
    sql = "UPDATE cultivo SET nombre = %s, descripcion = %s, temporada = %s WHERE id = %s"
    cursor.execute(sql, (nombre, descripcion, temporada, id_cultivo))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje": "cultivo modificada", "id": id_cultivo}),200


@app.route('/api/libros/<int:id_cultivo>', methods = ['DELETE'])
def eliminar_cultivo(id_cultivo):

    cursor = mysql.connection.cursor() #
    sql = "DELETE FROM cultivo WHERE id = %s"
    cursor.execute(sql, (id,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "cultivo eliminado", "id":id_cultivo}),200


@app.route('/api/huerto/', methods = ['GET'])
def listar_huertos():
    cursor = mysql.connection.cursor()
    sql = "SELECT * FROM huerto"
    cursor.execute(sql)
    huerto = cursor.fetchall()
    cursor.close()
    return jsonify(huerto)


@app.route('/api/huerto', methods=['POST'])
def registrar_huerto():  
    datos = request.get_json(silent=True)

    nombre = datos.get('nombre')
    ubicacion = datos.get('ubicacion')
    superficie_total = datos.get('superficie_total')
    
    cursor = mysql.connection.cursor()
    sql = "INSERT INTO cosecha (nombre, ubicacion, superficie_total) VALUES (%s, %s, %s)"
    cursor.execute(sql, (nombre, ubicacion, superficie_total))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje":"huerto registrado"}),201


@app.route('/api/cultivo/<int:id_huerto>', methods = ['PUT'])
def modificar_huerto(id_huerto):
    datos = request.get_json(silent=True)

    nombre = datos.get('nombre')
    ubicacion = datos.get('ubicacion')
    superficie_total = datos.get('superficie_total')
    

    cursor = mysql.connection.cursor()
    sql = "UPDATE cultivo SET nombre = %s, ubicacion = %s, superficie_total = %s WHERE id = %s"
    cursor.execute(sql, (nombre, ubicacion, superficie_total, id_huerto))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje": "cultivo modificada", "id": id_huerto}),200


@app.route('/api/libros/<int:id_huerto>', methods = ['DELETE'])
def eliminar_huerto(id_huerto):

    cursor = mysql.connection.cursor() #
    sql = "DELETE FROM huerto WHERE id = %s"
    cursor.execute(sql, (id,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "cultivo eliminado", "id":id_huerto}),200


@app.route('/api/parcela/', methods = ['GET'])
def listar_parcelas():
    cursor = mysql.connection.cursor()
    sql = "SELECT * FROM parcela"
    cursor.execute(sql)
    parcela = cursor.fetchall()
    cursor.close()
    return jsonify(parcela)


@app.route('/api/parcela', methods=['POST'])
def registrar_parcela():  
    datos = request.get_json(silent=True)

    nombre = datos.get('nombre')
    superficie = datos.get('superficie')
    
    cursor = mysql.connection.cursor()
    sql = "INSERT INTO parcela (nombre, superficie) VALUES (%s, %s)"
    cursor.execute(sql, (nombre, superficie))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje":"parcela registrada"}),201


@app.route('/api/cultivo/<int:id_parcela>', methods = ['PUT'])
def modificar_parcela(id_parcela):
    datos = request.get_json(silent=True)

    nombre = datos.get('nombre')
    superficie = datos.get('superficie')

    cursor = mysql.connection.cursor()
    sql = "UPDATE cultivo SET nombre = %s, superficie = %s WHERE id = %s"
    cursor.execute(sql, (nombre, superficie, id_parcela))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje": "cultivo modificada", "id": id_parcela}),200


@app.route('/api/libros/<int:id_parcela>', methods = ['DELETE'])
def eliminar_parcela(id_parcela):

    cursor = mysql.connection.cursor() #
    sql = "DELETE FROM parcela WHERE id = %s"
    cursor.execute(sql, (id,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "cultivo eliminado", "id":id_parcela}),200



@app.route('/api/siembra/', methods = ['GET'])
def listar_siembras():
    cursor = mysql.connection.cursor()
    sql = "SELECT * FROM siembra"
    cursor.execute(sql)
    siembra = cursor.fetchall()
    cursor.close()
    return jsonify(siembra)


@app.route('/api/siembra', methods=['POST'])
def registrar_siembra():  
    datos = request.get_json(silent=True)

    fecha_siembra = datos.get('fecha_siembra')
    cantidad = datos.get('cantidad')
    unidad = datos.get('unidad')
    fecha_estimada_cosecha = datos.get('fecha_estimada_cosecha')
    estado = datos.get('estado')

    cursor = mysql.connection.cursor()
    sql = "INSERT INTO siembra (fecha_siembra, cantidad, unidad, fecha_estimada_cosecha, estado) VALUES (%s, %s, %s, %s, %s)"
    cursor.execute(sql, (fecha_siembra, cantidad, unidad, fecha_estimada_cosecha, estado))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje":"siembra registrada"}),201


@app.route('/api/cultivo/<int:id_siembra>', methods = ['PUT'])
def modificar_siembra(id_siembra):
    datos = request.get_json(silent=True)

    fecha_siembra = datos.get('fecha_siembra')
    cantidad = datos.get('cantidad')
    unidad = datos.get('unidad')
    fecha_estimada_cosecha = datos.get('fecha_estimada_cosecha')
    estado = datos.get('estado')

    cursor = mysql.connection.cursor()
    sql = "UPDATE siembra SET fecha_siembra = %s, cantidad = %s, unidad = %s, fecha_estimada_cosecha = %s, estado = %s WHERE id = %s"
    cursor.execute(sql, (fecha_siembra, cantidad, unidad, fecha_estimada_cosecha, estado, id_siembra))
    mysql.connection.commit()
    cursor.close()

    return jsonify({"mensaje": "cultivo modificada", "id": id_siembra}),200


@app.route('/api/libros/<int:id_parcela>', methods = ['DELETE'])
def eliminar_parcela(id_parcela):

    cursor = mysql.connection.cursor() #
    sql = "DELETE FROM parcela WHERE id = %s"
    cursor.execute(sql, (id,))
    mysql.connection.commit()
    cursor.close()
    return jsonify({"mensaje": "cultivo eliminado", "id":id_parcela}),200





if __name__ == '__main__':
    app.run(debug=True)  

