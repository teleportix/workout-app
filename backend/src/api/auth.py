from typing import Annotated

from fastapi import APIRouter
from fastapi.params import Body
from fastapi.responses import RedirectResponse
from fastapi import status

from src.services.auth_google import generate_google_oauth_redirect_uri, get_user_data_google

router = APIRouter(prefix="/auth")

@router.get("/google/url")
def get_google_oauth_redirect_uri():
    uri = generate_google_oauth_redirect_uri()
    return RedirectResponse(uri, status_code=status.HTTP_302_FOUND)

@router.post("/google/callback")
async def google_oauth_callback(code: Annotated[str, Body(embed=True)]):
    user_data = await get_user_data_google(code)

    return user_data['name']
