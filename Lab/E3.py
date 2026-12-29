import numpy as np

house_data = np.array([
    [3, 1500, 250000],
    [5, 2200, 400000],
    [4, 1800, 300000],
    [6, 2500, 500000],
    [5, 2000, 450000]
])

bedrooms = house_data[:, 0]
prices = house_data[:, 2]

selected = prices[bedrooms > 4]

avg = np.mean(selected)

print("Average Sale Price:", avg)
