"""
Program Name: Lab15_AntLampaca-2.py
Author Antoni Labsz
Purpose: Creates and saves two plots of cubic numbers: first 5 cubes and first 5000 cubes.
Starter Code: None
Date: August 1, 2026
"""

import matplotlib.pyplot as plt

#Part 1: First 5 Cubes
values = [1, 2, 3, 4, 5]
cubes = [1, 8, 27, 64, 125]

plt.figure(figsize=(8,5))
plt.plot(values, cubes, marker='o')

plt.title("First 5 Cubes")
plt.xlabel("Value")
plt.ylabel("Cube of Value")

plt.savefig("cube_5.png")
plt.close()

#Part 2: First 5000 Cubes
values = list(range(1, 5001))
cubes = [value ** 3 for value in values]

plt.figure(figsize=(8,5))
plt.plot(values, cubes)

plt.title("First 5000 Cubes")
plt.xlabel("Values")
plt.ylabel("Cube of Value")

plt.savefig("cubes_5000.png")
plt.close()
