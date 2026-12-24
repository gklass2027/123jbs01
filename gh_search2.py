import urllib.request, json, time
def get(url):
    req=urllib.request.Request(url, headers={"User-Agent":"audit-agent","Accept":"application/vnd.github+json"})
    return json.load(urllib.request.urlopen(req,timeout=30))
def repo(full):
    try:
        d=get("https://api.github.com/repos/"+full)
        return {"name":d["full_name"],"stars":d["stargazers_count"],"updated":d["pushed_at"][:10],"desc":(d["description"] or "")[:150],"url":d["html_url"]}
    except Exception as e: return {"name":full+" ERR","stars":"?","updated":"","desc":str(e)[:60],"url":""}
queries=[
 ("jb-checkra1n","checkra1n"),("jb-palera1n","palera1n"),("jb-dopamine","dopamine jailbreak"),
 ("webkit","webkit exploit ios in:name,description"),("iphone-forensics","iphone forensics in:name,description"),
 ("snapchat2","snapchat in:name,description"),("snapchat3","snapchat scraper OR wrapper OR web in:name,description"),
 ("tiktok2","tiktok unofficial api in:name,description"),("telegram-session","telegram session in:name,description"),
 ("cookie-steal","session hijack cookie stealer in:name,description"),("zeroclick","zero click pegasus in:name,description,readme"),
]
out={}
for key,q in queries:
    url="https://api.github.com/search/repositories?q="+urllib.parse.quote(q)+"&sort=stars&order=desc&per_page=8"
    try:
        d=get(url); out[key]=[{"name":r["full_name"],"stars":r["stargazers_count"],"updated":r["pushed_at"][:10],"desc":(r["description"] or "")[:150],"url":r["html_url"]} for r in d.get("items",[])]
        print(key,len(out[key]))
    except Exception as e: out[key]=[{"name":"ERR "+str(e)[:50]}]; print(key,"ERR",str(e)[:50])
    time.sleep(7)
known=["davidteather/TikTok-Api","checkra1n/checkra1n","opa334/Dopamine","palera1n/palera1n","libimobiledevice/libimobiledevice","sherlock-project/sherlock","subzeroid/instagrapi","Tieske/snapchat?"]
out["known"]=[repo(k) for k in known[:-1]]
for r in out["known"]: print(f"  KNOWN {r['stars']:>6} {r['name']} {r['desc'][:80]}")
json.dump(out,open("gh_results2.json","w"),indent=1)
for k,v in out.items():
    if k=="known": continue
    print("== "+k)
    for r in v: print(f"  {r.get('stars','?'):>6} {r['name']}  {r.get('desc','')[:90]}")
