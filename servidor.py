from flask import Flask, request, render_template, jsonify
import mysql.connector

app = Flask(__name__)

# Configuração da conexão com o MySQL
db_config = {
    'user': 'root',
    'password': 'mavinga898',
    'host': 'localhost',
    'database': 'estoque',
}

# Função para estabelecer a conexão com o banco de dados
def get_db_connection():
    conn = mysql.connector.connect(**db_config)
    return conn

# Rota para a página inicial (exibição de produtos, empresas, clientes e fornecedores)
@app.route('/')
def aprodutos():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM estoque')
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('aprodutos.html', produtos=produtos)
@app.route('/empresa')    
def empresa():
    return render_template('empresa.html')
@app.route('/clientes')    
def clientes():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM cliente')
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()
    return render_template('clientes.html')  
@app.route('/fornecedores')
def fornecedores(): 
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM fornecedor')
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()   
    return render_template('fornecedores.html') 
@app.route('/sair')
def sair():    
    return render_template('sair.html') 
    
# Rota para inserir os dados na tabela estoque
@app.route('/inserir', methods=['POST'])
def inserir():
    data = request.get_json()
    nome = data.get("nome")
    estoque = data.get("estoque")
    local = data.get("local")

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        sql = "INSERT INTO estoque (nome, estoque, local) VALUES (%s, %s, %s)"
        val = (nome, estoque, local)
        cursor.execute(sql, val)
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"status": "sucesso", "mensagem": "Produto inserido com sucesso!"}), 201
    except Exception as e:
        return jsonify({"status": "erro", "mensagem": str(e)}), 500
 # Rota para inserir os dados na tabela cliente      
@app.route('/inserircliente', methods=['POST']) 
def inserircliente():
    data = request.get_json()
    nome = data.get("nome")
    telefone = data.get("telefone")
    email = data.get("email")

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        sql = "INSERT INTO cliente (nome, telefone, email) VALUES (%s, %s, %s)"
        val = (nome, telefone, email)
        cursor.execute(sql, val)
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"status": "sucesso", "mensagem": "Cliente inserido com sucesso!"}), 201
    except Exception as e:
        return jsonify({"status": "erro", "mensagem": str(e)}), 500
        
 #Rota para inserir os dados na tablea fornecedor
@app.route('/inserirfornecedor', methods=['POST'])
def inserirfornecedor():
    data = request.get_json()
    nome = data.get("nome")
    telefone = data.get("telefone")
    email = data.get("email")

    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        sql = "INSERT INTO fornecedor (nome, telefone, email) VALUES (%s, %s, %s)"
        val = (nome, telefone, email)
        cursor.execute(sql, val)
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"status": "sucesso", "mensagem": "Fornecedor inserido com sucesso!"}), 201
    except Exception as e:
        return jsonify({"status": "erro", "mensagem": str(e)}), 500       

# Rota para pesquisar produtos
@app.route('/pesquisar', methods=['GET'])
def pesquisar_produto():
    termo = request.args.get('termo')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # <- assim cada linha vira dict {coluna: valor}
    sql = "SELECT * FROM estoque WHERE nome LIKE %s"
    val = (f'%{termo}%',)
    cursor.execute(sql, val)
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(produtos=produtos, termo=termo)
# Rota para pesquisar clientes    
@app.route('/pesquisarcliente', methods=['GET'])
def pesquisar_cliente():
    termo = request.args.get('termo')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # <- assim cada linha vira dict {coluna: valor}
    sql = "SELECT * FROM cliente WHERE nome LIKE %s"
    val = (f'%{termo}%',)
    cursor.execute(sql, val)
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(produtos=produtos, termo=termo)
# Rota para pesquisar fornecedor
@app.route('/pesquisarfornecedor', methods=['GET'])
def pesquisar_fornecedor():
    termo = request.args.get('termo')
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)  # <- assim cada linha vira dict {coluna: valor}
    sql = "SELECT * FROM fornecedor WHERE nome LIKE %s"
    val = (f'%{termo}%',)
    cursor.execute(sql, val)
    produtos = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(produtos=produtos, termo=termo)
    
# Rota para buscar os dados produto da tabela no MySQL
@app.route('/get-data', methods=['GET'])
def get_data():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "SELECT codigo, nome, estoque, local FROM estoque"
        cursor.execute(query)
        data = cursor.fetchall()
        return jsonify(data)  # Retorna os dados no formato JSON
    except Exception as e:
        return jsonify({'error': str(e)})
        cursor.close()
        conn.close()
    
# Rota para buscar os dados clientes da tabela no MySQL
@app.route('/get-datacliente', methods=['GET'])
def get_datacliente():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "SELECT id, nome, telefone, email FROM cliente"
        cursor.execute(query)
        data = cursor.fetchall()
        return jsonify(data)  # Retorna os dados no formato JSON
    except Exception as e:
        return jsonify({'error': str(e)})
        cursor.close()
        conn.close()
 # Rota para buscar os dados clientes da tabela no MySQL
@app.route('/get-datafornecedor', methods=['GET'])
def get_datafornecedor():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        query = "SELECT id, nome, telefone, email FROM fornecedor"
        cursor.execute(query)
        data = cursor.fetchall()
        return jsonify(data)  # Retorna os dados no formato JSON
    except Exception as e:
        return jsonify({'error': str(e)})
        cursor.close()
        conn.close()   
        
if __name__ == '__main__':
    app.run(debug=True)
        






