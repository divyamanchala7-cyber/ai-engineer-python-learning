import json

employee = {
    "name": "Divya",
    "role": "Oracle DBA",
    "experience": 15
}

json_data = json.dumps(employee, indent=4)

print(json_data)