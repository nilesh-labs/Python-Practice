import json
infile=open(r'./sample.json')

data=json.load(infile)
print(data)

outfile=open(r"./sampleback.json",'w')

json.dump(data,outfile,indent=2)

outfile.close()