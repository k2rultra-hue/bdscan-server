from flask import Flask, request, jsonify
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

headers = {"User-Agent":"Mozilla/5.0"}

def search_ebay(q):
    url = f"https://www.ebay.fr/sch/i.html?_nkw={q}"
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")
    results=[]
    for item in soup.select(".s-item")[:5]:
        title=item.select_one(".s-item__title")
        price=item.select_one(".s-item__price")
        link=item.select_one("a")
        if title and price and link:
            results.append({
                "site":"eBay",
                "title":title.text,
                "price":price.text,
                "url":link["href"]
            })
    return results

@app.route("/search")
def search():
    q = request.args.get("q","")
    ebay = search_ebay(q)
    return jsonify(ebay)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
