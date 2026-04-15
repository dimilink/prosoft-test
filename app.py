from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Главная страница
@app.route('/')
def home():
    return render_template('index.html')

# Страница приветствия
@app.route('/hello/<name>')
def hello_name(name):
    return f'Привет, {name}!'

# API endpoint
@app.route('/api/data', methods=['GET', 'POST'])
def api_data():
    if request.method == 'POST':
        data = request.get_json()
        return jsonify({
            'status': 'success',
            'received': data,
            'message': 'Данные получены'
        })
    
    return jsonify({
        'status': 'success',
        'data': [1, 2, 3, 4, 5],
        'message': 'Пример данных API'
    })

# Форма обработки
@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name', 'Гость')
    return render_template('index.html', name=name)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
