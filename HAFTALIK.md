# 14 haftalık çalışma rotası

Bu sıra öğrenciye çalışma rehberi olarak önerilir. Ders takvimi, ara sınav ve teslim tarihleri UKEY’de ilan edilir. Bölüm numaraları [Kurose–Ross 9. baskının yazar sitesindeki konu dizinine](https://gaia.cs.umass.edu/kurose_ross/knowledgechecks/) göredir.

| Hafta | Kitap bölümü | Odak | Hafta sonunda yapabilmelisin |
|---:|---:|---|---|
| 1 | 1 | İnternet, uç sistem, çekirdek, katmanlar | Bir isteği uygulamadan fiziksel bağlantıya kadar çiz. |
| 2 | 1 | Paket anahtarlama, iletim ve yayılım gecikmesi | Bayt/bit ve ms/s birimlerini ayır; [gecikme deneyini](LAB.md#1--gecikme-ve-darboğaz) yorumla. |
| 3 | 2 | HTTP, bağlantılar ve önbellek | İstek satırı, durum kodu ve başlığı ayırt et; 200 ve 304’ü karşılaştır. |
| 4 | 2 | DNS, istemci/sunucu ve soket fikri | Özyinelemeli çözümleyici ve yetkili sunucunun rolünü çiz. |
| 5 | 3 | Çoklama, UDP ve güvenilir aktarım ilkeleri | Kayıp veri ile kayıp ACK için iki zaman çizelgesi çiz. |
| 6 | 3 | TCP bağlantısı, sıra numarası, ACK, RTT/RTO | ACK’nin hangi baytı beklediğini ve RTO’nun hangi durumda devreye girdiğini açıkla. |
| 7 | 3 | TCP akış ve tıkanıklık kontrolü | Alıcının ilan ettiği pencereyle tıkanıklık penceresini ayırt et. |
| 8 | 1–3 | Birleştirme ve tekrar | Bir web isteğini DNS çözümünden TCP aktarımına kadar paketlerle anlat. |
| 9 | 4 | Veri düzlemi, IPv4, CIDR ve NAT | [İletim tablosunda](LAB.md#2--ipv4-ve-en-uzun-önek) en uzun eşleşen öneki seç. |
| 10 | 5 | Kontrol düzlemi, bağlantı durumu ve Dijkstra | [Maliyet değişince](LAB.md#3--en-kısa-yol) seçilen yolu yeniden hesapla. |
| 11 | 5 | Mesafe vektörü, OSPF ve BGP’ye giriş | En kısa yol maliyetiyle alanlar arası ilke tercihini ayırt et. |
| 12 | 6 | Ethernet, MAC, ARP, anahtar öğrenmesi | Aynı IP hedefine giderken ilk Ethernet çerçevesinin MAC hedefini belirle. |
| 13 | 7 | Wi‑Fi, ortam erişimi ve hareketlilik | Paylaşılan ortamda erişim ile kablolu anahtarlamayı karşılaştır. |
| 14 | 8 | TLS, güvenlik ilkeleri ve bütünleşik tekrar | Gizlilik, bütünlük ve kimlik doğrulamayı bir HTTPS bağlantısıyla ilişkilendir. |

Her hafta için: **bir çizim, bir hesap/iz ve bir açıklama.** Dersten önce ilgili [konu kontrolünü](https://gaia.cs.umass.edu/kurose_ross/knowledgechecks/) deneyin; sonra yanıtınızı bir paket izi veya ölçümle destekleyin.
