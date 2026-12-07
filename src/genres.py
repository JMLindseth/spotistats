from artists import artists_in_playlist, unique_artist_ids, all_artist_ids
from utils.dict_utils import sort_dict_desc
from utils.graph import bar_graph
from utils.json_utils import write_json


def save_genres(total_genres, unique_artist_genres, out_dir):
    sorted_genres_all = sort_dict_desc(total_genres)
    sorted_genres_unique = sort_dict_desc(unique_artist_genres)

    sorted_genres_all = {"navn": "Alle artister", **sorted_genres_all}
    sorted_genres_unique = {"navn": "Unike artister", **sorted_genres_unique}

    write_json(out_dir / "sjangre.json", [sorted_genres_all, sorted_genres_unique])


def genres_for_artist(sp, artist_id):
    artist_info = sp.artist(artist_id)
    return artist_info['genres']


def genres_from_artist_list(sp, artists):
    genre_dict = {}

    for i, artist in enumerate(artists):
        try:
            genre_list = genres_for_artist(sp, artist)
            for genre in genre_list:
                if genre in genre_dict:
                    genre_dict[genre] += 1
                else:
                    genre_dict[genre] = 1
            print(f"Behandlet artist {i+1}/{len(artists)}: {artist}")
        except Exception as e:
            print(f"Feil ved behandling av artist {artist}: {e}")

    return genre_dict


def genres(sp, songs, out_dir):
    artists = artists_in_playlist(songs)
    len(artists)

    all_artists = all_artist_ids(artists)
    print(all_artists)

    unique_artists = unique_artist_ids(artists)
    print(unique_artists)
    print(len(unique_artists))

    genres_for_all_artists = genres_from_artist_list(sp, all_artists)
    genres_for_unique_artists = genres_from_artist_list(sp, unique_artists)

    save_genres(genres_for_all_artists, genres_for_unique_artists, out_dir)

    return genres_for_all_artists, genres_for_unique_artists

def graph_genres(genres_dict, extra_text, filename, out_dir):
    sorted_desc = sort_dict_desc(genres_dict)
    top_10 = dict(list(sorted_desc.items())[0:10])
    bar_graph(top_10, "Topp 10 sjangre for unike artister", filename, extra_text, out_dir)


def genre_stats(sp, songs, out_dir):
    all_artist_genres, unique_artis_genres = genres(sp, songs, out_dir)

    extra_text_unique = "For hver unike artist, finn alle sjangre og tell antall forekomster."
    extra_text_all = "For hver låt, finn alle sjangre til tilhørende artist og tell antall forekomster."

    graph_genres(unique_artis_genres, extra_text_unique, "unike_sjangre.png", out_dir)
    graph_genres(all_artist_genres, extra_text_all, "alle_sjangre.png", out_dir)
