import json
with open('big_data.json') as f:
    data = json.load(f)
print("Ключі:", list(data.keys()))
for u in data['users']:
    print(u['name'], u['profile']['email'])
