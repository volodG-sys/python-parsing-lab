import xmltodict, json, yaml
x = xmltodict.parse(open('devices.xml').read())
json.dump(x, open('devices.json','w'), indent=2)
yaml.safe_dump(x, open('devices.yml','w'), sort_keys=False)
print("XML → JSON → YAML успішно")
