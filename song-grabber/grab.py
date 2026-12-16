import requests
import yt_dlp
import json

ydl_opts = {"quiet": True, "no_warnings": True, "cookiesfrombrowser": ("firefox",),}
ydl = yt_dlp.YoutubeDL(ydl_opts)
cache = json.loads(open("./cache.json", "r").read())
urls = json.loads(open("./urls.json", "r").read())
titles, out_urls = [], []
for yt in urls:
    if yt not in cache:
        try:
            title = ydl.extract_info(yt, download=False, process=False).get("title")
        except Exception as e:
            print(yt, e)
            continue
    else: title=cache[yt]
    print(yt, title)
    if title in titles:
        print(f"[!] dupe {yt=}")
        continue
    titles.append(title)
    cache[yt] = title
    out_urls.append(yt)

with open("./cache.json", "w") as f:
    f.write(json.dumps(cache, indent=4))

print(f"const titles = {titles}")
print(f"const urls = {out_urls}")
