import scrape_pages
import save_scraper
import duplicate_checker
import search_articles

def main():
    try:
        existing_articles = save_scraper.load_json("articles.json")
    except Exception as e:
        print(f"Error loading articles: {e}")
        existing_articles = []

    new_articles, failed_pages = scrape_pages.pages_scraper("https://news.ycombinator.com/", 4)
    if failed_pages:
        print("scraping completed with some failures")
        print(f"Failed Pages:")
        for failure in failed_pages:
            print(f"Page : {failure['page']}")
            print(f"Error: {failure['error']}")
    else:
        print(f"Scraping completed successfully!")
    updated_articles = duplicate_checker.remove_duplicates(existing_articles, new_articles)
    save_scraper.save_json(updated_articles, "articles.json")
    while True:
        choice = input(
            "What will you want to do next?\n1. Search Articles\n"
            "2. Exit (Enter 1 or 2 to select): ")
        if choice == "1":
            search_term = input("Enter article to search!: ")
            filtered_articles = search_articles.search_articles(updated_articles, search_term)
            if filtered_articles:
                print(filtered_articles)
            else:
                print("Article not found")    
        elif choice == "2":
            print("Exiting....")
            return
        else:
            print("invalid input, enter 1 or 2 to select your choice")

if __name__ == "__main__":
    main()