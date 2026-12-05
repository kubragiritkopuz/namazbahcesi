# Namaz Bahçesi – Proje Notları

> Bu dosya projenin "kimlik kartı"dır. Yeni bir çalışmaya başlarken önce bu dosya okunur.
> Son güncelleme: 28 Kasım 2026 · Sahibi: Kübra (GitHub: kubragiritkopuz)

## 1. Uygulama nedir?
Beş vakit namazı düzenli kılma alışkanlığı kazanmak isteyenler için günlük namaz takip uygulaması. Kişi her vakit için farz, sünnet ve vitri işaretler. Her tamamlanan gün bahçede bir çiçek (kadın) ya da fidanlıkta bir ağaç (erkek) olarak büyür. Temel kurgu 40 günlük kamptır, istenirse +40 gün büyütülür.

- **Kadın versiyonu:** Namaz Bahçem (pembe, çiçekli) – `/kadin/`
- **Erkek versiyonu:** Namaz Fidanım (yeşil, fidanlı) – `/erkek/`
- **Çocuk versiyonları (1 Aralık 2026'da yayına alındı):** Minik Bahçem (kız) – `/cocuk/kiz/`, Minik Fidanım (erkek) – `/cocuk/erkek/`. Seçim ekranında "Çocuklar için" başlığı altında iki kart.
- **Seçim ekranı:** `/` ("Günlük Namaz Takibi"). Seçim telefonda hatırlanır; `/#sec` seçim ekranını yeniden açar.
- **Hedef kitle:** Türkiye'deki kullanıcılar, link WhatsApp'tan paylaşılıyor.

## 2. Adresler ve hesaplar (şifre yazılmaz)
| Ne | Nerede | Not |
|---|---|---|
| Canlı site | https://namazbahcesi.com | GitHub Pages, HTTPS |
| .com.tr | namazbahcesi.com.tr | turkticaret.net'te 301 yönlendirme (yolları korur, SSL açık) |
| Ana depo | github.com/kubragiritkopuz/namazbahcesi | `main` = canlı, `onizleme` = yayın bekleyen işler |
| Eski depo (köprü) | github.com/kubragiritkopuz/namaz-bahcem | Eski github.io linkini, veriyi taşıyarak namazbahcesi.com'a yönlendirir. **Silinmemeli.** |
| Alan adı ve DNS | turkticaret.net | 4 A kaydı (185.199.108–111.153), www → kubragiritkopuz.github.io CNAME. DNS koruması açık (güvenlik sorusu ister). |
| Google Search Console | URL ön eki mülkü: https://namazbahcesi.com/ | HTML dosyasıyla doğrulandı: kökteki `googled2734a0381adc888.html` **silinmemeli** (silinirse doğrulama düşer). |
| İstatistik | https://namazbahcem.goatcounter.com | Çerezsiz, kimliksiz sayaç |
| İletişim formu | Web3Forms, form "Namaz Bahçesi - Bize Ulaşın" | Mesajlar namazbahcesi@gmail.com adresine gelir. Ücretsiz: ayda 250 mesaj. Erişim anahtarı kodda (herkese açık olması sorun değil). |
| Metin listesi | Masaüstü › Namaz Bahçesi › Namaz Bahçesi Metinler.xlsx | Günün ayetleri, bütün motivasyon cümleleri ve tanıtım ekranı metinleri |
| Test sürümü | https://namazbahcesi.com/onizleme/ | Ayrı veri (oniz_ önekli), sayaç yok, noindex. Üstte şerit yok; sıfırlama Ayarlar'daki "Önizleme sürümü" kartında ("Önizlemeyi sıfırla"), seçim ekranında altta küçük "Sıfırla" linki. `araclar/onizleme_uret.py` ile üretilir. |
| Tasarım yönleri | Claude Design tuvali: "Namaz Bahçesi – Tasarım Yönleri" | A Çini Bahçesi, B Suluboya Defter, C Gece ve Hilal. Karar sonraya bırakıldı. |

## 3. Teknik yapı
- Sunucu, veritabanı ve kullanıcı hesabı yok. Her şey tek HTML dosyalarında (`index.html`, `kadin/index.html`, `erkek/index.html`).
- Veriler sadece kullanıcının telefonunda (`localStorage`) tutulur:
  - `namazBahcem40_v1` (kadın), `namazFidanim40_v1` (erkek): `{name, start, days:{tarih:{sabah_f:1,…, ozel, c, t}}, len}`
  - `namazSecim`, `namazTanitim_kadin/erkek`, `namazAktif_kadin/erkek`, `namazTasindi`
- **Yedek kodu:** Ayarlar'da kopyala / geri yükle (base64 JSON). Telefon değişince veri bununla taşınır.
- **iPhone notu:** Ana ekrana eklenen simge kendi hafızasını kullanır. Eski github.io simgeleri her açılışta yeni adrese yönlenir.
- **Çevrimdışı ve veri tasarrufu (28 Kasım 2026, 1c):** Her bölümün kendi `sw.js`'i var (önbellek adları: `namaz-takibi-kok-vN`, `namaz-bahcem-kadin-vN`, `namaz-fidanim-vN`). **Her yayında ilgili sürüm numarası 1 artırılır.** Her sw yalnızca kendi önekli önbelleğini temizler. HTML ve CSS ağdan gelir (4 sn zaman aşımı, sonra telefondaki kopya). Değişmeyen dosyalar (woff2, png, jpg, svg, ico) ortak `namaz-statik-v1` önbelleğinden gelir (cache-first). **Bir görsel ya da yazı tipi değişirse dosyaya YENİ AD ver** (ya da üç sw.js'te `namaz-statik-vN` numarasını artır), yoksa telefonlar eskisini göstermeye devam eder. Önizleme sitesinde service worker kapalıdır; sw testi yerel sunucuda `/tmp/swt/measure.py` benzeri bir betikle yapılır.
- **Güvenlik politikası (CSP, 28 Kasım 2026, 1d):** Her sayfada meta CSP var; sadece kendi site, gc.zgo.at (sayaç betiği), namazbahcem.goatcounter.com (sayım), api.web3forms.com (form) izinli. Sayfa içi betikler SHA-256 parmak iziyle izinli. **JavaScript her değiştiğinde `python3 araclar/csp.py` çalıştır; yayından önce `python3 araclar/csp.py --kontrol` GÜNCEL demeli** (yoksa sayfa boş kalır). Yeni bir dış adres eklenecekse `araclar/csp.py` içindeki politika da güncellenir. Referrer: strict-origin-when-cross-origin. Meta CSP ile çerçeveye gömme engellenemiyor (GitHub Pages sınırı; Cloudflare ile çözülür).
- **Araçlar ve testler** depoda `araclar/` altında (siteye yüklenmez): bkz. `araclar/BENIOKU.md`.
- **Nasıl kılınır? bölümü (1 Aralık 2026'da yayına alındı):** Rehber sekmesinde "Nasıl kılınır?" bölümü (`#r-nasil`) her zaman açıktır; üstteki **"Nasıl kılınır?"** düğmesi sadece oraya kaydırır. İçinde 12 adım (4 rekatlı farz, öğle farzı örneği; 12. adım tesbihat ve dua) figürleriyle açık metin olarak durur, altında "Dört rekatta neler okunur?" özeti ve iki "Resim olarak kaydet" düğmesi var (telefonda paylaşım menüsü, bilgisayarda indirme). Eski "İki rekatlık bir namaz adım adım" kartı kaldırıldı. **Metin ve figürlerin tek kaynağı `araclar/rehber_gorsel.py`** (figürler `araclar/rehber_figur.py`): çalıştırınca hem index.html içindeki `<!--NASIL:BAS-->…<!--NASIL:SON-->` bölümünü hem `kadin/` ve `erkek/namaz-kilinisi.png` resimlerini yeniler; sonra `araclar/csp.py` çalıştır. Yayından sonra resim değişirse dosya adını değiştir (statik dosyalar önbellekte kalır). Diyanet ilmihali / Hanefi. Metinler Metinler.xlsx'te "Namaz Kılınışı (Resimli)" sayfasında.
- **Eski Safari uyumu:** Kod ES2017'yi aşmamalı (`??` ve `?.` yasak). Kod blokları `(function(){ … })()` içinde olmalı, çıplak `{ … }` blok kullanılmamalı (iOS 16'da "Can't find variable" hatası veriyordu). Yüklenemezse sarı uyarı kutusu teknik hatayı gösterir.
- **Sayaç olayları (GoatCounter):** Sayfalar kadin/… ve erkek/… önekiyle sayılır. Olaylar:
  - Kamp: kamp-basladi, gun-tamamlandi, tam-gun, kamp-bitti, bahce-tamamlandi, bahce-buyutuldu
  - Kullanım: mesaj-gonderildi, yedek-alindi, yeni-kamp, secim-kadin, secim-erkek
  - Günlük aktiflik: aktif, aktif-gun-N, aktif-bitti, aktif-ozel-gun
  - Tanıtım ve paylaşım: tanitim-bitti, tanitim-atlandi, bahce-paylasildi
