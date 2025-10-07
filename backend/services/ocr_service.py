import os, requests

def run_ocr(image_bytes: bytes):
    endpoint = os.getenv("VISION_ENDPOINT")
    key = os.getenv("VISION_KEY")
    vision_url = f"{endpoint}/vision/v3.2/ocr"

    headers = {
        "Ocp-Apim-Subscription-Key": key,
        "Content-Type": "application/octet-stream"
    }

    response = requests.post(vision_url, headers=headers, data=image_bytes)

    if response.status_code != 200:
        raise Exception(f"OCR failed: {response.text}")

    return response.json()
