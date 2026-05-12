from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/sumar', methods=['POST'])
def sumar():
    data = request.get_json()
    a = data.get('operandoA')
    b = data.get('operandoB')
    resultado = a + b
    return jsonify({
        "resultado": resultado
        })
    
@app.route('/restar', methods=['POST'])
def restar():
    data = request.get_json()
    a = data.get('operandoA')
    b = data.get('operandoB')
    resultado = a - b
    return jsonify({
        "resultado": resultado
        })
    
@app.route('/multiplicar', methods=['POST'])
def multiplicar():
    data = request.get_json()
    a = data.get('operandoA')
    b = data.get('operandoB')
    resultado = a * b
    return jsonify({
        "resultado": resultado
        })
    
@app.route('/dividir', methods=['POST'])
def dividir():
    data = request.get_json()
    a = data.get('operandoA')
    b = data.get('operandoB')
    if b == 0:
        return jsonify({
            "error": "No se puede dividir por cero"
        }), 400
    resultado = a / b
    return jsonify({
        "resultado": resultado
        })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)