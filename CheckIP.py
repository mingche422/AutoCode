import requests

PROXY = "http://chem:123456@47.108.144.83:8080"
IP_API = "https://api.ipify.org"


def get_ip(proxies=None):
    try:
        response = requests.get(
            IP_API,
            proxies=proxies,
            timeout=10
        )
        response.raise_for_status()
        return response.text.strip()
    except Exception as e:
        return f"查询失败: {e}"


print("=" * 50)
print("代理前")
print("=" * 50)

ip_before = get_ip()
print("公网 IP:", ip_before)


print()
print("=" * 50)
print("代理后")
print("=" * 50)

proxies = {
    "http": PROXY,
    "https": PROXY,
}

ip_after = get_ip(proxies)
print("公网 IP:", ip_after)


print()
print("=" * 50)
print("结果")
print("=" * 50)

if ip_before != ip_after:
    print("✅ 代理生效")
    print(f"代理前: {ip_before}")
    print(f"代理后: {ip_after}")
else:
    print("⚠️ 代理前后 IP 相同")
    print(f"IP: {ip_before}")
