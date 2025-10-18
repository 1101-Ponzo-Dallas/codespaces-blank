import requests, time

def get_elevations(points, source="opentopodata", dataset="srtm90m"):
    # points = [(lat,lon), ...]
    elev = []
    if source == "opentopodata":
        # batch up to ~100 per call
        for i in range(0, len(points), 90):
            chunk = points[i:i+90]
            locs = "|".join([f"{p[0]},{p[1]}" for p in chunk])
            r = requests.get(f"https://api.opentopodata.org/v1/{dataset}?locations={locs}", timeout=20)
            r.raise_for_status()
            elev += [row["elevation"] for row in r.json()["results"]]
            time.sleep(0.2)
    else:
        raise NotImplementedError
    return elev