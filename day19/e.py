age=int(input("please enter your age: "))

print("invalid age entered...!!\n'you are just born baby'") if not age else (print("yayy...you are eligible to vote") if age>=18 else print("no...you are not eligible to vote\nas your age is",age))
