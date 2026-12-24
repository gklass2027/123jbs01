import urllib.request, json, time
queries = [
 ("iphone-exploits","ios exploit in:name,description,readme"),
 ("iphone-exploits2","iphone jailbreak exploit in:name,description"),
 ("iphone-forensic","iphone backup extractor forensic in:name,description"),
 ("iphone-remote","iphone remote control screen in:name,description"),
 ("tiktok-session","tiktok session cookie login in:name,description,readme"),
 ("tiktok-api","tiktok api scraper in:name,description"),
 ("snapchat","snapchat session api in:name,description,readme"),
 ("social-osint","social media osint account in:name,description"),
 ("imessage","imessage exploit pegasus in:name,description,readme"),
]
out={}
for key,q in queries:
    url="https://api.github.com/search/repositories?q="+urllib.parse.quote(q)+"&sort=stars&order=desc&per_page=8"
    req=urllib.request.Request(url, headers={"User-Agent":"audit-agent","Accept":"application/vnd.github+json"})
    try:
        d=json.load(urllib.request.urlopen(req,timeout=30))
        out[key]=[{"name":r["full_name"],"stars":r["stargazers_count"],"updated":r["pushed_at"][:10],"desc":(r["description"] or "")[:150],"url":r["html_url"]} for r in d.get("items",[])]
        print(key, len(out[key]))
    except Exception as e:
        out[key]=[{"name":"ERR "+str(e)[:60]}]; print(key,"ERR",e)
    time.sleep(7)
json.dump(out,open("gh_results.json","w"),indent=1)
for k,v in out.items():
    print("== "+k)
    for r in v: print(f"  {r.get('stars','?'):>6} {r['name']}  {r.get('desc','')[:90]}")
