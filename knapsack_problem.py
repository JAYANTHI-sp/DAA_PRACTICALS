
n = int(input("Enter number of items: "))

weights = []
values = []

for i in range(n):
    w = int(input("Enter weight of item: "))
    v = int(input("Enter value of item: "))

    weights.append(w)
    values.append(v)

capacity = int(input("Enter knapsack capacity: "))

dp = [[0 for j in range(capacity + 1)]
      for i in range(n + 1)]

for i in range(1, n + 1):
    for w in range(capacity + 1):

        if weights[i-1] <= w:
            dp[i][w] = max(
                dp[i-1][w],
                values[i-1] + dp[i-1][w-weights[i-1]]
            )
        else:
            dp[i][w] = dp[i-1][w]

print("\nMaximum Profit:", dp[n][capacity])

w = capacity
selected = []

for i in range(n, 0, -1):
    if dp[i][w] != dp[i-1][w]:
        selected.append(i)
        w -= weights[i-1]

print("Selected Items:", selected[::-1])
