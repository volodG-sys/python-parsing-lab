import xml.etree.ElementTree as ET
for ev, elem in ET.iterparse('devices.xml', events=('end',)):
    if elem.tag.endswith('device'):
        hn = elem.find('./{http://example.com/network}hostname')
        print('Found:', elem.get('id'), hn.text)
        elem.clear()
