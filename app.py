import os
from flask import Flask, render_template, request
from PIL import Image, ImageDraw, ImageFont
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Folder u kojem se čuvaju generisani memovi
UPLOAD_FOLDER = "static/memes"

# Dozvoljeni formati slika
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Provjera da li je format slike dozvoljen
def dozvoljena_datoteka(ime):
    return "." in ime and ime.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# Dodavanje teksta na sliku
def generisi_meme(putanja, gornji_tekst, donji_tekst):
    slika = Image.open(putanja).convert("RGB")
    sirina, visina = slika.size

    crtac = ImageDraw.Draw(slika)

    # Učitavanje fonta
    velicina = max(20, sirina // 12)

    try:
        font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            velicina
        )
    except OSError:
        font = ImageFont.load_default()

    # Funkcija za ispis teksta sa crnim obrubom
    def ispisi_tekst(tekst, y):
        if not tekst:
            return

        granice = crtac.textbbox((0, 0), tekst, font=font)
        sirina_teksta = granice[2] - granice[0]
        x = (sirina - sirina_teksta) // 2

        crtac.text(
            (x, y),
            tekst,
            font=font,
            fill="white",
            stroke_width=max(2, velicina // 15),
            stroke_fill="black"
        )

    # Ispis gornjeg i donjeg teksta
    ispisi_tekst(gornji_tekst.upper(), 20)
    ispisi_tekst(donji_tekst.upper(), visina - velicina - 30)

    return slika


# Početna stranica
@app.route("/", methods=["GET", "POST"])
def index():
    meme_putanja = None
    greska = None

    if request.method == "POST":
        datoteka = request.files.get("slika")
        gornji_tekst = request.form.get("gornji_tekst", "").strip()
        donji_tekst = request.form.get("donji_tekst", "").strip()

        if not datoteka or datoteka.filename == "":
            greska = "Morate odabrati sliku."

        elif not dozvoljena_datoteka(datoteka.filename):
            greska = "Podržani formati su PNG, JPG, JPEG i WEBP."

        else:
            ime = secure_filename(datoteka.filename)
            originalna_putanja = os.path.join(
                app.config["UPLOAD_FOLDER"], ime
            )

            datoteka.save(originalna_putanja)

            meme = generisi_meme(
                originalna_putanja,
                gornji_tekst,
                donji_tekst
            )

            ime_mema = "meme_" + ime.rsplit(".", 1)[0] + ".png"
            puna_putanja = os.path.join(
                app.config["UPLOAD_FOLDER"], ime_mema
            )

            meme.save(puna_putanja)
            meme_putanja = ime_mema

    return render_template(
        "index.html",
        meme_putanja=meme_putanja,
        greska=greska
    )


if __name__ == "__main__":
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
