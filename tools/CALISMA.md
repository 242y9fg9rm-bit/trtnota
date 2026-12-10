# TRT Nota: çalışma notları (yeni oturumlar için)

Site: https://242y9fg9rm-bit.github.io/trtnota/  ·  Depo: 242y9fg9rm-bit/trtnota (GitHub Pages, main dalı, kök klasör)

## Yapı
- `index.html` eser listesi: arama (Türkçe harf istemez, çift harf teke iner, beş harften uzun kelimede bir harf hatasını bağışlar), makam düğmeleri, sıralama (varsayılan repertuar no, isteğe bağlı isim). `eser.html?no=N` tek eser sayfası.
- `akort/` Saz Akort akort aleti (sazakort deposundan kopya, 10 Aralık 2026). Bundan sonra akort aleti burada geliştirilir; eski sazakort sitesi olduğu gibi duruyor.
  Dinleme kipi: Normal (ilk hal, dokunulmadı) ve Yakın ses (gürültülü yer için): kapı son net tel sesinin tepesinin dörtte birine çıkar, tepe yavaş söner, yalnız net (clar < 0.12) ses kabul edilir, düzen seçiliyse seçili tellerden 150 centten uzak ses yok sayılır, nota değişimi için 5 kare istenir. Yapay sesle denendi (yakın La, uzak Mi); gerçek provada Mutlu deneyecek.
- `js/motor.js` ortak motor: çizim (abcjs 6.4.4, jsDelivr), ses (üç telli bağlama modeli, 53 koma), transpoze, yalnız ses transpozesi, çalışma kipleri (nota, ritim okuma, solfej), metronom, ölçü sayma, ölçü aralığı döngüsü.
- Yazdır / PDF: eser sayfasındaki düğme `buildPrint()` ile gizli `#printScore` kutusuna her dizeği ayrı svg olarak çizer (sayfa sonu dizeği bölmez), sonra tarayıcının yazdırma penceresini açar. Ekrandaki transpoze ve kip (nota, ritim, solfej) kağıda aynen çıkar. Baskı kuralları `css/site.css` sonunda; abcjs kutuya satır içi stil yazdığı için `!important` gerekli.
- `eserler/N.json` her eser için veri. `eserler/index.json` katalog: `python3 tools/katalog.py` üretir.
- `tools/eserler_yaz.py` bütün eser verilerinin kaynağı (No 4506 hariç, o elle yazılmış JSON). Yeni eser buraya eklenir, `YENI` listesine konur, sonra `python3 tools/eserler_yaz.py && python3 tools/katalog.py`. Betik her ölçünün süre toplamını denetler ve "HATA" yazar.
- HTML içindeki `?v=N` sürüm etiketi: motor, css ya da veri biçimi değişince artır (önbellek sorunu yaşandı).

## Eser veri biçimi
Alanlar: no, baslik, yore, kimden, derleyen, derlemeTarihi, notayaAlan, inceleme, usul, meter, vurus (tempo biriminin onaltılık sayısı: dörtlük 4, sekizlik 2, noktalı dörtlük 6), tempo, karar, donanim (örnek ["B{-2}"], ["F#","C#"]), lines (satır başına ölçü dizinleri), sira (isteğe bağlı çalma sırası; yoksa dönüş ve dolaplardan çıkarılır), metronom (usul bölünüşü, onaltılık: {"9/8":[6,4,4,4]}), gruplar, sozluk, onay (dinlenip onaylandıysa true; yoksa listede "kontrol bekliyor").

Ölçü: {pre, post, meter, volta, n}. pre "|:" ya da "[1"; post ":|", "||", "|]".

Nota dizgisi `n`: `Harf[#|b|n|{koma}]Oktav/süre[t][~][:söz1;söz2;...]`
- Süre onaltılık birimi: 4 dörtlük, 2 sekizlik, 1 onaltılık, .5 otuzikilik, 1.5 noktalı onaltılık. `t` üçleme, `~` bağ.
- `z/2` sus, `(E5)C5/2` çarpma, tek başına `,` kiriş ayırır (bir ölçüde virgül varsa kirişler yalnızca virgüllere göre kurulur).
- Notalar kağıtta yazıldığı gibi girilir: donanım ve ölçü içi değiştirici (aynı oktav) kendiliğinden uygulanır. Bekar için `n`.
- Söz: hece almayan nota bağlı çalınır ve bağ çizilir. `:_` söz yazmadan cümleyi ayırır. Yalnız 2. kıtada hece: `:;LE`.
- Donanımda komalı si bemol varsa düz yazılan fa diyez komalıdır (si bemol 2 ile fa diyez 3, si bemol 3 ile fa diyez 2). Açık koma: `F{+3}5`.

