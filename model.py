import pandas as pd
import matplotlib.pyplot as plt


# making a model for the ai

werst= pd.read_csv("./new.csv")
werst["tag"] =(werst["tag"] == "Fruit").astype(int)

werst.head()

for lable in werst.columns[:-1]:
    plt.hist(werst[werst["tag"] == 1][lable], alpha=0.5, label="Fruit")
    plt.hist(werst[werst["tag"] == 0][lable], alpha=0.5, label="Vegetable")
    
    plt.legend()
    plt.show()