import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _parse_line(line):
    parts = line.split("|")
    return [parts[0], parts[1], parts[2], int(parts[3]), float(parts[4])]


def get_books(filename):
    with open(filename, encoding="utf-8") as file:
        lines = file.read().strip().split("\n")
    return list(map(_parse_line, lines[1:]))


def _title_contains(search_string, book):
    return search_string.lower() in book[1].lower()


def _make_title_filter(search_string):
    return lambda book: _title_contains(search_string, book)


def _merge_title_author(book):
    merged_title = book[1] + ", " + book[2]
    return [book[0], merged_title, book[3], book[4]]


def filtered_books(books_list, search_string):
    matched = filter(_make_title_filter(search_string), books_list)
    return list(map(_merge_title_author, matched))


def _to_cost_tuple(book):
    return (book[0], book[2] * book[3])


def book_costs(books_list):
    return list(map(_to_cost_tuple, books_list))
