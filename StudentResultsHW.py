a = ''
l = []
l2 = []
l3 = []
ll3 = len(l3) - 2

low = 100
high = 0
second_highest = 0
difference = 100
name = ''
name2 = ''
age = 0
age2 = 0

while True:
    a = input('Please enter the students name.')
    l.append(a)
    if a == 'stop':
        break
    b = int(input('Please enter the students age.'))
    l.append(b)
    c = int(input('Please enter how many marks the student got.'))
    l.append(c)
    l2.append(l)
    l = []



for i in l2:
    if i[2] < low:
        low = i[2]
        name = i[0]
        age = i[1]
    if i[2] > high:
        second_highest = high
        high = i[2]
        name2 = i[0]
        age2 = i[1]

if second_highest == 0:
    for j in l2:
        if high - j[2] < difference:
            difference = high - j[2]
            
        

    
    

print(second_highest)
    







print('{} scored the lowest mark of {} and is {} years old, {} scored the second highest mark of {} and is {} years old.'.format(name, low, age, name2, high, age2))


# student_details = [['hiruka', 90], ['max', 98], ['josh', 19], ['james', 100]]

# high = 0
# name = ''

# for i in student_details:
#     if i[1] > high:
#         high = i[1]
#         name = i[0]
    

# print('{} scored the highest with a mark of {}.'.format(name, high))




    