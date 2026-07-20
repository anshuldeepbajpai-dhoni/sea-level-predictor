import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Import data
    df = pd.read_csv("epa-sea-level.txt")

    # Create scatter plot
    fig, ax = plt.subplots(figsize=(12, 6))

    ax.scatter(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    # First line of best fit
    res = linregress(
        df["Year"],
        df["CSIRO Adjusted Sea Level"]
    )

    years = range(1880, 2051)

    ax.plot(
        years,
        res.intercept + res.slope * years,
        color="red"
    )

    # Second line (Year >= 2000)
    recent = df[df["Year"] >= 2000]

    res_recent = linregress(
        recent["Year"],
        recent["CSIRO Adjusted Sea Level"]
    )

    recent_years = range(2000, 2051)

    ax.plot(
        recent_years,
        res_recent.intercept + res_recent.slope * recent_years,
        color="green"
    )

    # Labels
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title("Rise in Sea Level")

    fig.savefig("sea_level_plot.png")

    return plt.gca()