# Hotels.com Scraper API

Scrape Hotels.com with a JSON API. This repo has working Python examples for DataGuru's Hotels.com scraper APIs: Hotels.com Deals, Hotels.com Search and Hotels.com Property Details.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0092 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Hotels.com APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Hotels.com Deals](#hotels-com-deals) | Scrape discounted hotel deals, member prices, ratings, and nightly rates from Hotels.com deal pages. | $0.0125 | [https://dataguru.cc/apis/hotels-com-deals/](https://dataguru.cc/apis/hotels-com-deals/) |
| [Hotels.com Search](#hotels-com-search) | Search hotels and stays on Hotels.com with nightly prices, total stay rates, ratings, and popular filters. | $0.02 | [https://dataguru.cc/apis/hotels-com-search/](https://dataguru.cc/apis/hotels-com-search/) |
| [Hotels.com Property Details](#hotels-com-property-details) | Extract full hotel details, street address, coordinates, descriptions, languages, categorized amenities, highlights, nearby places, policies, room offers, and gallery photos from Hotels.com. | $0.0092 | [https://dataguru.cc/apis/hotels-com-details/](https://dataguru.cc/apis/hotels-com-details/) |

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
- Price: $0.0125 per successful request ($12.50 per 1,000)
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
  "deal_type": "last-minute",
  "url": "https://www.hotels.com/deals/last-minute-hotel-deals?locale=en_US&siteid=300000001",
  "heading": "Last Minute Hotel Deals",
  "total_deals": 10,
  "deals": [
    {
      "hotel_id": "849409",
      "name": "Lucille's Hotel, Restaurant, & Bar",
      "city": "Weatherford",
      "vip_access": false,
      "member_price_available": true,
      "rating": 9.2,
      "rating_label": "Wonderful",
      "reviews_count": 9210733,
      "nightly_price": "$110 nightly",
      "total_price": null,
      "original_price": "Price was $343, see more information about Standard Rate.",
      "image_url": "https://images.trvl-media.com/lodging/1000000/850000/849500/849409/53183b94.jpg?impolicy=fcrop&w=600&h=400&p=1&q=high",
      "url": "https://www.hotels.com/Hotel-Search?startDate=2026-12-25&endDate=2026-12-27&selected=849409&adults=2&guestRating=40&star=20&star=30&star=40&star=50"
    },
    {
      "hotel_id": "1799297",
      "name": "La Quinta Inn & Suites by Wyndham Dodge City",
      "city": "Dodge City",
      "vip_access": false,
      "member_price_available": false,
      "rating": 8.0,
      "rating_label": "Very Good",
      "reviews_count": 80101001,
      "nightly_price": "$104 nightly",
      "total_price": null,
      "original_price": "Price was $310, see more information about Standard Rate.",
      "image_url": "https://images.trvl-media.com/lodging/2000000/1800000/1799300/1799297/286c8dab.jpg?impolicy=fcrop&w=600&h=400&p=1&q=high",
      "url": "https://www.hotels.com/Hotel-Search?startDate=2026-12-25&endDate=2026-12-27&selected=1799297&adults=2&guestRating=40&star=20&star=30&star=40&star=50"
    },
    {
      "hotel_id": "30092973",
      "name": "Frontier Hotel Pawhuska",
      "city": "Pawhuska",
      "vip_access": true,
      "member_price_available": true,
      "rating": 9.6,
      "rating_label": "Exceptional",
      "reviews_count": 96101020,
      "nightly_price": "$163 nightly",
      "total_price": null,
      "original_price": "Price was $480, see more information about Standard Rate.",
      "image_url": "https://images.trvl-media.com/lodging/31000000/30100000/30093000/30092973/56a1777e.jpg?impolicy=fcrop&w=600&h=400&p=1&q=high",
      "url": "https://www.hotels.com/Hotel-Search?startDate=2026-12-25&endDate=2026-12-27&selected=30092973&adults=2&guestRating=40&star=20&star=30&star=40&star=50"
    }
  ],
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
  "destination": "Dubai",
  "url": "https://www.hotels.com/Hotel-Search?destination=Dubai&adults=2&locale=en_US&siteid=300000001&startDate=2027-01-15&endDate=2027-01-18",
  "heading": "Dubai Hotel Search Results",
  "check_in": "2027-01-15",
  "check_out": "2027-01-18",
  "adults": 2,
  "total_results": 9,
  "hotels": [
    {
      "hotel_id": "3470648736",
      "name": "Mandarin Oriental Downtown, Dubai",
      "url": "https://www.hotels.com/ho3470648736/",
      "neighborhood": "Dubai",
      "highlights": [
        "2 indoor pools",
        "Spa",
        "Bar and lounge"
      ],
      "rating": 10.0,
      "rating_label": "Loved by guests",
      "reviews_count": 71,
      "pricing": {
        "nightly_rate": "$738 nightly",
        "total_price": "$2,483 total",
        "previous_price": null,
        "discount": "VIP Access"
      },
      "is_sponsored": true,
      "thumbnail_url": "https://images.trvl-media.com/lodging/109000000/108430000/108426600/108426523/acd0ac7f.jpg?impolicy=resizecrop&ra=fit&rw=455&rh=455",
      "coordinates": {
        "latitude": null,
        "longitude": null
      }
    },
    {
      "hotel_id": "328432",
      "name": "Media One Hotel Dubai, WorldHotels Crafted",
      "url": "https://www.hotels.com/ho328432/media-one-hotel-dubai-dubai-united-arab-emirates/",
      "neighborhood": "Dubai",
      "highlights": [
        "Bar and lounge",
        "British restaurant",
        "Outdoor pool"
      ],
      "rating": 8.6,
      "rating_label": "Excellent",
      "reviews_count": 1003,
      "pricing": {
        "nightly_rate": "$149 nightly",
        "total_price": "$509 total",
        "previous_price": null,
        "discount": "VIP Access"
      },
      "is_sponsored": true,
      "thumbnail_url": "https://images.trvl-media.com/lodging/4000000/3030000/3026600/3026573/w5755h3835x5y5-f84d7071.jpg?impolicy=resizecrop&ra=fit&rw=455&rh=455",
      "coordinates": {
        "latitude": null,
        "longitude": null
      }
    },
    {
      "hotel_id": "697523648",
      "name": "Canopy by Hilton Dubai Al Seef",
      "url": "https://www.hotels.com/ho697523648/canopy-by-hilton-dubai-al-seef-dubai-united-arab-emirates/",
      "neighborhood": "Bur Dubai",
      "highlights": [
        "Spa",
        "Bar and lounge",
        "Swimming pool"
      ],
      "rating": 9.0,
      "rating_label": "Wonderful",
      "reviews_count": 320,
      "pricing": {
        "nightly_rate": "$107 nightly",
        "total_price": "$369 total",
        "previous_price": null,
        "discount": null
      },
      "is_sponsored": true,
      "thumbnail_url": "https://images.trvl-media.com/lodging/22000000/21770000/21766400/21766364/0d955347.jpg?impolicy=resizecrop&ra=fit&rw=455&rh=455",
      "coordinates": {
        "latitude": null,
        "longitude": null
      }
    }
  ],
  "popular_filters": [
    "Min",
    "Max",
    "$30, Minimum, Nightly price",
    "$400 and above, Maximum, Nightly price",
    "Any"
  ],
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
- Price: $0.0092 per successful request ($9.20 per 1,000)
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
  "hotel_id": "3236020",
  "name": "Holiday Inn Express Dubai Airport by IHG",
  "url": "https://www.hotels.com/ho338989/holiday-inn-express-dubai-airport-an-ihg-hotel-dubai-united-arab-emirates/",
  "check_in": "2026-12-29",
  "check_out": "2026-12-31",
  "star_rating": 3.0,
  "vip_access": false,
  "address": "Opp. Dubai Int'l Airport Terminal 3, PO Box 35257, Umm Ramool, Dubai",
  "coordinates": {
    "latitude": 25.242755,
    "longitude": 55.359604
  },
  "rating": 8.0,
  "rating_label": null,
  "reviews_count": 1531,
  "tagline": "Hotel with restaurant, near Dubai Festival City Mall",
  "description": "Located just 2.9 mi (4.6 km) from the airport, Holiday Inn Express Dubai Airport by IHG offers a free shuttle (available 24 hours). The restaurant is the perfect spot for a bite to eat, and after visiting the 24-hour fitness center for a workout, you can unwind with a drink at the bar/lounge. Also, Dubai Creek and Gold Souk are within a short drive. Fellow travelers say great things about the…",
  "area_description": "Near a metro station, Holiday Inn Express Dubai Airport by IHG is in Garhoud, a neighborhood in Dubai with good airport proximity. Gold Souk and City Centre Deira are worth checking out if shopping is on the agenda, while those wishing to experience the area's natural beauty can explore Dubai Creek and Jumeirah Beach. Museum of the Future and Global Village are not to be missed.",
  "languages": [
    "Arabic",
    "English",
    "Filipino",
    "French",
    "Hindi"
  ],
  "top_amenities": [
    "Airport transportation included",
    "Bar and lounge",
    "Restaurant",
    "Buffet breakfast included",
    "24-hour fitness center"
  ],
  "amenities_by_category": {
    "Internet": [
      "Available in all rooms: Free WiFi and wired internet",
      "Available in some public areas: Free WiFi"
    ],
    "Parking": [
      "Free self parking on site",
      "Wheelchair-accessible parking available"
    ],
    "Shuttle": [
      "24-hour free round-trip airport shuttle at scheduled times",
      "Free area shuttle",
      "Limo/town car service",
      "Guests must contact the property 48 hours prior to arrival for details"
    ],
    "Breakfast": [
      "Buffet breakfast included",
      "Served daily from 6 AM - 10 AM"
    ],
    "Food and drink": [
      "A bar/lounge",
      "A restaurant",
      "Snack bar/deli"
    ],
    "Restaurants on site": [
      "Onsite venue - This restaurant serves breakfast, lunch, and dinner."
    ],
    "Gym": [
      "24-hour fitness facility on site"
    ],
    "Pets": [
      "No pets or service animals"
    ],
    "Things to do": [
      "Billiards/pool table"
    ],
    "Family friendly": [
      "Babysitting (surcharge)",
      "Free area shuttle",
      "Grocery/convenience store",
      "In-room crib",
      "In-room refrigerator"
    ],
    "Conveniences": [
      "24-hour front desk",
      "ATM",
      "Free newspapers in lobby",
      "Gift shop/newsstand",
      "Grocery/convenience store"
    ],
    "Guest services": [
      "Concierge services",
      "Dry cleaning/laundry service",
      "Housekeeping (daily)",
      "Multilingual staff",
      "Tour and ticket assistance"
    ],
    "Business services": [
      "24-hour business center",
      "Meeting rooms"
    ],
    "Accessibility": [
      "If you have requests for specific accessibility needs, please contact the property using the information on the reservation confirmation received after booking.",
      "2 accessible parking spaces",
      "Assistive listening devices available",
      "Bathroom emergency pull cord",
      "Braille/raised signage"
    ],
    "More": [
      "5 floors",
      "Banquet hall",
      "Designated smoking areas"
    ]
  },
  "all_amenities": [
    "Available in all rooms: Free WiFi and wired internet",
    "Available in some public areas: Free WiFi",
    "Free self parking on site",
    "Wheelchair-accessible parking available",
    "24-hour free round-trip airport shuttle at scheduled times"
  ],
  "highlights": [
    {
      "title": "Highly rated by couples",
      "description": "This property received multiple high ratings from couples."
    },
    {
      "title": "Hassle-free airport shuttle",
      "description": "Enjoy seamless travel with a top-rated airport shuttle for easy transfers."
    },
    {
      "title": "24 hour airport shuttle available",
      "description": "A rare find - Convenient and round-the-clock airport shuttle service for easy travel."
    }
  ],
  "nearby_places": [
    {
      "name": "Dubai Creek",
      "category": "Place",
      "distance": "4 min drive"
    },
    {
      "name": "Dubai Tennis Stadium",
      "category": "Place",
      "distance": "4 min drive"
    },
    {
      "name": "Dubai Festival City Mall",
      "category": "Place",
      "distance": "5 min drive"
    }
  ],
  "policies": {
    "Hotel size": [
      "381 rooms",
      "Arranged over 5 floors"
    ],
    "Arriving/Leaving": [
      "Check-in start time: 2:00 PM; Check-in end time: anytime",
      "Contactless check-in available",
      "Express check-in/out available",
      "Minimum check-in age: 18",
      "Check-out time is noon"
    ],
    "Special check-in instructions": [
      "This property offers transfers from the airport; to arrange pick-up, guests must contact the property 48 hours prior to arrival, using the contact information on the booking confirmation",
      "Front desk staff will greet guests on arrival at the property",
      "Information provided by the property may be translated using automated translation tools",
      "Guests booked in breakfast included rate plans receive breakfast for up to 2 adults who are sharing a guestroom. Breakfast fees apply for additional guests."
    ],
    "Required at check-in": [
      "Credit card, debit card, or cash deposit required for incidental charges",
      "Government-issued photo ID may be required",
      "Minimum check-in age is 18"
    ],
    "Children": [
      "One child (17 years old and younger) stays free when occupying the parent or guardian's room, using existing bedding",
      "Babysitting*"
    ],
    "Pets": [
      "No pets or service animals allowed"
    ],
    "Internet": [
      "Free WiFi in public areas",
      "Free WiFi and wired internet access in rooms"
    ],
    "Parking": [
      "Free onsite self parking",
      "Wheelchair-accessible parking on site"
    ],
    "Transfers": [
      "Free airport shuttle (available 24 hours)*"
    ],
    "Offsite": [
      "Free area shuttle"
    ],
    "Other information": [
      "Designated smoking areas"
    ],
    "Accessibility": [
      "If you have requests for specific accessibility needs, please contact the property using the information on the reservation confirmation received after booking.",
      "Common areas",
      "Wheelchair accessible (may have limitations)",
      "Accessible parking spaces",
      "Assistive listening devices available"
    ]
  },
  "rooms": [
    {
      "name": "Standard Room, 1 King Bed with Sofa bed",
      "rating": 8.2,
      "nightly_price": "$152 nightly",
      "total_price": "$379 total",
      "cancellation_policy": "Non-Refundable",
      "specs": [
        "Free breakfast",
        "Free parking",
        "258 sq ft",
        "1 bedroom",
        "Sleeps 3"
      ]
    },
    {
      "name": "Standard Room",
      "rating": 8.4,
      "nightly_price": "$152 nightly",
      "total_price": "$379 total",
      "cancellation_policy": "Non-Refundable",
      "specs": [
        "Free breakfast",
        "Free parking",
        "1 bedroom",
        "Sleeps 2",
        "1 Twin Bed"
      ]
    },
    {
      "name": "Standard Room, 1 King Bed with Sofa bed, Smoking",
      "rating": null,
      "nightly_price": "$152 nightly",
      "total_price": "$379 total",
      "cancellation_policy": "Non-Refundable",
      "specs": [
        "Free breakfast",
        "Free parking",
        "258 sq ft",
        "1 bedroom",
        "Sleeps 3"
      ]
    }
  ],
  "photos": [
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/5935b904.jpg?impolicy=resizecrop&rw=1200&ra=fit",
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/17a9ced8.jpg?impolicy=resizecrop&rw=1200&ra=fit",
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/cf26b464.jpg?impolicy=resizecrop&rw=1200&ra=fit",
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/2d894f21.jpg?impolicy=resizecrop&rw=1200&ra=fit",
    "https://images.trvl-media.com/lodging/4000000/3240000/3236100/3236020/d59b901c.jpg?impolicy=resizecrop&rw=1200&ra=fit"
  ],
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
