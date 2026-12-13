Ad Soyad: Christa Merveille SHIMA

Öğrenci Numara: 25360859261

Görsel Veri Temsili ve Piksel Sanatı

Python PPM Piksel Sanatı Oluşturucu – Dokümantasyon

1. Genel Bakış
Bu program, piksel sanatı görüntüsü oluşturur ve bunu bir PPM dosyası (.ppm) olarak kaydeder. Kullanıcı bir desen seçer, görüntü boyutunu ve RGB renklerini girer ve program, GIMP, IrfanView veya XnView gibi bir görüntüleyici programında açılabilecek tamamen renkli bir görüntü dosyası yazar.

Mevcut Desenler
Seçenek
Desen
İstenen Renkler
1
Kalp
Kalp rengi, arka plan rengi
2
Renkli bayrak
2 ila 10 şerit rengi
3
İki renk arasında gradyan
Başlangıç ​​rengi ve bitiş rengi
2. PPM Dosya Formatı
PPM (Portable Pixmap), en basit görüntü formatlarından biridir. Burada kullanılan sürüm, her şeyi düz metin olarak saklayan P3'tür. Dosya şu şekilde görünür:
P3
4 2
255
255 0 0 0 255 0 0 0 255 255 255 255
0 0 0 128 128 128 255 255 0 0 255 255
• 1. Satır: P3, bunun "düz metin renkli görüntü" olduğunu açıklar.
• 2. Satır: Piksel cinsinden genişlik ve yükseklik.

• 3. Satır: 255, her renk kanalının maksimum değeridir.

• Kalan satırlar: Her piksel için üç sayı (Kırmızı, Yeşil, Mavi, her biri 0-255 arası), soldan sağa ve yukarıdan aşağıya doğru okunur.

Dosya düz metin olduğu için, sayıları incelemek üzere Not Defteri'nde de açılabilir.
3. Program Nasıl Çalıştırılır
1. Komut dosyasını herhangi bir .py dosya adı ile kaydedin.
2. PyCharm'da Çalıştır düğmesini kullanarak python ile çalıştırın.

3. PyCharm'daki Çalıştır Penceresinde soruları yanıtlayın.

4. Komut dosyasının klasöründe görünen .ppm dosyasını bir resim görüntüleyici ile açın.
Programın sorduğu sorular
1. Desen seçimi (1-3)
2. Piksel cinsinden görüntü genişliği ve yüksekliği
3. Desene bağlı olarak renkler
4. Şerit veya gradyan yönü (yatay veya dikey).

5. Her piksel için büyütme faktörü.

6. Çıktı dosya adını girin veya adın değişmemesini istiyorsanız sadece Enter tuşuna basın.

4. Program yapısı
Kod, üç fonksiyon grubuna ve bunları birbirine bağlayan bir main() fonksiyonuna ayrılmıştır.

4.1 Giriş yardımcı fonksiyonları
Bu fonksiyonlar, kullanıcı geçerli bir şey yazana kadar sormaya devam eder, böylece programın geri kalanı aldığı değerlere güvenebilir.
`ask_int(prompt, minimum, maximum, default)` Metni okur ve `int()` ile dönüştürür. Dönüştürme başarısız olursa veya sayı izin verilen aralığın dışındaysa, bir mesaj yazdırır ve tekrar sorar. Kullanıcı sadece Enter tuşuna basarsa ve varsayılan bir değer varsa, varsayılan değer döndürülür.

`ask_color(prompt)` 255 0 0 veya 255,0,0 gibi bir renk okur. Virgüller boşluklarla değiştirilir, metin parçalara ayrılır ve fonksiyon, tam olarak üç tam sayı olup olmadığını ve her birinin 0 ile 255 arasında olup olmadığını kontrol eder. Bir demet (r, g, b) döndürür.

`ask_choice(prompt, options)` `h` veya `v` gibi harf cevapları için kullanılır. Cevap izin verilen seçeneklerden biri olana kadar tekrarlanır.

4.2 Desen fonksiyonları
Her desen fonksiyonu, görüntüyü 2 boyutlu bir piksel listesi olarak döndürür: her satırın (r, g, b) demetlerinden oluşan bir liste olduğu bir satır listesi. Örneğin, pixels[y][x], y satırındaki, x sütunundaki pikselin rengidir. Görüntüyü önce bellekte tutmak, dosyaya yazmaktan ayrı tutmak, her desenin yalnızca her pikselin rengine karar vermesi gerektiği anlamına gelir.
heart(width, height, heart_color, background) Matematiksel kalp eğrisini kullanarak bir kalp çizer:
(x² + y² − 1)³ − x²·y³ ≤ 0
Bir piksel, konumu için bu eşitsizlik doğruysa kalp rengiyle boyanır, aksi takdirde arka plan rengini alır. Formülü kullanmak için, her piksel konumu (px, py) matematiksel koordinatlara dönüştürülür:
• Konum, pikselin ortası kullanılacak şekilde px + 0,5 ve py + 0,5 kullanılarak görüntünün merkezinden ölçülür.

• Genişlik ve yüksekliğin küçüğü olan boyut için k = 1,3 / (boyut / 2) ölçek faktörü uygulanır. Bu, kalbin kare olmayan boyutlarda bile görüntünün içine gerilmeden sığmasını sağlar.
• Y değeri ters çevrilir (görüntüler satırları aşağı doğru sayar, matematik yukarı doğru sayar) ve kalp dikey olarak ortalanmış görünecek şekilde 0,13 kaydırılır.
şeritler (genişlik, yükseklik, renkler, yatay) Görüntüyü her renk için bir tane olmak üzere eşit şeritlere böler. Yatay şeritler için şerit indeksi y * n // yükseklik'tir, burada n renk sayısıdır. Dikey şeritler için x * n // genişlik kullanılır. Tam sayı bölme (//) indeksin her zaman 0 ile n - 1 arasında kalmasını sağlar.
geçiş (genişlik, yükseklik, renk1, renk2, yatay) Renk1'den renk2'ye yumuşak bir geçiş sağlar. Her piksel için, 0 ile 1 arasında bir t değeri, pikselin görüntüde ne kadar uzakta olduğunu gösterir (yatay geçişler için x'e veya dikey geçişler için y'ye bağlı olarak). Her renk kanalı daha sonra doğrusal enterpolasyon ile hesaplanır:
değer = başlangıç ​​+ (bitiş - başlangıç) * t
Sonuç tam sayıya yuvarlanır. Genişlik veya yükseklik 1 ise, sıfıra bölmeyi önlemek için t 0 olarak ayarlanır.

4.3 Dosya yazma
write_ppm(dosyaadı, piksel, ölçek) Bu fonksiyon dosyayı oluşturur. Şunları yapar:
1. Son genişliği ve yüksekliği hesaplar (ızgara boyutu çarpılarak)
