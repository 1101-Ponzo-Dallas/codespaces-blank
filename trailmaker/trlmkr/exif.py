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
        try:
            im = Image.open(path)
        except Exception:
            continue
        exif_blob = im.info.get('exif', b'')
        try:
            exif = piexif.load(exif_blob) if exif_blob else {}
        except Exception:
            exif = {}
        gps = exif.get('GPS', {})
        if 2 in gps and 4 in gps and 1 in gps and 3 in gps:
            lat = _dms_to_deg(gps[2], gps[1])
            lon = _dms_to_deg(gps[4], gps[3])
        else:
            # no GPS, skip
            continue
        dt = None
        for k in (
            piexif.ExifIFD.DateTimeOriginal,
            piexif.ExifIFD.DateTimeDigitized,
        ):
            try:
                v = exif.get('Exif', {}).get(k, b'').decode()
                if v:
                    dt = v; break
            except Exception:
                pass
        if not dt:
            dt = exif.get('0th', {}).get(piexif.ImageIFD.DateTime, b'').decode() if exif else ''
        ts = None
        if dt:
            try:
                ts = datetime.datetime.strptime(dt, "%Y:%m:%d %H:%M:%S")
            except Exception:
                ts = None
        rows.append({"file": fn, "lat": lat, "lon": lon, "timestamp": ts})
    rows.sort(key=lambda r: (r["timestamp"] or datetime.datetime.min))
    return rows
