import json
from pathlib import Path
import matplotlib.pyplot as plt
from utils.graph import save_graph_file

OUT_DIR = Path(__file__).resolve().parent.parent / "out"
SAMLET_DIR = OUT_DIR / "samlet"
ANTALL_TOPP = 6


def les_json(year, filnavn):
    with open(OUT_DIR / year / filnavn) as fil:
        return json.load(fil)


def les_alle_år():
    years = sorted(mappe.name for mappe in OUT_DIR.iterdir() if mappe.name.isdigit())
    artister = {year: les_json(year, "artister.json") for year in years}
    album = {year: les_json(year, "album.json") for year in years}
    # Andre element i sjangre.json er "Unike artister"
    sjangre = {year: {navn: antall for navn, antall in les_json(year, "sjangre.json")[1].items() if navn != "navn"}
               for year in years}
    return years, artister, album, sjangre


def linjegraf(years, serier, tittel, filnavn, ylabel):
    fig = plt.figure(figsize=(10, 6))
    for navn, verdier in serier.items():
        plt.plot(years, verdier, marker="o", label=navn)
    plt.title(tittel)
    plt.ylabel(ylabel)
    plt.legend(loc="center left", bbox_to_anchor=(1, 0.5))
    plt.tight_layout()
    save_graph_file(filnavn, SAMLET_DIR)
    plt.close(fig)


def topp_navn(per_år, antall):
    totalt = {}
    for year_dict in per_år.values():
        for navn, verdi in year_dict.items():
            totalt[navn] = totalt.get(navn, 0) + verdi
    return sorted(totalt, key=totalt.get, reverse=True)[:antall]


def serier_for_topp(years, per_år, antall):
    return {navn: [per_år[year].get(navn, 0) for year in years] for navn in topp_navn(per_år, antall)}


def main():
    years, artister, album, sjangre = les_alle_år()

    linjegraf(years,
              {"Unike artister": [len(artister[year]) for year in years],
               "Unike album": [len(album[year]) for year in years]},
              "Spredning per år", "spredning.png", "Antall")

    linjegraf(years, serier_for_topp(years, artister, ANTALL_TOPP),
              f"Antall sanger for topp {ANTALL_TOPP} artister totalt", "artister_over_tid.png", "Sanger")

    linjegraf(years, serier_for_topp(years, sjangre, ANTALL_TOPP),
              f"Topp {ANTALL_TOPP} sjangre totalt (unike artister)", "sjangre_over_tid.png", "Antall artister")

    overlapp = [len(set(artister[forrige]) & set(artister[neste])) for forrige, neste in zip(years, years[1:])]
    linjegraf(years[1:], {"Felles artister med året før": overlapp},
              "Overlapp i artister fra året før", "overlapp.png", "Antall artister")


main()
