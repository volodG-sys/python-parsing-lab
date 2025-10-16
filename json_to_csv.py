import json, pandas as pd
data = json.load(open('big_data.json'))
rows = [{'id':u['id'],'name':u['name'],'email':u['profile']['email'],'age':u['profile']['age']} for u in data['users']]
pd.DataFrame(rows).to_csv('users.csv', index=False)
print("Файл users.csv створено")
