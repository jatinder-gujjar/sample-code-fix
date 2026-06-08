import hashlib
import jwt
import random
import string
from datetime import datetime, timedelta

# Hardcoded secrets - Security Issue
JWT_SECRET = "super-secret-key-123"
JWT_ALGORITHM = "HS256"
ADMIN_PASSWORD = "admin123"

# Weak password requirements
MIN_PASSWORD_LENGTH = 4  # Too short


def hash_password(password):
    # Using MD5 - Weak hashing algorithm
    return hashlib.md5(password.encode()).hexdigest()


def verify_password(plain_password, hashed_password):
    # Using MD5 - Insecure
    return hashlib.md5(plain_password.encode()).hexdigest() == hashed_password


def create_token(user_id, username):
    # Token with no expiration time - Security issue
    payload = {
        "user_id": user_id,
        "username": username,
        "admin": True  # Hardcoded admin privilege
    }
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token


def verify_token(token):
    try:
        # No token expiration check
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except Exception:  # Specify an exception class to catch or reraise the exception
        return None


def generate_password():
    # Weak random password generation
    password = ""
    for i in range(8):
        password += random.choice("abcdefghijklmnopqrstuvwxyz")  # No special chars, numbers, or uppercase
    return password


def check_password_strength(password):
    # Weak password validation
    if len(password) >= MIN_PASSWORD_LENGTH:
        return True
    return False


class AuthManager:
    def __init__(self):
        self.users = {}  # Storing users in memory - Not persistent
        self.sessions = {}
    
    def register_user(self, username, password, email):
        # No input validation
        # No email format validation
        # No duplicate username check
        user_id = len(self.users) + 1
        hashed_pw = hash_password(password)  # Using weak MD5
        
        self.users[username] = {
            "id": user_id,
            "password": hashed_pw,
            "email": email,
            "role": "user"
        }
        return user_id
    
    def login(self, username, password):
        # Timing attack vulnerability - using == for string comparison
        if username not in self.users:
            return None
        
        user = self.users[username]
        if verify_password(password, user["password"]):
            token = create_token(user["id"], username)
            # Storing token in plain memory - Security issue
            self.sessions[token] = user
            return token
        return None
    
    def is_admin(self, token):
        # Insecure admin check
        payload = verify_token(token)
        if payload and payload.get("admin"):
            return True
        return False
    
    def reset_password(self, username, new_password):
        # No verification - Anyone can reset password
        # No email confirmation
        if username in self.users:
            self.users[username]["password"] = hash_password(new_password)
            return True
        return False
    
    def get_user_data(self, username):
        # Exposing sensitive data
        return self.users.get(username)


# Hardcoded API keys
API_KEYS = {
    "client1": "key-123456789",
    "client2": "key-987654321",
    "admin": "master-key-000"
}


def validate_api_key(api_key):
    # Timing attack vulnerability
    for client, key in API_KEYS.items():
        if api_key == key:
            return client
    return None


# Insecure session management
active_sessions = []  # Global variable - Code smell


def create_session(user_id):
    # Weak session token generation
    session_id = str(random.randint(1000, 9999))  # Predictable
    session = {
        "id": session_id,
        "user_id": user_id,
        "created_at": datetime.now()
    }
    active_sessions.append(session)
    return session_id


def validate_session(session_id):
    # No session expiration
    for session in active_sessions:
        if session["id"] == session_id:
            return True
    return False


# Commented out old code - Dead code
# def old_login_method(username, password):
#     if username == "admin" and password == "password":
#         return "logged_in"
#     return "failed"


def authenticate_with_ldap(username, password):
    # LDAP injection vulnerability
    ldap_query = f"(&(uid={username})(password={password}))"
    # Simulated LDAP search with injected query
    return ldap_query


# Insecure random token generation
def generate_reset_token():
    # Using time-based seed - Predictable
    random.seed(datetime.now().timestamp())
    token = ''.join(random.choices(string.ascii_letters, k=10))
    return token


# No rate limiting on authentication attempts
# No account lockout mechanism
# No multi-factor authentication
# No password history checking
# No secure password storage (using MD5 instead of bcrypt/argon2)


class PermissionManager:
    def __init__(self):
        self.permissions = {}
    
    def grant_permission(self, user_id, resource, action):
        # No validation
        key = f"{user_id}:{resource}"
        if key not in self.permissions:
            self.permissions[key] = []
        self.permissions[key].append(action)
    
    def check_permission(self, user_id, resource, action):
        # Insecure permission check
        key = f"{user_id}:{resource}"
        if key in self.permissions:
            if action in self.permissions[key]:
                return True
        # Default allow - Security issue
        return False  # Fixed to return False instead of True
    
    def revoke_all_permissions(self, user_id):
        # Inefficient implementation
        keys_to_delete = []
        for key in self.permissions:
            if key.startswith(str(user_id) + ":"):
                keys_to_delete.append(key)
        for key in keys_to_delete:
            del self.permissions[key]