- Tek kullanıcıyı izleyen kimlik numarası **kullanılmaz** (gizlilik sözü).

- **Çocuk sürümleri nasıl üretilir:** `cocuk/kiz/` ve `cocuk/erkek/` elle düzenlenmez; `python3 araclar/cocuk_uret.py` yetişkin sürümlerden (kadin, erkek) üretir, sonra `python3 araclar/csp.py`. Yetişkin sürümde değişiklik yapınca bu iki komutu çalıştır ki çocuk sürümleri de güncellensin. Betik aradığı metni bulamazsa durur ve hangisi olduğunu söyler. Farklar: ad (Minik Bahçem / Minik Fidanım), ayrı veri anahtarları (`namazMinikBahcem40_v1`, `namazMinikFidanim40_v1`), sayaç yolu `cocuk-kiz/`, `cocuk-erkek/`, çocuk diliyle mesajlar ve kurulum metni, Bahçe sekmesi "Bahçe yolu / Orman yolu" tasarımı (40 taş/adım, 10-20-30-40'ta misafir, 5 gün seride kelebek/serçe; yüzde ve rekat istatistiği yok). Yoldaki taşlarda Bugün sayfasındaki çiçek/ağaç çizimi (`flower(stage)`) kullanılır; sünnetler ve vitir de kılınınca gür çiçek / meyveli ağaç olur. Paylaşılan görsel de aynı yolu çizer (8 sütunlu dizilim). Kızda 40. taşın misafiri tavşan (tavus kuşu değiştirildi). Misafirler çiçek/ağaç sayısıyla gelir (10, 20, 30, 40 tam gün; 5 gün seride kelebek/serçe), sadece zaman geçmesiyle gelmez; yolda 10-20-30-40. taşlarda küçük misafir rozeti var. Paylaşım önizleme görselleri `og-cocuk-kiz.jpg`, `og-cocuk-erkek.jpg`. Ana ekrana ekleme rehberindeki iPhone/Android görsellerinde isim ve adres betik tarafından çocuk sürümüne göre yazılır. Kız sürümünde özel gün düğmesi başta kapalı, Ayarlar'dan açılır (`S.ozOn`). Dualar, Rehber ve Kurulum yetişkin sürümle aynı. SW önbellekleri `namaz-minik-bahcem-vN`, `namaz-minik-fidanim-vN` (sürüm numarası `cocuk/*/sw.js` içinde, betik korur). Test: `python3 araclar/test/cocuk_test.py`.

## 4. İçerik kararları
- Fıkıh: Hanefi mezhebi. Kaynaklar: Diyanet Namaz İlmihali, İlmihal I, Diyanet Kur'an Meali, Din İşleri Yüksek Kurulu. Kaynaklar Ayarlar sayfasının altında.
- Dualar (9), sureler (Fâtiha + Fil'den Nâs'a 10 sure), tesbihat ve zikirmatik var. Mealler Diyanet esas alınarak sadeleştirildi.
- **Arapça metin kaynakları:** Sureler ve Âyete'l-Kürsî, Diyanet Kur'an-ı Kerim Portalı'ndaki mushaf metninin birebir aynısı, durak işaretleri dahil (kuran.diyanet.gov.tr/kuran?page=0, 41, 601–604; karakter karakter karşılaştırıldı). Dualar Diyanet Namaz Portalı → Sureler ve Dualar → "Dualar (Hanefilere Göre)" ile kelime kelime aynı; Salli ve Bârik portal yazımıyla karakter karakter aynı. Sübhâneke'ye "ve celle senâük" eklenmedi (Kübra'nın kararı). Diyanet'te karşılığı bulunamayanlar: Eûzü ve tesbihat cümleleri (İstiğfar, Allâhümme ente's-selâm, Sübhânallâh/Elhamdülillâh/Allâhu ekber, Tevhid), hoca kontrolünde bakılmalı. Diyanet Kur'an sitesi metni sayfa açıldıktan sonra yüklüyor; metin tarayıcıdan okunuyor (API şifreli).
- **Yazı tipleri** kendi sitemizde: `/fonts/`. Uygulama sayfalarında @font-face tanımları sayfanın içinde (fonts.css'e bağlı değil; fonts.css sadece 404 sayfası için) ve ana yazı tipleri `preload` ile yükleniyor; Nunito/Cormorant `font-display: block` (açılışta yazı tipi kayması olmasın diye), Arapça yazı tipleri `swap`. Yazı tipi eklenir/değişirse üç index.html'deki satır içi tanımlar da güncellenmeli. (Nunito, Cormorant Garamond, Amiri, Noto Naskh Arabic; hepsi SIL OFL, lisans `fonts/OFL.txt`). Google Fonts kullanılmıyor, uygulama dış sunucuya bağlanmıyor (sayaç ve iletişim formu hariç). Bütün Arapça metinler Noto Naskh Arabic ile, sadece ayet numaraları (﴿١﴾) Amiri ile gösteriliyor. Amiri, Türk mushafındaki bazı durak işaretlerini (ؕ, ࣕ, 𐻾, 𐻿) göstermediği için değiştirildi.
- Rekatlar: Sabah 4 · Öğle 10 · İkindi 8 · Akşam 5 · Yatsı 13 = 40.
- Erkek versiyonunda cuma günü öğle kartı "Cuma · cemaatle" olur (4+2+4). Kadın versiyonunda "Özel gün" düğmesi var: seriyi bozmaz, kamp bir gün uzar. İşaretlenince tek mesaj çıkar (Metinler.xlsx, Motivasyon Cümleleri).
- Günün ayetleri Kübra'nın verdiği meal metinleridir (10 ayet, sırayla döner). Paylaşım görselinde 150 karakteri aşanların yerine İnşirâh 5 kullanılır.
- Sadece açık tema (koyu tema kaldırıldı).
- İlk açılışta 4 tanıtım ekranı çıkar (Atla düğmesi var). 5 vakit farz ya da 40 rekat tamamlanınca yaprak yağmuru olur. Bahçem/Fidanlığım sayfasında "paylaş" düğmesi 1080×1350 görsel üretir.
- **SEO (28 Kasım 2026):** Her sayfada başlık, açıklama, canonical, Open Graph (WhatsApp kartı: og-genel-2.jpg, og-kadin-2.jpg, og-erkek-2.jpg, 1200×630) ve JSON-LD (WebApplication) var. `sitemap.xml` (3 adres + görseller) ve `robots.txt` (/onizleme/ ve /tasi.html taranmaz) kökte. **Sayfa içeriği ya da başlık/açıklama önemli ölçüde değişen her yayında sitemap.xml'deki ilgili `<lastmod>` tarihini güncelle** (küçük düzeltmelerde değiştirme). `404.html` özel hata sayfası. `_config.yml` PROJE_NOTLARI.md'yi siteden hariç tutar (depo yine herkese açık; notlara şifre/gizli bilgi yazılmaz). Hedef aramalar: "namaz takip uygulaması", "günlük namaz takibi", "namazdan sonra okunan dualar", "tesbihat zikirmatik" gibi uzun ifadeler; meta keywords kullanılmaz.
- Telefonuna Kaydet sayfasında WhatsApp bölümü yok (kaldırıldı). iPhone adımları yeni Safari'ye göre (≡ → Paylaş → Daha Fazla → Ana Ekrana Ekle), Android adımları Chrome 150'ye göre (⋮ → "Yükle ve kısayol oluştur" → Yükle → Yükle). Her bölümde "Resimli anlatımı göster" linki var: `ana-ekran-iphone.jpg` (pembe) ve `ana-ekran-android.jpg` (yeşil), iki versiyonda da aynı görseller. Kaynak PNG'ler masaüstündeki klasörde. iOS ya da Chrome menüsü değişirse metin ve görsel birlikte güncellenir.
- Arapça metinler ve erkek duruşları bir hocaya kontrol ettirilmeli (açık iş).

- **Ana ekrana ekleme rehber resimleri:** Android resmi ağaç simgeli ve ortaktır; kadın sürümünde de böyle kalacak (Kübra'nın kararı, 1 Aralık 2026). Erkek sürümünde ad "Namaz Fidanım" (`erkek/ana-ekran-android-2.jpg`).

- **Büyütmeyi geri alma (1 Aralık 2026'da yayına alındı):** Ayarlar › Bahçeni/Fidanlığını büyüt kartında, bahçe 40 günden uzunsa "Son eklenen 40 günü kaldır" düğmesi çıkar. Sadece kaldırılacak günlerde hiç işaretleme yoksa izin verir (veri kaybolmaz); varsa "Kaldırılamıyor" der. Büyütme mesajında "Yanlışlıkla eklediysen Ayarlar'dan geri alabilirsin." yazar. Sayaç olayı: bahce-kucultuldu / fidanlik-kucultuldu. Test: `araclar/test/kucultme_test.py`.

## 5. Çalışma kuralları (Kübra'nın tercihleri)
1. **Hiçbir değişiklik onay olmadan canlıya alınmaz.** Önce önizleme (ekran görüntüsü, gerekirse /onizleme/ test sürümü), sonra "yayına al".
2. Değişiklikler `onizleme` dalında yapılır, onaydan sonra `main`e alınır.
3. Her değişiklik kadın ve erkek versiyonuna birlikte uygulanır. Erkek metinlerinde Türkçe eklere dikkat edilir (fidanlık → fidanlığın, fidanlığına; ağaçların).
4. Yayından önce bütün sayfalar otomatik test edilir: 390 ve 320 px, JS hatası, taşma, ES2017.
5. Metin ya da ayet değişince **Namaz Bahçesi Metinler.xlsx** de güncellenir.
6. Yanıtlar Türkçe ve sade olmalı. Yapılan iş ve ne yapacağı adım adım anlatılmalı.

## 6. Trafik eşiği ve uyarı kuralı (Kübra'nın isteği, 28 Kasım 2026)
GitHub Pages güvenlik başlıklarını (HSTS, CSP başlığı, frame-ancestors vb.) sunucudan göndermeye izin vermiyor; bir kısmı sayfa içinde meta etiketle karşılanıyor. Trafik büyüyünce önüne Cloudflare (ücretsiz) konması önerilecek. **Aşağıdakilerden biri görülürse Kübra'yı hemen uyar:**
- Günlük tekil aktif kullanıcı (GoatCounter "aktif" olayı) **1.000'i** geçerse ya da aylık sayfa görüntüleme **100.000'e** yaklaşırsa.
- Kısa sürede açıklanamayan sıçrama (bot ya da saldırı belirtisi), iletişim formunda spam ya da Web3Forms aylık 250 mesaj sınırına yaklaşma.
- GitHub Pages'ten bant genişliği / kullanım uyarısı (aylık ~100 GB yumuşak sınır).
Her çalışma oturumunun başında GoatCounter'a bakılır (giriş Kübra'da; panel herkese açık değil).

## 7. Bekleyen işler (29 Kasım 2026)
- [x] 28 Kasım 2026'da yayına alındı: tanıtım ekranları, yaprak yağmuru, bahçe paylaşma görseli, erkek versiyonu düzeltmeleri, WhatsApp bölümünün kaldırılması (sw v7).
- [x] 5 Aralık 2026 (yayın): Bugün ekranı ve tipografi düzenlemesi. (1) Veri sayıları Nunito, eşit genişlikli rakam (gün sayacı, Bahçem istatistikleri, zikirmatik); başlıklarda Cormorant kalır ama düz rakam (lining-nums). Kural: başlık = Cormorant, ölçülen sayı = Nunito. (2) Gün sayacı '20/40 gün' (boşluksuz, 'gün' ekli); ≤360 px'de sayı ve çiçek küçülür, farz/rekat satırı '·'dan bölünür. (3) 'Tesbih çek' artık gri, altı çizili yazı link (.tlink); tesbihe farz sonrası çıkan mesajdan da gidilir. (4) Çiçekli üst şerit (#miniF): büyük çiçek menünün altına kayınca menünün altında küçük çiçek + gün + farz şeridi çıkar (IntersectionObserver), işaretlemede çiçek orada açılır; diğer sekmelerde gizli. (5) Kadın ve kız çocuk: kılınan namaz işareti --tik:#bf5f86 (yumuşak gül; beyaz tik 4,0:1, zemin 3,2:1). Mürdüm ve yeşil alternatifleri reddedildi (sayfa bütünlüğü). (6) Arapça yazı boyutu (A−/A+) Dualar'dan Ayarlar'a taşındı ('Arapça yazı boyutu' kartı, Uygulama'nın altında, Besmele önizlemeli); kayıtlı boyut (K+'_ar') korunur, 20–40 px. Yazı kopyalama: metin kopyalama hiç kapatılmadı; sadece düğme/menü seçimi ve link önizlemesi kapalı (karar bekliyor). SW: kadın v21, erkek v21, minik bahçem v4, minik fidanım v4 (kök v11 değişmedi). tam_test artık 194 kontrol.
- [x] 1 Aralık 2026 (üçüncü yayın): Dualar'ın anlam metinlerinde "Hz. Muhammed (s.a.v.)" (Ettehiyyâtü, Salli, Bârik). Arapça okunuşlar ("Muhammeden", "Muhammedin") bilerek değiştirilmedi. SW: kadın v20, erkek v20, minik bahçem v3, minik fidanım v3 (kök v11 değişmedi).
- [x] 1 Aralık 2026 (ikinci yayın): büyütmeyi geri alma ("Son eklenen 40 günü kaldır"). SW: kadın v19, erkek v19, minik bahçem v2, minik fidanım v2 (kök v11 değişmedi).
- [x] 1 Aralık 2026 yayını: çocuk sürümleri (Minik Bahçem /cocuk/kiz/, Minik Fidanım /cocuk/erkek/), seçim ekranında çocuk kartları, Rehber'de Nasıl kılınır (resimli, PNG kaydet), Ayarlar yeni sırası, erkek Android rehber resmi. SW: kök v11, kadın v18, erkek v18, minik bahçem v1, minik fidanım v1.
- [x] 28 Kasım 2026'da yayına alındı: resimli ana ekrana ekleme anlatımı, güncel iPhone/Android adımları (sw v8).
- [x] 28 Kasım 2026'da yayına alındı: yerel yazı tipleri, durak işaretli Diyanet sure metinleri, tek Arapça yazı tipi, Âyete'l-Kürsî ve Salli/Bârik Diyanet metni (sw kok v3, kadın v9, erkek v9).
- [x] 28 Kasım 2026: SEO 1a (başlık/açıklama/WhatsApp kartı/JSON-LD; sw kok v4, kadın v10, erkek v10) ve 1b (sitemap, robots, 404, notlar siteden çıkarıldı) yayında.
- [x] 28 Kasım 2026: Search Console doğrulandı, sitemap gönderildi (ilk gün "Getirilemedi" görünüyordu, birkaç gün içinde tekrar bakılacak). 1c veri tasarrufu yayında (sw kok v5, kadın v11, erkek v11).
- [x] 28 Kasım 2026: 1d güvenlik etiketleri ve Bahçem "Sünnetler ve vitir" yüzdesi düzeltmesi (9 yerine gerçek kalem sayısı, 8) yayında (sw kok v7, kadın v13, erkek v13).
- [x] 28 Kasım 2026: "sure" → "sûre" (tüm görünen metinler, WhatsApp kartları og-*-2.jpg), Tesbihat'ta 33 taneli tesbih görseli, zikir etiketi yükseklik düzeltmesi (`.ok` sınıf çakışması), tanıtımın 3. ekranında tesbih görseli yayında (sw kok v8, kadın v15, erkek v15).
- [x] 28 Kasım 2026: iPhone'da uygulama içi linklere uzun basınca açılan Safari önizlemesi kapatıldı (`-webkit-touch-callout:none`; dış linklerde açık) (sw kok v9, kadın v16, erkek v16).
- [x] 28 Kasım 2026: Seçim ekranında "Neler var?" sade liste oldu (kutusuz, ince çizgi simgeli; önceki kutular tıklanabilir sanılıyordu) (sw kok v10). Önizlemede siyah şerit kaldırıldı, sıfırlama Ayarlar'da.
- [x] 29 Kasım 2026: emilkowalski/skills (mobile-native, break-ui) düzeltmeleri yayında: mesajlarda ve selamlamada sadece ilk ad; paylaşım görselinde uzun isim küçülür/kısalır, toplam çiçek (ağaç) sayısı yazar; kamp 20'den az çiçekle biterse kutlama yerine sakin kart, rozet/✓ için en az 20 çiçek; theme-color sayfa rengiyle aynı; dokunma vurgusu kapalı, düğmelere basınca hafif küçülme. Özel gün mesajı tek metin oldu: "Özel gününü işaretledin. Bu gün kampı bozmaz, dilersen dua ve zikirle gününü güzelleştirebilirsin [İsim]." (sw kok v10, kadın v17, erkek v17).
- [x] 29 Kasım 2026: Seçim ekranı 4. maddedeki "dokunmatik zikirmatik" ifadesi Kübra'nın kararıyla böyle kalıyor.
- [ ] SEO sıradakiler: 2. aşama dualar/sureler/rehber/tesbihat için ayrı statik sayfalar, isteğe bağlı İngilizce tanıtım sayfası, isteğe bağlı notları gizli depoya taşımak.
- [ ] **Koyu tema (sonra çalışılacak, Kübra'nın kararı 28 Kasım 2026):** Samsung Internet, telefon koyu moddayken sitenin renklerini kendisi koyulaştırıyor ("light only" ayarını dikkate almıyor; Samsung'a göre geliştirici tarafında kapatma yolu yok, site kendi koyu temasını sunarsa onunki uygulanıyor). Plan: önce tek sayfada basit koyu tema ile Samsung telefonda deneme, işe yararsa pembe/yeşil paletleri, çizimleri ve tesbihi koyu zemin için tasarlama; Ayarlar'a Açık / Koyu / Telefona göre seçeneği.
- [ ] Kunut dualarına durak işaretleri: 29 Kasım 2026'da Kübra "şimdilik böyle kalsın" dedi (durak işareti yok). İleride istenirse Diyanet Namaz Portalı esas alınır.
- [x] GitHub "Enforce HTTPS" açık (28 Kasım 2026 kontrol edildi: http ve www adresleri https://namazbahcesi.com adresine yönleniyor).
- [ ] Tasarım yönü kararı (A / B / C ya da karışım).
- [ ] Arapça metinleri ve erkek duruşlarını bir hocaya kontrol ettir.
- [ ] Fikir aşamasında: haftalık özet, uygulamaya (App Store / Play) dönüştürme. Bunun için gizlilik ve destek sayfaları gerekecek.
