# Netflix Movies and TV Shows Data Analytics

Four-week Data Analytics Winter Internship project (10 December 2026 to 7 January 2027) by Chalukya B.

## Objectives
Clean a public dataset, answer five questions with spreadsheet formulas and PivotTables, show the results in charts and a dashboard, and report findings and recommendations.

1. How many titles are Movies and how many are TV Shows, and what percentage does each type represent?
2. Which countries contribute the largest number of titles to the catalogue?
3. Which genres or categories appear most frequently?
4. How has the number of titles released changed over the years?
5. What are the most common maturity ratings, and how do rating patterns differ between Movies and TV Shows?

## Dataset
[Netflix Movies and TV Shows](https://www.kaggle.com/datasets/shivamb/netflix-shows) by Shivam Bansal: 8,807 titles, 12 columns, titles added up to 25 September 2021.

## Tools
Excel-format workbooks (formulas, PivotTables, charts), Python with pandas and openpyxl, LibreOffice Calc. The workbooks and Week 2 to 4 reports were generated with scripts and checked in LibreOffice. Screenshots are from LibreOffice Calc.

## Data cleaning
No duplicate rows or IDs were found. Blanks are marked "Not Available", dates use one format, and three durations were moved out of the rating column. See the [cleaning log](documentation/data_cleaning_log.md).

## Weekly work
| Week | Task | Files |
|---|---|---|
| 1 | Find and clean the data | [Report](Week-1-Find-and-Clean/Week_1_Report.pdf), [workbook](Week-1-Find-and-Clean/Week_1_Cleaned_Data.xlsx) |
| 2 | Analyse with formulas | [Report](Week-2-Analyse-with-Formulas/Week_2_Report.pdf), [workbook](Week-2-Analyse-with-Formulas/Netflix_Formula_Analysis.xlsx) |
| 3 | Visualise the data | [Report](Week-3-Visualise-the-Data/Week_3_Report.pdf), [dashboard](Week-3-Visualise-the-Data/Netflix_Dashboard.xlsx) |
| 4 | Insights report | [Report](Week-4-Insights-Report/Week_4_Report.pdf) |

The Week 1 report is the submitted version. The Week 1 workbook is a reference copy rebuilt from the raw data using the report's cleaning rules.

## Key findings
- Movies: 6,131 (69.6%). TV Shows: 2,676 (30.4%).
- The United States is listed on 3,690 titles, India on 1,046 and the United Kingdom on 806.
- International Movies (2,752), Dramas (2,427) and Comedies (1,674) are the top genre labels.
- 64.2% of titles were released in 2016 or later.
- TV-MA (3,207) and TV-14 (2,160) are the most common ratings.
- TV-MA covers 42.8% of TV Shows and 33.6% of Movies.

## Dashboard
![Dashboard](Week-3-Visualise-the-Data/screenshots/dashboard.png)

## Charts
### Movies vs TV Shows
![Movies vs TV Shows](Week-3-Visualise-the-Data/charts/content_type.png)

Movies outnumber TV Shows by about 2.3 to 1.

### Top 10 countries
![Top 10 countries](Week-3-Visualise-the-Data/charts/top_countries.png)

The United States appears on 3.5 times as many titles as India.

### Top 10 genre labels
![Top 10 genre labels](Week-3-Visualise-the-Data/charts/top_genres.png)

International Movies and Dramas lead.

### Titles by release year
![Titles by release year](Week-3-Visualise-the-Data/charts/release_year_trend.png)

The count peaks at 1,147 for 2018. 2021 is partial.

### Maturity ratings
![Maturity ratings](Week-3-Visualise-the-Data/charts/content_ratings.png)

TV-MA and TV-14 make up 60.9% of titles.

## Repository structure
```text
data/raw/                      original CSV
data/cleaned/                  cleaned CSV
Week-1-Find-and-Clean/         Week 1 report, workbook, screenshots
Week-2-Analyse-with-Formulas/  formulas, PivotTables, report
Week-3-Visualise-the-Data/     charts, dashboard, report
Week-4-Insights-Report/        insights report
documentation/                 source, cleaning log, method, references
```

## How to reproduce
1. `pip install pandas`
2. `python documentation/clean_data.py`
3. Open the Week 2 and Week 3 workbooks to inspect the formulas. PivotTable steps are in [methodology](documentation/methodology.md).

## Limitations
- No viewing, revenue or cost data, so popularity cannot be measured.
- The data is a snapshot ending in September 2021.
- Director, country, cast, date added, rating and duration have missing values.
- Multi-country and multi-genre titles are counted in more than one group.

## Acknowledgements
Dataset by Shivam Bansal on Kaggle. Chart selection guidance from Atlassian.
