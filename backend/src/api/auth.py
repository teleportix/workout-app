from fastapi import APIRouter
from fastapi.responses import RedirectResponse
from fastapi import status

from src.utils.oauth_google import generate_google_oauth_redirect_uri

router = APIRouter(prefix="/auth")

@router.get("/google/url")
def get_google_oauth_redirect_uri():
    uri = generate_google_oauth_redirect_uri()
    return RedirectResponse(uri, status_code=status.HTTP_302_FOUND)