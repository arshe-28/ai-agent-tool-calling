import requests
from urllib.parse import quote


def api_lookup(country: str):

    try:
        if not country or not country.strip():
            raise ValueError("Country name cannot be empty")

        url = f"https://api.restcountries.com/countries/v5/names.common/{quote(country.strip())}"

        headers = {
            "Authorization": "Bearer rc_live_demo"
        }

        response = requests.get(
            url,
            headers=headers,
            params={
                "response_fields": "names.common,capitals,region,population"
            },
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        countries = data.get("data", {}).get("objects", [])

        if not countries:
            return {
                "success": False,
                "error": f"Country '{country}' was not found"
            }

        country_data = countries[0]

        capitals = country_data.get("capitals", [])
        capital = capitals[0].get("name", "Not available") if capitals else "Not available"

        return {
            "success": True,
            "country": country_data.get("names", {}).get("common"),
            "capital": capital,
            "region": country_data.get("region", "Not available"),
            "population": country_data.get("population", "Not available")
        }

    except requests.exceptions.HTTPError as e:
        return {
            "success": False,
            "error": f"API HTTP error: {str(e)}"
        }

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "error": "The API request timed out"
        }

    except requests.exceptions.RequestException as e:
        return {
            "success": False,
            "error": f"API request failed: {str(e)}"
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }