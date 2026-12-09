
# AI STOCK SCREENER
# Version 1.0 - Screening engine

def screen_company(company):

    # Calculate tangible equity
    tangible_equity = (
        company["shareholders_equity"]
        - company["goodwill"]
        - company["intangibles"]
    )

    # Apply screening rules
    checks = {
        "Market cap": company["market_cap"] >= 2_000_000_000,
        "Net income": company["net_income"] > 0,
        "EPS": company["eps"] > 0,
        "Tangible equity": tangible_equity > 0,
        "P/E ratio": 0 < company["pe_ratio"] < 15,
        "Share price near 180-day low": (
            company["low_180d"] <= company["share_price"]
            <= company["low_180d"] * 1.05
        )
    }

    passed = all(checks.values())

    return {
        "company": company["name"],
        "tangible_equity": tangible_equity,
        "checks": checks,
        "result": "PASS" if passed else "FAIL"
    }


# TEST COMPANY (fictional data)

test_company = {
    "name": "Example Corporation",
    "market_cap": 5_000_000_000,
    "net_income": 350_000_000,
    "eps": 4.50,
    "shareholders_equity": 2_000_000_000,
    "goodwill": 300_000_000,
    "intangibles": 200_000_000,
    "pe_ratio": 12,
    "share_price": 48,
    "low_180d": 46
}

# Run test

result = screen_company(test_company)

print("\nSTOCK SCREENING RESULTS")
print("-----------------------")
print("Company:", result["company"])
print("Tangible equity:", f"${result['tangible_equity']:,.0f}")

for criterion, passed in result["checks"].items():
    print(criterion, ":", "PASS" if passed else "FAIL")

print("\nFINAL RESULT:", result["result"])
