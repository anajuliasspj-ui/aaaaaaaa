from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/entradaesaida')
def entradaesaida():
    return render_template('entradaesaida.html')


@app.route('/tabela')
def tabela():
    conexao = mysql.connector.connect(
        host='10.154.20.252',
        port = 3306,
        username='root',
        password= '',
        database = 'almoxarifado'
)
cursor = conexao.cursor()
cursor.eecute("SELECT * FROM estoque")

      resultado = cursor.fetchall()
    return render_template('tabela.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=5000)