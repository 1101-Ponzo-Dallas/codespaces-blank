import os, pandas as pd
from trlmkr.exif import extract_from_folder
from trlmkr.geo import cumulative_distance
from trlmkr.elevation import get_elevations
from trlmkr.plots import elevation_profile, parchment_map
from trlmkr.flythrough import make_flythrough

IN_DIR = "photos_in"
if not os.path.isdir(IN_DIR):
    os.makedirs(IN_DIR, exist_ok=True)

rows = extract_from_folder(IN_DIR)
if not rows:
    raise SystemExit(f"No GPS-tagged photos found in '{IN_DIR}'. Drop originals (.HEIC/.JPG) there and run again.")

coords = [(r["lat"], r["lon"]) for r in rows]
elev_m = get_elevations(coords)  # OpenTopoData
dist_km = cumulative_distance(coords)

df = pd.DataFrame({
    "file":[r["file"] for r in rows],
    "lat":[c[0] for c in coords],
    "lon":[c[1] for c in coords],
    "elev_m":elev_m,
    "dist_km":dist_km
})
df.to_csv("route.csv", index=False)

elevation_profile(dist_km, elev_m, "elevation_profile.png")
labels = [f"Pt {i+1}" for i in range(len(coords))]
parchment_map(coords, labels, "treasure_map.png")

# Flythrough MP4 (will take a bit)
try:
    make_flythrough(coords, elev_m, "flythrough.mp4")
except Exception as e:
    print("Flythrough failed (okay on some hosts). Still produced CSV and images.")
    print("Reason:", e)

print("Done: route.csv, elevation_profile.png, treasure_map.png, flythrough.mp4 (if success)")
