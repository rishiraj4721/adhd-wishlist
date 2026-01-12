from fastapi import APIRouter, Depends
from typing import Annotated

from schemas.movies import MovieSchema, MovieSchemaInput
from services.movies import MovieService

router = APIRouter(prefix='/movies')
movie_service = MovieService()


@router.get('/list', response_model=list[MovieSchema])
async def get_movies(count=5):
    return movie_service.get_n_random_movies(n=count)

@router.put('/add', response_model=list[MovieSchema])
async def add_movies(movies: list[MovieSchemaInput]):
    return movie_service.add_n_movies(movies)


@router.get('/year')
async def get_movies_by_year(after_year: int = 1900, before_year: int = 2030, n: int = 5):
    return movie_service.get_n_random_movies_by_year(n,after_year,before_year)

@router.get('/list/name')
async def get_by_name(name:str):
    return movie_service.search_movies_by_name(name)

# @router.get('/history')
# async def get_movies_seen():
#     pass