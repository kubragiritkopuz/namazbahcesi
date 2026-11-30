# Araçlar (siteye yüklenmez, `_config.yml` ile hariç)

- `csp.py` – Sayfa içi betiklerin CSP parmak izlerini yeniler. **Sayfadaki JavaScript her değiştiğinde çalıştır**; yayından önce `python3 araclar/csp.py --kontrol` "GÜNCEL" demeli.
- `onizleme_uret.py` – `onizleme` dalındaki dosyalardan `/tmp/oniz` test kopyasını üretir (oniz_ anahtarları, sayaçsız, SW kapalı, noindex, şerit, CSP yenileme). Yollar: SRC=/home/claude/namazbahcesi, OUT=/tmp/oniz.
- `test/` – Playwright testleri. Varsayılan sunucu düzeni: `/tmp/srv2/nb -> depo` 8767 portunda (`python3 -m http.server 8767 --directory /tmp/srv2`), önizleme `/tmp/oniz` 8768'de.
  - `es2017_kontrol.py` (depo kökünden çalıştır), `tam_test.py` (190 kontrol), `tanitim_paylasim_test.py`, `csp_test.py`, `sw_olcum.py <depo> <port>` + `sw_sunucu.py`, `yazitipi_kayma.py <depo> <port>`.

- `rehber_gorsel.py`: Rehber sekmesindeki resimli namaz anlatımını (kadin/erkek namaz-kilinisi.png) üretir. Figürler `rehber_figur.py` içinde. Gerekenler: playwright.

- `cocuk_uret.py`: Çocuk sürümlerini (cocuk/kiz, cocuk/erkek) yetişkin sürümlerden üretir. Sonra `csp.py` çalıştır.
- `test/cocuk_test.py`: Çocuk sürümlerinin testi (sunucu: python3 -m http.server 8797, depo kökünden).
