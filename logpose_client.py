"""Tiny LogPose client: submit a job, wait for it, fetch the result. Stdlib only."""
import json
import os
import urllib.parse
import urllib.request

BASE = os.environ.get("LOGPOSE_API_URL", "https://api.logposervices.com")


def call(path, **params):
    url = BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={
        "X-API-Key": os.environ["LOGPOSE_API_KEY"],
        "User-Agent": "logpose-client-example/0.1",
    })
    with urllib.request.urlopen(req, timeout=100) as r:
        return json.load(r)


def scrape(path, wait_seconds=900, **params):
    """Submit a job, long-poll until it ends, return the result."""
    import time
    job_id = call(path, **params)["job_id"]
    deadline = time.time() + wait_seconds
    while time.time() < deadline:
        status = call(f"/api/v1/jobs/{job_id}", wait="true", timeout=60).get("status")
        if status in ("completed", "failed", "cancelled", "paused"):
            break
    else:
        raise TimeoutError(f"job {job_id} still running")
    if status != "completed":
        raise RuntimeError(f"job {job_id} ended as {status}")
    return call(f"/api/v1/jobs/{job_id}/result")


if __name__ == "__main__":
    out = scrape("/api/v1/ecommerce/amazon/smart", url="https://www.amazon.com/s?k=headphones")
    print(json.dumps(out, indent=2)[:2000])
