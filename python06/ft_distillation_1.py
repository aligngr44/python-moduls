import alchemy

print("=== Distillation 1 ===\n"
      "Using: 'import alchemy' structure to access potions")
print(f"Testing strength_potion: {alchemy.potions.strength_potion()}")
print(f"Testing heal alias: {alchemy.heal()}")
