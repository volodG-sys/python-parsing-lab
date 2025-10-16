from lxml import etree
ns = {'n':'http://example.com/network','hw':'http://example.com/hw'}
doc = etree.parse('devices.xml')
for dev in doc.xpath('//n:device', namespaces=ns):
    print(dev.get('id'), dev.find('n:hostname',namespaces=ns).text, dev.get('{http://example.com/hw}vendor'))
