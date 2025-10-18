import matplotlib.pyplot as plt
from PIL import Image
import numpy as np

def elevation_profile(dist_km, elev_m, out_png):
    plt.figure(figsize=(8,4))
    plt.plot(dist_km, elev_m, marker="o")
    plt.xlabel("Distance (km)"); plt.ylabel("Elevation (m)")
    plt.title("Elevation Profile")
    plt.grid(True); plt.tight_layout(); plt.savefig(out_png); plt.close()

def parchment_map(latlon, labels, out_png, texture="assets/parchment.jpg"):
    # ultra-simple “parchment” using background texture and rough path
    tex = Image.open(texture).convert("RGBA").resize((1800,1100))
    fig = plt.figure(figsize=(12,7))
    plt.imshow(tex); plt.axis('off')
    xs = np.interp([p[1] for p in latlon],[min(p[1] for p in latlon),max(p[1] for p in latlon)],[200,1600])
    ys = np.interp([p[0] for p in latlon],[min(p[0] for p in latlon),max(p[0] for p in latlon)],[900,200])
    plt.plot(xs, ys, 'k--', linewidth=3)
    for i,(x,y,lbl) in enumerate(zip(xs,ys,labels), start=1):
        plt.scatter([x],[y], s=80, c='red')
        plt.text(x+10, y-10, f"{i}. {lbl}", fontsize=12, color='black')
    plt.text(1550,1000,"N", fontsize=18)
    plt.savefig(out_png, dpi=180, bbox_inches='tight'); plt.close()