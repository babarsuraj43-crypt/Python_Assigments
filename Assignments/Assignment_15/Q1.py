numbers = [1,2,3,4,5,6]    #Stores a list of numbers.

square = list(map(lambda x:x **2 ,numbers))  #Stores a list of numbers.
                                             #map() = Applies the lambda function to each number in the list.
                                           #list() = Converts the map object into a list.
print("square:",square)