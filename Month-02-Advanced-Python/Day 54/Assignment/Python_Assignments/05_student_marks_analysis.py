import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

marks = np.array([70, 80, 90, 85, 75])
data = pd.DataFrame({"Student": ["A", "B", "C", "D", "E"], "Marks": marks})
print(data)
print("Average Marks:", np.mean(marks))
plt.bar(data["Student"], data["Marks"])
plt.title("Student Marks Analysis")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.tight_layout()
plt.show()
