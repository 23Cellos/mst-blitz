import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def solve_one(data):
    n, m = data[0], data[1]
    if n == 1:
        return "0"
    edges = sorted(
        (data[i + 2], data[i], data[i + 1])
        for i in range(2, len(data), 3)
    )
    parent = list(range(n))
    rank = bytearray(n)
    total = 0
    taken = 0
    for weight, u, v in edges:
        ru = find(parent, u)
        rv = find(parent, v)
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
        total += weight
        taken += 1
        if taken == n - 1:
            break
    return str(total) if taken == n - 1 else "-1"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    for name in sorted(os.listdir(INPUT_DIR)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(INPUT_DIR, name), "rb") as handle:
            data = list(map(int, handle.read().split()))
        result = solve_one(data)
        out_path = os.path.join(OUTPUT_DIR, name[:-2] + "out")
        with open(out_path, "w") as handle:
            handle.write(result + "\n")
        os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
