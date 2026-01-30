MOD = 10 ** 9 + 7

def solve():
    n, k = map(int, input().split())

    if k > 2 * n - 2:
        print(0)
        return

    white_diags = []
    black_diags = []

    for d in range(2 * n - 1):
        length = d + 1 if d < n else 2 * n - 1 - d

        if d < n:
            i, j = 0, d
        else:
            i, j = d - n + 1, n - 1
        if (i + j) % 2 == 0:
            white_diags.append(length)
        else:
            black_diags.append(length)

    white_diags.sort()
    black_diags.sort()


    def count_ways(diags, max_figures):
        m = len(diags)
        dp = [[0] * (max_figures + 1) for _ in range(m + 1)]
        dp[0][0] = 1

        for i in range(1, m + 1):
            length = diags[i - 1]
            for j in range(max_figures + 1):
                dp[i][j] = dp[i - 1][j]
                if j > 0:
                    available = length - (j - 1)
                    if available > 0:
                        dp[i][j] = (dp[i][j] + dp[i - 1][j - 1] * available) % MOD
        return dp[m]

    white_ways = count_ways(white_diags, k)
    black_ways = count_ways(black_diags, k)
    result = 0

    for i in range(k + 1):
        if i < len(white_ways) and (k - i) < len(black_ways):
            result = (result + white_ways[i] * black_ways[k - i]) % MOD
    print(result)

if __name__ == "__main__":
    solve()