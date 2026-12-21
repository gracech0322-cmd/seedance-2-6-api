"""Python 3.9+. Submit once or resume with --task-id."""
import argparse
import json
import os
import time
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def call(route, key, body=None):
    req = Request("https://seegen.ai/api/v1/jobs/" + route, data=body,
                  headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    try:
        with urlopen(req, timeout=45) as response:
            return json.load(response)
    except HTTPError as e:
        raise SystemExit(f"HTTP {e.code}: {e.read(600).decode(errors='replace')}")
    except (URLError, TimeoutError, ValueError) as e:
        raise SystemExit(f"{e}. Check existing jobs before submitting again.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    options = p.add_mutually_exclusive_group(required=True)
    options.add_argument("--submit", type=Path)
    options.add_argument("--task-id")
    args = p.parse_args()
    key = os.environ.get("SEEGEN_API_KEY")
    if not key:
        p.error("Set SEEGEN_API_KEY first.")
    task = args.task_id
    if args.submit:
        body = args.submit.read_bytes()
        if "REPLACE_" in json.dumps(json.loads(body)):
            p.error("Replace all sample media IDs and URLs first.")
        task = call("createTask", key, body).get("taskId")
        if not task:
            raise SystemExit("Missing taskId. Check your job history before retrying.")
    print("taskId:", task, flush=True)
    for _ in range(120):
        job = call("queryTask?" + urlencode({"taskId": task}), key)
        if job.get("status") == "COMPLETED":
            print("Credits:", job.get("creditsUsed", "see account"))
            print(job["output"][0]["url"])
            return
        if job.get("status") == "FAILED":
            raise SystemExit(str(job.get("error") or "Generation failed"))
        time.sleep(5)
    raise SystemExit("Polling paused. Resume with --task-id " + task)


if __name__ == "__main__":
    main()
