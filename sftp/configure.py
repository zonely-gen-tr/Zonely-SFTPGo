"""Create local connection settings for SFTPGo v2.8."""

import os, time, base64, json, urllib.request, urllib.error, secrets
from pathlib import Path


def configure(url, site, pwd, folder):
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / "sftpgo.json"
    auth = "Basic " + base64.b64encode(("p2-setup:" + pwd).encode()).decode()

    def api(method, route, data=None, key=""):
        headers = {"Content-Type": "application/json"}
        if key:
            headers["X-SFTPGO-API-KEY"] = key
        else:
            headers["Authorization"] = auth
        req = urllib.request.Request(
            url + route,
            method=method,
            headers=headers,
            data=json.dumps(data).encode() if data is not None else None,
        )
        with urllib.request.urlopen(req, timeout=5) as r:
            return json.loads(r.read() or "{}")

    for attempt in range(45):
        try:
            token = api("GET", "/token")["access_token"]
            break
        except (OSError, ValueError, KeyError):
            if attempt == 44:
                raise RuntimeError("Could not connect to the SFTPGo management API.")
            time.sleep(1)
    auth = "Bearer " + token
    if dest.exists():
        config = json.loads(dest.read_text())
        if config.get("host") != "sftp." + site:
            raise RuntimeError("The existing configuration belongs to a different site.")
        api("GET", "/users?limit=1", key=config["api_key"])
        return
    name = "p2-users"
    rights = ["add_users", "edit_users", "del_users", "view_users"]
    try:
        admin = api("GET", "/admins/" + name)
        if sorted(admin["permissions"]) != sorted(rights) or not admin.get("filters", {}).get(
            "allow_api_key_auth"
        ):
            raise RuntimeError(
                "The SFTPGo administrator permissions do not match the required permissions."
            )
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise
        api(
            "POST",
            "/admins",
            dict(
                username=name,
                password=secrets.token_hex(24) + "A9b!",
                status=1,
                permissions=rights,
                filters={"allow_api_key_auth": True},
            ),
        )
    key = api("POST", "/apikeys", dict(name="Site - " + site, scope=1, admin=name))["key"]
    api("GET", "/users?limit=1", key=key)
    with dest.open("x", encoding="utf8") as f:
        json.dump(
            dict(
                api="http://127.0.0.1:18089/api/v2",
                api_key=key,
                host="sftp." + site,
                port=2022,
                mount="/srv/p2-work",
            ),
            f,
        )


if __name__ == "__main__":
    os.umask(0o077)
    configure(
        "http://sftpgo:8080/api/v2",
        os.environ["SITE_DOMAIN"],
        os.environ["ADMIN_PASSWORD"],
        Path("/export"),
    )
    print("SFTPGo is ready.")
