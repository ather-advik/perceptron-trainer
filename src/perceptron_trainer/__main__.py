import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Train a deterministic binary perceptron over fixed passes and return weights.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
