tool_input = [
    {
        "type": "function",
        "function": {
            "name": "search_reddit",
            "description": "Search Reddit for posts about a topic. Use this first to find relevant posts.",
            "parameters": {
                "type": "object",
                "properties": {
                    "topic":     {"type": "string", "description": "The search query"},
                    "subreddit": {"type": "string", "description": "Subreddit to search, default 'all'"},
                    "maxpost":   {"type": "string", "description": "Number of posts, max 15"}
                },
                "required": ["topic"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_comments",
            "description": "Get top comments from a specific Reddit post by its ID. Use after search to dig deeper.",
            "parameters": {
                "type": "object",
                "properties": {
                    "post_id": {"type": "string", "description": "The Reddit post ID from search results"},
                    "limit":   {"type": "string", "description": "Number of comments to fetch"}
                },
                "required": ["post_id"]
            }
        }
    }
]
