from urllib.parse import urlencode

from src.constans import GOOGLE_OAUTH_URL
from src.config import settings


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