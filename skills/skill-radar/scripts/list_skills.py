"""Read the enabled skill metadata for a Codex working directory."""

import argparse
import json
import subprocess
import threading
from pathlib import Path


def list_skills(cwd):
    requests = (
        {
            "id": 1,
            "method": "initialize",
            "params": {"clientInfo": {"name": "skill-radar", "version": "0.1.0"}},
        },
        {"method": "initialized"},
        {
            "id": 2,
            "method": "skills/list",
            "params": {"cwds": [str(cwd)], "forceReload": True},
        },
    )
    with subprocess.Popen(
        ["codex", "app-server", "--listen", "stdio://"],
        cwd=cwd,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        encoding="utf-8",
    ) as server:
        timeout = threading.Timer(20, server.kill)
        timeout.start()
        try:
            for request in requests:
                server.stdin.write(json.dumps(request) + "\n")
                server.stdin.flush()
                if "id" not in request:
                    continue
                for line in server.stdout:
                    message = json.loads(line)
                    if message.get("id") == request["id"]:
                        break
                else:
                    raise RuntimeError("Codex stopped responding before listing skills")
                if "error" in message:
                    raise RuntimeError(message["error"]["message"])
            return message["result"]["data"][0]
        finally:
            timeout.cancel()
            server.kill()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cwd", type=Path, default=Path.cwd())
    parser.add_argument("--limit", type=int, default=20)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("terms", nargs="*", help="Match any of these terms")
    args = parser.parse_args()
    if args.limit < 1 or args.offset < 0:
        parser.error("--limit must be positive and --offset must be nonnegative")

    cwd = args.cwd.resolve()
    if not cwd.is_dir():
        parser.error(f"--cwd must be an existing directory: {cwd}")
    try:
        catalog = list_skills(cwd)
    except FileNotFoundError:
        parser.exit(1, "Could not start Codex. Check that codex is on PATH.\n")
    except (OSError, RuntimeError, ValueError, IndexError, KeyError) as error:
        parser.exit(1, f"Could not list Codex skills: {error}\n")

    terms = {term.strip().casefold() for term in args.terms if term.strip()}
    matches = []
    for skill in catalog["skills"]:
        if not skill["enabled"]:
            continue
        name = skill["name"].casefold()
        description = skill["description"].casefold()
        name_matches = sum(term in name for term in terms)
        description_matches = sum(term in description for term in terms)
        if not terms or name_matches or description_matches:
            priority = (name not in terms, -name_matches, -description_matches)
            matches.append((priority, skill))

    matches.sort(key=lambda match: (match[0], match[1]["name"].casefold(), match[1]["path"]))
    page = matches[args.offset : args.offset + args.limit]
    output = {
        "cwd": catalog["cwd"],
        "total_matches": len(matches),
        "offset": args.offset,
        "discovery_errors": len(catalog["errors"]),
        "skills": [
            {key: skill[key] for key in ("name", "description", "scope", "path")}
            for _, skill in page
        ],
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
