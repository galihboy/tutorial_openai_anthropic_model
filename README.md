# Tutorial: OpenAI Format dan Anthropic Format

Folder ini berisi 3 script Python sederhana untuk belajar memakai API model AI:

- `format_openai_list.py` → melihat daftar model
- `format_openai_chat.py` → kirim chat dengan format OpenAI
- `format_anthropic_chat.py` → kirim chat dengan format Anthropic

Tujuan tutorial ini adalah **sederhana, universal, dan mudah dipakai pemula**.

## 1. Instal dependensi

```bash
pip install requests python-dotenv
```

## 2. Buat file `.env`

Isi minimal yang direkomendasikan:

```env
API_KEY=isi_api_key_anda
```

Catatan:
- Untuk kompatibilitas lama, script juga masih menerima `GALIH_API_KEY` dan `PROVIDER_API_KEY`.
- Tetapi untuk tutorial, paling mudah gunakan `API_KEY`.

## 3. Konsep dasar

### OpenAI format
- Base URL contoh: `https://api.provider.com/v1`
- Endpoint chat: `/chat/completions`
- Endpoint list model: `/models`
- Header auth: `Authorization: Bearer API_KEY`

### Anthropic format
- Base URL contoh: `https://api.provider.com/anthropic/v1`
- Endpoint chat: `/messages`
- Header auth: `x-api-key: API_KEY`
- Perlu header tambahan: `anthropic-version: 2023-06-01`

## 4. Cara menjalankan

### A. List model (OpenAI format)

```bash
python format_openai_list.py -b "https://api.provider.com/v1"
```

Contoh Mimo Galih Gateway:

```bash
python format_openai_list.py -b "https://mimo-gateway.galih-hermawan.workers.dev/v1"
```

### B. Chat (OpenAI format)

```bash
python format_openai_chat.py -m "nama_model" -p "Halo" -b "https://api.provider.com/v1"
```

Contoh Mimo Galih Gateway:

```bash
python format_openai_chat.py -m "mimo-v2.5" -p "Halo" -b "https://mimo-gateway.galih-hermawan.workers.dev/v1"
```

### C. Chat (Anthropic format)

```bash
python format_anthropic_chat.py -m "nama_model" -p "Halo" -b "https://api.provider.com/anthropic/v1"
```

Contoh Mimo Galih Gateway:

```bash
python format_anthropic_chat.py -m "mimo-v2.5" -p "Halo" -b "https://mimo-gateway.galih-hermawan.workers.dev/anthropic/v1"
```

## 5. Contoh provider yang bisa dipakai

### OpenAI format
- OpenAI: `https://api.openai.com/v1`
- DeepSeek: `https://api.deepseek.com/v1`
- Mimo Galih Gateway: `https://mimo-gateway.galih-hermawan.workers.dev/v1`
- Pioneer AI: `https://api.pioneer.ai/v1`
- Alibaba: `https://dashscope-intl.aliyuncs.com/compatible-mode/v1`
- Xiaomi Mimo: `https://token-plan-sgp.xiaomimimo.com/v1`

### Anthropic format
- Anthropic: `https://api.anthropic.com/v1`
- Mimo Galih Gateway: `https://mimo-gateway.galih-hermawan.workers.dev/anthropic/v1`
- Xiaomi Mimo: `https://token-plan-sgp.xiaomimimo.com/anthropic`

## 6. Tips untuk pemula

- Kalau bingung, mulai dari `format_openai_list.py`.
- Jika muncul error autentikasi, cek isi `.env`.
- Jika output tidak terbaca jelas, jalankan ulang dengan `--raw` untuk melihat JSON lengkap.
- Jika provider berbeda, biasanya yang berubah hanya `API_KEY`, `base URL`, dan `model`.

## 7. Troubleshooting singkat

### Error 401 / Unauthorized
- API key salah atau belum diisi
- Header auth tidak cocok

### Error 404 / Not Found
- Base URL salah
- Endpoint provider berbeda

### Error 403 / Forbidden
- Model tidak tersedia
- Kuota habis

### Error 503 / Service Unavailable
- Server provider sedang bermasalah
- Coba lagi beberapa saat nanti
