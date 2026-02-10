import  random

chars = "sbywgda7e6923476ewsşds-*/?=/+%&/()g"
pass_len = int(input("kaç harf olacak:"))
               
my_pass = ""
for i  in range(pass_len):
    my_pass += random.choice(chars)


print(my_pass)
      

 
   
