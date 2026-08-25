import os
import requests

PROXY = "http://chem:123456@47.108.144.83:8080"
IP_API = "https://api.ipify.org"


def get_ip():
    try:
        response = requests.get(
            IP_API,
            timeout=10
        )
        response.raise_for_status()
        return response.text.strip()
    except Exception as e:
        return f"查询失败: {e}"


# 保存原来的环境变量
old_http_proxy = os.environ.get("HTTP_PROXY")
old_https_proxy = os.environ.get("HTTPS_PROXY")
old_all_proxy = os.environ.get("ALL_PROXY")

print("=" * 50)
print("① 代理前")
print("=" * 50)

ip_before = get_ip()
print("公网 IP:", ip_before)


print()
print("=" * 50)
print("② 临时设置代理")
print("=" * 50)

os.environ["HTTP_PROXY"] = PROXY
os.environ["HTTPS_PROXY"] = PROXY
os.environ["ALL_PROXY"] = PROXY

print("HTTP_PROXY =", os.environ["HTTP_PROXY"])
print("HTTPS_PROXY =", os.environ["HTTPS_PROXY"])


print()
print("=" * 50)
print("③ 代理查询")
print("=" * 50)

ip_proxy = get_ip()
print("公网 IP:", ip_proxy)


print()
print("=" * 50)
print("④ 恢复原来的环境变量")
print("=" * 50)


def restore_env(name, value):
    if value is None:
        os.environ.pop(name, None)
    else:
        os.environ[name] = value


restore_env("HTTP_PROXY", old_http_proxy)
restore_env("HTTPS_PROXY", old_https_proxy)
restore_env("ALL_PROXY", old_all_proxy)

print("环境变量已恢复")


print()
print("=" * 50)
print("⑤ 恢复后再次查询")
print("=" * 50)

ip_after = get_ip()
print("公网 IP:", ip_after)


print()
print("=" * 50)
print("结果")
print("=" * 50)

if not ip_before.startswith("查询失败") and not ip_proxy.startswith("查询失败"):
    if ip_before != ip_proxy:
        print("✅ 代理生效")
        print("代理前 :", ip_before)
        print("代理后 :", ip_proxy)
    else:
        print("⚠️ 代理可能没有生效")
        print("代理前 :", ip_before)
        print("代理后 :", ip_proxy)
else:
    print("⚠️ 无法判断代理是否生效")
    print("代理前 :", ip_before)
    print("代理后 :", ip_proxy)

print()
print("恢复后 IP:", ip_after)
