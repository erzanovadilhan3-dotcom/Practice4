import json

with open("sample-data.json") as f:
    data = json.load(f)

print("Interface Status")
print("=" * 80)
print(f"{'DN':50} {'Description':20} {'Speed':8} {'MTU':6}")
print("-" * 80)

for item in data["interfaces"]:
    dn = item.get("dn", "")
    desc = item.get("description", "")
    speed = item.get("speed", "")
    mtu = item.get("mtu", "")

    print(f"{dn:50} {desc:20} {speed:8} {mtu:6}")