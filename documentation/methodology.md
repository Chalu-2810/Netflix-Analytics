# Methodology

## Questions
1. How many titles are Movies and how many are TV Shows, and what percentage does each type represent?
2. Which countries contribute the largest number of titles to the catalogue?
3. Which genres or categories appear most frequently?
4. How has the number of titles released changed over the years?
5. What are the most common maturity ratings, and how do rating patterns differ between Movies and TV Shows?

## Counting rules
- A title that lists several countries or genre labels is counted once in each, so these shares add to more than 100%.
- Titles with no country are left out of the country ranking.
- Release year is used for the year trend, not date added. 2021 is partial.

## Formulas (Week 2)
COUNTA, COUNTIF, COUNTIFS, SUM, SUMIF, AVERAGE, AVERAGEIF, MEDIAN, MAX, MIN, IF, VLOOKUP, INDEX and MATCH.

## Recreating the PivotTables in Excel
1. Open `Netflix_Formula_Analysis.xlsx` and select any cell on the `Data` sheet.
2. Insert > PivotTable > New Worksheet. Put `type` in Rows and `show_id` in Values (Count).
3. Repeat from the `Country_Split` sheet with `country` in Rows and `show_id` in Values (Count).
4. Right-click a count > Sort > Largest to Smallest.
