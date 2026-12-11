# Hotels.com Scraper API

Scrape Hotels.com with a JSON API. This repo has working Python examples for DataGuru's Hotels.com scraper APIs: Hotels.com Deals, Hotels.com Search and Hotels.com Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.02 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Hotels.com APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Hotels.com Deals](#hotels-com-deals) | Scrape discounted hotel deals, member prices, ratings, and nightly rates from Hotels.com deal pages. | $0.02 | [https://dataguru.cc/apis/hotels-com-deals/](https://dataguru.cc/apis/hotels-com-deals/) |
| [Hotels.com Search](#hotels-com-search) | Search hotels and stays on Hotels.com with nightly prices, total stay rates, ratings, and popular filters. | $0.02 | [https://dataguru.cc/apis/hotels-com-search/](https://dataguru.cc/apis/hotels-com-search/) |
| [Hotels.com Property Details](#hotels-com-property-details) | Extract full hotel details, street address, coordinates, descriptions, languages, categorized amenities, highlights, nearby places, policies, room offers, and gallery photos from Hotels.com. | $0.02 | [https://dataguru.cc/apis/hotels-com-details/](https://dataguru.cc/apis/hotels-com-details/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/hotels-com-scraper-api.git
cd hotels-com-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py hotels-com-deals
```

## Examples

Every example covers all 3 Hotels.com APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O hotels-com.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Hotels.com Deals

Scrape discounted hotel deals, member prices, ratings, and nightly rates from Hotels.com deal pages.

- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/deals`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/hotels-com-deals/
- Documentation: https://dataguru.cc/documentation/hotels-com-deals/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `deal_type` | string | no | Deal category (last-minute, free-cancellation, deals) or full Hotels.com deals URL Default: `last-minute`. |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |

**Response fields:** `deal_type`, `url`, `heading`, `total_deals`, `deals`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/hotels-com/deals" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "deal_type": "string",
  "url": "https://example.com/...",
  "heading": "string",
  "total_deals": 0,
  "deals": [
    {
      "hotel_id": "1234567890",
      "name": "string",
      "city": "string",
      "vip_access": false,
      "member_price_available": false,
      "rating": 0.0,
      "rating_label": "string",
      "reviews_count": 0,
      "nightly_price": "string",
      "total_price": "string",
      "original_price": "string",
      "image_url": "https://example.com/...",
      "url": "https://example.com/..."
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Hotels.com Deals",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Hotels.com Search

Search hotels and stays on Hotels.com with nightly prices, total stay rates, ratings, and popular filters.

- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/search`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/hotels-com-search/
- Documentation: https://dataguru.cc/documentation/hotels-com-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD) |
| `check_out` | string | no | Check-out date (YYYY-MM-DD) |
| `destination` | string | yes | City, destination, or Hotels.com search URL, e.g. Dubai |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |

**Response fields:** `destination`, `url`, `heading`, `check_in`, `check_out`, `adults`, `total_results`, `hotels`, `popular_filters`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/hotels-com/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "Dubai"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "destination": "string",
  "url": "https://example.com/...",
  "heading": "string",
  "check_in": "string",
  "check_out": "string",
  "adults": 0,
  "total_results": 0,
  "hotels": [
    {
      "hotel_id": "1234567890",
      "name": "string",
      "url": "https://example.com/...",
      "neighborhood": "string",
      "highlights": [
        "string"
      ],
      "rating": 0.0,
      "rating_label": "string",
      "reviews_count": 0,
      "pricing": {
        "nightly_rate": "string",
        "total_price": "string",
        "previous_price": "string",
        "discount": "string"
      },
      "is_sponsored": false,
      "thumbnail_url": "https://example.com/...",
      "coordinates": {
        "latitude": 0.0,
        "longitude": 0.0
      }
    }
  ],
  "popular_filters": [
    "string"
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Hotels.com Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Hotels.com Property Details

Extract full hotel details, street address, coordinates, descriptions, languages, categorized amenities, highlights, nearby places, policies, room offers, and gallery photos from Hotels.com.

- Endpoint: `POST https://api.dataguru.cc/api/v1/hotels-com/details`
- Price: $0.02 per successful request ($20.00 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/hotels-com-details/
- Documentation: https://dataguru.cc/documentation/hotels-com-details/

The examples find the `target` with [Hotels.com Search](#hotels-com-search) first, then pass it to this API. Both calls are billed.

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `adults` | integer | no | Number of adults Default: `2`. |
| `check_in` | string | no | Check-in date (YYYY-MM-DD); defaults to 14 days ahead if omitted |
| `check_out` | string | no | Check-out date (YYYY-MM-DD); defaults to 16 days ahead if omitted |
| `geolocation` | string | no | Optional two-letter country code to fetch the page from, e.g. US, GB |
| `target` | string | yes | Full Hotels.com hotel URL, ho-prefixed slug, or numeric hotel ID |

**Response fields:** `hotel_id`, `name`, `url`, `check_in`, `check_out`, `star_rating`, `vip_access`, `address`, `coordinates`, `rating`, `rating_label`, `reviews_count`, `tagline`, `description`, `area_description`, `languages`, `top_amenities`, `amenities_by_category`, `all_amenities`, `highlights`, `nearby_places`, `policies`, `rooms`, `photos`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/hotels-com/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "URL_FROM_SEARCH"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "hotel_id": "1234567890",
  "name": "string",
  "url": "https://example.com/...",
  "check_in": "string",
  "check_out": "string",
  "star_rating": 0.0,
  "vip_access": false,
  "address": "string",
  "coordinates": {
    "latitude": 0.0,
    "longitude": 0.0
  },
  "rating": 0.0,
  "rating_label": "string",
  "reviews_count": 0,
  "tagline": "string",
  "description": "string",
  "area_description": "string",
  "languages": [
    "string"
  ],
  "top_amenities": [
    "string"
  ],
  "amenities_by_category": {},
  "all_amenities": [
    "string"
  ],
  "highlights": [
    {
      "title": "string",
      "description": "string"
    }
  ],
  "nearby_places": [
    {
      "name": "string",
      "category": "string",
      "distance": "string"
    }
  ],
  "policies": {},
  "rooms": [
    {
      "name": "string",
      "rating": 0.0,
      "nightly_price": "string",
      "total_price": "string",
      "cancellation_policy": "string",
      "specs": [
        "string"
      ]
    }
  ],
  "photos": [
    "https://example.com/..."
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Hotels.com Property Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
