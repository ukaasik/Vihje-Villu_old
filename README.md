# Vihje-Villu

Mobiilibrauseris töötav arvamismäng. Mängija skännib kaardilt QR-koodi, rakendus tuvastab selle järgi tegelase (seda ei näidata), **Vihje Villu** annab ühe juhusliku vihje korraga (nt „Müts on olemas“, „Kindaid pole“) ning lõpuks pakub mängija, kes see oli, ja näeb õiget vastust.

Rakendus on **üks staatiline HTML-fail**. Serveripoolset koodi, andmebaasi ega sisselogimist pole.

Kuidas faile GitHubi üles laadida: vaata **JUHEND-GITHUB.md**.

## Sisu

```
JUHEND-GITHUB.md      ← samm-sammuline juhend GitHubi üleslaadimiseks
index.html            ← VALMIS RAKENDUS. Ainult seda faili on vaja serverisse panna.
build.py              ← ehitab index.html-i allikatest uuesti (Python 3.8+, lisateeke pole vaja)
src/template.html     ← rakenduse kood ja kujundus (HTML + CSS + JS ühes failis)
data/game.json        ← mängu andmed: nimi, aadress, 12 tunnust, 16 tegelast
assets/logo.png       ← mängu pilt avalehel
assets/tegelased/     ← tegelaste avatarid (failinimes kaardi kood)
assets/tunnused/      ← tunnuste pildid, mida Villu vihje juures näitab
qr/00-ava-mang.png    ← QR-kood, mis avab mängu (sisaldab game.json → url)
qr/XXXX.png           ← tegelaskaartide QR-koodid (sisu kujul LEV-XXXX)
```

## Paigaldamine

`index.html` on täiesti iseseisev (pildid on base64-na sees, ~2,5 MB). Sobib iga staatiline veebimajutus:

| Variant | Kuidas |
|---|---|
| **Suvaline veebiserver** (nginx, Apache, IIS) | Kopeeri `index.html` veebijuurkausta. |
| **GitHub Pages** | Repo → Settings → Pages → Source: *Deploy from a branch*, haru `main`, kaust `/ (root)`. |
| **Netlify / Vercel / Cloudflare Pages** | Ühenda repo, build-käsku pole vaja, publish directory `/`. |

### Nõuded

- **HTTPS on kohustuslik.** Brauserid lubavad kaamerat (QR-skänner) ainult turvalises kontekstis (`https://` või `localhost`). Ilma selleta saab koodi sisestada ainult käsitsi.
- Kui serveril on `Permissions-Policy` päis, peab see lubama kaamerat samalt päritolult: `camera=(self)`.
- Rakendus laadib brauseris kaks välist ressurssi:
  - Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`) — fondid; kui blokeeritud, kasutatakse süsteemifonti.
  - jsQR (`cdn.jsdelivr.net`) — QR-dekooder brauseritele, kus puudub sisseehitatud `BarcodeDetector` (nt iOS Safari). **Vajalik skänneri tööks.**
  - qrcodejs (`cdnjs.cloudflare.com`) — kasutatakse ainult Claude'i haldusvaates QR-lehe genereerimiseks; avalikus versioonis ei lähe vaja.

  Kui organisatsioonis on range CSP või väline võrk piiratud, laadi need teegid alla, pane serverisse ja muuda `src/template.html` alguses `<script src>` viited kohalikeks. Näidis-CSP praeguse seisuga:

  ```
  Content-Security-Policy: default-src 'self'; script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net https://cdnjs.cloudflare.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src 'self' data: blob:; media-src 'self' blob:
  ```

### nginx näide

```nginx
server {
    listen 443 ssl http2;
    server_name vihjevillu.example.ee;
    root /var/www/vihje-villu;
    index index.html;

    add_header Permissions-Policy "camera=(self)" always;
    gzip on;
    gzip_types text/html;          # index.html pakib ~25% väiksemaks

    location = /index.html { add_header Cache-Control "no-cache"; }
}
```

## Sisu muutmine

### A. Claude'i haldusvaates (mängu omanik)
Tegelasi, pilte ja tunnuseid hallatakse Claude'i lehel (avalehel nupp „Halda mängu“, nähtav ainult omanikule). Pärast „Salvesta ja avalda“ → „Laadi alla index.html“ asenda repos `index.html` ja tee commit. Haldusosa avalikus versioonis ei paista ega tööta (see tugineb Claude'i keskkonnale).

### B. Otse repos (IT)
1. Muuda `data/game.json` ja/või asenda pildid kaustas `assets/`.
2. Käivita `python3 build.py` → tekib uus `index.html`.
3. Commit ja deploy.

`data/game.json` väljad:

| Väli | Tähendus |
|---|---|
| `nimi` | Mängu nimi (avaleht, lehe pealkiri) |
| `url` | Avaliku mängu aadress (avamise QR-koodi sisu) |
| `logo` | Avalehe pildi tee; tühi = sisseehitatud joonistus |
| `traits[]` | Tunnused: `n` nimi, `e` emoji (kui pilti pole), `img` pilt, `jah` / `ei` Villu lause kummalgi juhul |
| `chars[]` | Tegelased: `kood` (QR-is `LEV-<kood>`), `nimi`, `img` avatar, `t` tunnuste rida (`1` = on, `0` = pole, samas järjekorras kui `traits`) |

**Ära muuda olemasolevaid `kood` väärtusi** — need on prinditud kaartidel. Kahel tegelasel ei tohiks olla sama `t` väärtus, muidu ei saa neid eristada.

### Kui muudad avaliku aadressi
Uuenda `data/game.json` → `url`, ehita uuesti ja genereeri uus `qr/00-ava-mang.png` (või prindi QR-leht Claude'i haldusvaatest). Tegelaskaartide QR-koodid aadressist ei sõltu.

## Tehniline kokkuvõte

- Puhas HTML/CSS/JavaScript, ilma raamistikuta ja ilma build-tööriistata (build.py ainult põimib andmed ja pildid malli sisse).
- QR-skänner: `getUserMedia` + `BarcodeDetector` (Chrome/Android), varuvariandina jsQR.
- Andmeid ei salvestata ega saadeta kuhugi; kõik toimub mängija brauseris.
- Toetab heledat ja tumedat teemat, mobiili (iOS Safari, Android Chrome) ja töölaua brausereid.
