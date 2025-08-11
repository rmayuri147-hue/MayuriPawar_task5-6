#Name :- Mayuri Dnyaneshwar Pawar
#Branch :- Computer

import matplotlib.pyplot as plt

categories = ["A", "B", "C", "D", "E"]
values = [20, 35, 30, 35, 27]

bars = plt.bar(categories, values, color='skyblue')

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, height, str(height), ha='center', va='bottom')

plt.title("Bar Chart with Annotations")
plt.show()
