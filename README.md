# Meme Generator

Web aplikacija za kreiranje vlastitih memova pomoću Python Flask okvira i Pillow biblioteke.

## Funkcionalnosti

- Upload slike putem web obrasca.
- Unos gornjeg i donjeg teksta.
- Automatsko dodavanje teksta na sliku.
- Prikaz generisanog mema u browseru.
- Preuzimanje generisanog mema.

## Korištene tehnologije

- Python 3.12
- Flask
- Pillow
- HTML5
- CSS3
- Docker

## Pokretanje aplikacije pomoću Dockera

Izgradnja Docker slike:

```bash
docker build -t meme-generator .
```

Pokretanje kontejnera:

```bash
docker run -d -p 5000:5000 --name meme-app meme-generator
```

Provjera kontejnera:

```bash
docker ps
```

Aplikacija je dostupna na:

http://localhost:5000

## Zaustavljanje kontejnera

```bash
docker stop meme-app
```

Uklanjanje kontejnera:

```bash
docker rm meme-app
```
