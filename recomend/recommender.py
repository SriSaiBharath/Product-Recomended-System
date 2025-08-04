import pandas as pd

# Load product data
df = pd.read_csv("product_data.csv")

# Preprocess: lowercase, remove punctuation (commas)
df['processed_desc'] = df['description'].str.replace(",", "").str.lower()
df['keyword_set'] = df['processed_desc'].apply(lambda x: set(x.split()))

# Recommendation function
def recommend(product_title, df, top_n=3):
    if product_title not in df['product_name'].values:
        return f"'{product_title}' not found in product list."

    idx = df[df['product_name'] == product_title].index[0]
    target_keywords = df.loc[idx, 'keyword_set']

    similarities = []
    for i, row in df.iterrows():
        if i == idx:
            continue
        common_words = target_keywords.intersection(row['keyword_set'])
        score = len(common_words)
        similarities.append((row['product_name'], score))

    # Sort by score in descending order
    similarities.sort(key=lambda x: x[1], reverse=True)

    # Get top N similar products
    top_products = [name for name, score in similarities[:top_n]]

    return top_products

# Example usage
if __name__ == "__main__":
    product = "Realme Narzo 60X 5G"
    results = recommend(product, df)
    print(f"Top recommendations for '{product}':")
    for i, rec in enumerate(results, 1):
        print(f"{i}. {rec}")
