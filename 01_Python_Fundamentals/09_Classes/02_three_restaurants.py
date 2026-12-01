# 9-2. Three Restaurants: Start with your class from Exercise 9-1 Create
#                         three different instances from the class, and 
#                         call describe_restaurant() for each instance.

# class restaurant is from ex: 9.1


from restaurant import Restaurant


restaurant_1 = Restaurant("Hotel Lotus", "Continental")
restaurant_2 = Restaurant("Hotel Hot Buket", "Non-Vegetarian")
restaurant_3 = Restaurant("Hotel Naraya", "Vegetarian")

restaurant_1.describe_restaurant()
restaurant_2.describe_restaurant()
restaurant_3.describe_restaurant()