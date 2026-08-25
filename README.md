# Book Data Web Scraping Using Python

## Objective
This project demonstrates how to use Python for web scraping, data cleaning, and basic data analysis. It collects book information from the public website Books to Scrape, stores it in a CSV file, and creates simple charts for analysis.

## Website Used
- https://books.toscrape.com/

This website is designed for learning web scraping and is safe for beginner practice. It does not require login or personal information.

## Technologies Used
- Python
- Requests
- BeautifulSoup4
- Pandas
- Matplotlib
- Seaborn

## Data Collected
The scraper saves the following fields for each book:
- title
- price_gbp
- rating
- availability
- url

## Project Structure
Web_Scraping_Project/
├── data/
│   └── books_dataset.csv
├── charts/
│   ├── rating_distribution.png
│   ├── price_distribution.png
│   ├── price_vs_rating.png
│   ├── top_10_expensive.png
│   └── average_price_by_rating.png
├── scraping.py
├── eda.py
├── visualization.py
├── main.py
├── requirements.txt
├── README.md
├── REPORT.md

## Installation Instructions
1. Open a terminal in the project folder.
2. Create a virtual environment (optional but recommended):
   python -m venv venv
3. Activate the environment:
   - Windows: venv\Scripts\activate
4. Install required packages:
   python -m pip install -r requirements.txt

## How to Run the Project
From the project folder run:
python main.py

This will:
1. Run the scraper to collect data from 3 pages.
2. Load the dataset and show basic analysis.
3. Generate charts and save them in the charts folder.

## Expected Output
After the project runs successfully, you should see:
- A CSV file at data/books_dataset.csv
- Five PNG chart files in the charts folder
- Printed analysis results in the terminal

## Beginner Explanation of Web Scraping
Web scraping means automatically collecting information from websites using code. The script sends a request to a website, reads the HTML page, finds useful elements, and extracts the needed information.

In this project:
- Requests gets the page HTML from the website.
- BeautifulSoup reads and organizes the HTML.
- Pandas stores the extracted data in a table.
- CSV saves the data in a simple file format.

## Task 1 Requirement Mapping
This project meets the assignment requirements by:
- Using Python libraries like Requests and BeautifulSoup4
- Scraping a public website designed for learning
- Following pagination through multiple pages
- Collecting useful book data
- Saving the data to CSV
- Handling errors and missing elements
- Keeping the code beginner-friendly
- Limiting the project to 3 pages for simplicity

## Notes
The project is intentionally simple so beginners can understand each step clearly and explain it in a viva interview.
