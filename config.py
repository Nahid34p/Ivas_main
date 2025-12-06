
# config.py
# --- Edit these values before running ---

# Telegram Bot settings
BOT_TOKEN = "8012131099:AAH_B4cXhVXv27fE03T4mOounRkVOaRod1E"
ADMIN_ID = 5344335558
GROUP_ID = -4921747439
OWNER_LINK = "Https://t.me/protcp"


# ==========================================================
# IVASMS Login Credentials
# ==========================================================
LOGIN_URL = "https://www.ivasms.com/login"
LOGIN_EMAIL = "xandera811@gmail.com"
LOGIN_PASSWORD = "kulkas123"

# IVASMS endpoints
BASE = "https://www.ivasms.com"
GET_SMS_URL = f"{BASE}/portal/sms/received/getsms"
GET_NUMBER_URL = f"{BASE}/portal/sms/received/getsms/number"
GET_OTP_URL = f"{BASE}/portal/sms/received/getsms/number/sms"

# ==========================================================
# Session and CSRF token (leave these as they are)
# ==========================================================
SESSION_COOKIE = "eyJpdiI6IkszMHNMajhGQVZxeUgxNzZ6MTZxVmc9PSIsInZhbHVlIjoiMHp2dlphUmVaUkxMcWkwRjZkOXJIK0ttb0dBNTRaeTdpWGNWeVgwVGFha2creG0vY3NHdDF6MlVZaTZxbk9xdW9TWEpEOS9uUjZMOTVRRm5YRlpPZU44WGs3aGFiZG9sQ3JqemZXR3dETnBUZ3pycHhSVW0zL2ZrZXRjbWF1MzYiLCJtYWMiOiJhNzFkODI3MTVhM2ZkODYxODdiZjc2NTkyNGEwMGU3MmZiMWIxMGM4OWIyNzUwM2MyNjQ3MmU4NWE2Mzk5M2UwIiwidGFnIjoiIn0%3D"
CSRF_TOKEN = "eyJpdiI6IkJCMlU1bTJxbkZuZUpkOFRUN2tVYnc9PSIsInZhbHVlIjoibUltbThjT25UZWxPMHUrSFU0VmFvTGQxZ2NnQVpBc0lqZnNtT0djbUlJOEFsV1pLSjVja1ZhUnRVeFBrK0JCb2JpVFJDTEFUK2NBdnFpTGNKeEowOS9nZG1vTE1CYTZlOXRmOCtTZW9ndzBhcnBOc3B5dkNTZC9Gcy91RC92QVUiLCJtYWMiOiJiYjZjYjNlNTNiOWY5YWI2YWMyZGRmNDkxMDY2Njc2ZjU1NWEwOTM1OTAyZjdiOTNlMGE4OTNjMDhhMzA3NzU2IiwidGFnIjoiIn0%3D"

# Request headers (don't change unless necessary)
HEADERS = {
    "Origin": "https://www.ivasms.com",
    "Referer": "https://www.ivasms.com/portal/sms/received",
    "User-Agent": "Mozilla/5.0 (Linux; Android 10) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Mobile Safari/537.36",
    "X-Requested-With": "XMLHttpRequest",
    "Accept": "application/json, text/javascript, */*; q=0.01"
}

# Polling interval (seconds)
FETCH_INTERVAL = 6

# DB file
DB_FILE = "otps_and_errors.db"
# ==========================================================
# Country and Service Mappings
# ==========================================================
COUNTRY_FLAGS = {
    "234": "🇳🇬 Nigeria",
    "880": "🇧🇩 Bangladesh",
    "51": "🇵🇪 Peru",
    "225": "🇨🇮 Ivory Coast",
    "20": "🇪🇬 Egypt",
    "255": "🇹🇿 Tanzania",
    "44": "🇬🇧 United Kingdom",
    "58": "🇻🇪 Venezuela",
    "996": "🇰🇬 Kyrgyzstan",
    "593": "🇪🇨 Ecuador",
    "591": "🇧🇴 Bolivia",
    "228": "🇹🇬 Togo",
    "221": "🇸🇳 Senegal",
    "1": "🇺🇸 United States",
    "970": "🇵🇸 Palestine",
    "98": "🇮🇷 Iran",
    "964": "🇮🇶 Iraq",
    "966": "🇸🇦 Saudi Arabia",
    "236": "🇨🇫 Central African Republic",
    "93": "🇦🇫 Afghanistan",
    "261": "🇲🇬 Madagascar",
    "977": "🇳🇵 Nepal",
    "967": "🇾🇪 Yemen",
    "998": "🇺🇿 Uzbekistan",
    "216": "🇹🇳 Tunisia",
    "963": "🇸🇾 Syria",
    # Sabbin Ƙasashe
    "229": "🇧🇯 Benin",
    "63": "🇵🇭 Philippines",
    "60": "🇲🇾 Malaysia",
    "992": "🇹🇯 Tajikistan",
    "254": "🇰🇪 Kenya"
}

# An ƙara wasu kalmomi don gane sabis da kyau
SERVICES = {
    "whatsapp": "WhatsApp",
    "facebook": "Facebook",
    "meta": "Facebook",
    "fb": "Facebook",
    "telegram": "Telegram",
    "google": "Google",
    "instagram": "Instagram",
    "signal": "Signal",
    "snapchat": "Snapchat",
    "tiktok": "Tiktok",
    "twitter": "Twitter",
    "premierbet": "Premier Bet",
    "premier bet": "Premier Bet",
    # Sabbin Ayyuka
    "truecaller": "Truecaller",
    "netflix": "Netflix",
    "microsoft": "Microsoft",
    "binance": "Binance",
    "twilio":  "Twilio"
}

# Masking rule: keep first N chars then **** then last M chars
MASK_PREFIX_LEN = 7
MASK_SUFFIX_LEN = 3
