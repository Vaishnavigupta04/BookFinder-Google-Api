import urllib.request
import urllib.parse
import json

# Ask user for details
book_name = input("Enter a book name (or leave empty): ")
author = input("Enter an author name (or leave empty): ")
other = input("Enter any other keywords (or leave empty): ")

# Build the search query
query_parts = []

if book_name:
    query_parts.append(book_name)
if author:
    query_parts.append("inauthor:" + author)
if other:
    query_parts.append(other)

# Join everything into one search string
query = " ".join(query_parts)

# Make the full API link
address = "https://www.googleapis.com/books/v1/volumes?q=" + urllib.parse.quote(query) + "&maxResults=40"
print(address)

# Open the URL and read data
response = urllib.request.urlopen(address)
text = response.read().decode("utf-8")
response.close()

# Convert JSON text into Python dictionary
data = json.loads(text)

# Show results
if "items" in data:
    print(f"\nFound {len(data['items'])} books for your search:\n")
    count = 0
    for item in data["items"]:
        info = item.get("volumeInfo", {})
        title = info.get("title", "No title")
        authors = ", ".join(info.get("authors", ["Unknown author"]))
        count += 1
        print(str(count) + ".", title, "-", authors)
else:
    print("No books found.")    