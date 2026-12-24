import urllib.request, json, time
def get(url):
    req=urllib.request.Request(url, headers={"User-Agent":"audit-agent","Accept":"application/vnd.github+json"})
    return json.load(urllib.request.urlopen(req,timeout=30))
queries=[("snap-cookie","snapchat cookie in:name,description,readme"),
("snap-bot","snapchat bot in:name,description"),
("snap-login","snapchat login session api in:name,description"),
("sessid","sessionid hijack in:name,description,readme"),
("tt-sess","tiktok sessionid cookie in:name,description,readme")]
out={}
for key,q in queries:
    url="https://api.github.com/search/repositories?q="+urllib.parse.quote(q)+"&sort=stars&order=desc&per_page=6"
    try:
        d=get(url); out[key]=[{"name":r["full_name"],"stars":r["stargazers_count"],"updated":r["pushed_at"][:10],"desc":(r["description"] or "")[:140],"url":r["html_url"]} for r in d.get("items",[])]
        print(key,len(out[key]))
    except Exception as e: out[key]=[{"name":"ERR"}]; print(key,"ERR",str(e)[:40])
    time.sleep(7)
json.dump(out,open("gh_results3.json","w"),indent=1)
for k,v in out.items():
    print("== "+k)
    for r in v: print(f"  {r.get('stars','?'):>6} {r['name']}  {r.get('desc','')[:85]}")
