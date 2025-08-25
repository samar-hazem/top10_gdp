## GDP Data Scraper & Analyzer

This Python project scrapes GDP (Nominal) data for all countries from Wikipedia, cleans the dataset, and analyzes the top economies in the world. The final results are exported into a CSV file for easy use.

## Features

Fetches GDP data from the List of countries by GDP (Nominal) page on Wikipedia.
Extracts and cleans the table (removes commas, special symbols, and footnotes).
Converts GDP values into billions of USD for easier readability.
Identifies and displays the Top 10 world economies (IMF 2025 estimates).
Saves the cleaned dataset into a CSV file (top10_gdp.csv).

## Requirements

Python 3.x
Libraries:
requests (for fetching web data)
beautifulsoup4 (for parsing HTML tables)
pandas (for cleaning and analyzing data)
