#!/bin/sh
set -e
cd "$(dirname "$0")"
python3 gen_deities.py >/dev/null
python3 gen_events.py >/dev/null
python3 gen_pillar.py >/dev/null
python3 gen_book.py >/dev/null
python3 gen_shlokas.py >/dev/null
python3 gen_shloka_reader.py >/dev/null
python3 nav.py
python3 titlecase.py
python3 gen_gita_chat.py
python3 seo.py
