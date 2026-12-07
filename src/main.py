import sys
from spotipySetup import init_spotipy
from stats import generate_stats


def main():
    years = [int(arg) for arg in sys.argv[1:]]
    sp = init_spotipy()
    generate_stats(sp, years)


main()
