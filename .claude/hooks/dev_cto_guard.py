"""PreToolUse 훅: sentinel의 파일 접근을 제한한다. 종료 코드 2는 차단."""
import json
import sys
from fnmatch import fnmatch
from pathlib import Path

SECRETS = (".env", ".env.*", "*.env", "*.pem", "*.key", "credentials*.json", "secrets.toml")
WRITABLE = ("readme.md", "requirements.txt")


def main():
    data = json.load(sys.stdin)
    name = Path(data["tool_input"]["file_path"]).resolve().name.lower()
    if any(fnmatch(name, pattern) for pattern in SECRETS):
        return f"차단: {name} 은 비밀 파일이라 접근할 수 없습니다."
    if data["tool_name"] != "Read" and name not in WRITABLE:
        return "차단: README.md와 requirements.txt만 수정할 수 있습니다."


if __name__ == "__main__":
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        reason = main()
    except Exception as error:
        reason = f"차단: 접근 검사에 실패했습니다 ({type(error).__name__})."
    if reason:
        print(reason, file=sys.stderr)
        sys.exit(2)
