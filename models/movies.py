import pandas as pd
from pathlib import Path
from typing import Iterable, Optional, List, Any

from models.utils import df_to_pydantic
from schemas.movies import MovieSchema


class MovieModel:
    def read_movies(self, path: str = None):
        """Read the movies CSV into a pandas DataFrame.

        Args:
            path: Optional path to the CSV file. If not provided, the function
                will look for `data/movies.csv` relative to the repository root.

        Returns:
            A pandas DataFrame with the CSV contents.
        """
        if path is None:
            # default: repository root/data/movies.csv (models/ -> .. / data)
            path = Path(__file__).resolve().parent.parent / "data" / "movies.csv"
        return df_to_pydantic(path, MovieSchema)

    def write_movie(self, items: Iterable, path: Optional[str] = None) -> Path:
        """Write a list (or iterable) of items to a CSV file.

        items may be:
        - an iterable of dicts
        - an iterable of Pydantic model instances (have `dict()`)

        Args:
            items: The iterable to write.
            path: Optional path to write the CSV to. Defaults to `data/movies.csv`.

        Returns:
            The `Path` to the written CSV file.
        """
        if path is None:
            path = Path(__file__).resolve().parent.parent / "data" / "movies.csv"
        path = Path(path)

        records: List[dict[str, Any]] = []
        for it in items:
            if it is None:
                continue
            if hasattr(it, "dict"):
                records.append(it.dict())
            elif isinstance(it, dict):
                records.append(it)
            else:
                try:
                    from dataclasses import asdict, is_dataclass

                    if is_dataclass(it):
                        records.append(asdict(it))
                        continue
                except Exception:
                    pass
                records.append({"value": it})

        pd.DataFrame(records).to_csv(path, index=False, mode='a', header=False)
        return path


