from supabase_auth.errors import AuthApiError
from fastapi.exceptions import HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi import Depends
from supabase import create_client, Client
import os
import httpx
from supabase import ClientOptions
from collections.abc import Iterator
from dotenv import load_dotenv
load_dotenv()

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_KEY = os.environ["SUPABASE_PUBLISHABLE_KEY"]

bearer_auth = HTTPBearer()

def get_supabase(
        credentials: HTTPAuthorizationCredentials = Depends(bearer_auth)) -> Iterator[Client]:
    token = credentials.credentials

    with httpx.Client(timeout=10) as client:
        supabase = create_client(
             SUPABASE_URL,
             SUPABASE_KEY,
             options = ClientOptions(
                 httpx_client=client,
                 headers={"Authorization": f"Bearer {token}"},
                 persist_session=False,
                 auto_refresh_token=False
            ),
        )

        try:
             supabase.auth.get_user(token)
        except AuthApiError as exec:
             if exec.status in (400, 401, 403):
                 raise HTTPException(401, "Invalid or expired access token")
             raise HTTPException(502, "Supabase authentication failed") 
        yield supabase