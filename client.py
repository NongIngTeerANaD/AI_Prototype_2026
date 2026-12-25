import requests
import time
import argparse


def parse_input():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        '--address',
        required=True,
        help='URL of the server, e.g. http://70.153.143.12:5003/receive_post'
    )
    parser.add_argument(
        '--round',
        type=int,
        default=3,
        help='number of rounds for the program to run'
    )

    args = parser.parse_args()
    return args


if __name__ == "__main__":
    input_v = parse_input()

    for i in range(input_v.round):
        myobj = {'msg': f'hello {i}', 'name': 'NongIng'}
        r = requests.post(input_v.address, json=myobj)  # json= sets Content-Type automatically
        print(f'round {i}:', r.status_code, r.json())
        time.sleep(1)
