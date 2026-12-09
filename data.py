def data():
    patients=[
        {"Name":"ali",
         "Age":"",
         "Date":12-6,},
        {"Name":"ahsan",
         "Age":"",
         "Date":11-6}
    ]
    for patient in patients:
       for field,values in patient.items():
         if values=="":
           print(f"{patient['Name']}> Missing {field}")
data()