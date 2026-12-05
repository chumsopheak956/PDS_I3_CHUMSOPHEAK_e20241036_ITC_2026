import pandas as pd

# data = {
#     "name" : ["Soha","Dara","Lina"],
#     "age" : [20,21,22],
#     "gpa" : [3.0,3.5,4.0]
# }
# df = pd.DataFrame(data)
# print(df)

orders = pd.DataFrame({
    "order_id": [1, 2, 3, 4, 5, 5],
    "city": ["Phnom Penh", " siem reap", "Phnom Penh",
             "Battambang", "Siem Reap", "Siem Reap"],
    "product": ["Coffee", "Tea", "Coffee", "Juice", "Tea", "Tea"],
    "qty": [2, 1, None, 3, 4, 4],
    "price": ["1.50", "1.20", "1.50", "2.00", "1.20", "1.20"],
})
print(orders.isna().sum()) # missing per column
print(orders.duplicated().sum()) # fully repeated rows



# import pandas as pd

# data = {
#     "name" : ["Soha","Dara","Lina"],
#     "age" : [20,21,22],
#     "gpa" : [3.0,3.5,4.0]
# }
# df = pd.DataFrame(data)
# print(df)

# orders = pd.DataFrame({
#     "order_id": [1, 2, 3, 4, 5, 5],
#     "city": ["Phnom Penh", " siem reap", "Phnom Penh",
#              "Battambang", "Siem Reap", "Siem Reap"],
#     "product": ["Coffee", "Tea", "Coffee", "Juice", "Tea", "Tea"],
#     "qty": [2, 1, None, 3, 4, 4],
#     "price": ["1.50", "1.20", "1.50", "2.00", "1.20", "1.20"],
# })
# print(orders.isna().sum()) # missing per column
# print(orders.duplicated().sum()) # fully repeated rows

#Chapter 4

import matplotlib.pyplot as plt

years = [2019, 2020, 2021, 2022, 2023]
sales = [12, 19, 14, 25, 31]

plt.plot(years, sales)     # x values, y values
plt.show()                 # open the window

