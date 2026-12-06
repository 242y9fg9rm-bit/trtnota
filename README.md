# TRT Nota

TRT THM repertuar notaları: ekranda gör, dinle, transpoze et, tempoyu değiştir.

Site: https://242y9fg9rm-bit.github.io/trtnota/

## Yapı

- `index.html` eser listesi ve arama
- `eser.html?no=4506` tek eser sayfası
- `js/motor.js` ortak motor: çizim, ses, transpoze, tempo
- `eserler/<no>.json` her eser için bir veri dosyası
- `eserler/index.json` arama kataloğu, `python3 tools/katalog.py` ile üretilir
