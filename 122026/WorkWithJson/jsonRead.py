import json
infile=open(r'./sample.json')

data=json.load(infile)

print(data)

print(data['101']['salary'])