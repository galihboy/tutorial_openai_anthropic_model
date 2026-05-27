"""
Contoh sederhana: chat dengan format OpenAI.

Rekomendasi isi file .env:
  API_KEY=isi_api_key_anda

Cara menjalankan:
  python format_openai_chat.py -m "nama_model" -p "Halo" -b "https://api.provider.com/v1"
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
BASE_URL = "https://api.provider.com/v1"

if not API_KEY:
    print("Error: API_KEY tidak ditemukan.")
    print("Tambahkan ke file .env, contoh:")
    print("  API_KEY=isi_api_key_anda")
    exit(1)


def main():
    parser = argparse.ArgumentParser(description="Chat dengan format OpenAI")
    parser.add_argument("-m", "--model", required=True, help="Nama model")
    parser.add_argument("-p", "--pesan", required=True, help="Pesan/pertanyaan")
    parser.add_argument("-t", "--tokens", type=int, default=1024, help="Max tokens")
    parser.add_argument("-b", "--base", default=BASE_URL, help="Base URL API")
    parser.add_argument("--raw", action="store_true", help="Tampilkan JSON mentah")

    args = parser.parse_args()

    headers = {
        "Authorization": f"Bearer {API_KEY}",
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
            f"{args.base}/chat/completions", headers=headers, json=payload, timeout=30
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
            choices = data.get("choices")
            if choices and isinstance(choices, list):
                message = choices[0].get("message", {})
                content = message.get("content")

                if isinstance(content, str) and content.strip():
                    answer = content.strip()
                elif isinstance(content, list):
                    text_parts = []
                    for item in content:
                        if isinstance(item, dict):
                            text_value = item.get("text") or item.get("content")
                            if isinstance(text_value, str) and text_value.strip():
                                text_parts.append(text_value.strip())
                    if text_parts:
                        answer = "\n".join(text_parts)

                if not answer:
                    reasoning = message.get("reasoning_content") or message.get(
                        "reasoning"
                    )
                    if isinstance(reasoning, str) and reasoning.strip():
                        answer = reasoning.strip()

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
            print(f"  Prompt tokens: {usage.get('prompt_tokens', '?')}")
            print(f"  Completion tokens: {usage.get('completion_tokens', '?')}")
            print(f"  Total tokens: {usage.get('total_tokens', '?')}")

        print(f"\nLatency: {latency_ms:.0f} ms")

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        print("\nKemungkinan penyebab:")
        print("  1. API key tidak valid")
        print("  2. Model tidak tersedia")
        print("  3. Kuota API habis")
        print("  4. Base URL salah")
        print("  5. Server provider down")


if __name__ == "__main__":
    main()
