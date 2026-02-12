import math
import Numpy as np
import copy

#line stripping & split & turn str to int function (default)
def line_strip_split(line):
    line = line.rstrip()
    line = line.split()
    length = len(line)
    for x in range (length):
        line[x] = int(line[x])
    return line


#create default zero vectors
def vector(x, y):
    vectors = []
    for item in range (x):
        vector = np.zeros(y)
        vectors.append(vector)
    return vectors


# read lines and save history value into vector, return entries
def history_value(file, history_vectors):
    entries = 0
    for line in file:
        line = line_strip_split(line)
        customer = line[0]
        item = line[1]
        if history_vectors[(item-1)][customer-1] == 0:
            entries = entries +1
            history_vectors[(item-1)][customer-1] = 1
    return history_vectors, entries

#full(combine) history functions
def history(file):
    #read first line
    first_line = file.readline()
    first_line = line_strip_split(first_line)
    item_no = first_line[1]
    customer_no = first_line[0]

    #create history vector
    history_vectors = vector(item_no, customer_no)
    history_values = history_value(file, history_vectors)
    return history_values


#cal angles between vectors
def calcu_angle(x,y):
    norm_x = np.linalg.norm(x)
    norm_y = np.linalg.norm(y)
    cos_theta = np.dot(x, y) / (norm_x * norm_y)
    theta = math.degrees(math.acos(cos_theta))
    return theta


#cal e angles (in degrees) between every pair of items
def angle(history_vector):
    item_no = len(history_vector)
    angle_vector = vector(item_no, item_no)
    sum = 0
    count = 0

    #loop for finding angles between each pair of vector
    for x in range (item_no):
        for y in range (x+1, item_no):
            if x < y:
                angle_vector[x][y] = round(calcu_angle(history_vector[x], history_vector[y]),2)
                angle_vector[y][x] = angle_vector[x][y]
                sum = sum + angle_vector[x][y]
                count = count + 1
                
    #find average
    average = round(sum/count, 2)
    return angle_vector, average


#read query file
def query_read():
    file = open("queries.txt","r")
    query = []
    for line in file:
        line = line_strip_split(line)
        query.append(line)
    file.close()
    return query

#print item matching loop
def match(query, angles):
    #query loop
    for i in range (len(query)):
        #create empty array each query line
        recommend_list = []

        #print items in shopping cart
        cart_str = ", ".join(str(item) for item in query[i])
        print("Shopping cart: ", cart_str)

        #item in a query line loop
        for item in query[i]:

            #call MIN function to find min value
            temp = MIN(angles[item-1], query[i])

            #print item matching 
            if temp != -1:
                min_value = temp[0]
                index = temp[1]
                print("Item: " , item , "; match: ", index,"; angle: ", min_value)

                #append recommend item to recommend array
                recommend_list.append(index)
            else:
                print("Item: ", item , " no match")
        
        #call recommend function to print the list
        recommend(recommend_list)
        print()
        

#find min value in vector
def MIN(angle,item_list):

    #copy angle list to vector
    vector = copy.deepcopy(angle)

    #turn the angle of item in cart to 0
    if len(item_list) > 1:
        for item in item_list:
            index = item-1
            vector[index] = 0

    #create vector without 0 to find min
    non_zero_vector = [x for x in vector if x != 0]

    #find min
    min_value = min(non_zero_vector)

    #return min_value and item no. if min value is not = to 90
    if min_value <90 :
        for index in range(len(vector)):
            if vector[index] == min_value:
                return min_value, index+1
    else:
        return -1


#print recommend list 
def recommend(r_list):
    r_list = list(set(r_list))
    r_list = ' '.join(str(item) for item in r_list)
    print("Recommend: ", r_list)


# MAIN
#open history file
def hi():
    file = open("history.txt","r")

    #make a item history vector
    history_vectors = history(file)
    history_values = history_vectors[0]
    entries = history_vectors[1]

    file.close()

    #read query
    query = query_read()

    #call angle() to find average angle and angles between each vectors
    temp = angle(history_values)
    angles = temp[0]
    average = temp[1]

x = [0,1,2,1]
norm_x = np.linalg.norm(x)

print(norm_x)











            
