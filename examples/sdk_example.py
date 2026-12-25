"""Hotels.com scraper API: DataGuru Python SDK example.

Runs DataGuru's Hotels.com APIs and prints the JSON they return:
  - Hotels.com Deals: $0.0125 per successful request ($12.50 per 1,000)
  - Hotels.com Search: $0.02 per successful request ($20.00 per 1,000)
  - Hotels.com Property Details: $0.0092 per successful request ($9.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py hotels-com-deals
"""
import json
import re
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError


def first_url(data, pattern):
    """The first URL in an API response that matches pattern."""
    match = re.search(pattern, json.dumps(data))
    if not match:
        raise DataGuruError("No matching URL in the search results; try another search.")
    return match.group(0)


def hotels_com_deals(dg):
    """Hotels.com Deals: Scrape discounted hotel deals, member prices, ratings, and nightly rates from Hotels.com deal pages."""
    return dg.call("hotels-com-deals")


def hotels_com_search(dg):
    """Hotels.com Search: Search hotels and stays on Hotels.com with nightly prices, total stay rates, ratings, and popular filters."""
    return dg.call(
        "hotels-com-search",
        destination="Dubai",
    )


def hotels_com_details(dg):
    """Hotels.com Property Details. Finds a URL with Hotels.com Search first (both calls are billed)."""
    results = hotels_com_search(dg)
    url = first_url(results, r"https://www\.hotels\.com/ho\d+/[\w%./?=&~-]*")
    return dg.call("hotels-com-details", target=url)


EXAMPLES = {
    "hotels-com-deals": hotels_com_deals,
    "hotels-com-search": hotels_com_search,
    "hotels-com-details": hotels_com_details,
}
DEFAULT = ['hotels-com-deals', 'hotels-com-search', 'hotels-com-details']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
