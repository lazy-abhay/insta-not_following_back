import json

with open("following.json", "r", encoding="utf-8") as f:
    following_data = json.load(f)

with open("followers_1.json", "r", encoding="utf-8") as f:
    followers_data = json.load(f)

followers_usernames = {
    item["value"]
    for user in followers_data
    for item in user["string_list_data"]
}

not_following_back_hrefs = [
    item["href"]
    for user in following_data["relationships_following"]
    for item in user["string_list_data"]
    if item["href"].rstrip("/").split("/")[-1] not in followers_usernames
]

not_following_back_hrefs.sort()

with open("not_following_back.txt", "w", encoding="utf-8") as f:
    for href in not_following_back_hrefs:
        f.write(href + "\n")

print(f"Total: {len(not_following_back_hrefs)}")