## Nota okuma yöntemi
1. PDF'i 300 dpi gri PNG'ye çevir (`pdftoppm -r 300 -png -gray`), 100 dpi önizlemeye bak.
2. `tools/okuma/serit_kes.py` dizek başına 1800 px şerit keser; ritmi şeritten oku.
3. `tools/okuma/nota_basi_bul.py` nota başlarının dizek konumunu verir; perdeleri bununla doğrula (kirişli yerlerde gürültülü, tam sayıya yakın olanlar gerçek nota).
4. Emin olunmayan yeri 2 kat büyütüp bak. Ölçü toplamı tutmuyorsa kiriş sayısını yeniden say.
5. Küçük yazılmış kıta varyantları ("2", "3", "4" işaretli): yalnız 1. kıtanın ritmi çalınır, sözler bütün kıtalar için yazılır.
6. Röpriz (segno): türkü bitince saz bölümüne dönülüp orada bitirilir (`sira` ile).
7. Yerelde `python3 -m http.server` ve `tools/okuma/test_ciz.py N` ile çiz, ekran görüntüsüne bak, sonra gönder.

## Mutlu'nun kararları
- Koma perdeleri gerçek perdesiyle çalınır, rakam ekranda görünür.
- Ses bağlama gibi ve bağlı çalınır (tek tezene, parmakla perde değişimi).
- Yanıtlar Türkçe, kelimeler arasında tire kullanılmaz.
- Kaynak repertukul.com olan eserlerde toplu çekme yapılmaz; dosyaları Mutlu yükler.
- Makam bilgisi: her eser işlenirken Repertükül'deki sayfasına (adres biçimi `BASLIK-NO`, alan "Makamsal Dizi") tek tek bakılır, `tools/makam.json` içine yazılır. Sitede "Repertükül'e göre" diye gösterilir, aramaya dahildir. Bulunamayanlar: No 2, 3, 9, 4506.

## Durum (10 Aralık 2026)
Sitede 19 eser: No 1 ile 15, 61, 98, 106, 4506. Hiçbiri henüz onaylanmadı (`onay` yok).
Son eklenen: No 106 Fidayda (Hüdayda), 91 ölçü, türkü ve oyun kısmı; makam Ferahnüma. Sıradaki: No 16 ve sonrası; PDF'leri Mutlu yükler.
Donanımda iki işaret olunca (No 12: si bemol 2 ve mi bemol) koma rakamı ilk işaretin üstüne yazılır (`komaMark` içinde `ust`).
Yöntem notları (No 106'dan): "%" ölçü tekrarı açık yazılır; söz ölçüsünün içindeki saz notalarına tek tek `:_` konur, yoksa bağ çizilir ve bağlı çalınır.
Açık sorular: No 5'te "TEK KA PI DAN" ölçüsündeki do bekar mı diyez mi; No 2'de çift saplı varyantlar; No 61, 98 ve 106 için tempo (kağıtta yok, 100 verildi); No 11'de nakaratın son üç ölçüsü (Can ile cânanı / Aşk ile pervane) kağıtta dönüş işareti olmadan iki söz satırıyla yazılı, şimdilik bir kez çalınıyor; No 12'de röprizde baştaki saz iki kez çalınıyor; No 106'da 2. kıtanın sözleri notanın altına yerleştirilmedi (sözlükte duruyor), "Böyle okunacak" örnek dizeği alınmadı, "bir kaç defa" bölümü iki kez çalınıyor, 53. ölçüde si bemol düz yazılı (oyun kısmındaki eşi 78. ölçüde si bemol 2).
Sırada bekleyen özellikler: dokunarak ritim vurma ve puanlama, mikrofonla solfej denetimi.
