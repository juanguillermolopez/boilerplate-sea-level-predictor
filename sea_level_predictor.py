import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.figure(figsize=(10, 6))
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', alpha=0.7, label='Data')

    # Create first line of best fit (all data)
    slope_all, intercept_all, r_value_all, p_value_all, std_err_all = linregress(df['Year'],
                                                                                 df['CSIRO Adjusted Sea Level'])

    # Extend the line to year 2050
    years_all = range(1880, 2051)
    line_all = [slope_all * year + intercept_all for year in years_all]
    plt.plot(years_all, line_all, 'r-', label='Best Fit Line (1880-2013)')

    # Create second line of best fit (from year 2000)
    df_recent = df[df['Year'] >= 2000]
    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(df_recent['Year'],
                                                                                                df_recent[
                                                                                                    'CSIRO Adjusted Sea Level'])

    # Extend the line to year 2050
    years_recent = range(2000, 2051)
    line_recent = [slope_recent * year + intercept_recent for year in years_recent]
    plt.plot(years_recent, line_recent, 'g-', label='Best Fit Line (2000-2013)')

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()