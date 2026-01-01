# Domain Sniper v1.0 - Çok İzlekli Alan Adı Sorgulayıcı

Domain Sniper, Python ve CustomTkinter ile geliştirilmiş, modern arayüze sahip hızlı bir domain müsaitlik kontrol aracıdır.

![Ekran Görüntüsü](img/ss.png)

## Özellikler

- **Hızlı Sorgulama:** Multi-thread (çok izlekli) yapısı sayesinde yüzlerce domaini saniyeler içinde kontrol eder.
- **Modern Arayüz:** Karanlık mod destekli, kullanıcı dostu tasarım.
- **Zeki Kontrol:** Önce hızlı DNS kontrolü yapar, ardından detaylı WHOIS sorgusu ile doğrular.
- **Sonuçları Kaydet:** Boşta olan veya dolu olan domain listelerini `.txt` olarak dışa aktarabilir.

## Kurulum ve Çalıştırma

1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

2. Uygulamayı başlatın:
   ```bash
   python main.py
   ```

## Kullanım

1. Sol taraftaki listeye domainleri her satıra bir tane gelecek şekilde ekleyin.
2. **"Hızlı Sorgulamayı Başlat"** butonuna basın.
3. Sonuçları sağ taraftaki panellerden takip edebilir ve isterseniz kaydedebilirsiniz.
