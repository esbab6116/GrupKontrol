# GrupKontrol 5.2

GrupKontrol, Roblox’un herkese açık grup bilgilerini Windows’ta kontrol eder. Sahibi görünmeyen, katılıma açık, en az bir üyesi bulunan ve kilitli olarak işaretlenmemiş ilk grupta durur. Grubun bağlantısını, üye sayısını ve kontrol zamanını **Adaylar.html** dosyasına ekler.

[**Windows için ZIP indir**](https://github.com/esbab6116/GrupKontrol/releases/download/v5.2/GrupKontrol-5.2.zip) · [Sürüm notları](https://github.com/esbab6116/GrupKontrol/releases/tag/v5.2) · [Sorun bildir](https://github.com/esbab6116/GrupKontrol/issues)

> [!NOTE]
> **Aday** ifadesi, grubun kontrol anında bu koşulları sağladığını gösterir. Grubun devralınabileceğini garanti etmez. Araç Roblox hesabına giriş yapmaz, gruplara katılmaz ve sahiplik işlemi yapmaz.

## Windows’ta kurulum

1. [Python 3’ü Windows için indir](https://www.python.org/downloads/windows/) ve kur. Python 3.11 veya daha yeni bir sürüm önerilir. Kurucu **Add python.exe to PATH** seçeneğini gösterirse işaretle.
2. [GrupKontrol-5.2.zip](https://github.com/esbab6116/GrupKontrol/releases/download/v5.2/GrupKontrol-5.2.zip) dosyasını indir. Dosyaya sağ tıkla ve **Tümünü ayıkla** seçeneğini kullan. Belgeler altında yazma iznin olan bir klasör seç.
3. Ayıkladığın klasörde `Baslat.cmd` ve `gruplar.py` dosyalarının yan yana olduğunu kontrol et. **Baslat.cmd** dosyasına çift tıkla.

İnternet bağlantısı gerekir. Program yalnızca Python’un standart kütüphanesini kullanır. Ek paket kurmana, Roblox parolanı veya çerezlerini paylaşmana gerek yoktur.

<details>
<summary>PowerShell ile çalıştırma</summary>

Dosyaların bulunduğu klasörde PowerShell’i aç. Aşağıdaki ilk komut Python sürümünü gösterir, ikincisi programı başlatır.

```powershell
python --version
python -I -X utf8 .\gruplar.py
```

Bilgisayarında Python başlatıcısı varsa `python` yerine `py -3` kullanabilirsin. `Baslat.cmd` önce Blender 5.3’ün varsayılan kurulumundaki Python’u arar. Bulamazsa `python` komutunu kullanır. Blender kurman gerekmez.

</details>

## İlk çalıştırma

- **Başlangıç** — Kayıt yoksa ilk kontrol `1000000 - 1000099` aralığından başlar. Program kimlikleri 100’lük gruplar hâlinde kontrol eder. Ayrıntı sorgularından önce ve sonraki gruba geçerken 6–7 saniye bekler.
- **Sonuç** — İlk adayda tarama durur ve yerel rapor varsayılan tarayıcıda açılır. Sonraki çalıştırmalarda yeni sonuçlar aynı raporun sonuna eklenir.
- **Durdurma** — Konsol penceresinde **Ctrl+C** tuşlarına bas. Tekrar başlattığında program son kaydedilen konumdan devam eder. Ekrandaki sayaçlar her oturumda sıfırlanır.

## Dosyalar nerede?

`Baslat.cmd` ile başlattığında aşağıdaki dosyalar programın bulunduğu klasörde, ihtiyaç duyuldukça oluşturulur.

| Dosya | Ne işe yarar? |
| --- | --- |
| `Adaylar.html` | İlk sonuçla birlikte oluşur. Önceki sonuçlara bakmak için çift tıkla. |
| `siradaki.txt` | Bir sonraki kontrolün başlayacağı grup kimliğini saklar. |
| `siradaki-yedek.txt` | Ana kayda yazılamadığında ilerlemeyi saklar. İki geçerli kayıt varsa büyük olan kullanılır. |
| `bekleme.json` | Roblox’un istek sınırına ulaşıldığında bekleme süresini ve tekrar sayısını saklar. |
| `tarama.lock` | Aynı klasörde iki taramanın eş zamanlı çalışmasını önler. |

## Sık karşılaşılan sorunlar

| Durum | Ne yapabilirsin? |
| --- | --- |
| Python bulunamadı | Yeni bir PowerShell penceresinde `python --version` veya `py -3 --version` komutunu dene. Çalışan komutla yukarıdaki PowerShell adımlarını uygula. |
| HTTP 429 | Roblox istekleri geçici olarak sınırladı. Program bekleme süresini gösterir ve aynı sorguyu otomatik olarak tekrar dener. Pencereyi açık bırakabilirsin. |
| Rapor açılmadı | Konsolda **Aday bulundu** mesajı varsa klasördeki `Adaylar.html` dosyasını aç. Henüz sonuç yoksa rapor oluşmaz. |
| Dosya erişim hatası | ZIP’i yazma iznin olan bir klasöre tamamen ayıkla. Aynı klasörde başka bir tarama açıksa önce onu durdur. |

Bu bağımsız projenin Roblox ile resmî bir bağlantısı yoktur. Kullanırken [Roblox Kullanım Koşulları](https://en.help.roblox.com/hc/en-us/articles/115004647846-Roblox-Terms-of-Use) ve hizmetin istek sınırlarına uy.
