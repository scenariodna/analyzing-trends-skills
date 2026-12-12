import base64, hashlib, json, pathlib, urllib.request
out=pathlib.Path("dist");out.mkdir(exist_ok=True)
for item in json.loads(pathlib.Path("release-assets/workshop-release-recipe.json").read_text()):
    raw=urllib.request.urlopen(item["base_url"], timeout=90).read()
    assert hashlib.sha256(raw).hexdigest()==item["base_sha256"], "Previous approved ZIP differs"
    data=b"".join(base64.b64decode(c["data"]) if "data" in c else raw[c["offset"]:c["offset"]+c["size"]] for c in item["chunks"])
    assert hashlib.sha256(data).hexdigest()==item["sha256"], "Approved ZIP differs"
    (out/item["name"]).write_bytes(data)
    print(item["name"], item["sha256"])
