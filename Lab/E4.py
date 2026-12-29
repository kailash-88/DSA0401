import numpy as np

sales_data = np.array([120000, 150000, 180000, 200000])

total = np.sum(sales_data)

increase = ((sales_data[3] - sales_data[0])
            / sales_data[0]) * 100

print("Total Annual Sales:", total)
print("Percentage Increase:", increase, "%")
