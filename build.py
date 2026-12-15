"""Monta o site em ./public e gera a imagem de prévia (og.png) e o ícone (icone.png).
Roda na Vercel a cada publicação. Não precisa mexer aqui para trocar sabores."""
import hashlib, os, shutil, urllib.request
from PIL import Image, ImageDraw, ImageFont

OUT = "public"
ARQUIVOS = ["index.html", "styles.css", "app.js", "dados.js", "fundo.js", "topo.js"]
PASTAS = ["fotos"]
# Fontes fixadas numa versão (commit) do repositório do Google e conferidas pelo SHA-256,
# para o build nunca usar um arquivo diferente do esperado.
BASE = "https://raw.githubusercontent.com/google/fonts/eb20e9cf19d97cf579fa3867d729d4222d6c59e1/ofl/"
FONTES = {
    "Figtree.ttf": (BASE + "figtree/Figtree%5Bwght%5D.ttf", "26ad3db9b31ff7dde67a91ff515d022d2f495cd506590699cf264f0bfe6fb714"),
}
CARVAO = (45, 41, 40); AMARELO = (246, 195, 28)

os.makedirs(OUT, exist_ok=True)
for a in ARQUIVOS:
    shutil.copy(a, os.path.join(OUT, a))
for p in PASTAS:
    if os.path.isdir(p):
        shutil.copytree(p, os.path.join(OUT, p), dirs_exist_ok=True)

os.makedirs("/tmp/fontes", exist_ok=True)
def sha256(caminho):
    with open(caminho, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


for nome, (url, esperado) in FONTES.items():
    destino = "/tmp/fontes/" + nome
    if not os.path.exists(destino) or sha256(destino) != esperado:
        urllib.request.urlretrieve(url, destino)
    if sha256(destino) != esperado:
        os.remove(destino)
        raise SystemExit(f"Fonte {nome} não confere com o SHA-256 esperado; build interrompido.")
SANS = "/tmp/fontes/Figtree.ttf"


def fonte(path, tam, peso):
    f = ImageFont.truetype(path, tam)
    f.set_variation_by_axes([peso])
    return f


LOGO = Image.open("fotos/logo-selo.png").convert("RGBA")
LOGO = LOGO.crop(LOGO.getbbox())  # tira a folga transparente em volta do selo

# ---------- og.png (1200x630) ----------
W, H = 1200, 630
X = 2
og = Image.new("RGB", (W * X, H * X), AMARELO)
lg = LOGO.resize((640 * X, round(640 * X * LOGO.height / LOGO.width)), Image.LANCZOS)
og.paste(lg, (W * X // 2 - lg.width // 2, 70 * X), lg)
d = ImageDraw.Draw(og)
f = fonte(SANS, 34 * X, 600)
d.text((W * X // 2, 545 * X), "Picolés, sorvetes, taças, açaí e café", font=f, fill=CARVAO, anchor="mm")
og = og.resize((W, H), Image.LANCZOS)
og.save(os.path.join(OUT, "og.png"), optimize=True)

# ---------- icone.png (180x180, tela inicial do celular) ----------
ic = Image.new("RGB", (180, 180), AMARELO)
lg = LOGO.resize((164, round(164 * LOGO.height / LOGO.width)), Image.LANCZOS)
ic.paste(lg, (8, 90 - lg.height // 2), lg)
ic.save(os.path.join(OUT, "icone.png"), optimize=True)

print("site montado em", OUT, "com fotos, og.png e icone.png")
