"""Rebuild data/cleaned/netflix_titles_cleaned.csv from the raw file. Needs pandas.
Run from the repository root: python documentation/clean_data.py"""
import pandas as pd

d = pd.read_csv("data/raw/netflix_titles.csv")
for c in d.select_dtypes(exclude="number"):
    d[c] = d[c].str.strip()
misplaced = d.rating.fillna("").str.endswith(" min")
d.loc[misplaced, "duration"] = d.loc[misplaced, "rating"]
d.loc[misplaced, "rating"] = None
d["date_added"] = pd.to_datetime(d.date_added, format="mixed").dt.strftime("%Y-%m-%d")
d.fillna("Not Available").to_csv("data/cleaned/netflix_titles_cleaned.csv", index=False)
