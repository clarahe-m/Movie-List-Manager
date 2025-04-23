import unittest
from mlm.store import Movie, add_movie, all_movies, remove_movie, update_movie, search

class StoreTest(unittest.TestCase):
    def setUp(self):
        # ensure a clean store
        from pathlib import Path
        p = Path(__file__).parent.parent / "data" / "movies.json"
        if p.exists():
            p.unlink()

    def test_add_and_list(self):
        add_movie(Movie(title="Inception", year=2010, tags=["scifi"]))
        ms = all_movies()
        self.assertEqual(len(ms), 1)
        self.assertEqual(ms[0].title, "Inception")

    def test_watch_and_search(self):
        add_movie(Movie(title="Dune", year=2021, tags=["scifi"]))
        update_movie("Dune", watched=True, rating=8)
        res = search("dune")
        self.assertTrue(res and res[0].watched)

    def test_remove(self):
        add_movie(Movie(title="Tenet"))
        self.assertTrue(remove_movie("Tenet"))
        self.assertFalse(remove_movie("Tenet"))

if __name__ == '__main__':
    unittest.main()
