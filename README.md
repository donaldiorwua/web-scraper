# Web Scraper

A Python-based web scraping application that extracts article information from web pages, organizes the collected data, detects duplicate articles, and stores the results in a structured JSON file for future access and searching.

The project currently uses [Hacker News](https://news.ycombinator.com/) as its target website and is designed with a modular architecture that separates scraping, data storage, duplicate detection, and article searching into independent components.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Architecture](#project-architecture)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Module Documentation](#module-documentation)
  - [1. scrape_page](#1-scrape_page)
  - [2. scrape_pages](#2-scrape_pages)
  - [3. save_scraper](#3-save_scraper)
  - [4. duplicate_checker](#4-duplicate_checker)
  - [5. search_articles](#5-search_articles)
  - [6. main.py](#6-mainpy)
- [Data Storage](#data-storage)
- [Error Handling](#error-handling)
- [Installation and Setup](#installation-and-setup)
- [Running the Application](#running-the-application)
- [Example Output](#example-output)
- [Extending the Project](#extending-the-project)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

Web Scraper is a Python application developed to automate the collection of article information from websites.

Instead of manually visiting individual pages and copying article information, the application retrieves web pages, extracts relevant article details, and saves the collected information locally.

The application follows a modular approach, allowing different responsibilities to be handled independently.

Its primary workflow consists of:

1. Retrieving web pages from a target website.
2. Parsing the HTML content.
3. Extracting article titles and links.
4. Processing multiple pages through pagination.
5. Detecting and eliminating duplicate articles.
6. Saving collected articles in JSON format.
7. Searching previously collected articles.

The application is currently configured to scrape Hacker News, but its architecture can be extended to support additional websites.

## Features

### 1. Automated Web Scraping

Automatically retrieves web pages and extracts article information without requiring manual copying.

### 2. HTML Parsing

Identifies article elements within the HTML structure and extracts relevant information, including:

- Article title.
- Article URL.

### 3. Multi-page Scraping

Supports scraping multiple pages from a website through pagination.

The number of pages to scrape can be specified when calling the pagination scraper.

### 4. Duplicate Detection

Checks newly collected articles against previously stored articles to prevent duplicate entries.

This ensures that repeated scraping operations do not unnecessarily populate the database with identical articles.

### 5. JSON Data Persistence

Stores collected articles in a local JSON file.

The JSON format makes the data readable, portable, and accessible to other Python applications.

### 6. Article Searching

Provides functionality for searching previously collected articles using their titles.

The search functionality is designed to support case-insensitive matching.

### 7. Error Handling

Handles individual page failures without necessarily terminating the entire scraping operation.

Failed pages are recorded alongside their associated error information.

### 8. Modular Architecture

Separates the application into independent Python modules, making the code easier to understand, maintain, test, and extend.

---

## Project Architecture

The application follows a modular architecture in which each component has a specific responsibility.

The main components are:

| Module | Responsibility |
|---|---|
| `scrape_page.py` | Retrieves and parses an individual web page. |
| `scrape_pages.py` | Handles pagination and coordinates multiple scraping operations. |
| `save_scraper.py` | Loads and saves article data in JSON format. |
| `duplicate_checker.py` | Identifies and filters duplicate articles. |
| `search_articles.py` | Searches collected articles. |
| `main.py` | Coordinates the application's overall execution. |

### Architecture Overview

The general application workflow is:

```text
                 main.py
                    |
                    v
              scrape_pages.py
                    |
                    v
              scrape_page.py
                    |
                    v
             Extracted Articles
                    |
                    v
          duplicate_checker.py
                    |
                    v
             Unique Articles
                    |
                    v
              save_scraper.py
                    |
                    v
               articles.json
                    |
                    v
             search_articles.py
                    |
                    v
             Search Results
```

The main application coordinates the workflow, while individual modules handle their respective operations.

---

## Project Structure

The expected project organization is:

```text
web_scraper/
│
├── main.py
│
├── scrape_page.py
├── scrape_pages.py
├── save_scraper.py
├── duplicate_checker.py
├── search_articles.py
│
├── articles.json
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

**File descriptions:**

- `main.py`: Application entry point.
- `scrape_page.py`: Contains the logic for scraping an individual page.
- `scrape_pages.py`: Handles scraping multiple pages.
- `save_scraper.py`: Handles JSON file operations.
- `duplicate_checker.py`: Handles duplicate article detection.
- `search_articles.py`: Provides article searching functionality.
- `articles.json`: Stores collected article information.
- `requirements.txt`: Lists the project's external Python dependencies.
- `.gitignore`: Specifies files and directories Git should ignore.
- `README.md`: Project documentation.

The JSON file is generated when the application saves its collected articles.

---

## How It Works

The application operates through a sequence of coordinated operations.

### Step 1: Loading Existing Articles

Before scraping begins, the application attempts to load previously collected articles from `articles.json`.

This allows the scraper to retain existing data rather than starting from an empty collection every time it runs.

If the file does not exist or cannot be loaded, the application handles the exception and initializes an empty collection.

### Step 2: Scraping Web Pages

The application calls the pagination scraper with two arguments:

- The base URL of the target website.
- The number of pages to scrape.

For example:

```python
new_articles, failed_pages = scrape_pages.pages_scraper(
    "https://news.ycombinator.com/",
    4
)
```

This instructs the application to scrape four pages from Hacker News.

### Step 3: Extracting Article Information

Each page is retrieved and parsed to identify article information.

The current Hacker News implementation targets the following HTML structure:

```html
<span class="titleline">
    <a href="https://example.com/article">
        Example Article
    </a>
</span>
```

The scraper extracts:

- The article title from the anchor text.
- The article URL from the anchor's `href` attribute.

Relative URLs are normalized using `urljoin` so that extracted links can be stored as complete URLs.

### Step 4: Detecting Duplicate Articles

Newly scraped articles are compared against previously stored articles.

The duplicate checker identifies articles that have already been collected and ensures that only unique articles are retained.

### Step 5: Saving Articles

After duplicate detection, the resulting article collection is saved to `articles.json`.

The application uses JSON for persistent local storage.

### Step 6: Searching Articles

The article search functionality allows users to retrieve previously collected articles by searching their titles.

Case-insensitive matching allows searches to work regardless of capitalization.

---

## Module Documentation

### 1. scrape_page

**Responsibility:** Scraping an individual web page.

This module handles the retrieval and parsing of a single webpage.

Its responsibilities include:

- Sending a request to the target webpage.
- Retrieving the HTML response.
- Parsing the HTML document.
- Locating article elements.
- Extracting article titles and links.
- Normalizing relative URLs.
- Handling errors encountered during scraping.

The module provides the foundation for the multi-page scraping functionality.

### 2. scrape_pages

**Responsibility:** Scraping multiple pages.

This module coordinates the scraping of multiple pages using the individual page scraper.

It accepts a base URL and a page count.

Example:

```python
new_articles, failed_pages = scrape_pages.pages_scraper(
    "https://news.ycombinator.com/",
    4
)
```

The function returns two collections:

**`new_articles`**

Contains the articles successfully extracted from the requested pages.

**`failed_pages`**

Contains information about pages that could not be scraped.

Failed page records include the page identifier and associated error information.

This approach allows the scraper to continue processing other pages even when an individual page fails.

### 3. save_scraper

**Responsibility:** Persistent JSON storage.

This module manages saving and loading article information.

It provides functionality for:

- Loading existing articles from JSON.
- Saving updated article collections.
- Maintaining structured JSON data.
- Supporting the application's first execution when no existing data file is available.

Example:

```python
existing_articles = save_scraper.load_json("articles.json")
```

The application can subsequently save its updated collection:

```python
save_scraper.save_json("articles.json", articles)
```

The JSON file provides persistent storage between application executions.

### 4. duplicate_checker

**Responsibility:** Preventing duplicate article records.

This module compares newly scraped articles against existing records.

Its purpose is to ensure that an article already present in the collection is not unnecessarily added again.

The duplicate-checking process helps maintain a cleaner and more organized article collection.

It also makes repeated scraping operations more useful because the application can focus on collecting newly discovered articles.

### 5. search_articles

**Responsibility:** Searching stored articles.

This module provides the functionality for locating previously collected articles.

The intended search behavior includes:

- Searching by article title.
- Case-insensitive matching.
- Returning matching article records.

For example, a search for:

```text
python
```

should match titles containing `Python`, `PYTHON`, or `python`.

The search module operates on collected article data rather than needing to scrape the website again.

### 6. main.py

**Responsibility:** Application orchestration.

The main module coordinates the different components and controls the overall execution sequence.

Its responsibilities include:

1. Loading existing articles.
2. Handling errors encountered while loading stored data.
3. Initiating the scraping process.
4. Collecting successfully scraped articles.
5. Receiving failed-page information.
6. Coordinating duplicate detection.
7. Saving the updated article collection.
8. Reporting the outcome of the scraping operation.

The main module brings the independent components together into one executable application.

---

## Data Storage

The application uses a local JSON file named:

```text
articles.json
```

This file stores the article records collected during scraping.

### Article Data

Each article contains the information extracted from the webpage.

A representative article record looks like:

```json
{
    "title": "Example Article",
    "link": "https://example.com/article"
}
```

The file contains a collection of article records.

Example:

```json
[
    {
        "title": "Example Article One",
        "link": "https://example.com/article-one"
    },
    {
        "title": "Example Article Two",
        "link": "https://example.com/article-two"
    }
]
```

The examples above illustrate the intended data structure; the actual keys should remain consistent with the implementation.

### Why JSON?

JSON was selected because it:

- Is easy to read and understand.
- Supports structured data.
- Integrates naturally with Python.
- Can be edited manually when necessary.
- Can be consumed by other programming languages.
- Does not require setting up a database server.

---

## Error Handling

Error handling is important because web scraping depends on external websites and network availability.

The application accounts for potential failures during data loading and page scraping.

### Existing Data Loading

When loading existing articles, the main application handles exceptions.

If the JSON file cannot be loaded, the application initializes an empty article collection.

### Individual Page Failures

When a page cannot be scraped successfully, its failure information is recorded.

The scraper can continue processing other pages rather than allowing one failed request to interrupt the entire operation.

### Failed Page Reporting

The pagination scraper returns failed-page information alongside successfully extracted articles.

This makes it possible to identify pages that require attention.

---

## Installation and Setup

### Prerequisites

Before running the application, ensure that you have:

- Python 3 installed.
- A working internet connection.
- Git (optional, for cloning the repository).

### 1. Clone the Repository

```bash
git clone https://github.com/donaldiorwua/web-scraper
```

Navigate into the project directory:

```bash
cd web_scraper
```
## Running the Application

After completing the installation steps, run:

```bash
python main.py
```

The application will:

1. Load previously collected articles.
2. Scrape the configured number of Hacker News pages.
3. Process the extracted article information.
4. Identify duplicate records.
5. Save the updated collection.
6. Report scraping results and any failed pages.

The current scraping target is:

```text
https://news.ycombinator.com/
```

The current example configuration requests four pages.

To change the number of pages scraped, modify the page-count argument passed to `pages_scraper()` in the main application.

---

## Example Output

The following illustrates the kind of information the application processes.

**Successfully extracted articles:**

```text
Article 1:
Title: Example Article One
Link: https://example.com/article-one

Article 2:
Title: Example Article Two
Link: https://example.com/article-two
```

**Failed page information:**

```text
Page: 3
Error: Connection timeout
```

**Stored data:**

```text
articles.json
```

These are illustrative examples, not guaranteed console output from the current implementation.

---

## Extending the Project

The modular architecture makes it possible to expand the application without having to rewrite the entire codebase.

### Supporting Additional Websites

The current scraper targets Hacker News and uses its HTML structure to locate article information.

To support another website, the scraping logic will need to account for that website's HTML structure.

Different websites may use different HTML elements, classes, and attributes to represent articles.

Keeping website-specific extraction logic separate from the general pagination, storage, and duplicate-checking functionality will make future expansion easier.

### Expanding Article Information

The current article extraction focuses on titles and links.

Additional information could be incorporated into the article records, such as:

- Publication dates.
- Author names.
- Article descriptions.
- Categories.
- Source website.
- Article summaries.

### Improving Storage

JSON is suitable for the current application's local storage requirements.

However, as the article collection grows, a database such as SQLite or PostgreSQL could provide more advanced querying, indexing, and data management capabilities.

### Improving Search

The existing title-search approach can be expanded to support:

- Searching article descriptions.
- Filtering by source.
- Searching by publication date.
- Keyword-based filtering.
- Sorting search results.

---

## Future Improvements

Potential improvements for future versions include:

- [ ] Support for multiple websites.
- [ ] Configurable target URLs.
- [ ] Configurable page limits.
- [ ] More advanced duplicate detection.
- [ ] Improved network retry mechanisms.
- [ ] Request timeouts and configurable delays.
- [ ] Logging instead of relying exclusively on console output.
- [ ] Automated unit and integration tests.
- [ ] More advanced article searching and filtering.
- [ ] SQLite database integration.
- [ ] Scheduled scraping.
- [ ] A command-line interface.
- [ ] A web-based dashboard for displaying collected articles.
- [ ] Article categorization and filtering.

These are proposed enhancements and should not be interpreted as features already implemented.

---

## Contributing

Contributions, suggestions, and improvements are welcome.

To contribute:

1. Fork the repository.
2. Create a new branch for your changes.
3. Implement your changes.
4. Test your implementation.
5. Commit your changes with descriptive commit messages.
6. Submit a pull request.

When contributing, maintain the existing modular architecture and avoid introducing unnecessary dependencies.

---

## License

A license has not yet been specified for this project.

---

## Author

**Project:** Web Scraper

**Language:** Python

**Primary Target:** Hacker News

**Storage:** JSON

**Architecture:** Modular Python application

---

## Acknowledgements

- [Hacker News](https://news.ycombinator.com/) for providing the website used as the current scraping target.
- The Python community for the tools and resources that make web scraping and data processing possible.

---

*Web Scraper — Collecting, organizing, and searching articles through Python automation.*
