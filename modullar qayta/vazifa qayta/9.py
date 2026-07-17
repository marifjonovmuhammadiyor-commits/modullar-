import random
import math

sonlar = [random.randint(1, 100) for _ in range(10)]
print("Tasodifiy sonlar:", sonlar)
ortacha = sum(sonlar) / len(sonlar)
print("O'rtacha (floor):", math.floor(ortacha))
