DOCUMENT_METADATA = {
    "vpn_access_guide.txt": {
        "title": "VPN Access Guide",
        "keywords": [
            "vpn", "remote", "remote access", "password", "credentials",
            "connect", "connection", "portal", "network", "home"
        ]
    },
    "password_reset_guide.txt": {
        "title": "Password Reset Guide",
        "keywords": [
            "password", "reset", "forgot", "unlock", "account",
            "locked", "credentials", "sign in", "login"
        ]
    },
    "outlook_sync_guide.txt": {
        "title": "Outlook Sync Guide",
        "keywords": [
            "outlook", "email", "mail", "sync", "password",
            "inbox", "microsoft", "send", "receive", "office"
        ]
    },
    "shared_drive_access_guide.txt": {
        "title": "Shared Drive Access Guide",
        "keywords": [
            "shared drive", "drive", "mapped drive", "network drive",
            "files", "folders", "permissions", "home", "remote", "vpn"
        ]
    },
}


FALLBACK_RESPONSE = {
    "answer": (
        "I could not find a strong match in the current helpdesk knowledge documents. "
        "Please provide more detail about the issue or contact the service desk for manual review."
    ),
    "source": "No matching document",
    "confidence": "Low",
    "suggested_next_step": "Open a helpdesk ticket and include device type, error message, and when the issue started."
}
