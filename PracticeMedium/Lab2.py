# # #my_list = []
# # #for i in range(5):
# #     #value = input("Enter your Number: ")
# #     #my_list.append(value)
# # #print("The given number is: ")
# # #print(my_list)

# # #my_list = []
# # #for i  in range(5):
# #     #value = input("Enter your number: ")
# #     #my_list.append(value)
# # #my_list.sort()
# # #print(my_list)

# # #my_list1 = []
# # #print("Enter objects of first list ")
# # #for i in range(5):
# #     #value = input("Enter your Number: ")
# #     #n = int(value)
# #     #my_list1.append(n)

# # #my_list2=[]
# # #print("Enter objects of second list: ")
# # #for i in range(5):
# #     #value = input("Enter your Number: ")
# #     #n = int(value)
# #     #my_list2.append(n)

# # #my_list3 = my_list1 + my_list2
# # #print(my_list3)


# # #List = ["Geeks", "for", "Geeks"]
# # #print("\n list of multiple values")
# # #print(List)

# # #List2 = ["Geeks", "for"], ["Geeks"]
# # #print("\nMulti-Dimensional array")
# # #print(List2)

# # #print(List[0])
# # #print(List[2])


# # #print(List[-2])
# # #print(List[-1])

# # #Dict = {"Name" : "Geeks", 1: [1, 2, 3, 4]}
# # #print("Creating Dictionary: ")
# # #print(Dict)

# # #print("Acessing an element using get: ")
# # #print(Dict.get(1))

# # #myDict = {x: x**2 for x in [1, 2, 3, 4, 5]}
# # #print(myDict)

# # from collections import OrderedDict
# # print("Before deleting:\n")
# # od = OrderedDict()
# # od['a'] = 1
# # od['b'] = 2
# # od['c'] = 3
# # od['d'] = 4
# # for key, value in od.items():
# #  print(key, value)
# # print("\nAfter deleting:\n")
# # od.pop('c')
# # for key, value in od.items():
# #  print(key, value)
# # print("\nAfter re-inserting:\n")
# # od['c'] = 3
# # for key, value in od.items(): 
# #  print(key, value)

# from collections import ChainMap

# d1 = {'a': 1, 'b': 2}
# d2 = {'c': 3, 'd': 4}
# d3 = {'e': 5, 'f': 6}

# c = ChainMap(d1, d2, d3)
# print(c)
# print(c['a'])
# print(c['f'])
# Tuple = ('Geeks', 'For')
# print("\nTuple with the use of String: ")
# print(Tuple)

# list1 = [1, 2, 4, 5, 6]
# print("\nTuple using List: ")
# Tuple = tuple(list1)

# print("First element of tuple")
# print(Tuple[0])

# print("\nLast element of tuple")
# print(Tuple[-1])

# print("\nThird last element of tuple")
# print(Tuple[-3])

# from collections import namedtuple
# Student = namedtuple('Student',['name','age','DOB'])

# S = Student('Ali','18','2542004')

# print ("The Student age using index is : ",end ="")
# print (S[1])

# print ("The Student name using keyname is : ",end ="")
# print (S.name)

# Set = set([1, 2, 'Geeks', 4, 'For', 6, 'Geeks'])
# print("\nSet with the use of Mixed Values")
# print(Set)

# print("\nElements of set: ")
# for i in Set:
#  print(i, end =" ")
# print()
# print("Geeks" in Set)

# current_temperature = float(input("Enter room temperature in °C: "))
# current_light_level = input("Enter light level ('low' or 'sufficient'): ")

# fan_state = "OFF"
# light_state = "OFF"
# fan_action = "No action"
# light_action = "No action"

# if current_temperature > 30:
#     fan_state = "ON"
#     fan_action = "Turn ON Fan"
# else:
#     fan_state = "OFF"
#     fan_action = "Turn OFF Fan"

# light_clean = current_light_level.strip().lower()

# if light_clean == "low":
#     light_state = "ON"
#     light_action = "Turn ON Light"
# elif light_clean == "sufficient":
#     light_state = "OFF"
#     light_action = "Turn OFF Light"
# else:
#     light_action = "Keep current state"

# print("\n----------------------------------------")
# print("🤖 SMART ROOM AGENT REPORT")
# print("----------------------------------------")
# print("📥 Current Percepts:", "Temp =", current_temperature, "°C | Light =", current_light_level)
# print("⚙️  Internal State :", "Fan is", fan_state, "| Light is", light_state)
# print("🚀 Selected Actions:", fan_action, "and", light_action)
# print("----------------------------------------")


# class Device:
#     def __init__(self, name, status):
#         self.name = name
#         self.status = status

# gadget = Device("Smart Thermostat", "Active")
# print(gadget.__dict__)


# def student_data(student_id, **kwargs):
#     print(f"Student ID: {student_id}")
#     if "student_name" in kwargs:
#         print(f"Student Name: {kwargs['student_name']}")
#     if "student_class" in kwargs:
#         print(f"Student Class: {kwargs['student_class']}")

# student_data(student_id="S101")
# print("-" * 20)
# student_data(student_id="S102", student_name="Alex", student_class="Grade 10")

