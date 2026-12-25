num = [1,2,3,4,5,6,7,8,9,10]

count_even = len(list(filter(lambda x:x%2 == 0,num)))

#filter() = Selects only even numbers from the list.
#list() = Converts the filter object into a list.
#len() = Counts the total number of even elements.

print("count of even no: ",count_even)