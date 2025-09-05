# get rid of duplicates

student = {
    "id1":{
        "name":"David",
        "grade":"9",
        "subject":['Maths', 'Science', 'English']

        },
    "id2":{
       "name":"Sara",
        "grade":"9",
        "subject":['Commercial', 'Civic Education', 'English']

    },
    "id3":{
        "name":"David",
        "grade":"9",
        "subject":['Maths', 'Science', 'English']

    },
    "id4":{
        "name":"John",
        "grade":"10",
        "subject":['Maths', 'Biology', 'English']

    }
}

result = {}
for key, value in student.items():
    if value not in result.values():
        result[key] = value

print("without duplicates")
print(result)