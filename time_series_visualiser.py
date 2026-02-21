"""
 ===============================================================
 time_series_visualiser.py
 ===============================================================

 This module file is meant to help us compute and visualise the
 page view counts data.

 Author : Améluc Ahognidjè <ameluc.ahognidje@protonmail.com>
 Date : 2026-02-19
 Version : 1.5.0
"""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from pandas.plotting import register_matplotlib_converters

register_matplotlib_converters()

DATA_PATH = "./fcc-forum-pageviews.csv"
COLOR_PALETTE = [
    "#3a86ff",  # bleu vif
    "#06d6a0",  # vert vif
    "#8d99ae",  # gris-bleu clair
    "#2a9d8f",  # vert-bleu
    "#e9c46a",  # jaune sable
    "#ff006e",  # rose-magenta
    "#264653",  # bleu-gris foncé
    "#f4a261",  # orange doux
    "#ffb627",  # jaune doré
    "#f72585",  # rose vif
    "#6a4c93",  # violet profond
    "#e76f51"   # rouge saumon
]
MONTHS_LITT_FULL = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
MONTHS_LITT_SHORT = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec"
]
MONTHS_NUM = [
    "01",
    "02",
    "03",
    "04",
    "05",
    "06",
    "07",
    "08",
    "09",
    "10",
    "11",
    "12"
]

df = pd.read_csv(DATA_PATH)

df[["year", "month", "day"]] = df["date"].str.split("-", expand=True)
df["date"] = pd.to_datetime(df["date"])
df = df.set_index("date")
df = df.drop(columns="day")
df = df[
    (df["value"] >= df["value"].quantile(0.025)) &
    (df["value"] <= df["value"].quantile(0.975))
]
df["value"] = df["value"].astype("int32")
df["year"] = df["year"].astype("int32")

def draw_line_plot():
    """
     This function draws a line plot
     after making some adjustment to the data.

     Returns
     -------
         A visualisation figure
    """

    fig, ax = plt.subplots(figsize=(12, 4))

    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")
    ax.spines["top"].set_linewidth(0.2)
    ax.spines["bottom"].set_linewidth(0.5)
    ax.spines["left"].set_linewidth(0.5)
    ax.spines["right"].set_linewidth(0.2)
    sns.lineplot(df, legend=False, ax=ax)
    fig.savefig("line_plot.png")

    return fig

def draw_bar_plot():
    """
     This function draws a bar plot
     after making some adjustment to the data.

     Returns
     -------
         A visualisation figure
    """

    df_bar = df.copy()

    df_bar["month"] = df_bar["month"].replace(MONTHS_NUM, MONTHS_LITT_FULL)
    df_bar["month"] = df_bar["month"].astype(
        pd.CategoricalDtype(categories=MONTHS_LITT_FULL, ordered=True)
    )

    fig, ax = plt.subplots(figsize=(12, 8))

    ax.set_xlabel("Years")
    ax.set_ylabel("Average Page Views")
    ax.spines["top"].set_linewidth(0.2)
    ax.spines["bottom"].set_linewidth(0.5)
    ax.spines["left"].set_linewidth(0.5)
    ax.spines["right"].set_linewidth(0.2)
    sns.barplot(
        df_bar.groupby(by=["year", "month"]).mean().round(2),
        palette=COLOR_PALETTE,
        x="year",
        y="value",
        hue="month",
        width=0.4,
        ax=ax
    )
    ax.legend(title="Months", loc="upper left")
    fig.savefig("bar_plot.png")

    return fig

def draw_box_plot():
    """
     This function draws a box plot
     after making some adjustment to the data.

     Returns
     -------
         A visualisation figure
    """

    df_box = df.copy()

    df_box["month"] = df_box["month"].replace(MONTHS_NUM, MONTHS_LITT_SHORT)
    df_box["month"] = df_box["month"].astype(
        pd.CategoricalDtype(
            categories=MONTHS_LITT_SHORT,
            ordered=True
        )
    )
    # df_box.reset_index(inplace=True)
    # df_box["year"] = [d.year for d in df_box.date]
    # df_box["month"] = [d.strftime("%b") for d in df_box.date]

    fig, ax = plt.subplots(1, 2, figsize=(24, 6))

    ax[0].set_xlabel("Year")
    ax[0].set_ylabel("Page Views")
    ax[0].set_title("Year-wise Box Plot (Trend)")
    ax[0].spines["top"].set_linewidth(0.2)
    ax[0].spines["bottom"].set_linewidth(0.5)
    ax[0].spines["left"].set_linewidth(0.5)
    ax[0].spines["right"].set_linewidth(0.2)
    sns.boxplot(
        df_box,
        # palette=palette,
        x="year",
        y="value",
        hue="year",
        legend=False,
        width=0.8,
        fliersize=6,
        linewidth=0.5,
        ax=ax[0]
    )
    ax[1].set_xlabel("Month")
    ax[1].set_ylabel("Page Views")
    ax[1].set_title("Month-wise Box Plot (Seasonality)")
    ax[1].spines["top"].set_linewidth(0.2)
    ax[1].spines["bottom"].set_linewidth(0.5)
    ax[1].spines["left"].set_linewidth(0.5)
    ax[1].spines["right"].set_linewidth(0.2)
    sns.boxplot(
        df_box,
        palette=COLOR_PALETTE,
        x="month",
        y="value",
        # hue="month",
        legend=False,
        fliersize=6,
        width=0.6,
        # gap=2,
        linewidth=0.5,
        ax=ax[1]
    )
    fig.savefig("box_plot.png")

    return fig
