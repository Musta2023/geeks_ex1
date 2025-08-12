my_fav_numbers = {3,7,13,15,21}
my_fav_numbers.update([34,12])
my_friends_fav_numbers = {1,2,3,4,5,21,7,8,15,10}
print(my_fav_numbers)
#we can't remove a number from a set by index, but we can remove it by valus or choose a randome number to remove it.
my_fav_numbers.remove(12)
print(my_fav_numbers)
my_fav_numbers.pop()
print(my_fav_numbers)
our_fav_numbers = my_fav_numbers.union(my_friends_fav_numbers)
print("our favarites are",our_fav_numbers)

