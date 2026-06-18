import random

dice = int(input("How many dice to roll? "))
sides = int(input("How many sides on each die? "))

results = [random.randint(1, sides) for i in range(dice)]
print(f"Results: {results}")
print(f"Total: {sum(results)}")