# dict1 = {'a':123,'b':456}
#
# import json
# json_str=json.dumps(dict1)
# print(json_str) # {"a": 123, "b": 456}
#
# json_string = '{"a":123,"b":456}'
# py_object = json.loads(json_string)
# print(py_object) # {'a': 123, 'b': 456}

import re
# strings = 'Words,words,words.'
strings = ' "{" hello ":" world "}" '
# result = re.split(r'\W+',strings,1)
print(strings.strip().strip('"'))
# result = re.split()
# print(result)