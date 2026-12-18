import argparse

def heapsort(a):
    
    n = len(a)

    def sift_down(start, end):
        root = start
        while True:
            child = 2 * root + 1
            if child > end:
                break
            if child + 1 <= end and a[child] < a[child + 1]:
                child += 1
            if a[root] < a[child]:
                a[root], a[child] = a[child], a[root]
                root = child
            else:
                break

    for start in range(n // 2 - 1, -1, -1):
        sift_down(start, n - 1)

    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        sift_down(0, end - 1)

    return a

def trim(a, k):
   
    if k < 0:
        raise ValueError("k must be >= 0")
    if len(a) <= 2 * k:
        raise ValueError("at least one number must remain after trimming")

    sorted_copy = heapsort(list(a))
    n = len(sorted_copy)

    remaining = sorted_copy[k:n - k]

    mean_remaining = sum(remaining) / len(remaining)
    greater_count = sum(1 for x in a if x > mean_remaining)

    return mean_remaining, greater_count, remaining[0], remaining[-1]

def clamp_copy(a, low, high):

    return [low if x < low else high if x > high else x for x in a]

def print_list(values):
    if len(values) == 0:
        print("EMPTY")
    else:
        for i in range(len(values)):
            if i > 0:
                print(" ", end="")
            print(values[i], end="")
        print()

def format_number(x):
    if isinstance(x, float) and x.is_integer():
        return str(int(x))
    return str(x)

def build_parser():
    parser = argparse.ArgumentParser()
    parser.add_argument("--values", nargs="+", type=int, required=True)
    parser.add_argument("--trim", type=int, default=0)
    parser.add_argument("--replace", action="store_true")
    return parser

def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    values = args.values
    k = args.trim

    if k < 0 or len(values) <= 2 * k:
        parser.error("invalid --trim")

    mean_all = sum(values) / len(values)
    mean_trimmed, greater_count, low, high = trim(values, k)

    print(
        format_number(mean_all),
        format_number(mean_trimmed),
        greater_count,
    )

    if args.replace:
        replaced = clamp_copy(values, low, high)
        print_list(replaced)
        print(format_number(sum(replaced) / len(replaced)))

    return 0

if __name__ == "__main__":
    raise SystemExit(main())