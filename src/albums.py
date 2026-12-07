from utils.dict_utils import sort_dict_desc, dict_with_values_above_x
from utils.graph import bar_graph
from utils.json_utils import write_json


def albums_bar_graph(albums_dict, out_dir):
    top_album_threshold = 3
    top_artists = dict_with_values_above_x(albums_dict, top_album_threshold)
    title = f"Album med > {top_album_threshold} sanger"
    filename = "topp_album.png"
    extra_text = f"Unike album: {len(albums_dict)}"

    bar_graph(top_artists, title, filename, extra_text, out_dir)


def album_ranking(albums):
    album_dict = {}

    for album in albums:
        album_name = album['name']
        album_name_and_artist = album_name + " (" + album['artists'][0]['name'] + ")"

        if album_name_and_artist in album_dict:
            album_dict[album_name_and_artist] += 1
        else:
            album_dict[album_name_and_artist] = 1

    return album_dict


def albums_in_playlist(songs):
    albums = []

    for song in songs['tracks']['items']:
        track = song['track']
        albums.append(track['album'])

    return albums


def album_stats(songs, out_dir):
    albums = albums_in_playlist(songs)

    album_ranks = album_ranking(albums)
    sorted_album_ranks = sort_dict_desc(album_ranks)

    write_json(out_dir / "album.json", sorted_album_ranks)
    albums_bar_graph(sorted_album_ranks, out_dir)
