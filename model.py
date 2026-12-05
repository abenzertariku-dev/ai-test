import pandas as pd
import matplotlib.pyplot as plt


# making a model for the ai

werst= pd.read_csv("./new.csv")
werst["WillBuy"] =(werst["WillBuy"] == "Yes").astype(int)

werst.head()

for lable in werst.columns[:-1]:
    plt.hist(werst[werst["WillBuy"] == 1][lable], alpha=0.5, label="buyer")
    plt.hist(werst[werst["WillBuy"] == 0][lable], alpha=0.5, label="non-buyer")
    
    plt.legend()
    plt.show()

# spliting the data into training and testing sets
train , valid ,test = np.split(werst.sample(frac=1, random_state=42), [int(.6*len(werst)), int(.8*len(werst))])