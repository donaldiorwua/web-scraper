
def remove_duplicates(existing_articles, new_articles):
    existing_links = set()
    unique_articles = []

    for article in existing_articles:
        existing_links.add(article["link"])

    for article in new_articles:
        if article["link"] in existing_links:
            continue
        unique_articles.append(article)
        existing_links.add(article["link"])
            
    combined_articles = existing_articles + unique_articles
    return combined_articles

