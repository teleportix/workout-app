from typing import Annotated
import aiohttp

from fastapi import APIRouter
from fastapi.params import Body
from fastapi.responses import RedirectResponse
from fastapi import status

from src.utils.oauth_google import generate_google_oauth_redirect_uri
from src.constans import GOOGLE_TOKEN_EXCHANGE_URL
from src.config import settings

router = APIRouter(prefix="/auth")

@router.get("/google/url")
def get_google_oauth_redirect_uri():
    uri = generate_google_oauth_redirect_uri()
    return RedirectResponse(uri, status_code=status.HTTP_302_FOUND)

@router.post("/google/callback")
async def google_oauth_callback(code: Annotated[str, Body(embed=True)]):
    async with aiohttp.ClientSession() as session:
        async with session.post(
                GOOGLE_TOKEN_EXCHANGE_URL,
                data={
                    "client_id": settings.OAUTH_GOOGLE_CLIENT_ID,
                    "client_secret": settings.OAUTH_GOOGLE_CLIENT_SECRET_KEY,
                    "code": code,
                    "grant_type": "authorization_code",
                    "redirect_uri": settings.OAUTH_GOOGLE_REDIRECT_URI,
                    }
        ) as response:
            res = await response.json()
            print(f"{res=}")
