# Kuidas mäng GitHubi laadida

Programmeerimist ega käsurida pole vaja, kõik käib brauseris.

## 1. Loo GitHubi konto (kui veel pole)
Mine aadressile **github.com** ja vajuta **Sign up**. Kasutajanime valides mõtle, et see tuleb hiljem mängu aadressi sisse (nt `andrus` → `andrus.github.io/...`).

## 2. Loo uus repositoorium
1. Sisselogituna vajuta paremal üleval **+** → **New repository**.
2. **Repository name:** `vihje-villu`
3. Vali **Public** (GitHub Pages töötab tasuta ainult avaliku repoga) või **Private**, kui mäng läheb ainult IT-le edasi.
4. Ära märgi linnukesi (README, .gitignore, license) — need on ZIP-is juba olemas.
5. Vajuta **Create repository**.

## 3. Laadi failid üles
1. Paki **vihje-villu.zip** arvutis lahti. Tekib kaust `vihje-villu`.
2. Uue repo lehel vajuta lingil **uploading an existing file**.
3. Ava arvutis kaust `vihje-villu`, vali **kogu selle sisu** (Ctrl+A) ja lohista brauserisse. Lohista kausta *sisu*, mitte kausta ennast — siis jäävad alamkaustad (assets, data, qr, src) õigesti paika.
4. Oota, kuni kõik failid on üles laaditud (~60 faili).
5. All lahtrisse **Commit changes** kirjuta nt „Esimene versioon“ ja vajuta **Commit changes**.

> Peidetud fail `.gitignore` ei pruugi lohistamisel kaasa tulla. See pole oluline.

## 4. (Valikuline) Pane mäng GitHubis avalikult tööle
1. Repo lehel vajuta **Settings** → vasakul **Pages**.
2. **Source:** *Deploy from a branch*. **Branch:** `main`, kaust `/ (root)`. Vajuta **Save**.
3. Paari minuti pärast ilmub samale lehele aadress, nt `https://andrus.github.io/vihje-villu/`.

Kui jääd Netlify juurde, pole seda sammu vaja. Kui hakkad kasutama GitHubi aadressi, muuda Claude'i haldusvaates väli **„Mängu aadress“** ja prindi mängu avamise QR-kood uuesti (tegelaskaartide koodid jäävad samaks).

## 5. Hiljem uuenduste tegemine
1. Claude'i haldusvaates: **Salvesta ja avalda** → **Laadi alla index.html**.
2. GitHubis ava repo → **Add file** → **Upload files**.
3. Lohista uus `index.html` sinna ja vajuta **Commit changes**. Vana fail asendatakse.

GitHub Pages uueneb mõne minutiga ise. Netlify kasutamisel lohista sama fail ka Netlifysse (**Deploys**). Netlify saab ka GitHubiga ühendada (Netlify → *Add new site* → *Import an existing project* → GitHub), siis uueneb Netlify iga GitHubi muudatusega automaatselt.

## 6. IT-ga jagamine
- **Avalik repo:** saada IT-le lihtsalt repo link.
- **Privaatne repo:** repo → **Settings** → **Collaborators** → **Add people** ja lisa IT inimese GitHubi kasutajanimi või e-post.

Tehniline paigaldusjuhend on failis **README.md**.
