I set up the user table up using mapped column to manage the attributes.
The id is the primary key. Then I also have name, email, and list of orders to back populate users to..
Then, came the products table where I used ID as the primary key. For the rest of the attributes I used
name, price and orders to back_populate produts too.
The last table is Orders same pattern. Id for primary key then user_id as foreignkey to specify who's,
and product_id to specify what, then we have quantity to show how many.

I added 2 users Kristina and Jade. Each has an email.
Then I added 3 products; shirt, pants, shoes. Each has its own price 
To save them session.commit()

the I set 4 orders @ for each user originally. 

Now its time for queries
one to print all users
one to print all products
one to print all orders, I had mark that out because it kept throwing an error

then i changed the price of shoes from $50 to $100

then I deleted the 2nd user Jade
to make sure then deleting worked I made a user query

Then I did the part 6 bonus
I made a order count for all unshipped orders. Shipped is set to false because none of the orders have been sent

then print total orders per a user. This was a little harder for me. I had never used func.count yet but i got it.
