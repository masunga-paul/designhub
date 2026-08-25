import os
from dotenv import load_dotenv

# Try importing supabase package gracefully
try:
    from supabase import create_client, Client
    HAS_SUPABASE_LIB = True
except ImportError:
    create_client = None
    Client = None
    HAS_SUPABASE_LIB = False

_supabase_client = None

def get_supabase():
    global _supabase_client, HAS_SUPABASE_LIB, create_client
    if not HAS_SUPABASE_LIB:
        try:
            from supabase import create_client as _cc
            create_client = _cc
            HAS_SUPABASE_LIB = True
        except ImportError:
            print("[Supabase Import Error] 'supabase' module not found in active Python environment.")
            return None

    if _supabase_client is None:
        # Load .env file explicitly from project directory
        base_dir = os.path.dirname(os.path.abspath(__file__))
        env_file = os.path.join(base_dir, ".env")
        if os.path.exists(env_file):
            load_dotenv(dotenv_path=env_file, override=True)
        else:
            load_dotenv(override=True)

        url = os.getenv("SUPABASE_URL", "").strip()
        key = (
            os.getenv("SUPABASE_KEY") or
            os.getenv("SUPABASE_PUBLISHABLE_KEY") or
            os.getenv("SUPABASE_SECRET_KEY") or
            ""
        ).strip()

        if url and key and url.startswith("http"):
            try:
                _supabase_client = create_client(url, key)
                print(f"[Supabase Success] Connected to project at: {url}")
            except Exception as e:
                print(f"[Supabase Init Error] Failed to create client: {e}")
                _supabase_client = None
        else:
            print(f"[Supabase Config Warning] Missing or invalid SUPABASE_URL/SUPABASE_KEY/SUPABASE_PUBLISHABLE_KEY in .env. URL: '{url}'")

    return _supabase_client

def authenticate_admin(email: str, password: str):
    """
    Authenticates admin strictly against Supabase Auth database credentials.
    Returns (success: bool, access_token_or_msg: str)
    """
    client = get_supabase()
    if not client:
        # Retry explicit .env load once
        base_dir = os.path.dirname(os.path.abspath(__file__))
        env_file = os.path.join(base_dir, ".env")
        load_dotenv(dotenv_path=env_file, override=True)
        
        client = get_supabase()
        if not client:
            return False, "Failed to connect to Supabase database. Please check your .env configuration."

    try:
        response = client.auth.sign_in_with_password({"email": email.strip(), "password": password.strip()})
        if response and hasattr(response, "session") and response.session and response.session.access_token:
            return True, response.session.access_token
        return False, "Invalid email or password. Please verify your Supabase Auth credentials."
    except Exception as e:
        err_msg = str(e)
        if "Invalid login credentials" in err_msg or "400" in err_msg or "invalid" in err_msg.lower():
            return False, "Invalid email or password. Please check your Supabase credentials."
        return False, f"Supabase Auth error: {err_msg}"

def reset_admin_password(email: str):
    """
    Sends a password reset email via Supabase Auth.
    Returns (success: bool, message: str)
    """
    client = get_supabase()
    if not client:
        return False, "Database connection error"

    try:
        client.auth.reset_password_for_email(email.strip())
        return True, f"Password reset instructions have been sent to {email}."
    except Exception as e:
        return False, f"Password reset request failed: {str(e)}"

def upload_file_to_supabase(content: bytes, filename: str, content_type: str = "image/jpeg") -> str:
    """
    Uploads raw file content to Supabase Storage bucket and returns the public CDN URL.
    Falls back to local file storage if Supabase client is unconfigured.
    """
    client = get_supabase()
    clean_filename = os.path.basename(filename)
    bucket_name = os.getenv("SUPABASE_BUCKET_NAME", "photos").strip()

    # 1. Fallback to Local Storage if Supabase is not configured
    if not client:
        os.makedirs("photos", exist_ok=True)
        local_path = os.path.join("photos", clean_filename)
        with open(local_path, "wb") as f:
            f.write(content)
        return f"photos/{clean_filename}"

    # 2. Upload to Supabase Storage Bucket
    try:
        storage = client.storage.from_(bucket_name)
        res = storage.upload(
            path=clean_filename,
            file=content,
            file_options={"content-type": content_type, "x-upsert": "true"}
        )
        public_url = storage.get_public_url(clean_filename)
        return public_url
    except Exception as e:
        print(f"[Supabase Storage Warning] Could not upload to bucket '{bucket_name}': {e}. Falling back to local storage.")
        os.makedirs("photos", exist_ok=True)
        local_path = os.path.join("photos", clean_filename)
        with open(local_path, "wb") as f:
            f.write(content)
        return f"photos/{clean_filename}"
