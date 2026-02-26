import requests

url = "https://www.drugs.com/alpha/p.html"

response = requests.get(url)

print("Status code:", response.status_code)