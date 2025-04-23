from __future__ import annotations
import argparse
from typing import List
from .store import Movie, add_movie, all_movies, update_movie, remove_movie, search


def _print_movies(ms: List[Movie]) -> None:
    if not ms:
        print("(no results)")
        return
    for m in ms:
        flag = "✓" if m.watched else "-"
        yr = f" ({m.year})" if m.year else ""
        tg = f" [#{',#'.join(m.tags or [])}]" if m.tags else ""
        rt = f" ★{m.rating}" if m.rating is not None else ""
        note = f" — {m.note}" if m.note else ""
        print(f"{flag} {m.title}{yr}{tg}{rt}{note}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="mlm", description="Movie List Manager")
    sub = p.add_subparsers(dest="cmd", required=True)

    addp = sub.add_parser("add", help="add a movie")
    addp.add_argument("title")
    addp.add_argument("--year", type=int)
    addp.add_argument("--tag", action="append", dest="tags")
    addp.add_argument("--note")

    listp = sub.add_parser("list", help="list movies")
    listp.add_argument("--pending", action="store_true")

    watchp = sub.add_parser("watch", help="mark as watched")
    watchp.add_argument("title")
    watchp.add_argument("--rating", type=int)
    watchp.add_argument("--note")

    rmp = sub.add_parser("rm", help="remove a movie")
    rmp.add_argument("title")

    srch = sub.add_parser("search", help="search by text/tag")
    srch.add_argument("query", nargs="?")
    srch.add_argument("--tag")
    srch.add_argument("--pending", action="store_true")

    return p


def main(argv: List[str] | None = None) -> int:
    p = build_parser()
    a = p.parse_args(argv)

    if a.cmd == "add":
        add_movie(Movie(title=a.title, year=a.year, tags=a.tags or [], note=a.note or ""))
        print("added")
    elif a.cmd == "list":
        _print_movies(all_movies() if not a.pending else search(pending=True))
    elif a.cmd == "watch":
        ok = update_movie(a.title, watched=True, rating=a.rating, note=a.note)
        print("ok" if ok else "not found")
    elif a.cmd == "rm":
        print("removed" if remove_movie(a.title) else "not found")
    elif a.cmd == "search":
        _print_movies(search(a.query, tag=a.tag, pending=a.pending))
    else:
        p.error("unknown command")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
