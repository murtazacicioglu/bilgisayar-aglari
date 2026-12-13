# Laboratuvarlar

Her deneyde önce tahmininizi kaydedin. Çıktıyı gördükten sonra hangi varsayımın sonucu değiştirdiğini yazın. Aşağıdaki Python deneyleri yalnızca hesap yapar; ağ trafiği üretmez.

## 1 · Gecikme ve darboğaz

Varsayılan paket 1.500 bayt; iki hat 10 ve 2 Mb/s, yayılma gecikmeleri 1 ve 4 ms. Yönlendirici, paketin tamamını almadan iletime başlamaz. Kuyruk ve işleme gecikmeleri yoktur.

- **Tahmin:** Önce her hat için paket bit sayısını hat hızına bölün. 1 Mb/s = 1.000.000 bit/s alın. Sonra yayılmayı ekleyin.
- **Çalıştır:** `python lab.py gecikme` (kontrol: tek paket uçtan uca **12,200 ms**, ideal uzun akış darboğazı **2 Mb/s**).
- **Değiştir:** `python lab.py gecikme --mbps 10 10 --yayilma-ms 1 4`, ardından `--bayt 3000` ile iki hattı yeniden karşılaştırın.
- **Yorum:** Paket boyutu değişince hangi terim değişiyor? Tek paket gecikmesi ile ardışık paketlerin aktarım hızı neden aynı ölçü değil?

## 2 · IPv4 ve en uzun önek

Varsayılan tablo: `10.0.0.0/8 → A`, `10.1.0.0/16 → B`, `10.1.2.0/24 → C`, `0.0.0.0/0 → dış`.

- **Tahmin:** `10.1.2.7`, `10.1.3.7` ve `192.0.2.10` için eşleşen tüm önekleri, sonra seçilen çıkışı yazın.
- **Çalıştır:** `python lab.py iletim 10.1.2.7` (kontrol: `/24 → C`).
- **Değiştir:** `python lab.py iletim 10.1.2.7 --girdi 10.0.0.0/8=A --girdi 10.1.0.0/16=B`. Aynı tabloyla `192.0.2.10` hedefini deneyin.
- **Yorum:** Varsayılan rota yoksa ne oluyor? Bu model eşit önek için alternatif çıkışları kabul etmez; gerçek ağda hangi ek bilgiler gerekebilir?

## 3 · En kısa yol

Çift yönlü örnek ağ: A–B=2, A–C=5, B–C=1, B–D=7, C–D=2. Dijkstra yalnızca negatif olmayan kenar maliyetlerini kullanır; gerçek yönlendirme protokollerinin tamamını modellemez.

- **Tahmin:** A’dan başlayıp her adımda kesinleşen düğümü ve geçici maliyetleri yazın.
- **Çalıştır:** `python lab.py rota` (kontrol: A → B → C → D, maliyet **5**).
- **Değiştir:** `python lab.py rota --bc 9`; sonra `python lab.py rota --kes BC` ile bağlantıyı tamamen kaldırın.
- **Yorum:** Bağlantının pahalılaşması ile kesilmesi kavramsal olarak nasıl ayrılır? Paketin ilk uğrağı hangi durumda değişti?
- **TCP uzantısı:** [TCP RTO deneyinde](https://github.com/murtazacicioglu/tcp-rto-lab) aynı ortalama RTT’ye sahip iki izi karşılaştırın; ham ve alt sınır uygulanmış RTO’yu ayrı yorumlayın.

## Wireshark · Paket okuma

[Yazarların Wireshark laboratuvar sayfasını](https://gaia.cs.umass.edu/kurose_ross/wireshark.php) kullanın. İlgili yönergede hazır iz veriliyorsa **önce hazır izi** tercih edin. Başkalarının trafiğini yakalamayın; kişisel veri içeren PCAP dosyalarını bu herkese açık olabilecek depoya yüklemeyin.

| İz | Wireshark görüntüleme filtresi | Kaydedilecek kanıt |
|---|---|---|
| HTTP | `http.request || http.response` | İstek yöntemi, durum kodu ve bir başlık. Düz HTTP izi kullanın; HTTPS içeriği şifreli olabilir. |
| DNS | `dns` | Soru adı/türü ve karşılık gelen yanıt. İşlem kimliği ile akışın yönünü birlikte kontrol edin. |
| TCP | `tcp.flags.syn == 1` | SYN ve SYN-ACK kareleri. Üçüncü ACK’yi doğrulamak için ilgili `tcp.stream` akışına geçin. |

Bunlar görüntüleme filtresidir, yakalama filtresi değildir. Rapora bütün iz yerine yalnızca gerekli kare numaralarını ve ilgili alanları yazın.

## Kısa rapor şablonu

1. **Soru ve tahmin:** Ne bekledim, neden?
2. **Yöntem:** Komut veya filtre, girdi/birim ve sürüm.
3. **Kanıt:** Bir küçük tablo, paket kare numaraları veya ölçüm çıktısı.
4. **Yorum:** Tahminim ne kadar tuttu, hangi varsayım sonucu etkiledi?
5. **Tekrar:** Sonucu değiştiren bir girdi ve etkisi.

Teslim kanalı ve tarih için ders duyurusunu izleyin. Açık GitHub issue veya pull request’ine kişisel bilgi, not ya da ödev teslimi koymayın.
