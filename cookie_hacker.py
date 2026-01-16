import requests

# 目标：GitHub 个人资料设置页 (只有登录才能看)
url = "https://github.com/settings/profile"

# --- 1. 只有 User-Agent 的请求 (模拟未登录) ---
headers_guest = {
    "User-Agent": "Mozilla/5.0"
}
response = requests.get(url, headers=headers_guest, allow_redirects=False)

print(f"未登录时的状态码: {response.status_code}") 
# 预期：302 (重定向去登录页) 或者 404/403


# --- 2. 带上 Cookie 的请求 (模拟已登录) ---
# ⚠️ 请把你在浏览器里复制的那一大串 Cookie 粘贴到下面
# 注意：Cookie 是非常私密的信息，不要发给别人！
my_cookie = "_octo=GH1.1.453104255.1768462213; cpu_bucket=xlg; preferred_color_mode=light; tz=Asia%2FShanghai; _device_id=19f734f67162bf77c9a41a6515415d93; saved_user_sessions=15995820%3AP1fnJuJ9LBYSqTsMMwEutN4hHg1D9DfDDyWgvrk11e-vG6Sj; user_session=P1fnJuJ9LBYSqTsMMwEutN4hHg1D9DfDDyWgvrk11e-vG6Sj; __Host-user_session_same_site=P1fnJuJ9LBYSqTsMMwEutN4hHg1D9DfDDyWgvrk11e-vG6Sj; tz=Asia%2FShanghai; color_mode=%7B%22color_mode%22%3A%22auto%22%2C%22light_theme%22%3A%7B%22name%22%3A%22light%22%2C%22color_mode%22%3A%22light%22%7D%2C%22dark_theme%22%3A%7B%22name%22%3A%22dark%22%2C%22color_mode%22%3A%22dark%22%7D%7D; logged_in=yes; dotcom_user=yakamiori; last_write_ms=1768462235607; _gh_sess=WHA43G%2F3v1J7ipptsQZ75V%2Fb8EQRafXDqA4Y4VxX946RGsMiSwuE2i6dMDuENQXwucfU3uUbcFnzoqqWPxhumDKVfvMd%2FW1m6ChbV%2B2NwstFMbG3XG4TGVQQw%2B%2BIQW8XbZ4zzgYx8l8AWhegmYCrfpnG%2FxqEAAJStlhBq%2BJXFObUz%2FPolVvgQOItcg2hrUUzsYOTAhFuRo%2FDFdybr6G6RGq8IQnoL4bWpBgCe77h1wgGfFCHnpfk94H7CesRU%2Bkhwbcill6CGTlkAJaUchwozfPNNS1W%2FxCJyFy2pNPIuVKXc3bPvEOBzGGDQ6VgmTi60olwNMOO1VxA9rlTquWUQbnhirv2fjQaQ%2FHGLqLnd73pZPCfkqR564fDvG6L7WBFw%2FzuSGNdS7UZ0GuDykhupDcsPfJecrdMXddhhgWd6uB87cRJpl9GN%2BRGx5KmxQEgirp9fKE%2FUgjMZF4k%2BRFIo63Y8EUYLe5ymRzxFC2xpZANHNeOuYC2p46UliZiLZrHNDMbMTET%2FI8%2FNJ5TUaCjbdG3Jox%2F%2BP37e8yJKe6FkbBgdp4t1nA%2F6ELFfZ%2FVm2YuLIBHhIYh6TGF50ee8WDxVX1OJZ%2Btmq1zktJzfWF%2BcNvNTXXiWKFhbA478C9VEZwz7pl%2BC3agZviAZ10tvg9zXdTlqQ9b6g4jTTCmlymM6TGY%2Fw8KsTfskWnBO1eDeU%2FfSt2JJnpovGBYUKK0a%2BN%2BCCNi1yMFaGQ0bY9zKvcnB1IgjpTY2%2BleIaSCLK0gVQGBwQ4gQXAcuCXeAA3I7V63TzOOT8nELyVW7gP71qRBai5XOMC6XvHV95Alu%2FL%2F1H%2BMfM3Olg0DvnkYWkhk2xLpX17OM03xDq5Y21%2BjnRLOSmlEPkweL5ZVICYLlSRdqjyS%2Beosjfa6JC5W8nzTrpIclovxPXzfUTdFAKBFeob8qX26feC2IY4hRqc7P51Gro%2FpLe5jtZWuCbHKwVqf7zdnDITVQ3d05JXD7X1Mj4v5Or1zKu9ETvMIY%2Fcg3WJMGpWs%2F%2Fk%2By2K8%2BVOaP5bb--Ur92pJag6Ku43IXn--sS8SIzi0LA17l6uAdzW%2BlA%3D%3D" 

headers_login = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 ...",
    "Cookie": my_cookie  # <--- 核心！把门票贴在脑门上
}

print("\n🚀 正在尝试携带 Cookie 偷渡...")
response = requests.get(url, headers=headers_login)

print(f"偷渡后的状态码: {response.status_code}") # 预期：200

if response.status_code == 200:
    print("✅ 登录成功！我看到了只有登录用户才能看的内容。")
    # 验证一下：看看网页里有没有我的用户名
    # 假设你的 GitHub 用户名是 "tony", 我们看看能不能搜到
    if "Public profile" in response.text:
        print("确认已进入 Profile 页面！")
else:
    print("❌ 登录失败，可能是 Cookie 复制错了或过期了。")