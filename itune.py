import requests
import sys
#what is sys actually for?

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=") + sys.argv[1]

o = response.json()
for result in o["results"]:
    print(result["trackName"])
