'''
Output:

Enter your name: Sindhuja
Enter your age: 18
Enter your college name: ABC College
Are you a cybersecurity student? True

Name: Sindhuja
Age: 18
College: ABC College
Cybersecurity student: True
'''

name = input("Enter your name: ")
age = int(input("Enter your age: "))
college_name = input("Enter your college name: ")
is_cybersecurity_student = input("Are you a cybersecurity student? (True/False): ") == "True"

print("\nName:", name)
print("Age:", age)  
print("College:", college_name)
print("Cybersecurity student:", is_cybersecurity_student)

print(type(name))
print(type(age))
print(type(college_name))
print(type(is_cybersecurity_student))
