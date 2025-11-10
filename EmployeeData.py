import matplotlib.pyplot as plt

# Sample data for two departments
dept1_ids = [101, 102, 103, 104, 105]
dept1_salaries = [45000, 50000, 47000, 52000, 49000]

dept2_ids = [201, 202, 203, 204, 205]
dept2_salaries = [48000, 53000, 50000, 55000, 51000]

# Create a figure
plt.figure(figsize=(8, 5))

# Width for bars
bar_width = 0.35

# Create index positions for bars
import numpy as np
index = np.arange(len(dept1_ids))

# Plot bars for both departments
plt.bar(index, dept1_salaries, bar_width, label='Department 1', color='skyblue')
plt.bar(index + bar_width, dept2_salaries, bar_width, label='Department 2', color='orange')

# Add labels and title
plt.xlabel('Employee ID')
plt.ylabel('Salary (in ₹)')
plt.title('Salary Comparison between Two Departments')
plt.xticks(index + bar_width / 2, [str(i) for i in dept1_ids])
plt.legend()

# Display the bar graph
plt.show()
