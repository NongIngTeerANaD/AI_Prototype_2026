import requests
import json
import argparse


def parse_input():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        '--address',
        required=True,
        help='URL of the server, e.g. http://70.153.143.12:5003/receive_post'
    )

    args = parser.parse_args()
    return args


if __name__ == "__main__":
    url = parse_input()

    myobj = {
        'name': 'Teeranad',
        'program': 'stat'
    }

    x = requests.post(url.address, data=json.dumps(myobj))
    output = json.loads(x.text)
    print(output['y'])
