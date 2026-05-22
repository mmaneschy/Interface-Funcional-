from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('landing.html')

@app.route('/cadastro')
def cadastro():
    return render_template('index.html')

@app.route('/home_cliente')
def home_cliente():
    return render_template('home_cliente.html')

@app.route('/home_empresa')
def home_empresa():
    return render_template('home_empresa.html')

@app.route('/crud')
def crud():
    return render_template('crud.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0',debug=True)