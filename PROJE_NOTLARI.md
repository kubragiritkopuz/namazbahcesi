# Namaz Bahçesi – Proje Notları

> Bu dosya projenin "kimlik kartı"dır. Yeni bir çalışmaya başlarken önce bu dosya okunur.
> Son güncelleme: 28 Kasım 2026 · Sahibi: Kübra (GitHub: kubragiritkopuz)

## 1. Uygulama nedir?
Beş vakit namazı düzenli kılma alışkanlığı kazanmak isteyenler için günlük namaz takip uygulaması. Kişi her vakit için farz, sünnet ve vitri işaretler. Her tamamlanan gün bahçede bir çiçek (kadın) ya da fidanlıkta bir ağaç (erkek) olarak büyür. Temel kurgu 40 günlük kamptır, istenirse +40 gün büyütülür.

- **Kadın versiyonu:** Namaz Bahçem (pembe, çiçekli) – `/kadin/`
- **Erkek versiyonu:** Namaz Fidanım (yeşil, fidanlı) – `/erkek/`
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
| İstatistik | https://namazbahcem.goatcounter.com | Çerezsiz, kimliksiz sayaç |
| İletişim formu | Web3Forms, form "Namaz Bahçesi - Bize Ulaşın" | Mesajlar namazbahcesi@gmail.com adresine gelir. Ücretsiz: ayda 250 mesaj. Erişim anahtarı kodda (herkese açık olması sorun değil). |
| Metin listesi | Masaüstü › Namaz Bahçesi › Namaz Bahçesi Metinler.xlsx | Günün ayetleri, bütün motivasyon cümleleri ve tanıtım ekranı metinleri |
| Test sürümü | https://namazbahcesi.com/onizleme/ | Ayrı veri (oniz_ önekli), sayaç yok, noindex, "Sıfırla" düğmesi var |
| Tasarım yönleri | Claude Design tuvali: "Namaz Bahçesi – Tasarım Yönleri" | A Çini Bahçesi, B Suluboya Defter, C Gece ve Hilal. Karar sonraya bırakıldı. |

## 3. Teknik yapı
- Sunucu, veritabanı ve kullanıcı hesabı yok. Her şey tek HTML dosyalarında (`index.html`, `kadin/index.html`, `erkek/index.html`).
- Veriler sadece kullanıcının telefonunda (`localStorage`) tutulur:
  - `namazBahcem40_v1` (kadın), `namazFidanim40_v1` (erkek): `{name, start, days:{tarih:{sabah_f:1,…, ozel, c, t}}, len}`
  - `namazSecim`, `namazTanitim_kadin/erkek`, `namazAktif_kadin/erkek`, `namazTasindi`
- **Yedek kodu:** Ayarlar'da kopyala / geri yükle (base64 JSON). Telefon değişince veri bununla taşınır.
- **iPhone notu:** Ana ekrana eklenen simge kendi hafızasını kullanır. Eski github.io simgeleri her açılışta yeni adrese yönlenir.
- **Çevrimdışı:** Her bölümün kendi `sw.js`'i var (önbellek adları: `namaz-takibi-kok-vN`, `namaz-bahcem-kadin-vN`, `namaz-fidanim-vN`). **Her yayında ilgili sürüm numarası 1 artırılır.** Her sw yalnızca kendi önekli önbelleğini temizler.
- **Eski Safari uyumu:** Kod ES2017'yi aşmamalı (`??` ve `?.` yasak). Kod blokları `(function(){ … })()` içinde olmalı, çıplak `{ … }` blok kullanılmamalı (iOS 16'da "Can't find variable" hatası veriyordu). Yüklenemezse sarı uyarı kutusu teknik hatayı gösterir.
- **Sayaç olayları (GoatCounter):** Sayfalar kadin/… ve erkek/… önekiyle sayılır. Olaylar:
  - Kamp: kamp-basladi, gun-tamamlandi, tam-gun, kamp-bitti, bahce-tamamlandi, bahce-buyutuldu
  - Kullanım: mesaj-gonderildi, yedek-alindi, yeni-kamp, secim-kadin, secim-erkek
  - Günlük aktiflik: aktif, aktif-gun-N, aktif-bitti, aktif-ozel-gun
  - Tanıtım ve paylaşım: tanitim-bitti, tanitim-atlandi, bahce-paylasildi
