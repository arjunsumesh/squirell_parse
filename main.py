import pandas as pd
data=pd.read_csv("sq_data.csv")
count_gray=len(data[data["Primary Fur Color"]=="Gray"])
count_cinnamon=len(data[data["Primary Fur Color"] == "Cinnamon"])
count_black=len(data[data["Primary Fur Color"] == "Black"])

sq_dict={
    "Fur Color":["Gray","Cinnamon","Black"],
    "Count":[count_gray,count_cinnamon,count_black]
}
sq_df=pd.DataFrame(sq_dict)
sq_df.to_csv("sqrl_count.csv")

