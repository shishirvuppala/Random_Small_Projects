import random

NUM_TRACES = 2000
MIN_LEN = 10
OUT_FILE = 'test.txt'

with open(OUT_FILE, 'w') as f:
    for _ in range(NUM_TRACES):
        length = MIN_LEN
        trace = [str(random.randint(0, 3)) for _ in range(length)]
        f.write(' '.join(trace) + '\n')

print(f"Generated {NUM_TRACES} random traces in {OUT_FILE}")