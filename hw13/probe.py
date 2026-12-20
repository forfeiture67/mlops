import json, sys, urllib.request, urllib.error


def call(key):
    req = urllib.request.Request(
        "http://127.0.0.1:18080/predict",
        data=json.dumps({"pixels": [0] * 64}).encode(),
        headers={"Content-Type": "application/json", "X-API-Key": key},
    )
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.load(r)["digit"]


if sys.argv[1] != "basic":
    try:
        call("")
    except urllib.error.HTTPError as e:
        assert e.code == 401
    else:
        raise AssertionError("missing key accepted")
assert call("ci-only") in range(10)
