
import os
import json
import urllib.request
import urllib.parse
import urllib.error

# Retrieve API key securely from GitHub
API_KEY = os.environ.get("FMP_API_KEY")

if not API_KEY:
    raise RuntimeError("FMP API key not found.")

# Request Apple company profile
params = urllib.parse.urlencode({
    "symbol": "AAPL",
    "apikey": API_KEY
})

url = f"https://financialmodelingprep.com/stable/profile?{params}"

print("\nCONNECTING TO FINANCIAL MODELING PREP...")
print("----------------------------------------")

try:
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "AI-Stock-Screener"}
    )

    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.loads(response.read().decode("utf-8"))

    if not isinstance(data, list) or not data:
        raise RuntimeError(
            "No company data returned. Check API access and endpoint permissions."
        )

    company = data[0]

    print("\nCONNECTION SUCCESSFUL!")
    print("----------------------")
    print("Company:", company.get("companyName", "N/A"))
    print("Symbol:", company.get("symbol", "N/A"))
    print("Exchange:", company.get("exchange", "N/A"))
    print("Share price:", company.get("price", "N/A"))
    print("Market cap:", company.get("marketCap", "N/A"))

    print("\nFINAL RESULT: PASS")

except urllib.error.HTTPError as error:
    print("API HTTP ERROR:", error.code)
    raise

except urllib.error.URLError as error:
    print("CONNECTION ERROR:", error.reason)
    raise

except (ValueError, KeyError, RuntimeError) as error:
    print("DATA ERROR:", error)
    raise
