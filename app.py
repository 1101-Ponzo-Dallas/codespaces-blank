import pandas as pd
from trlmkr.exif import extract_from_folder
from trlmkr.geo import cumulative_distance
from trlmkr.elevation import get_elevations
from trlmkr.plots import elevation_profile, parchment_map
from trlmkr.flythrough import make_flythrough

FOLDER = "photos_in"
rows = extract_from_folder(FOLDER)
coords = [(r["lat"], r["lon"]) for r in rows]
elev_m = get_elevations(coords)  # API call
dist_km = cumulative_distance(coords)

# save CSV/GPX
df = pd.DataFrame({"file":[r["file"] for r in rows], "lat":[c[0] for c in coords],
                   "lon":[c[1] for c in coords], "elev_m":elev_m, "dist_km":dist_km})
df.to_csv("route.csv", index=False)

# visuals
elevation_profile(dist_km, elev_m, "elevation_profile.png")
labels = ["Cell Tower Tree","Tree Overlook","Spooner Backcountry","SLOW Sign",
          "Fire Trucks","Boulder Cave","Final Lookout"][:len(coords)]
parchment_map(coords, labels, "treasure_map.png")
make_flythrough(coords, elev_m, "flythrough.mp4")

print("Done: route.csv, elevation_profile.png, treasure_map.png, flythrough.mp4")