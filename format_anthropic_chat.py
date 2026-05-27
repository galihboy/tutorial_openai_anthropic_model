"""
Contoh sederhana: chat dengan format Anthropic.

Rekomendasi isi file .env:
  API_KEY=isi_api_key_anda

Cara menjalankan:
  python format_anthropic_chat.py -m "nama_model" -p "Halo" -b "https://api.provider.com/anthropic/v1"
"""

import argparse
import json
import os
import time

import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Disarankan pakai API_KEY agar tutorial lebih universal.
# Tetap fallback ke nama lama agar kompatibel.
API_KEY = (
    os.getenv("API_KEY") or os.getenv("PROVIDER_API_KEY") or os.getenv("GALIH_API_KEY")
)
BASE_URL = "https://api.provider.com/anthropic/v1"

if not API_KEY:
    print("Error: API_KEY tidak ditemukan.")
    print("Tambahkan ke file .env, contoh:")
    print("  API_KEY=isi_api_key_anda")
    exit(1)


def main():
    parser = argparse.ArgumentParser(description="Chat dengan format Anthropic")
    parser.add_argument("-m", "--model", required=True, help="Nama model")
    parser.add_argument("-p", "--pesan", required=True, help="Pesan/pertanyaan")
    parser.add_argument("-t", "--tokens", type=int, default=1024, help="Max tokens")
    parser.add_argument("-b", "--base", default=BASE_URL, help="Base URL API")
    parser.add_argument("--raw", action="store_true", help="Tampilkan JSON mentah")

    args = parser.parse_args()

    headers = {
        "x-api-key": API_KEY,
        "anthropic-version": "2023-06-01",
        "Content-Type": "application/json",
    }

    payload = {
        "model": args.model,
        "messages": [{"role": "user", "content": args.pesan}],
        "max_tokens": args.tokens,
    }

    print(f"\nBase URL: {args.base}")
    print(f"Model: {args.model}")
    print(f"Pesan: {args.pesan}")
    print("-" * 60)

    start_time = time.time()

    try:
        response = requests.post(
            f"{args.base}/messages", headers=headers, json=payload, timeout=30
        )
        response.raise_for_status()

        latency_ms = (time.time() - start_time) * 1000
        data = response.json()

        if args.raw:
            print(json.dumps(data, indent=2, ensure_ascii=False))
            return

        # Ekstrak output teks sesederhana mungkin.
        answer = None
        if isinstance(data, dict):
            content = data.get("content")
            if content and isinstance(content, list):
                text_parts = []
                thinking_parts = []
                for item in content:
                    if not isinstance(item, dict):
                        continue

                    text_value = item.get("text")
                    if isinstance(text_value, str) and text_value.strip():
                        text_parts.append(text_value.strip())

                    thinking_value = item.get("thinking")
                    if isinstance(thinking_value, str) and thinking_value.strip():
                        thinking_parts.append(thinking_value.strip())

                if text_parts:
                    answer = "\n".join(text_parts)
                elif thinking_parts:
                    answer = "\n".join(thinking_parts)

        if answer:
            print("\nOutput:")
            print("=" * 60)
            print(answer)
        else:
            print("\nTidak dapat mengambil teks output.")
            print("Gunakan --raw untuk melihat JSON lengkap.")
            print("\nPreview JSON:")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:2000])

        # Tampilkan usage
        usage = data.get("usage")
        if usage:
            print("\nUsage:")
            print(f"  Input tokens: {usage.get('input_tokens', '?')}")
            print(f"  Output tokens: {usage.get('output_tokens', '?')}")

        print(f"\nLatency: {latency_ms:.0f} ms")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        print("\nKemungkinan penyebab:")
        print("  1. API key tidak valid")
        print("  2. Model tidak tersedia")
        print("  3. Kuota API habis")
        print("  4. Base URL salah")
        print("  5. Server provider down")
        print("  6. Format header salah (harus x-api-key)")


if __name__ == "__main__":
    main()
