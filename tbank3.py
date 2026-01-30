t = int(input().strip())
results = []

for _ in range(t):

    s = input().strip()
    n = len(s)

    if '0' not in s:
        results.append(str(n * n))
        continue

    doubled = s + s
    max_ones = 0
    current = 0

    for char in doubled:
        if char == '1':
            current += 1
            max_ones = max(max_ones, current)
        else:
            current = 0

    max_ones = min(max_ones, n)
    m = max_ones + 1
    h = m // 2
    w = m - h
    results.append(str(h * w))

for res in results:
    print(res)