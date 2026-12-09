
import random
random.seed(10)
items = [
    ("Milk", 200, 8),
    ("Bread", 150, 6),
    ("Eggs", 300, 9),
    ("Rice", 500, 10),
    ("Juice", 250, 5),
    ("Chicken", 600, 10),
    ("Biscuits", 100, 3),
    ("Apples", 200, 7)
]
budget = 1200

def fitness(chromosome):
    price = 0
    value = 0 
    for i in range(len(items)):
        if chromosome[i] == 1:
            price += items[i][1]
            value += items[i][2]
    if price > budget:
        return 0
    return value

def selection(population):
    population.sort(key=fitness, reverse=True)
    return population[:2]

def crossover(parent1, parent2):
    point = random.randint(1, 7)
    return parent1[:point] + parent2[point:]

def mutation(child):
    for i in range(len(child)):
        if random.random() < 0.1:
            child[i] = 1 - child[i]
    return child

population = [
    [random.randint(0, 1) for i in range(8)]
    for j in range(10)
]
best = max(population, key=fitness)

for generation in range(200):
    parents = selection(population)
    new_population = parents[:]
    while len(new_population) < 30:
        child = crossover(parents[0], parents[1])
        child = mutation(child)
        new_population.append(child)

    population = new_population
    current_best = max(population, key=fitness)
    if fitness(current_best) > fitness(best):
        best = current_best[:]
    print("Generation:", generation + 1,
          "Fitness:", fitness(best))

print("\nBEST SHOPPING LIST")
total_price = 0
for i in range(8):
    if best[i] == 1:
        print(items[i][0], "- Rs.", items[i][1])
        total_price += items[i][1]

print("Total Price:", total_price)
print("Remaining Budget:", budget - total_price)
print("Total Fitness:", fitness(best))
