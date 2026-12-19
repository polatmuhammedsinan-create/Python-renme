
#------------- dict ---------------

#person = {'name':'ali','languages':['python','C#']}

# result = person['name']
# result = person['languages']
# result = person['languages'][0]



# ------------------json---------------
import json


# person_string = '{"name":"Ali","languages":["Python","C#"]}'
# ------------------JSON string to Dic------------------
# result = json.loads(person)
# result = result["name"]


# with open("person.json") as f:
#     data = json.load(f)
#     print(data["name"])





# person_dict = {
#     "name":"Ali",
#     "languages":["Python","C#"]
# }


# ------------------  Dic to JSON string------------------

# result = json.dumps(person_dict)
# print(result)
# print(type(result))






# with open("person.json","w") as f:           # dosyaya gönderme
#     json.dump(person_dict,f)





person_string = '{"name":"Ali","languages":["Python","C#"]}'
person_dict = {"name":"Ali","languages":["Python","C#"]}


person_dict = json.loads(person_string)

result = json.dumps(person_dict,indent=4,sort_keys=True)
print(person_dict)
print(result)