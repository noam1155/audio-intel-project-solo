
import json
import pathlib
import uuid
import bcrypt

BASE_DIR = pathlib.Path(__file__).resolve().parent.parent.parent
AGENTS_FILE = BASE_DIR / "data" / "agents.json"


def load_agents():
    """טוען את מאגר הסוכנים מקובץ ה-JSON"""
    if not AGENTS_FILE.exists():
        return {}
    with open(AGENTS_FILE, "r") as f:
        return json.load(f)

def login_agent(username, password):

    #קלט תקין
    if not username or not password:
        return {"success": False, "error": "Username and password are required"}

    #טעינת הסוכנים, ובדיקה שהיוזר קיים
    agents = load_agents()
    if username not in agents:
        return {"success": False, "error": "Invalid username or password"}

    #טעינת הסיסמה המוצפנת
    stored_hash = agents[username]["password_hash"]

    try:
        is_correct = bcrypt.checkpw(password.encode(), stored_hash.encode())
    except Exception:
        return {"success": False, "error": "Authentication error"}

    if not is_correct:
        return {"success": False, "error": "Invalid username or password"}
    token = str(uuid.uuid4())
    return {"success": True, "token": token}


