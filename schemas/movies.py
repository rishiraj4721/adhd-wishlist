from pydantic import BaseModel

class MovieSchema(BaseModel):
    movie_id: int
    title: str
    year: int

class MovieSchemaInput(BaseModel):
    title: str
    year: int