# Name: Bharti Yadav
# Roll Number: 10381
# Unit: 4
# Question Number: 4.3

import numpy as np

# Step 1: Generate 30 days x 4 cities data
np.random.seed(42)

data = np.random.randint(20, 101, size=120)
weather = data.reshape(30, 4)

cities = ["Bhopal", "Delhi", "Mumbai", "Jaipur"]

print("30 Days Data:")
print(weather)

# Step 2: Create weekly view
weekly_data = weather.reshape(3, 10, 4)

print("\nWeekly Data Shape:", weekly_data.shape)

# Step 3: Row-wise and column-wise operations
print("\nDaily Total:", np.sum(weather, axis=1))
print("Daily Average:", np.mean(weather, axis=1))

print("\nCity-wise Total:", np.sum(weather, axis=0))
print("City-wise Average:", np.mean(weather, axis=0))
print("City-wise Standard Deviation:", np.std(weather, axis=0))

# Step 4: Find maximum value
print("\nMaximum Value:", np.max(weather))
print("Maximum Position:", np.unravel_index(
    np.argmax(weather), weather.shape
))

# Step 5: Array slicing
print("\nFirst 7 Days:")
print(weather[:7])

print("\nFirst Two Cities:")
print(weather[:, :2])

# Step 6: Boolean indexing and outliers
threshold = np.percentile(weather, 90)
outliers = weather[weather > threshold]

print("\n90th Percentile:", threshold)
print("Outlier Values:", outliers)

# Step 7: Broadcasting
city_average = np.mean(weather, axis=0)

normalized = weather - city_average

print("\nNormalized Data:")
print(normalized)

# Calculate 10% tax using broadcasting
taxed_data = weather * 1.10

print("\nData After 10% Tax:")
print(taxed_data)

# Calculate percentage share of each city
city_totals = np.sum(weather, axis=0)
percentage_share = (city_totals / np.sum(city_totals)) * 100

print("\nCity-wise Percentage Share:")
for city, share in zip(cities, percentage_share):
    print(city, ":", round(share, 2), "%")

# Step 8: Handle invalid values using median
weather_with_invalid = weather.astype(float)
weather_with_invalid[0, 0] = np.nan
weather_with_invalid[5, 2] = np.nan

print("\nData With Invalid Values:")
print(weather_with_invalid)

for column in range(weather_with_invalid.shape[1]):
    median = np.nanmedian(weather_with_invalid[:, column])
    invalid_positions = np.isnan(weather_with_invalid[:, column])
    weather_with_invalid[invalid_positions, column] = median

print("\nData After Replacing Invalid Values:")
print(weather_with_invalid)

print("\nProgram Completed Successfully.")