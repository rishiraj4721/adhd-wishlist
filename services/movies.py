# from random

from schemas.movies import MovieSchema, MovieSchemaInput
from services.base import BaseService
from models.movies import MovieModel


class MovieService(BaseService):
    movie_model = MovieModel()
    def __init__(self):
        super().__init__()
    
    def get_n_random_movies(self, n, seen=False):
        movies = self.movie_model.get_all_movies()
        return movies
    
    def get_n_random_movies_by_year(self, n, gtyear, ltyear):
        filters = [
            f'year >= {gtyear}',
            f'year <= {ltyear}'
        ]
        movies = self.movie_model.filter_by_col(filters)
        return movies
    
    def search_movies_by_name(self, value):
        return self.movie_model.search_by_string('title', value)

    def add_n_movies(self, movies):
        """Add multiple movies supplied as `MovieSchemaInput` (or dicts).

        Assigns unique `movie_id` values (continuing from the current max id),
        converts inputs to `MovieSchema`, persists them via `MovieModel.write_movie`,
        and returns the created `MovieSchema` instances.
        """
        # read existing movies to determine the next id
        existing = self.movie_model.get_all_movies()
        max_id = 0
        if existing:
            try:
                max_id = max(getattr(m, "movie_id", 0) for m in existing)
            except Exception:
                max_id = 0

        created = []
        for i, m in enumerate(movies):
            if hasattr(m, "dict"):
                payload = m.dict()
            elif isinstance(m, dict):
                payload = m
            else:
                # unsupported type; skip
                continue

            movie_id = int(max_id) + i + 1
            movie = MovieSchema(movie_id=movie_id, **payload)
            created.append(movie)

        if created:
            self.movie_model.write_movies(created)

        return created