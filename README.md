# Spotistats

Lager statistikk fra Spotify-spillelister.

Bruker [Spotipy](https://github.com/plamere/spotipy) som wrapper rundt Spotify-API-et.

## Oppsett

Krever Python 3.

```
uv venv .venv
uv pip install -r requirements.txt
```

Uten `uv`: `python3 -m venv .venv`, `source .venv/bin/activate` og `pip install -r requirements.txt`.

### Miljøvariabler

Kjør `cp .env.example .env` og fyll inn verdiene i [.env](.env).

| Variabel | Beskrivelse |
| --- | --- |
| `SPOTIPY_CLIENT_ID` | Client ID fra Spotify |
| `SPOTIPY_CLIENT_SECRET` | Client secret fra Spotify |
| `PLAYLIST_ID_<år>` | ID-en til spillelisten for et år, for eksempel `PLAYLIST_ID_2025`. Legg til én linje per år. |

For å få credentials: gå til [Spotify developer dashboard](https://developer.spotify.com/dashboard/), logg inn og lag en ny app.
Les mer om Spotify-autentisering [her](https://developer.spotify.com/documentation/general/guides/authorization/).

## Kjøre

Kjør fra `src`-mappen:

```
cd src
../.venv/bin/python main.py          # alle årene som finnes i .env
../.venv/bin/python main.py 2025     # bare ett år
../.venv/bin/python main.py 2024 2025
```

## Output

Resultatet skrives til `out/<år>/`:

| Fil | Innhold |
| --- | --- |
| `artister.json` | Antall sanger per artist, sortert synkende |
| `album.json` | Antall sanger per album, sortert synkende |
| `sjangre.json` | Sjangre for alle artister og for unike artister |
| `topp_artister.png` | Artister med flere enn 3 sanger |
| `topp_album.png` | Album med flere enn 3 sanger |
| `unike_sjangre.png`, `alle_sjangre.png` | Topp 10 sjangre |

Eksisterende filer for samme år blir overskrevet.

Appen er laget for Spotifys topp 100-lister og leser bare de første 100 sporene i en spilleliste. Lengre lister blir ikke regnet med i sin helhet.