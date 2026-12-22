# Day 45 - Path parameters vs query parameters
from urllib.parse import urlparse, parse_qs, urlencode

# Path parameter: identifies ONE particular resource
url1 = "https://example.com/students/101"
parts = urlparse(url1)
student_id = parts.path.rsplit("/", 1)[1]
print("Path parameter  :", url1, "-> id =", student_id)

# Query parameters: filter / search / sort / paginate a collection
url2 = "https://example.com/students?department=CO"
print("Query parameter :", url2, "->", parse_qs(urlparse(url2).query))

url3 = "https://example.com/students?page=2&limit=10"
query = parse_qs(urlparse(url3).query)
page, limit = int(query["page"][0]), int(query["limit"][0])
print("Pagination      :", url3)
print(f"  -> page {page} with {limit} records: records {(page - 1) * limit + 1} to {page * limit}")

# Building a URL safely (special characters are encoded)
params = {"department": "Computer Engineering", "semester": 5}
print("\nBuilt URL:", "https://example.com/students?" + urlencode(params))

print("\nRule of thumb: path = WHICH resource | query = HOW to filter or shape the results")
