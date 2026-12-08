"""NFR-2: run against the local Compose app; creates a dedicated test account."""
import json
import time
from urllib.request import Request, urlopen
from urllib.parse import urlencode
from uuid import uuid4

BASE = "http://127.0.0.1:8088/api/v1"

def request(path, method="GET", data=None, token=None, form=False):
    headers = {}
    if token:
        headers["Authorization"] = "Bearer " + token
    if data is not None:
        headers["Content-Type"] = "application/x-www-form-urlencoded" if form else "application/json"
        data = (urlencode(data) if form else json.dumps(data)).encode()
    with urlopen(Request(BASE + path, data=data, headers=headers, method=method), timeout=30) as response:
        return json.load(response)

def main():
    email = f"nfr2-{uuid4().hex}@example.com"
    password = uuid4().hex
    request("/auth/register", "POST", {"email": email, "password": password})
    token = request("/auth/login", "POST", {"username": email, "password": password}, form=True)["access_token"]
    for i in range(100):
        request("/entries/", "POST", {"text": f"NFR2 test entry {i}", "tags": ["nfr2"]}, token)
    durations = []
    for _ in range(100):
        start = time.perf_counter()
        result = request("/entries/", token=token)
        durations.append(time.perf_counter() - start)
        assert result["total"] == 100
    count = sum(t <= 2 for t in durations)
    print(f"NFR-2: {count}/100 <= 2s; p95={sorted(durations)[94]:.4f}s; max={max(durations):.4f}s")
    print("PASS" if count >= 95 else "FAIL")
    return 0 if count >= 95 else 1

if __name__ == "__main__":
    raise SystemExit(main())

