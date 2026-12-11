import jwt
from urllib.parse import urlencode

from src.integrations.google_oauth import google_oauth_token_exchange
from src.constans import GOOGLE_OAUTH_URL
from src.config import settings

async def get_user_data_google(code: str) -> dict:
    oauth_tokens = await google_oauth_token_exchange(code)

    token_id = oauth_tokens['id_token']
    user_data = jwt.decode(token_id, algorithms=['RS256'], options={"verify_signature": False})

    return user_data

def generate_google_oauth_redirect_uri():
    query_parameters = {
        "client_id": settings.OAUTH_GOOGLE_CLIENT_ID,
        "redirect_uri": settings.OAUTH_GOOGLE_REDIRECT_URI,
        "response_type": "code",
        "scope": " ".join([
            "openid",
            "email",
            "profile"
        ]),
    }

    query_string = urlencode(query_parameters)

    return f"{GOOGLE_OAUTH_URL}?{query_string}"