# Book Data Web Scraping Using Python

## Title
Book Data Web Scraping Using Python

## Introduction
This internship project focuses on extracting useful information from a public website using Python. The main objective is to collect a small but meaningful dataset, clean it, and perform basic analysis. This project is designed to be simple enough for beginners while still covering real web scraping concepts.

## Problem Statement
Many websites contain useful information in structured HTML format. Manually collecting this information is time-consuming and repetitive. Web scraping helps automate this process by extracting data quickly and saving it in a usable format for analysis.

## Objectives
- Learn how to send HTTP requests to a public website
- Parse HTML content using BeautifulSoup
- Extract relevant fields such as title, price, rating, and availability
- Follow pagination to collect data from multiple pages
- Save the data in a CSV file
- Perform basic exploratory data analysis
- Create simple charts for visual understanding

## Tools and Technologies
- Python
- Requests
- BeautifulSoup4
- Pandas
- Matplotlib
- Seaborn
- CSV for dataset storage

## Methodology
The project begins by identifying a legal and public practice website that is safe for scraping. Books to Scrape was chosen because it is specifically built for beginner scraping practice. A script was created to send HTTP requests, parse page content, and locate product details using CSS selectors.

Data was collected from the first three pages. Each page was checked for the next-page link so the scraper could continue systematically. The script also handled errors, missing elements, and duplicate rows.

## Website Description
Books to Scrape is a fictional online bookstore designed for educational scraping exercises. It contains publicly available book listing pages with product titles, prices, ratings, and stock information. This makes it ideal for learning without violating privacy or security rules.

## Web Scraping Process
1. Use requests to make a GET request to the target webpage.
2. Check if the request was successful.
3. Parse the returned HTML using BeautifulSoup.
4. Use CSS selectors to locate product details.
5. Extract book title, price, rating, stock status, and URL.
6. Repeat the process for the next pages until the page limit is reached.
7. Save all results into a Pandas DataFrame.
8. Export the final data to CSV.

## Dataset Description
The final dataset contains a collection of books with information such as:
- title
- price_gbp
- rating
- availability
- url

This dataset is useful for analysis because it includes numeric values, categories, and website URLs.

## Data Fields
- title: Name of the book
- price_gbp: Book price in British Pounds
- rating: Star rating converted into a simple numeric value
- availability: Book stock information
- url: Link to the book page

## Code Workflow
The project is divided into simple scripts:
- scraping.py: fetches data and saves the CSV file
- eda.py: performs basic data analysis
- visualization.py: creates charts
- main.py: runs the full workflow

## Results
The project successfully collects a dataset from the website, stores it in a CSV file, and creates visual summaries. The output includes clean data and several charts that make the information easy to explain and understand.

## Conclusion
This project shows how web scraping can be used to gather public data, transform it into a dataset, and analyze it using Python. It also demonstrates how beginner-friendly projects can be structured in a way that is easy to explain in a viva or internship presentation.

## Future Scope
Future improvements could include:
- scraping more pages automatically
- storing the data in Excel or a database
- adding more advanced filtering and analysis
- using APIs for similar data collection tasks
- building a small dashboard for better visualization
