
def search_articles(articles, search_term):
    matching_articles = []

    for article in articles:
        if search_term.lower() in article["title"].lower():
            matching_articles.append(article)
    return matching_articles



