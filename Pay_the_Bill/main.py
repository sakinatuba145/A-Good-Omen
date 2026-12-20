import random

sibling = ["Sakina", "Roqia", "Noria", "Masooda", "sadia", "Ayesha"]
# Option 1
print(random.choice(sibling))

# Option 2
index = random.randint(0, len(sibling) - 1)
print(sibling[index])