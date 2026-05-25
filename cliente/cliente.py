import argparse
import requests

OPERACIONES = ['sumar', 'restar', 'multiplicar', 'dividir']
SERVICIOS = { #puerto de cada servicio
    'docker': {
        'sumar': 5001,
        'restar': 5002,
        'multiplicar': 5003,
        'dividir': 5004,
    },
    'k8s': {
        'sumar': 30001,
        'restar': 30002,
        'multiplicar': 30003,
        'dividir': 30004,
    },
}


def solicitar_operacion(host: str, operacion: str, a: float, b: float) -> float:
    url = f'http://{host}/{operacion}'
    body = {
        'operandoA': a,
        'operandoB': b
    }
    response = requests.post(url, json=body)
    response_data = response.json()

    if response.status_code == 200:
        return response_data

    error_message = response_data.get('error', 'Error desconocido')
    raise Exception(f'Error en la operación {operacion}: {error_message}')


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'operacion',
        choices=sorted(OPERACIONES),
    )
    parser.add_argument('a', type=float)
    parser.add_argument('b', type=float)
    parser.add_argument(
        '-m', '--modo',
        choices=sorted(SERVICIOS.keys()),
        default='docker',
    )
    parser.add_argument(
        '--host',
        default='localhost',
    )
    parser.add_argument(
        '-p', '--port',
        type=int,
    )
    return parser.parse_args()


if __name__ == '__main__':
    args = parse_args()
    puerto = args.port if args.port is not None else SERVICIOS[args.modo][args.operacion]

    host = f'{args.host}:{puerto}' #'host:puerto'
    print("HOST USADO:", host)

    try:
        resultado = solicitar_operacion(host, args.operacion, args.a, args.b)
        print(f"RESULTADO: {resultado['resultado']}, POD: {resultado['pod']}, IP: {resultado['ip']}")
    except Exception as e:
        print(str(e))
