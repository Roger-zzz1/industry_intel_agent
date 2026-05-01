
def clean_data(raw_data):
    cleaned = []
    for item in raw_data:
        if len(item["content"]) > 10:
            cleaned.append(item)
    return cleaned
