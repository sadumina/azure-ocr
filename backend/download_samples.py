# download_samples.py
import os
import requests

os.makedirs("samples", exist_ok=True)

urls = [
    # example plate images (public Wikimedia images) - replace/add others
    "https://upload.wikimedia.org/wikipedia/commons/2/28/License_plate_USA_CA_7.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/0/0a/European_license_plate.jpg",
    "https://upload.wikimedia.org/wikipedia/commons/7/79/UK_license_plate_on_car.jpg",
]

for i, url in enumerate(urls, 1):
    r = requests.get(url, stream=True, timeout=15)
    path = os.path.join("samples", f"sample_{i}.jpg")
    with open(path, "wb") as f:
        for chunk in r.iter_content(1024):
            f.write(chunk)
    print("Saved", path)
