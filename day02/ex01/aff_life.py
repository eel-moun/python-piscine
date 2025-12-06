import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from load_csv import load

def main():
    """
    this program loads some life expectancy data and plots it
    """
    data = load("life_expectancy_years.csv")
    France : pd.DataFrame = data[data["country"] == "France"]
    melted_Data = France.melt(id_vars= "country", var_name= "Year", value_name="Life expectancy")
    cleaned_data = melted_Data[["Year", "Life expectancy"]]
    sns.lineplot(cleaned_data, x='Year', y='Life expectancy')
    plt.xticks(range(0, len(melted_Data[["Year"]]), 40))
    plt.title("France Life expectancy Projections")
    plt.savefig("result.jpeg")
    return

if __name__ == "__main__":
    main()