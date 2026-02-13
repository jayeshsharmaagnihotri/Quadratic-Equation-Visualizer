import matplotlib.pyplot as plt
import numpy as np

# 1. Get User Input
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))

# 2. Generate x values (a range of numbers to plot)
# This creates 1000 points between -20 and 20
x = np.linspace(-20, 20, 1000)

# 3. Calculate y values for the parabola
y = a * x**2 + b * x + c

# 4. Create the plot
plt.figure(figsize=(10, 6))
plt.plot(x, y, label=f'y = {a}x² + {b}x + {c}', color='blue', linewidth=2)

# 5. Add a horizontal line for the X-axis (y=0)
plt.axhline(0, color='black', linewidth=1)
plt.axvline(0, color='black', linewidth=1)

# 6. Formatting the graph
plt.title("Quadratic Equation Visualization", fontsize=14)
plt.xlabel("x axis")
plt.ylabel("y axis")
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()



# 7. Show the result
plt.show()