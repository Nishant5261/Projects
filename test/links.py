import os


def _resolve_assistant_url() -> str:
    explicit = os.getenv("ASSISTANT_URL", "").strip()
    if explicit:
        return explicit
    host = os.getenv("ASSISTANT_HOST", "").strip()
    if host:
        if not host.startswith(("http://", "https://")):
            host = f"https://{host}"
        return f"{host.rstrip('/')}/ask"
    return "http://127.0.0.1:8000/ask"


LINKS = {
    "linkedin": "https://linkedin.com/in/nishant5261",
    "github": "https://github.com/nishant5261",
    "instagram": "https://www.instagram.com/nishant_giri.5261/",
    "resume": "https://drive.google.com/file/d/1A6SNUUdqQk5quB8HF20PwDLX_Otjl5Gz/view?usp=sharing",
    "email": "girinishant708@gmail.com",
    "formspree": "https://formspree.io/f/xkjjjkgz",
    "assistant_url": _resolve_assistant_url(),
}
