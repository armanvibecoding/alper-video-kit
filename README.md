# Alper Bora videosu — düzenleme kiti (Claude için)

Bu depo bir Claude oturumu için hazırlandı. Kullanıcın "şu saniyedeki şunu değiştir" dediğinde bu depoyla
saniyeyi bloğa çevirir, bloğun HTML/JS kaynağını düzenler, yalnız o bloğu render eder, son videoda o aralığı
aynı hız oranıyla değiştirir ve kalite kapılarından geçirirsin.

## Önce oku (sırayla)
1. `README-CLAUDE.md` — iş akışı, komutlar, tuzaklar
2. `CALISMA-GUNLUGU.md` — v1→v9c ne yapıldı, neden, hangi hatalar yapıldı (tekrarlama)
3. `edit/arastirma/hf/V9-YON.md` §6 — görsel-söz kuralı (alakasız görsel yok: köpek/bebek/çocuk vb.)

## Büyük dosyalar (git'te değil, Releases'ta)
```
gh release download v9c -R armanvibecoding/alper-video-kit -D edit/
```
| Dosya | Ne | Nereye koy |
|---|---|---|
| `AlperBoraCom3-v9c-hf.mp4` | Teslim edilen son video (11:41, 1920x1080) | `edit/` |
| `AlperBoraCom3-final-sansurlu.mp4` | Kurgunun kaynağı (taban kayıt, sansürlü) | `edit/` |
| `AlperBoraCom3-hevc.mov` | Ham ekran+kamera kaydı (HEVC, ALAC, kare sayısı korunmuş) | istediğin yer |
| `SHA256SUMS` | Doğrulama | `shasum -a 256 -c` |

## Gerekenler
macOS/Linux, ffmpeg+ffprobe, Node 20+ (`npx hyperframes`), Python 3.10+. Betiklerdeki eski mutlak yollar
(`/Users/...`, `/private/tmp/...`) README-CLAUDE.md'deki değişkenlerle değiştirilir.

## Kural
Her değişiklikten sonra `edit/arastirma/hf/v6/kapilar_v9c.sh` koşulur; kırma testi tutmayan kapı ölçülmemiş sayılır.
Ses değiştiyse teslimden önce bir insana/Gemini'ye dinletilir (Claude sesi duyamaz).
