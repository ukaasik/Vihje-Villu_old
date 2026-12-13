#!/usr/bin/env python3
"""Ehitab mängu valmis faili index.html.

Loeb:  src/template.html  (mängu kood ja kujundus)
       data/game.json     (nimi, tunnused, tegelased, viited piltidele)
       assets/...         (pildid)
Kirjutab: index.html      (üks iseseisev fail, pildid on sees)

Kasutus:  python3 build.py
Vajab ainult Pythonit (3.8+), lisateeke pole vaja.
"""
import base64, json, mimetypes, pathlib

ROOT = pathlib.Path(__file__).resolve().parent
mimetypes.add_type("image/svg+xml", ".svg")
mimetypes.add_type("image/webp", ".webp")


def inline(rel):
    """Asendab pildi faili tee data-URI-ga. Tühi väärtus jääb tühjaks."""
    if not rel:
        return ""
    if rel.startswith("data:"):
        return rel
    p = ROOT / rel
    mt = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
    return f"data:{mt};base64," + base64.b64encode(p.read_bytes()).decode()


def main():
    tpl = (ROOT / "src" / "template.html").read_text(encoding="utf-8")
    data = json.loads((ROOT / "data" / "game.json").read_text(encoding="utf-8"))

    data["logo"] = inline(data.get("logo", ""))
    for t in data["traits"]:
        t["img"] = inline(t.get("img", ""))
    for c in data["chars"]:
        c["img"] = inline(c.get("img", ""))
        if len(c["t"]) != len(data["traits"]):
            raise SystemExit(f"Tegelasel {c['nimi']} on {len(c['t'])} tunnust, peab olema {len(data['traits'])}.")

    codes = [c["kood"] for c in data["chars"]]
    if len(set(codes)) != len(codes):
        raise SystemExit("Tegelaste koodid peavad olema unikaalsed.")

    self_b64 = base64.b64encode(tpl.encode("utf-8")).decode()
    js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    out = tpl.replace("__DATA__", js, 1).replace("__SELF__", self_b64, 1)
    (ROOT / "index.html").write_text(out, encoding="utf-8")
    print(f"index.html valmis ({len(out) / 1e6:.1f} MB), {len(data['chars'])} tegelast, {len(data['traits'])} tunnust.")


if __name__ == "__main__":
    main()
