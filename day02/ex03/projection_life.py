import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from load_csv import load
from matplotlib.ticker import FuncFormatter

def thousand_formatter(value, pos):
    """
    this function is used in order to format an axis 
    that is in the millions
    
    :param value: the values
    :param pos: Description
    """
    return f'{int(value / 1000)}k'

def main():
    """
    this program loads some life expectancy data and gdp and plots correlation
    """
    lifeExpectancyData = load("life_expectancy_years.csv")
    gpdData = load("income_per_person_gdppercapita_ppp_inflation_adjusted.csv")
    cleanLifeExpectancyData = lifeExpectancyData[["country", "1900"]].dropna()
    cleanGdpData = gpdData[["country", "1900"]].dropna()
    joinedData = pd.merge(cleanGdpData,cleanLifeExpectancyData,"inner","country",suffixes=('_gdp', '_life_exp'))
    print(joinedData.head())
    sns.scatterplot(joinedData, x="1900_gdp", y="1900_life_exp")
    plt.xscale('log')
    plt.xticks([300, 1000, 10000], ['300', '1k', '10k'])
    plt.xlabel("Gross domestic product")
    plt.ylabel("Life Expectancy")
    plt.title("1900")
    plt.savefig("test.jpeg")
    return

if __name__ == "__main__":
    main()