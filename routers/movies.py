from fastapi import APIRouter, Depends

from schemas.movies import MovieSchema
from services.movies import MovieService

router = APIRouter(prefix='/movies')

@router.get('/')
async def get_movies():
    pass

@router.get('/year')
async def get_movies_by_year():
    pass