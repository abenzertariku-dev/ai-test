import pandas as pd
import matplotlib.pyplot as plt


# making a model for the ai

werst= pd.read_csv("./new.csv")


plt.figure(figsize=( 8 , 6 ))
plt.plot(werst["quality"], werst["price"], marker="o", linestyle="-", color="r")
plt.title("Geographical Coordinates from new.csv")      
plt.xlabel("Quality")
plt.ylabel("Price")
plt.show()
plt.axes("float", "off") 