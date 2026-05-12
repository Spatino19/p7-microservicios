from flask import Flask, request, jsonify

app = Flask(__name__)

def get_operands() -> tuple[int | float, int | float]:
    data = request.get_json()
    a = data.get('operandoA')
    b = data.get('operandoB')
    return a, b

def jsonify_resultado(resultado: int | float):
    return jsonify({
        "resultado": resultado
    })

@app.route('/sumar', methods=['POST'])
def sumar():
    a, b = get_operands()
    resultado = a + b
    return jsonify_resultado(resultado)
    
@app.route('/restar', methods=['POST'])
def restar():
    a, b = get_operands()
    resultado = a - b
    return jsonify_resultado(resultado)

@app.route('/multiplicar', methods=['POST'])
def multiplicar():
    a, b = get_operands()
    resultado = a * b
    return jsonify_resultado(resultado)


@app.route('/dividir', methods=['POST'])
def dividir():
    a, b = get_operands()
    if b == 0:
        return jsonify({
            "error": "No se puede dividir por cero"
        }), 400
    resultado = a / b
    return jsonify_resultado(resultado)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)