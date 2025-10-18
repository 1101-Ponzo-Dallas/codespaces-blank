from PIL import Image
import piexif, os, datetime
from pillow_heif import register_heif
register_heif()

def _dms_to_deg(dms, ref):
    d = dms[0][0]/dms[0][1]
    m = dms[1][0]/dms[1][1]
    s = dms[2][0]/dms[2][1]
    deg = d + m/60 + s/3600
    return -deg if ref in (b'S', b'W') else deg

def extract_from_folder(folder):
    rows = []
    for fn in sorted(os.listdir(folder)):
        if not fn.lower().endswith(('.jpg','.jpeg','.heic','.png')):
            continue
        path = os.path.join(folder, fn)
        im = Image.open(path)
        exif = piexif.load(im.info.get('exif', b''))
        gps = exif.get('GPS', {})
        if 2 in gps and 4 in gps and 1 in gps and 3 in gps:
            lat = _dms_to_deg(gps[2], gps[1])
            lon = _dms_to_deg(gps[4], gps[3])
        else:
            continue  # skip if no GPS
        dt = exif.get('0th', {}).get(piexif.ImageIFD.DateTime, b'').decode() or \
             exif.get('Exif', {}).get(piexif.ExifIFD.DateTimeOriginal, b'').decode()
        # 2025:01:18 12:28:05 format
        ts = None
        if dt:
            ts = datetime.datetime.strptime(dt, "%Y:%m:%d %H:%M:%S")
        rows.append({"file": fn, "lat": lat, "lon": lon, "timestamp": ts})
    rows.sort(key=lambda r: (r["timestamp"] or datetime.datetime.min))
    return rows