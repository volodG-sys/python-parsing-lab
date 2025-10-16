import json
from jsonschema import validate, ValidationError
schema = json.load(open('schema.json'))
data = json.load(open('big_data.json'))
try:
    validate(data,schema)
    print("JSON відповідає схемі ")
except ValidationError as e:
    print("Помилка:",e.message)
