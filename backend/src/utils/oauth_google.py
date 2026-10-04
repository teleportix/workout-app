from urllib.parse import urlencode
from src.config import settings


def generate_google_oauth_redirect_uri():
    base_url = "https://accounts.google.com/o/oauth2/v2/auth"
    
    query_parameters = {
        "client_id": settings.OAUTH_GOOGLE_CLIENT_ID,
        "redirect_uri": "http://localhost:3000/auth/google",
        "response_type": "code",
        "scope": " ".join([
            "openid",
            "email",
            "profile"
        ]),
    }

    query_string = urlencode(query_parameters)

    return f"{base_url}?{query_string}"