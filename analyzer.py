
def analyze(data):
    insights = []
    for item in data:
        if "AI" in item["title"]:
            insights.append("Competitor investing in AI रणनीति")
        if "Revenue" in item["content"]:
            insights.append("Competitor financial growth strong")
    return list(set(insights))
