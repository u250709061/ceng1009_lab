# def fizz_buzz(n):
#     for i in range(1,n+1):
#         if i % 15==0:
#             print("FizzBuzz")
#         elif i % 3==0:
#             print("Fizz")
#         elif i % 5==0:
#             print("Buzz")
#         else:
#             print(i)
# fizz_buzz(16)
# def digit_sum(n):
#     sum = 0
#     while n > 0:
#         sum += n % 10
#         n //= 10
#         print(n)
#     return sum
# print(digit_sum(1234))
# def alternate_case(s):
#     result = ''
#     for c in range(len(s)):
#         if c % 2 == 0:
#             result= result + s[c].upper()
#         else:
#             result= result + s[c].lower()
#     return result
# print(alternate_case('hello world'))
# import turtle
# def draw_polygon(t,sides,lenght):
#     for i in range(sides):
#         t.fd(lenght)
#         t.left(360/sides)
#
# t= turtle.Turtle()
# wn=turtle.Screen()
# wn.bgcolor("lightgreen")
# t.pensize(3)
# colors=["red","yellow","blue"]
# for i in range(3):
#     t.penup()
#     t.goto(-150+i*120,-30)
#     t.pendown()
#     t.color(colors[i])
#     draw_polygon(t,i+3,60)
# wn.exitonclick()
# import turtle
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range(4):
#         t.fd(size)
#         t.left(90)
#     t.end_fill()
#
# t=turtle.Turtle()
# wn=turtle.Screen()
# wn.bgcolor("lightgreen")
# for i in range(5):
#     t.penup()
#     t.goto(-165+i*70,-25)
#     t.pendown()
#     if i%2==0:
#         filled_square(t, 50, "red")
#     else:
#         filled_square(t, 50, "blue")
# wn.exitonclick()
# import turtle
# def draw_square(t,size):
#     for i in range(4):
#         t.fd(size)
#         t.lt(90)
# t=turtle.Turtle()
# wn=turtle.Screen()
# wn.bgcolor("lightgreen")
# t.pensize(2)
# for i in range(12):
#     draw_square(t,80)
#     t.left(30)
# wn.exitonclick()
# import turtle
# def draw_square(t,size,fill):
#     if fill:
#         t.begin_fill()
#     for i in range (4):
#         t.forward(size)
#         t.left(90)
#     if fill:
#         t.end_fill()
# t=turtle.Turtle()
# t.speed(0)
# wn=turtle.Screen()
# wn.bgcolor("lightgreen")
# size=40
# for row in range(6):
#     for col in range(6):
#         t.penup()
#         t.goto(-120+col*size,-120+row*size)
#         t.pendown()
#         draw_square(t,size,(row+col)%2==0)
# wn.exitonclick()




