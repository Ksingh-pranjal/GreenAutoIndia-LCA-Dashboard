# Project Name: Green Auto India
# Team Name: Belyy Prizrak
# Team ID: TM-1BCF394C942
# Project/Challenge: Creation of an India-Specific Life Cycle Assessment Database for the Automotive Sector
# Copyright/Attribution: Developed by Belyy Prizrak for the Green Auto India Hackathon.

from __future__ import annotations

import base64
import datetime
import hashlib
import hmac
import json
import os
import secrets
from pathlib import Path
from typing import Any

from fastapi import Depends, HTTPException, Request

from database import DatabaseUnavailableError, db_manager

BACKEND_DIR = Path(__file__).resolve().parent
TEMP_DIR = BACKEND_DIR.parent.parent / "temp_files"
LOCAL_USERS_FILE = TEMP_DIR / "local_users_store.json"
LOCAL_AUDIT_FILE = TEMP_DIR / "local_audit_logs.json"
INITIAL_CREDS_FILE = TEMP_DIR / "initial_accounts_credentials.txt"
SECRET_FILE = TEMP_DIR / ".auth_secret"

INITIAL_ACCOUNTS = [
    {"username": "gov_india", "role": "Government", "display_name": "Ministry / Govt Reviewer", "org": "Government of India"},
    {"username": "company_tata_steel", "role": "Company", "display_name": "Tata Steel Representative", "org": "Tata Steel"},
    {"username": "company_hindalco", "role": "Company", "display_name": "Hindalco Representative", "org": "Hindalco Industries"},
    {"username": "company_jk_tyre", "role": "Company", "display_name": "JK Tyre Representative", "org": "JK Tyre"},
    {"username": "admin_1", "role": "Administrator", "display_name": "Lead Administrator 1", "org": "Green Auto India"},
    {"username": "admin_2", "role": "Administrator", "display_name": "Lead Administrator 2", "org": "Green Auto India"},
    {"username": "admin_3", "role": "Administrator", "display_name": "Lead Administrator 3", "org": "Green Auto India"},
    {"username": "researcher_iitb", "role": "Academic Researcher", "display_name": "IITB LCA Researcher", "org": "Academic Research"},
]


def _get_auth_secret() -> bytes:
    env_sec = os.getenv("AUTH_SECRET", "").strip()
    if env_sec:
        return env_sec.encode("utf-8")
    TEMP_DIR.mkdir(parents=True, exist_ok=True)
    if SECRET_FILE.exists():
        return SECRET_FILE.read_text(encoding="utf-8").strip().encode("utf-8")
    generated = secrets.token_hex(32)
    SECRET_FILE.write_text(generated, encoding="utf-8")
    return generated.encode("utf-8")


def hash_password(password: str, salt: str | None = None) -> str:
    salt = salt or secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 120_000)
    return f"pbkdf2_sha256${salt}${base64.b64encode(dk).decode('ascii')}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        algo, salt, b64_dk = stored_hash.split("$", 2)
        if algo != "pbkdf2_sha256":
            return False
        expected = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 120_000)
        actual = base64.b64decode(b64_dk.encode("ascii"))
        return hmac.compare_digest(expected, actual)
    except Exception:
        return False


