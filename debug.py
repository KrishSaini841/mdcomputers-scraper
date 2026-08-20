import requests
import urllib.parse

query = urllib.parse.quote("external harddrive")
url = f"https://mdcomputers.in/?route=product/search&search={query}"

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

response = requests.get(url, headers=headers)
print("Status code:", response.status_code)
print("Length of response:", len(response.text))

with open("debug_output.html", "w", encoding="utf-8") as f:
    f.write(response.text)

print("Saved full page to debug_output.html — open it in a browser to see what was actually returned.")