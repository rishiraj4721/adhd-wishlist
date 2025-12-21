from fastapi import APIRouter, Depends
from typing import Annotated

from schemas.movies import MovieSchema, MovieSchemaInput
from services.movies import MovieService

router = APIRouter(prefix='/movies')
movie_service = MovieService()


@router.get('/list', response_model=list[MovieSchema])
async def get_movies(count=5):
    return movie_service.get_n_random_movies(n=count)

@router.put('/add')
async def add_movies(movies: list[MovieSchemaInput]):
    return movie_service.add_n_movies(movies)


@router.get('/year/{year}')
async def get_movies_by_year(year: int):
    pass

@router.get('/lang/{lang}')
async def get_movies_by_lang(lang: str):
    pass

@router.get('/history')
async def get_movies_seen():
    pass