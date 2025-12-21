from typing import List, Type
from pathlib import Path

import pandas as pd

def df_to_pydantic(path: str, model_cls: Type) -> List:
    """Convert a DataFrame to a list of Pydantic model instances.

    Args:
        df: The pandas DataFrame to convert. Columns should match the model fields.
        model_cls: A Pydantic model class (callable) that accepts kwargs for fields.

    Returns:
        A list of instantiated `model_cls` objects. Rows that fail validation will
        raise the underlying model exception.
    """
    path = Path(path)
    df = pd.read_csv(path, low_memory=False)
    records = df.where(pd.notnull(df), None).to_dict(orient="records")
    return [model_cls(**r) for r in records]