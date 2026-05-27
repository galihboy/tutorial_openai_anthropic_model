"""
Contoh sederhana: list model dengan format OpenAI.

Rekomendasi isi file .env:
  API_KEY=isi_api_key_anda

Cara menjalankan:
  python format_openai_list.py -b "https://api.provider.com/v1"
"""

import argparse
import os

import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Disarankan pakai API_KEY agar tutorial lebih universal.
# Tetap fallback ke nama lama agar kompatibel.
API_KEY = (
    os.getenv("API_KEY") or os.getenv("PROVIDER_API_KEY") or os.getenv("GALIH_API_KEY")
)
BASE_URL = "https://api.provider.com/v1"

if not API_KEY:
    print("Error: API_KEY tidak ditemukan.")
    print("Tambahkan ke file .env, contoh:")
    print("  API_KEY=isi_api_key_anda")
    exit(1)


def main():
    parser = argparse.ArgumentParser(description="List model dengan format OpenAI")
    parser.add_argument("-b", "--base", default=BASE_URL, help="Base URL API")
    args = parser.parse_args()

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Accept": "application/json",
    }

    try:
        print(f"\nMenghubungi {args.base}...")
        response = requests.get(f"{args.base}/models", headers=headers, timeout=10)
        response.raise_for_status()

        data = response.json()

        print("\n" + "=" * 60)
        print("DAFTAR MODEL (Format OpenAI)")
        print("=" * 60)

        if "data" in data and isinstance(data["data"], list):
            for model in data["data"]:
                model_id = model.get("id") or model.get("name") or str(model)
                print(f"  - {model_id}")
            print("=" * 60)
            print(f"Total: {len(data['data'])} model")
        else:
            print("  Tidak ada model yang ditemukan")
            print("\nPreview respons:")
            print(data)

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        print("\nKemungkinan penyebab:")
        print("  1. API key tidak valid")
        print("  2. Base URL salah")
        print("  3. Server provider sedang down")
        print("  4. Endpoint tidak tersedia")


if __name__ == "__main__":
    main()
