import pandas as pd
import matplotlib.pyplot as plt


# making a model for the ai

werst= pd.read_csv("./new.csv")
print(werst)

plt.figure(figsize=(10, 6))
plt.plot(werst['column1'], werst['column2'])
plt.xlabel('Column 1')
plt.ylabel('Column 2')
plt.title('AI Model Visualization')
plt.show()