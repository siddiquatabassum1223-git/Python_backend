import json

def calculate_bonus(experience,salary):
    if experience<=2:
        bonus = salary * 0.05
    elif experience>=5:
        bonus = salary * 0.10
    else:
        bonus = salary * 0.20
    return bonus


def save_data(employee_data):
    with open('data/Employees.json','w') as file_obj:
          json.dump(employee_data,file_obj)
    print("File data got saved")


def load_data():
    try:
        employee_data =  None
        with open('data/Employees.json','r') as file_obj:
            file_data = file_obj.read()
            if file_data:
                employee_data =  json.loads(file_data)
                print("loaded........")
                print("All data", employee_data)
            else:
                return []
                
        return employee_data
    except FileNotFoundError:
        print('File Not found')
        return[]
    except:
        print("got unexpected error")