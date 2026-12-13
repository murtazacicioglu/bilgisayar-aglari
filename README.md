# Bilgisayar Ağları | Öğrenci Rehberi

**Bursa Uludağ Üniversitesi · Bilgisayar Mühendisliği · Doç. Dr. Murtaza Cicioğlu**

Dersi bir web sayfasının nasıl açıldığından başlayarak, o isteği taşıyan protokollere doğru katman katman inceleyeceğiz. Her çalışmada aynı sıra: **önce tahmin et, sonra çalıştır veya paketi incele, en son farkı açıkla.**

## İlk 15 dakika

1. [Haftalık çalışma rotasına](HAFTALIK.md) bakın.
2. Bu depoyu GitHub’dan **Code → Download ZIP** ile indirin ve içindeki klasörde terminal açın.
3. Python 3.10+ ile aşağıdaki ilk deneyi çalıştırın. Ek paket, yönetici yetkisi ve deney sırasında internet gerekmez.

```sh
python lab.py gecikme
python -m unittest -v
```

Windows’ta `python` komutu bulunmazsa `py -3`, Linux/macOS’ta `python3` kullanın. Resmî teslim tarihleri, notlandırma ve duyurular için **UKEY’deki ders sayfasını** esas alın.

| Uygulama | Soru | Başlangıç |
|---|---|---|
| Gecikme | Bağlantı hızı ve yayılma gecikmesi sonucu nasıl etkiler? | `python lab.py gecikme` |
| IPv4 iletimi | Aynı hedefle birden fazla rota eşleşirse hangisi seçilir? | `python lab.py iletim 10.1.2.7` |
| Yönlendirme | Bir bağlantının maliyeti artarsa en kısa yol değişir mi? | `python lab.py rota` |
| TCP zaman aşımı | Aynı ortalama RTT, neden farklı ham RTO üretebilir? | [Ayrı deney: tcp-rto-lab](https://github.com/murtazacicioglu/tcp-rto-lab) |
| Wireshark | HTTP, DNS ve TCP’yi paket düzeyinde nasıl ayırt ederiz? | [Wireshark çalışma yönergesi](LAB.md#wireshark--paket-okuma) |

[Laboratuvar dosyası](LAB.md) her uygulama için tahmin, deney ve yorum soruları ile [kısa rapor şablonunu](LAB.md#kısa-rapor-şablonu) içerir. [Testler](test_lab.py) hesapların ve örnek komutların doğru çalıştığını kontrol eder; laboratuvar yorumlarının yerine geçmez.

## Ana kaynak

James F. Kurose ve Keith W. Ross, [*Computer Networking: A Top-Down Approach*, 9. baskı](https://gaia.cs.umass.edu/kurose_ross/). Yazarların [video anlatımları](https://gaia.cs.umass.edu/kurose_ross/lectures.php), [konu kontrolleri](https://gaia.cs.umass.edu/kurose_ross/knowledgechecks/), [etkileşimli alıştırmaları](https://gaia.cs.umass.edu/kurose_ross/interactive/) ve [Wireshark laboratuvarları](https://gaia.cs.umass.edu/kurose_ross/wireshark.php) kendi sitelerindedir. Kitap, slayt ve çözüm dosyaları burada yeniden yayımlanmaz; bu depodaki Python uygulamaları ve Türkçe yönergeler özgün ders desteğidir.
