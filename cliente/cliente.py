import argparse
import requests

SERVICIOS = { #puerto de cada servicio
    'sumar': 5001,
    'restar': 5002,
    'multiplicar': 5003,
    'dividir': 5004,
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
        return response_data.get('resultado')

    error_message = response_data.get('error', 'Error desconocido')
    raise Exception(f'Error en la operación {operacion}: {error_message}')


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'operacion',
        choices=sorted(SERVICIOS),
    )
    parser.add_argument('a', type=float)
    parser.add_argument('b', type=float)
    parser.add_argument(
        '--host',
        default='localhost',
    )
    return parser.parse_args()


if __name__ == '__main__':
    args = parse_args()
    host = f'{args.host}:{SERVICIOS[args.operacion]}' #'host:puerto'
    print("HOST USADO:", host)

    try:
        resultado = solicitar_operacion(host, args.operacion, args.a, args.b)
        print('Resultado:', resultado)
    except Exception as e:
        print(str(e))
