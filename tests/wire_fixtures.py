import os


def clean_git_env() -> dict[str, str]:
    return {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def error_body(code, message):
    return {
        "code": "BUSBAR-0001",
        "error": {
            "code": code,
            "reason": None,
            "message": message,
            "request_id": "request-1",
            "retryable": False,
            "details": {},
        }
    }


def key_metadata():
    return {
        "id": "key-1",
        "name": "test",
        "group": None,
        "enabled": True,
        "created_at": 1,
        "labels": {},
        "state": "active",
        "expires_at": 99,
        "etag": '"key-1.1"',
        "minted_by": None,
        "minted_via": None,
        "idp_subject": None,
        "binding_mode": None,
        "admin": None,
        "revocation": None,
        "deleted_at": None,
        "rotation": {"generation": "1", "rotated_at": None, "count": "0"},
        "credentials": [],
        "origin": None,
    }


def hook_metadata():
    return {
        "name": "hook",
        "kind": "tap",
        "transport": {"kind": "none", "target": None},
        "prompt": "no",
        "user": "no",
        "priority": 0,
        "on_error": "nothing",
        "on_empty": None,
        "signals": ["requested_model", "latency"],
        "default": True,
        "timeout_ms": 1000,
        "settings_keys": ["token"],
        "global": False,
        "phase": [],
        "fires_at": ["request"],
        "groups": [],
        "attachments": [],
    }
