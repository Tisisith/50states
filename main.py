# import csv
# with open('weather_data.csv') as file:
#     data = csv.reader(file)
#     temperatures = []
#     for row in data:
#         if row[1] != 'temp':
#             temperatures.append(int(row[1]))
#     print(temperatures)


'''This program reads the csv file using the csv module and also appends the integer '''



# import pandas

# data = pandas.read_csv('weather_data.csv')
# monday = data[data.day == 'Monday']
# monday_temp = monday.temp[0]
# monday_temp_F = monday_temp * 9/5 + 32
# print(monday_temp_F)


# data_dict = {
#     "students": ["Amy", "James", "Angela"],
#     "scores": [76, 56, 65]
# }

# data = pandas.DataFrame(data_dict)
# print(data)



import pandas as pd

data = pd.read_csv("squirrel_count.csv")

grey_squirrel = len(data[data['Primary Fur Color'] == 'Gray'])
red_squirrel = len(data[data['Primary Fur Color'] == 'Cinnamon'])
black_squirrel = len(data[data['Primary Fur Color'] == 'Black'])
print(grey_squirrel)
print(red_squirrel)
print(black_squirrel)

data_dict = {
    "Fur Color": ["Gray","Cinnamon","Black"],
    "Count": [grey_squirrel,red_squirrel,black_squirrel]
}

new_data = pd.DataFrame(data_dict)
new_data.to_csv("new_squirrel_count.csv")