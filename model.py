import os

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from dotenv import load_dotenv

load_dotenv()

# making a model for the ai

buyer_data= pd.read_csv("./new.csv")
buyer_data["WillBuy"] =(buyer_data["WillBuy"] == "Yes").astype(int)

buyer_data.head()

for lable in buyer_data.columns[:-1]:
    plt.hist(buyer_data[buyer_data["WillBuy"] == 1][lable], alpha=0.5, label="buyer")
    plt.hist(buyer_data[buyer_data["WillBuy"] == 0][lable], alpha=0.5, label="non-buyer")
    
    plt.legend()
    plt.show()


api_key = os.getenv("ai_api_key")

# spliting the data into training and testing sets
train , valid ,test = np.split(buyer_data.sample(frac=1, random_state=42), [int(.6*len(buyer_data)), int(.8*len(buyer_data))])
