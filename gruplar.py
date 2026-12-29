import json, time, webbrowser
from pathlib import Path
from html import escape
from urllib.request import urlopen
from urllib.error import HTTPError
from datetime import datetime

from http.client import HTTPException
from email.utils import parsedate_to_datetime

import math, random
sinir=Path("bekleme.json")

def bekleme():
    if not sinir.exists():
        return 0
    son,adet=json.loads(sinir.read_text())
    kalan=math.ceil(son-time.time())
    if kalan>0:
        print(f"Tarama bekliyor. Sonraki deneme {datetime.fromtimestamp(son):%d.%m %H:%M:%S} ({kalan} saniye).",flush=True)
        time.sleep(kalan)
    return adet

def sure_sec(deger, yedek):
    deger=(deger or "").strip()
    if deger.isascii() and deger.isdigit():
        return max(1,int(deger))
    try:
        return max(1, math.ceil(parsedate_to_datetime(deger).timestamp()-time.time()))
    except (TypeError,ValueError,OverflowError,OSError):
        return yedek

def oku(yol):
    adet=bekleme()
    bekle=10
    while True:
        try:
            with urlopen("https://groups.roblox.com/"+yol,timeout=15) as yanit:
                veri=json.loads(yanit.read())
        except HTTPError as e:
            if e.code not in (408,429) and e.code<500:
                raise
            neden=f"Roblox HTTP {e.code}"
            retry=e.headers.get("Retry-After","")
            e.close()
            if e.code==429:
                adet+=1
                sure=sure_sec(retry,min(600,60*2**min(adet-1,4)))
                sure=max(sure,random.randint(6,7))
                if adet>=2:
                    sure=max(sure,min(1800,15*2**min(adet-2,7)))
                print(f"HTTP 429 · Üst üste {adet} kez. Roblox Retry-After = {retry or 'belirtilmedi'}")
                try:
                    yaz(sinir,json.dumps([time.time()+sure,adet]))
                except OSError:
                    print("Bekleme dosyası yazılamadı. Bekleniyor (saniye)",sure)
                    time.sleep(sure)
                    continue
                print("Kapatmana gerek yok. Bekleme bitince aynı sorgu otomatik tekrarlanacak.")
                bekleme()
                continue
            sure=max(bekle,sure_sec(retry,bekle))
        except (OSError,HTTPException,ValueError) as e:
            neden=f"Bağlantı veya yanıt sorunu ({e})"
            sure=bekle
        else:
            if adet:
                try:
                    sinir.unlink(missing_ok=True)
                except OSError:
                    pass
                print("Roblox yanıt verdi. Tarama devam ediyor.")
            return veri
        print(f"{neden}. Aynı sorgu {sure} saniye sonra tekrar denenecek.",flush=True)
        time.sleep(sure)
        bekle=min(300,bekle*2)

import tempfile, msvcrt

def yaz(dosya,metin):
    for deneme in range(4):
        tmp=None
        try:
            with tempfile.NamedTemporaryFile(mode="w",encoding="ascii",dir=dosya.parent,delete=False) as f:
                tmp=Path(f.name)
                f.write(metin)
            tmp.replace(dosya)
            return
        except PermissionError:
            if deneme==3:
                raise
            time.sleep(0.25*(2**deneme))
        finally:
            if tmp:
                try:
                    tmp.unlink(missing_ok=True)
                except OSError:
                    pass

def baslangic(durum):
    konum=[]
    for p in (durum,durum.with_name("siradaki-yedek.txt")):
        try:
            n=int(p.read_text(encoding="utf-8-sig").strip())
            if n>0:
                konum.append(n)
        except FileNotFoundError:
            pass
        except (OSError,ValueError):
            print(p,"okunamadı. Diğer kayıt kontrol ediliyor.")
    return max(konum,default=1000000)

def ilerle(durum,n):
    try:
        yaz(durum,str(n))
    except OSError:
        try:
            yaz(durum.with_name("siradaki-yedek.txt"),str(n))
            print("Ana kayıt kullanılamıyor. Konum yedeğe kaydedildi.",n)
        except OSError as hata:
            print("Konum diske yazılamadı. Tarama sürüyor. Kapatırsan son kayıtlı yere dönülür.",n,hata)

from collections import Counter

def degerlendir(g,i):
    if g.get("id")!=i:
        return "belirsiz"
    if g.get("isLocked") is True:
        return "kilitli"
    if "owner" not in g:
        return "belirsiz"
    if g["owner"] is not None:
        return "sahipli"
    if g.get("publicEntryAllowed") is False:
        return "kapalı"
    if g.get("memberCount")==0:
        return "boş"
    if g.get("publicEntryAllowed") is True and (g.get("memberCount") or 0)>0 and not g.get("isLocked"):
        return "aday"
    return "belirsiz"