# class Student:
#     def __init__(self, student_name, marks):
#         self.student_name = student_name
#         self.marks = marks

# student = Student("John Doe", 85)

# print("Original Values:")
# print("Name:", student.student_name)
# print("Marks:", student.marks)

# student.student_name = "Jane Smith"
# student.marks = 92

# print("\nModified Values:")
# print("Name:", student.student_name)
# print("Marks:", student.marks)


# class Student:
#     def __init__(self, student_id, student_name):
#         self.student_id = student_id
#         self.student_name = student_name

# student_instance = Student("S001", "Emma Watson")

# student_instance.student_class = "Science Track"
# print("After adding student_class:")
# print(student_instance.__dict__)

# del student_instance.student_name
# print("\nAfter removing student_name:")
# print(student_instance.__dict__)


# class Student:
#     def __init__(self, student_id, student_name, student_class=None):
#         self.student_id = student_id
#         self.student_name = student_name
#         if student_class:
#             self.student_class = student_class

# student1 = Student("V10", "Jacqueline Fitzgerald")
# student2 = Student("V11", "Liam Neeson", "Class X")

# print(f"Student 1: {student1.student_id}, {student1.student_name}")
# print(f"Student 2: {student2.student_id}, {student2.student_name}, {getattr(student2, 'student_class', '')}")


# import sys

# class Student:
#     def __init__(self, student_id, student_name):
#         self.student_id = student_id
#         self.student_name = student_name

# student = Student(101, "Jacqueline Fitzgerald")

# base_size = sys.getsizeof(student)
# dict_size = sys.getsizeof(student.__dict__)
# total_memory = base_size + dict_size

# print(f"Base instance memory usage: {base_size} bytes")
# print(f"Internal dictionary namespace memory usage: {dict_size} bytes")
# print(f"Total calculated memory footprint: {total_memory} bytes")



#import sys

# class OptimizedStudent:
#     __slots__ = ['student_id', 'student_name']
    
#     def __init__(self, student_id, student_name):
#         self.student_id = student_id
#         self.student_name = student_name

# optimized_student = OptimizedStudent(101, "Jacqueline Fitzgerald")

# base_size = sys.getsizeof(optimized_student)

# print(f"Optimized instance memory usage: {base_size} bytes")
# print("Has __dict__ attribute:", hasattr(optimized_student, '__dict__'))

# class Trapezoid:
#     def __init__(self, name, a, b, h):
#         self.name = name
#         self.a = a
#         self.b = b
#         self.h = h

#     def calculate_area(self):
#         return 0.5 * (self.a + self.b) * self.h


# class Parallelogram:
#     def __init__(self, name, base, height):
#         self.name = name
#         self.base = base
#         self.height = height

#     def calculate_area(self):
#         return self.base * self.height


# shape1 = Trapezoid("Trapezoid A", 5, 7, 4)
# shape2 = Parallelogram("Parallelogram A", 8, 5)

# print(f"{shape1.name} Area: {shape1.calculate_area()}")
# print(f"{shape2.name} Area: {shape2.calculate_area()}")


# class ShapeComparator:
#     def __init__(self):
#         self.results = {}

#     def store_areas(self, shapes_list):
#         for shape in shapes_list:
#             self.results[shape.name] = shape.calculate_area()

#     def find_largest_shape(self):
#         largest_name = max(self.results, key=self.results.get)
#         return largest_name, self.results[largest_name]


# shapes = [
#     trapezoid("Trapezoid A", 5, 7, 4),
#     trapezoid("Trapezoid B", 10, 12, 6),
#     parallelogram("Parallelogram A", 8, 5),
#     parallelogram("Parallelogram B", 12, 8)
# ]

# comparator = ShapeComparator()
# comparator.store_areas(shapes)

# print("Stored Results Dictionary:", comparator.results)

# largest_name, largest_area = comparator.find_largest_shape()
# print(f"Largest Shape: {largest_name} with Area: {largest_area}")

class Trapezoid:
    def __init__(self, name, a, b, h):
        self.name = name
        self.a = a
        self.b = b
        self.h = h

    def calculate_area(self):
        return 0.5 * (self.a + self.b) * self.h


class Parallelogram:
    def __init__(self, name, base, height):
        self.name = name
        self.base = base
        self.height = height

    def calculate_area(self):
        return self.base * self.height


class ShapeComparator:
    def __init__(self):
        self.results = {}

    def store_areas(self, shapes_list):
        for shape in shapes_list:
            self.results[shape.name] = shape.calculate_area()

    def find_largest_shape(self):
        largest_name = max(self.results, key=self.results.get)
        return largest_name, self.results[largest_name]


shapes = [
    Trapezoid("Trapezoid A", 5, 7, 4),
    Trapezoid("Trapezoid B", 10, 12, 6),
    Parallelogram("Parallelogram A", 8, 5),
    Parallelogram("Parallelogram B", 12, 8)
]

comparator = ShapeComparator()
comparator.store_areas(shapes)

print("Stored Results Dictionary:", comparator.results)

largest_name, largest_area = comparator.find_largest_shape()
print(f"Largest Shape: {largest_name} with Area: {largest_area}")
































