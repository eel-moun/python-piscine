import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from load_csv import load
from matplotlib.ticker import FuncFormatter

def millions_formatter(value, pos):
    """
    this function is used in order to format an axis 
    that is in the millions
    
    :param value: the values
    :param pos: Description
    """
    return f'{int(value / 1000000)}M'

def main():
    """
    this program loads some life expectancy data and plots it
    """
    data = load("population_total.csv")
    countriesData = data[(data["country"] == "France") | (data["country"] == "Morocco")].loc[:, :'2050']
    print(countriesData.head())
    legend_years = countriesData.columns[1:]
    print(legend_years.values)
    formatter = FuncFormatter(millions_formatter)
    plt.plot(legend_years, [float(pop[:-1]) * 1e6 for pop in countriesData.values[0][1:]], label= 'France')
    plt.plot(legend_years, [float(pop[:-1]) * 1e6 for pop in countriesData.values[1][1:]], label= 'Morocco')
    plt.xticks(range(0, len(legend_years), 40))
    plt.yticks(range(20000000 , 80000000, 20000000))
    ax = plt.gca()
    ax.yaxis.set_major_formatter(formatter)
    plt.title("Population Projections")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.legend()
    plt.savefig("result.jpeg")
    return

if __name__ == "__main__":
    main()