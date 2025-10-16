import xml.etree.ElementTree as ET, re
tree = ET.parse('devices.xml')
root = tree.getroot()
m = re.match(r'\{.*\}', root.tag)
ns = m.group(0) if m else ''
for dev in root.findall(f'.//{ns}device'):
    dev_id = dev.get('id')
    vendor = None
    for k,v in dev.items():
        if k.endswith('vendor'): vendor = v
    hostname = dev.find(f'{ns}hostname').text
    print(f"{dev_id}: {hostname} ({vendor})")
