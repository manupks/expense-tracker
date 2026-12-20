import os
from getpass import getpass

from dotenv import load_dotenv
from supabase import create_client

load_dotenv()
supabase = create_client(
    os.environ["SUPABASE_URL"],
    os.environ["SUPABASE_PUBLISHABLE_KEY"],
)

result = supabase.auth.sign_in_with_password({
    "email": input("Test account email: ").strip(),
    "password": getpass("Test account password: "),
})
print("Signed-in user ID:", result.user.id)
print("Access token:", result.session.access_token)