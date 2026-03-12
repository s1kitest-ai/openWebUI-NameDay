# Nameday API Documentation

## Overview
This API provides nameday information for various countries. The service returns JSON data containing today's nameday for a specified country code.

## Endpoints

### GET /today
Get today's nameday for one or all countries.

- **URL:** `/api/V1/today`
- **Method:** GET
- **Query Parameters:** `country` (optional) - ISO 3166-1 alpha-2 country code (e.g., "US", "DE", "PL")
- **Headers:** `Accept: application/json`

#### Response Format

**Single country response** (when country is specified):
```json
{
  "data": ["Alice", "Bob"]
}
```

**All countries response** (no country specified):
```json
{
  "data": {
    "US": ["Alice"],
    "DE": ["Hans"],
    "PL": ["Jan"],
    "...": [...]
  }
}
```

### Base Information
- **Base URL:** https://nameday.abalin.net
- **Authentication:** None required
- **Rate Limiting:** Not specified
- **Response Encoding:** UTF-8

## Example Usage
```python
import requests

# Get nameday for US
response = requests.get("https://nameday.abalin.net/api/V1/today?country=US")
data = response.json()
print(data["data"])  # ["Alice", "Bob"]
```