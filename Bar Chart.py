# Group data by Hustle Type and get average income
grouped_data = df.groupby("Hustle Type")["Monthly_Income_USD"].mean()

# Plot bar chart
plt.figure(figsize=(10, 5))
grouped_data.plot(kind='bar', color='skyblue')
plt.title("Average Monthly Income by Hustle Type")
plt.xlabel("Hustle Type")
plt.ylabel("Average Income (USD)")
plt.xticks(rotation=45)
plt.tight_layout()

# Show the plot
plt.show()