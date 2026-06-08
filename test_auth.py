"""Unit tests for auth.py — some are deliberately incorrect to test AI auto-fix."""

import pytest
from auth import (
    hash_password,
    verify_password,
    create_token,
    verify_token,
    check_password_strength,
    generate_password,
    AuthManager,
    create_session,
    validate_session,
)


# ── hash_password ────────────────────────────────────────────────────────────

def test_hash_password_returns_string():
    result = hash_password("hello")
    assert isinstance(result, str)


def test_hash_password_deterministic():
    """Same input should produce same hash."""
    assert hash_password("password") == hash_password("password")


def test_hash_password_expected_value():
    """❌ WRONG expected hash — should fail."""
    result = hash_password("admin123")
    # Deliberately wrong MD5 hash (real one is 0192023a7bbd73250516f069df18b500)
    assert result == "abc123wronghash999"


# ── verify_password ──────────────────────────────────────────────────────────

def test_verify_password_correct():
    hashed = hash_password("secret")
    assert verify_password("secret", hashed) is True


def test_verify_password_wrong():
    hashed = hash_password("secret")
    assert verify_password("wrong", hashed) is False


# ── create_token / verify_token ──────────────────────────────────────────────

def test_create_token_returns_string():
    token = create_token(1, "alice")
    assert isinstance(token, str)


def test_verify_token_roundtrip():
    token = create_token(42, "bob")
    payload = verify_token(token)
    assert payload is not None
    assert payload["user_id"] == 42
    assert payload["username"] == "bob"


def test_verify_token_wrong_field():
    """❌ WRONG — token payload has 'user_id' not 'id'."""
    token = create_token(7, "charlie")
    payload = verify_token(token)
    # This key does not exist in the payload
    assert payload["id"] == 7


def test_verify_token_invalid():
    result = verify_token("this-is-not-a-valid-token")
    assert result is None


# ── check_password_strength ──────────────────────────────────────────────────

def test_password_strength_long():
    assert check_password_strength("longpassword") is True


def test_password_strength_short():
    """❌ WRONG — 'ab' is 2 chars which is less than MIN_PASSWORD_LENGTH (4),
       so check_password_strength returns False, not True."""
    assert check_password_strength("ab") is True


# ── generate_password ────────────────────────────────────────────────────────

def test_generate_password_length():
    pw = generate_password()
    assert len(pw) == 8


def test_generate_password_wrong_length():
    """❌ WRONG expected length — generate_password returns 8 chars, not 12."""
    pw = generate_password()
    assert len(pw) == 12


# ── AuthManager ──────────────────────────────────────────────────────────────

def test_auth_manager_register():
    mgr = AuthManager()
    uid = mgr.register_user("testuser", "pass1234", "test@example.com")
    assert uid == 1


def test_auth_manager_login_success():
    mgr = AuthManager()
    mgr.register_user("alice", "secret", "alice@example.com")
    token = mgr.login("alice", "secret")
    assert token is not None


def test_auth_manager_login_wrong_password():
    mgr = AuthManager()
    mgr.register_user("alice", "secret", "alice@example.com")
    token = mgr.login("alice", "wrongpass")
    assert token is None


def test_auth_manager_login_nonexistent_user():
    mgr = AuthManager()
    token = mgr.login("nobody", "nope")
    assert token is None


def test_auth_manager_is_admin():
    """❌ WRONG — is_admin() returns True/False, test expects a string."""
    mgr = AuthManager()
    mgr.register_user("admin", "admin123", "admin@example.com")
    token = mgr.login("admin", "admin123")
    # The method returns True (bool), not "admin"
    assert mgr.is_admin(token) == "admin"


# ── create_session / validate_session ────────────────────────────────────────

def test_create_session_returns_id():
    sid = create_session(1)
    assert isinstance(sid, str)


def test_validate_session_valid():
    sid = create_session(99)
    assert validate_session(sid) is True


def test_validate_session_invalid():
    assert validate_session("nonexistent-session-id") is False
