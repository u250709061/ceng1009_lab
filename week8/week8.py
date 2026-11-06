# grate = float(input("Enter a grate: "))
# def gardemarke(grate):
#     if grate>=90:
#         print("A"),
#     elif grate>=80:
#         print("B")
#     elif grate>=70:
#         print("C")
#     elif grate>=60:
#         print("D")
#     else:
#         print("F")
# gardemarke(grate)
# import turtle
# def choseColor(h):
#     if h >= 200:
#         return "red"
#     elif h >= 100:
#         return "yellow"
#     else:
#         return "green"
# def bar(t,h,gap):
#     t.penup()
#     t.left(90)
#     t.fd(h+gap)
#     t.write(" " +str(h))
#     t.backward(h+gap)
#     t.right(90)
#     t.pendown()
#     t.fillcolor(choseColor(h))
#     t.begin_fill()
#     t.left(90)
#     t.fd(h)
#     t.right(90)
#     t.fd(40)
#     t.right(90)
#     t.forward(h)
#     t.left(90)
#     t.end_fill()
# def barchart(data):
#     max_height = max(data)
#     num_bars = len(data)
#     border=10
#     gap = (max_height + border)/ 25
#     wn = turtle.Screen()
#     right =40*num_bars + border
#     top= max_height + 4* border
#     wn.setworldcoordinates(-border,-border,right,top)
#     t=turtle.Turtle()
#     t.color("blue")
#     wn.bgcolor("lightgreen")
#     t.pensize(3)
#     t.speed(1000)
#     for h in data:
#         bar(t,h,gap)
#     wn.exitonclick()
# data=[48,117,200,240,160,260,220]
# barchart(data)
# import turtle
# def choseColor(h):
#     if h >= 200:
#         return "red"
#     elif h >= 100:
#         return "yellow"
#     else:
#         return "green"
# def bar(t,h,gap):
#     if( h>=0):
#         labely= h + gap
#     else:
#         labely = gap
#     t.penup()
#     t.left(90)
#     t.fd(labely)
#     t.write(" " +str(h))
#     t.backward(labely)
#     t.right(90)
#     t.pendown()
#     t.fillcolor(choseColor(h))
#     t.begin_fill()
#     t.left(90)
#     t.fd(h)
#     t.right(90)
#     t.fd(40)
#     t.right(90)
#     t.forward(h)
#     t.left(90)
#     t.end_fill()
# def barchart(data):
#     max_height = max(data)
#     min_height = min(data)
#     num_bars = len(data)
#     border=10
#     gap = (max_height + border)/ 25
#     wn = turtle.Screen()
#     right =40*num_bars + border
#     top= max_height + 4* border
#     bottom =min(min_height,0) - border
#     wn.setworldcoordinates(-border,bottom,right,top)
#     t=turtle.Turtle()
#     t.color("blue")
#     wn.bgcolor("lightgreen")
#     t.pensize(3)
#     t.speed(1000)
#     for h in data:
#         bar(t,h,gap)
#     wn.exitonclick()
# data=[48,117,-60,240,160,-110,220]
# barchart(data)
# import math
# def findHypot(a,b):
#     hypot = (a**2 + b**2)**0.5
#     return hypot
# print(findHypot(3,4))



