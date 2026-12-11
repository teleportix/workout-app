import aiohttp

from src.config import settings
from src.constans import GOOGLE_TOKEN_EXCHANGE_URL


async def google_oauth_token_exchange(code: str) -> dict:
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
            return res