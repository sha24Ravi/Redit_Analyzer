import requests

def search_reddit(topic:str,subreddit:str="all",maxpost:str="5"):
    if subreddit == "all":
        url = "https://www.reddit.com/search.json"
        params = {"q": topic, "sort": "top", "t": "month", "limit": maxpost}
    else:
        url = f"https://www.reddit.com/r/{subreddit}/search.json"
        params = {"q": topic, "sort": "top", "t": "month", "limit": maxpost, "restrict_sr": 1}
    headers = {"User-Agent": "reddit-agent/1.0"}
    res = requests.get(url, params=params, headers=headers)
    data = res.json()
    if "data" not in data:
        return {"error": f"Reddit error: {data}"}
    posts = data["data"]["children"]
    return [
       {
        "id": p["data"]["id"],
        "title": p["data"]["title"],
        "score": p["data"]["score"],
        "url": p["data"]["url"],
        "num_comments": p["data"]["num_comments"],
        "selftext": p["data"]["selftext"][:500]
       }
       for p in posts      
    ]

def get_comments(post_id:str,limit:int="5"):
    url = f"https://www.reddit.com/comments/{post_id}.json"
    headers = {"User-Agent": "reddit-agent/1.0"}
    res= requests.get(url,headers=headers)
    data= res.json()
    comments = data[1]["data"]["children"]
    return [
        c["data"]["body"]
        for c in comments
        if c["kind"] == "t1" and len(c["data"].get("body", "")) > 20
    ][:int(limit)]