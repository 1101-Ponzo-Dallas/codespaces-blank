import requests, time

def get_elevations(points, dataset="srtm90m"):
    # points: [(lat,lon), ...]
    elev = []
    for i in range(0, len(points), 90):
        chunk = points[i:i+90]
        locs = "|".join([f"{p[0]},{p[1]}" for p in chunk])
        url = f"https://api.opentopodata.org/v1/{dataset}?locations={locs}"
        r = requests.get(url, timeout=25)
        r.raise_for_status()
        data = r.json()
        elev += [row.get("elevation", None) for row in data["results"]]
        time.sleep(0.2)
    return elev
