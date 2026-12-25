import requests

resp = requests.get("https://api.github.com/users/zzz_no_such_user_12345", timeout=10)
print(f"状态码: {resp.status_code}")

data = resp.json()          # 也可以对比 json.loads(resp.text)
print(f"用户名: {data['login']}")
print(f"粉丝数: {data['followers']}")
