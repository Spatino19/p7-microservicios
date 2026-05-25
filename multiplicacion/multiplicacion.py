from flask import Flask, request, jsonify
import socket

app = Flask(__name__)

pod = socket.gethostname()
ip_address = socket.gethostbyname(pod)

@app.route('/multiplicar', methods=['POST'])
def multiplicar():
    data = request.get_json()

    a = data.get('operandoA')
    b = data.get('operandoB')

    return jsonify({
        'resultado': a * b,
        'pod': pod,
        'ip': ip_address
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)