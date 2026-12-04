"""Baut fallturm-offline.html: fallturm.html mit eingebauter Three.js-Bibliothek.

Die Offline-Datei braucht kein Internet. Aufruf (im Ordner Schwerelosigkeit):

    python3 offline_bauen.py pfad/zu/three.module.min.js

three.module.min.js (Version 0.170.0) gibt es z. B. mit `npm pack three@0.170.0`
im Ordner package/build/.
"""
import base64
import pathlib
import sys

hier = pathlib.Path(__file__).resolve().parent
three = pathlib.Path(sys.argv[1]).read_bytes()
seite = (hier / "fallturm.html").read_text(encoding="utf-8")

b64 = base64.b64encode(three).decode("ascii")
lader = (
    '<script type="text/plain" id="three-b64">' + b64 + "</script>\n"
    "<script>{const s=atob(document.getElementById('three-b64').textContent);"
    "const u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);"
    "window.THREE_LOCAL=URL.createObjectURL(new Blob([u],{type:'text/javascript'}));}</script>\n"
)
marke = '<script type="module">'
assert seite.count(marke) == 1
seite = seite.replace(marke, lader + marke)
(hier / "fallturm-offline.html").write_text(seite, encoding="utf-8")
print("fallturm-offline.html geschrieben,", len(seite) // 1024, "KB")
