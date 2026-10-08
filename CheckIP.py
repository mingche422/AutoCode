import os
import requests

PROXY = "http://chem:123456@47.108.144.83:8080"

URLS = [
    "https://ifconfig.me/ip",
    "https://icanhazip.com",
    "https://api.ip.sb/ip",
    "http://httpbin.org/ip",
]


def test(name):
    print(f"\n===== {name} =====")

    for url in URLS:
        try:
            r = requests.get(url, timeout=10)
            print(f"{url}")
            print(f"HTTP {r.status_code}: {r.text.strip()}")
        except Exception as e:
            print(f"{url}")
            print(f"失败: {e}")


# 保存原环境
old = {
    "HTTP_PROXY": os.environ.get("HTTP_PROXY"),
    "HTTPS_PROXY": os.environ.get("HTTPS_PROXY"),
    "ALL_PROXY": os.environ.get("ALL_PROXY"),
}

# 代理前
test("代理前")


# 临时设置代理
os.environ["HTTP_PROXY"] = PROXY
os.environ["HTTPS_PROXY"] = PROXY
os.environ["ALL_PROXY"] = PROXY

# 代理后
test("代理后")


# 恢复环境
for key, value in old.items():
    if value is None:
        os.environ.pop(key, None)
    else:
        os.environ[key] = value

print("\n===== 环境变量已恢复 =====")

# 恢复后
test("恢复后")
