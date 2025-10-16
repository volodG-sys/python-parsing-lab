import yaml
from ruamel.yaml import YAML
print("--- PyYAML ---")
print(yaml.safe_load(open('config.yml')))
print("--- Ruamel ---")
y = YAML()
print(y.load(open('config.yml')))