- Tek kullanıcıyı izleyen kimlik numarası **kullanılmaz** (gizlilik sözü).

## 4. İçerik kararları
- Fıkıh: Hanefi mezhebi. Kaynaklar: Diyanet Namaz İlmihali, İlmihal I, Diyanet Kur'an Meali, Din İşleri Yüksek Kurulu. Kaynaklar Ayarlar sayfasının altında.
- Dualar (9), sureler (Fâtiha + Fil'den Nâs'a 10 sure), tesbihat ve zikirmatik var. Mealler Diyanet esas alınarak sadeleştirildi.
- Rekatlar: Sabah 4 · Öğle 10 · İkindi 8 · Akşam 5 · Yatsı 13 = 40.
- Erkek versiyonunda cuma günü öğle kartı "Cuma · cemaatle" olur (4+2+4). Kadın versiyonunda "Özel gün" düğmesi var: seriyi bozmaz, kamp bir gün uzar.
- Günün ayetleri Kübra'nın verdiği meal metinleridir (10 ayet, sırayla döner). Paylaşım görselinde 150 karakteri aşanların yerine İnşirâh 5 kullanılır.
- Sadece açık tema (koyu tema kaldırıldı).
- İlk açılışta 4 tanıtım ekranı çıkar (Atla düğmesi var). 5 vakit farz ya da 40 rekat tamamlanınca yaprak yağmuru olur. Bahçem/Fidanlığım sayfasında "paylaş" düğmesi 1080×1350 görsel üretir.
- Telefonuna Kaydet sayfasında WhatsApp bölümü yok (kaldırıldı). iPhone adımları yeni Safari'ye göre (≡ → Paylaş → Daha Fazla → Ana Ekrana Ekle), Android adımları Chrome 150'ye göre (⋮ → "Yükle ve kısayol oluştur" → Yükle → Yükle). Her bölümde "Resimli anlatımı göster" linki var: `ana-ekran-iphone.jpg` (pembe) ve `ana-ekran-android.jpg` (yeşil), iki versiyonda da aynı görseller. Kaynak PNG'ler masaüstündeki klasörde. iOS ya da Chrome menüsü değişirse metin ve görsel birlikte güncellenir.
- Arapça metinler ve erkek duruşları bir hocaya kontrol ettirilmeli (açık iş).

## 5. Çalışma kuralları (Kübra'nın tercihleri)
1. **Hiçbir değişiklik onay olmadan canlıya alınmaz.** Önce önizleme (ekran görüntüsü, gerekirse /onizleme/ test sürümü), sonra "yayına al".
2. Değişiklikler `onizleme` dalında yapılır, onaydan sonra `main`e alınır.
3. Her değişiklik kadın ve erkek versiyonuna birlikte uygulanır. Erkek metinlerinde Türkçe eklere dikkat edilir (fidanlık → fidanlığın, fidanlığına; ağaçların).
4. Yayından önce bütün sayfalar otomatik test edilir: 390 ve 320 px, JS hatası, taşma, ES2017.
5. Metin ya da ayet değişince **Namaz Bahçesi Metinler.xlsx** de güncellenir.
6. Yanıtlar Türkçe ve sade olmalı. Yapılan iş ve ne yapacağı adım adım anlatılmalı.

## 6. Bekleyen işler (28 Kasım 2026, akşam)
- [x] 28 Kasım 2026'da yayına alındı: tanıtım ekranları, yaprak yağmuru, bahçe paylaşma görseli, erkek versiyonu düzeltmeleri, WhatsApp bölümünün kaldırılması (sw v7).
- [x] 28 Kasım 2026'da yayına alındı: resimli ana ekrana ekleme anlatımı, güncel iPhone/Android adımları (sw v8).
- [ ] GitHub'da "Enforce HTTPS" kutusunu işaretle (sertifika hazır olunca).
- [ ] Tasarım yönü kararı (A / B / C ya da karışım).
- [ ] Arapça metinleri ve erkek duruşlarını bir hocaya kontrol ettir.
- [ ] Fikir aşamasında: haftalık özet, uygulamaya (App Store / Play) dönüştürme. Bunun için gizlilik ve destek sayfaları gerekecek.