def ozet(c,kalan):
    elenen=sum(c[k] for k in ("kilitli","kapalı","boş","sahipli"))
    print(f"Bu oturum   Kayıt {c['kayıt']} | Sahipsiz {c['sahipsiz']} | Kilitli {c['kilitli']} | Elenen {elenen}")
    print(f"Aday {c['aday']} | Belirsiz {c['belirsiz']} | Bu pakette ayrıntı bekleyen {kalan}",flush=True)

def tara(n, kaydet, durum):
    c=Counter()
    print("Kilitli gruplar elenenlere dahildir. Sahipsiz sayısı ayrıntılarda doğrulananları gösterir.")
    while True:
        print(f"Kontrol ediliyor   {n} - {n+99}",flush=True)
        grup=oku("v2/groups?groupIds="+",".join(map(str,range(n,n+100))))["data"]
        c["kayıt"]+=len(grup)
        liste=sorted({int(x["id"]) for x in grup if x.get("owner") is None})
        c["sahipli"]+=sum(x.get("owner") is not None for x in grup)
        ozet(c,len(liste))
        for j,i in enumerate(liste):
            print(f"Ayrıntı {j+1}/{len(liste)} · Grup {i}",flush=True)
            time.sleep(random.randint(6,7))
            try:
                g=oku(f"v1/groups/{i}")
            except HTTPError as e:
                if e.code not in (400,404):
                    raise
                g={}
            sonuc=degerlendir(g,i)
            if g.get("id")==i and g.get("owner",False) is None:
                c["sahipsiz"]+=1
            c[sonuc]+=1
            print(i,"·",sonuc)
            ozet(c,len(liste)-j-1)
            if sonuc=="aday":
                kaydet(g)
                ilerle(durum,i+1)
                return
            ilerle(durum,i+1)
        n+=100
        ilerle(durum,n)
        time.sleep(random.randint(6,7))

def main():
    durum=Path("siradaki.txt")
    ilk=baslangic(durum)
    cikti=Path("Adaylar.html").resolve()
    print("ROBLOX   /   Grup kontrolü 5.2 · Otomatik devam (6–7 sn)\nİlk aday bulunduğunda tarama durur. Durdurmak için Ctrl+C.")
    def kaydet(g):
        link=f'https://www.roblox.com/communities/{int(g["id"])}'
        print("Aday bulundu",link,flush=True)
        with cikti.open("a",encoding="utf-8") as f:
            if f.tell()==0:
                f.write('<!doctype html><meta charset=utf-8><title>Grup adayları</title><style>body{font:17px Segoe UI;background:#101a2a;color:#eef5ff;max-width:800px;margin:5% auto;padding:22px}a{color:#69e3ca}p{border-top:1px solid #435266;padding:16px 0}</style><h1>Roblox · Grup adayları</h1>Kontrol anında sahibi görünmeyen, katılıma açık gruplar. Devralma durumunu Roblox üzerinden kontrol et.')
            f.write(f'<p><a href="{link}">{escape(g["name"])}</a> · {int(g["memberCount"])} üye · {datetime.now():%d.%m.%Y %H:%M}</p>')
        bulunan.append(link)
    bulunan=[]

    try:
        tara(ilk,kaydet,durum)
    except KeyboardInterrupt:
        print("Durduruldu.")
    except (OSError,RuntimeError,ValueError,KeyError,TypeError) as e:
        print("Tarama tamamlanamadı.",e)
        print("Son kayıtlı konum korundu.")
    print("Bu turdaki aday sayısı",len(bulunan))
    if bulunan:
        print("Bağlantılar Adaylar.html dosyasında.")
        webbrowser.open(cikti.as_uri())
    print("Tekrar açıldığında kayıtlı numaradan devam edilir.")

def calistir():
    with open("tarama.lock","a+b") as kilit:
        kilit.seek(0)
        try:
            msvcrt.locking(kilit.fileno(),msvcrt.LK_NBLCK,1)
        except OSError:
            print("Bu klasörde tarama zaten açık veya kilit alınamadı. İkinci tarama başlatılmadı.")
            return
        main()

if __name__=="__main__":
    try:
        calistir()
    except OSError as hata:
        print("Dosya erişim sorunu. ZIP dosyasını yazılabilir bir klasöre ayıkla.",hata)
