import matplotlib.pyplot as plt

values = [1, 2, 3, 4, 5]
cubes = [1, 8, 27, 64, 125]

plt.figure(figsize=(8,5))
plt.plot(values, cubes, marker='o')

plt.title("First 5 Cubes")
plt.xlabel("Value")
plt.ylabel("Cube of Value")

plt.savefig("cube_5.png")
plt.close()