def create_token(user: dict[str, Any], ttl_hours: int = 12) -> str:
    exp = int((datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=ttl_hours)).timestamp())
    payload = {
        "sub": user["username"],
        "role": user["role"],
        "display_name": user.get("display_name", user["username"]),
        "must_change_password": bool(user.get("must_change_password", False)),
        "exp": exp,
    }
    raw = base64.urlsafe_b64encode(json.dumps(payload).encode("utf-8")).decode("ascii").rstrip("=")
    sig = hmac.new(_get_auth_secret(), raw.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{raw}.{sig}"


def decode_token(token: str) -> dict[str, Any]:
    try:
        raw, sig = token.split(".", 1)
        expected_sig = hmac.new(_get_auth_secret(), raw.encode("utf-8"), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(sig, expected_sig):
            raise ValueError("Invalid signature")
        padded = raw + "=" * (-len(raw) % 4)
        payload = json.loads(base64.urlsafe_b64decode(padded).decode("utf-8"))
        if payload.get("exp", 0) < int(datetime.datetime.now(datetime.timezone.utc).timestamp()):
            raise ValueError("Token expired")
        return payload
    except Exception as exc:
        raise HTTPException(status_code=401, detail="Invalid or expired authentication token.") from exc


class UserStore:
    """MongoDB-backed user & audit store with local gitignored fallback when MongoDB is unreachable."""

    def __init__(self) -> None:
        self.storage_mode = "mongodb"

    def _use_mongo(self) -> bool:
        try:
            db_manager.ping()
            self.storage_mode = "mongodb"
            return True
        except DatabaseUnavailableError:
            self.storage_mode = "local_fallback"
            TEMP_DIR.mkdir(parents=True, exist_ok=True)
            return False

    def _load_local_users(self) -> list[dict[str, Any]]:
        if not LOCAL_USERS_FILE.exists():
            return []
        return json.loads(LOCAL_USERS_FILE.read_text(encoding="utf-8"))

    def _save_local_users(self, users: list[dict[str, Any]]) -> None:
        TEMP_DIR.mkdir(parents=True, exist_ok=True)
        LOCAL_USERS_FILE.write_text(json.dumps(users, indent=2), encoding="utf-8")

    def log_audit(self, action: str, actor: str, target: str | None = None, details: str = "") -> None:
        entry = {
            "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "action": action,
            "actor": actor,
            "target": target,
            "details": details,
        }
        if self._use_mongo():
            db_manager.get_collection("audit_logs").insert_one(entry)
        else:
            TEMP_DIR.mkdir(parents=True, exist_ok=True)
            logs = json.loads(LOCAL_AUDIT_FILE.read_text(encoding="utf-8")) if LOCAL_AUDIT_FILE.exists() else []
            logs.append(entry)
            LOCAL_AUDIT_FILE.write_text(json.dumps(logs[-200:], indent=2), encoding="utf-8")

    def get_audit_logs(self) -> list[dict[str, Any]]:
        if self._use_mongo():
            docs = list(db_manager.get_collection("audit_logs").find({}, {"_id": 0}).sort("timestamp", -1).limit(100))
            return docs
        if LOCAL_AUDIT_FILE.exists():
            return list(reversed(json.loads(LOCAL_AUDIT_FILE.read_text(encoding="utf-8"))))
        return []

    def get_user(self, username: str) -> dict[str, Any] | None:
        if self._use_mongo():
            return db_manager.get_collection("users").find_one({"username": username}, {"_id": 0})
        return next((u for u in self._load_local_users() if u["username"] == username), None)

    def list_users(self) -> list[dict[str, Any]]:
        if self._use_mongo():
            return list(db_manager.get_collection("users").find({}, {"_id": 0, "password_hash": 0}))
        return [{k: v for k, v in u.items() if k != "password_hash"} for u in self._load_local_users()]

    def upsert_user(self, user_doc: dict[str, Any]) -> None:
        if self._use_mongo():
            db_manager.get_collection("users").update_one(
                {"username": user_doc["username"]}, {"$set": user_doc}, upsert=True
            )
        else:
            users = self._load_local_users()
            idx = next((i for i, u in enumerate(users) if u["username"] == user_doc["username"]), None)
            if idx is None:
                users.append(user_doc)
            else:
                users[idx] = user_doc
            self._save_local_users(users)

    def initialize_accounts_once(self) -> dict[str, Any]:
        """Create the 8 required initial accounts once if they do not already exist."""
        created: list[tuple[str, str, str]] = []
        existing_count = 0
        now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()

        for spec in INITIAL_ACCOUNTS:
            if self.get_user(spec["username"]) is not None:
                existing_count += 1
                continue
            temp_pw = secrets.token_urlsafe(12)
            doc = {
                "username": spec["username"],
                "role": spec["role"],
                "display_name": spec["display_name"],
                "org": spec["org"],
                "password_hash": hash_password(temp_pw),
                "must_change_password": True,
                "created_at": now_iso,
                "updated_at": now_iso,
            }
            self.upsert_user(doc)
            self.log_audit("ACCOUNT_CREATED", "system_init", spec["username"], f"Initial {spec['role']} account created")
            created.append((spec["username"], spec["role"], temp_pw))

        if created:
            TEMP_DIR.mkdir(parents=True, exist_ok=True)
            lines = [
                "Green Auto India — One-Time Initial Account Credentials",
                f"Generated at (UTC): {now_iso}",
                f"Storage mode: {self.storage_mode}",
                "NOTE: Password change is required on first login.",
                "",
            ]
            for uname, role, pw in created:
                lines.append(f"{role:20s} | username: {uname:20s} | temp_password: {pw}")
            INITIAL_CREDS_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")

        return {
            "storage_mode": self.storage_mode,
            "created_count": len(created),
            "existing_count": existing_count,
            "credentials_file": str(INITIAL_CREDS_FILE) if created else None,
        }


user_store = UserStore()


def get_current_user(request: Request) -> dict[str, Any]:
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Authentication required. Please sign in.")
    token = auth_header.split(" ", 1)[1].strip()
    return decode_token(token)


def require_roles(*allowed_roles: str):
    def _dep(user: dict[str, Any] = Depends(get_current_user)) -> dict[str, Any]:
        if user.get("role") not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail=f"Role '{user.get('role')}' is not authorized for this action. Required: {', '.join(allowed_roles)}.",
            )
        return user
    return _dep
