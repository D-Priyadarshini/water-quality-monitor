from fastapi import APIRouter, Query, HTTPException
import requests

router = APIRouter(
    prefix="/who",
    tags=["WHO"]
)

WHO_BASE_URL = "https://ghoapi.azureedge.net/api"

@router.get("/water")
def get_who_water_data(
    indicator: str = Query(...),
    country: str = Query("IND"),
    limit: int = Query(50, ge=1, le=200)
):
    url = f"{WHO_BASE_URL}/{indicator}"

    params = {
        "$filter": f"SpatialDim eq '{country}'",
        "$top": limit * 5
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        payload = response.json()
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=502, detail=f"WHO API error: {str(e)}")
    except ValueError:
        raise HTTPException(status_code=502, detail="Invalid JSON from WHO")

    records = []

    for row in payload.get("value", []):
        val = row.get("NumericValue")
        if val is None:
            continue

        records.append({
            "year": row.get("TimeDim"),
            "value": val,
            "region": row.get("SpatialDim")
        })

        if len(records) >= limit:
            break

    return {
        "source": "WHO",
        "indicator": indicator,
        "country": country,
        "records": records
    }
