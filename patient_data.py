def data():
    patients=[ 
        {"Name":"ali",
             "Age":"",
             "Date":12-6,},

        {"Name":"ahsan",
        "Age":"12",
        "Date":11-6}]
    for patient in patients:
        for fields,values in patient.items():
            if values=="":
                print(f"{patient['Name']}>> {fields}")
data()