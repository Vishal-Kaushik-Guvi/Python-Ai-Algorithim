import matplotlib.pyplot as plt

# Data: Years vs Profits (in ₹ lakhs)
years = [2018, 2019, 2020, 2021, 2022, 2023, 2024]
profits = [80, 90, 70, 100, 120, 150, 180]

# Create the line graph
plt.figure(figsize=(8, 5))
plt.plot(years, profits, marker='o', color='green', linewidth=2, label='Profit')

# Add titles and labels
plt.title('Company Profits Over the Years')
plt.xlabel('Year')
plt.ylabel('Profit (in ₹ Lakhs)')

# Add grid and legend
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()

# Display the graph
plt.show()
