
from itertools import permutations

n = int(input("Enter number of cities: "))

print("Enter the cost matrix:")

cost = []

for i in range(n):
    row = list(map(int, input().split()))
    cost.append(row)

min_cost = float('inf')
best_path = []

cities = list(range(1, n))

for path in permutations(cities):

    current_cost = 0
    k = 0

    for city in path:
        current_cost += cost[k][city]
        k = city

    current_cost += cost[k][0]

    if current_cost < min_cost:
        min_cost = current_cost
        best_path = [0] + list(path) + [0]

print("\nMinimum Travelling Cost:", min_cost)

print("Best Path:", end=" ")

for city in best_path:
    print(city, end=" ")
