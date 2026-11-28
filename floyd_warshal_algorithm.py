
INF = 99999

n = int(input("Enter number of vertices: "))

print("Enter the adjacency matrix (each row must have " + str(n) + " space-separated values):")
print("Enter 99999 for no direct edge")

dist = []

for i in range(n):
    while True:
        row = list(map(int, input(f"Row {i+1}: ").split()))
        if len(row) == n:
            dist.append(row)
            break
        else:
            print(f"Invalid input. Please enter exactly {n} numbers for this row.")

for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

print("\nShortest Distance Matrix:")

for i in range(n):
    for j in range(n):
        if dist[i][j] == INF:
            print("INF", end="   ")
        else:
            print(dist[i][j], end="   ")
    print()
