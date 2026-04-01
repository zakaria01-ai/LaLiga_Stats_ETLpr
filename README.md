# La Liga Moneyball: ETL Data Pipeline

## Project Overview
This project is an automated **ETL (Extract, Transform, Load) Pipeline** built to collect, clean, and process football squad statistics from La Liga. It demonstrates the ability to navigate HTML Document Object Models (DOM), extract raw data using professional scraping libraries, and structure it into an analytical format for Business Intelligence (BI) or Data Science purposes.

## Tech Stack & Tools
* **Python 3.x**
* **Jupyter Notebook (`.ipynb`)**: For a structured, step-by-step execution environment.
* **BeautifulSoup4**: For advanced HTML parsing and web data extraction.
* **Pandas**: For data structuring, cleaning, and transformation.
* **CSV**: As the final portable data output format.

## Architecture: The ETL Process

### 1. Extract (E)
To bypass aggressive anti-bot protections (like Cloudflare's 403 Forbidden errors), this version of the pipeline uses a **Mocking technique**. The raw HTML from FBref is saved locally, allowing the extraction engine to parse the data offline seamlessly using Python's native `open()` context manager.

### 2. Transform (T)
* Targets specific HTML tables using precise DOM ID selectors (`stats_squads_standard_for`).
* Iterates through table rows (`<tbody>`, `<tr>`) while strictly ignoring headers (`<thead>`) to prevent data contamination.
* Extracts critical business metrics by indexing specific table data cells (`<td>`).
* Cleans strings automatically using `.text.strip()` to remove invisible whitespace, HTML tags, and formatting artifacts.

### 3. Load (L)
* Assembles the extracted Python lists into a highly structured **Pandas DataFrame**.
* Exports the clean, analytical dataset to a `.csv` file (`LaLiga_Moneyball_Stats.csv`), ready to be ingested by SQL databases, Tableau, or PowerBI.

##  Extracted Features
The pipeline extracts the following key performance indicators (KPIs) for all 20 La Liga teams:
* `Club` (Team Name )
* `Age Avg` (Average squad age)
* `Possession (%)` 
* `Games` (Matches played)
* `Goals` 
* `Assists`
* `Yellow Cards`
* `Red Cards`

##  How to Run the Project
1. Clone this repository.
2. Ensure you have the required libraries installed (`pip install bs4 pandas`).
3. Open the Jupyter Notebook file.
4. Run the cells sequentially from top to bottom. The final cell will generate the cleaned `.csv` file in your working directory.

---
*Developed by Zakaria - Data Engineering Portfolio*