import os

from crawlora_netshort import NetShortClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with NetShortClient(api_key=api_key) as client:
    home = client.home()
    print('home', home)
    search = client.search(query='romance')
    print('search', search)
