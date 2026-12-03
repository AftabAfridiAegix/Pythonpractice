
import random
patient = "A"
donors = ["A", "B", "O", "AB", "A", "B", "O", "AB"]
population = random.choices(donors, k=100)

def fitness(donor):
    if donor == "A" or donor == "O":
        return 1
    else:
        return 0
    
for generation in range(5):
    print("\nGeneration:", generation + 1)

    for donor in population:
        print("Donor:", donor, "Fitness:", fitness(donor))

    population.sort(key=fitness, reverse=True)
    print("Selected Donors:", population)
    new_population = population[:2]

    while len(new_population) < 100:
        parent1 = random.choice(population[:4])
        parent2 = random.choice(population[:4])
        child = random.choice([parent1, parent2])

        if random.random() < 0.2:
            child = random.choice(donors)
        new_population.append(child)
    population = new_population
best_donor = max(population, key=fitness)
print("\nFinal Best Donor:", best_donor)

if fitness(best_donor) == 1:
    print("Compatible Donor Found!")
else:
    print("No Compatible Donor Found!")
