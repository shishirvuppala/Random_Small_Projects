import numpy as np
from main import Point,Arc,Linereturner,Line,Diagram

def returnletter(letter,subletter,diagram):
    # letter will be of form "T_" ie will have the underscore already
    stuff = diagram.parts
    i = 1
    arr = []
    st = f'{letter}_{{{subletter}{i}}} = \\left( {stuff[0].p0.x},{stuff[0].p0.y}  \\right)'
    arr.append(st)
    for j in range(len(stuff)):
        if(isinstance(stuff[j],Arc)):
            i += 1
            
            st = f'{letter}_{{{subletter}{i}}} = \\left( {stuff[j].p1.x},{stuff[j].p1.y}  \\right)'
            arr.append(st)
            i += 1
            
            st = f'{letter}_{{{subletter}{i}}} = \\left( {stuff[j].p2.x},{stuff[j].p2.y}  \\right)'
            arr.append(st)
            
            st = f'C_{{{subletter}{i-2}{i-1}{i}}} = \\left( {stuff[j].centerx},{stuff[j].centery}  \\right)'
            arr.append(st)
        elif(isinstance(stuff[j],Line)):
            i += 1

            st = f'{letter}_{{{subletter}{i}}} = \\left( {stuff[j].p1.x},{stuff[j].p1.y}  \\right)'
            arr.append(st)
    arr.append("")
    # ok  points defined now time for params
    arr2 = []
    arr2.append(0.4)
    for j in range(len(stuff)-2):
        arr2.append(0.2/(len(stuff)-2))
    arr2.append(0.4)
    st = f"\\alpha_{{{subletter}{0}}} = 0"
    arr.append(st)
    for j in range(len(stuff)):
        st = f"c_{{{subletter}{j+1}}} = {arr2[j]}"
        arr.append(st)
        st = f"\\alpha_{{{subletter}{j+1}}}=\\alpha_{{{subletter}{j}}}+c_{{{subletter}{j+1}}}"
        arr.append(st)
    arr.append("")
    # params defined now time for individual parts
    i = 1
    for j in range(len(stuff)):
        if(isinstance(stuff[j],Arc)):
            i+=2
            arci = stuff[j]
            
            st = f"r_{{{subletter}{i-2}{i-1}{i}}} = \\operatorname{{distance}} \\left( C_{{{subletter}{i-2}{i-1}{i}}} ,  {letter}_{{{subletter}{i-1}}}\\right) "
            arr.append(st)
            
            st = f"\\theta_{{{subletter}{i-2}{i-1}{i}}} \\left( x \\right) = {arci.theta0} + \\left( {arci.dir * arci.delta} \\right) \\frac {{ \\left( x - \\alpha_{{{subletter}{j}}} \\right) }}{{ \\left( c_{{{subletter}{j+1}}} \\right) }}"
            arr.append(st)
            
            st = f"{letter}_{{{subletter}a{j+1}}}\\left( x \\right) = C_{{{subletter}{i-2}{i-1}{i}}} + r_{{{subletter}{i-2}{i-1}{i}}} \\left( \\cos\\left( \\theta_{{{subletter}{i-2}{i-1}{i}}} \\left( x \\right) \\right) , \\sin\\left( \\theta_{{{subletter}{i-2}{i-1}{i}}} \\left( x \\right) \\right) \\right)"
            arr.append(st)
        if(isinstance(stuff[j],Line)):
            i += 1
            st = f"{letter}_{{{subletter}a{j+1}}}\\left( x \\right) = {letter}_{{{subletter}{i-1}}}\\left( 1 - \\left( \\left( \\frac{{x - \\alpha_{{{subletter}{j}}}  }}{{  c_{{{subletter}{j+1}}}  }} \\right)  \\right) \\right)  + {letter}_{{{subletter}{i}}} \\left( \\frac{{x - \\alpha_{{{subletter}{j}}}  }}{{  c_{{{subletter}{j+1}}}  }} \\right) "
            arr.append(st)
        arr.append("")
    #individual parts done now finally time for combination
    fin = f"f_{{{subletter}}}\\left(t\\right)= \\left\\{{ "
    for j in range(len(stuff)):
        par = f" t \\le \\alpha_{{{subletter}{j+1}}} : {letter}_{{{subletter}a{j+1}}}\\left( t \\right)"
        fin += par
        if(j!=len(stuff)-1):
            fin += f","
    fin += f"\\right\\}}"
    arr.append(fin)
    st = f"f_{{{subletter}}}\\left(t\\right)"
    arr.append(st)
    # combination done now limits left
    #st = f"g_{{{subletter}}} = \\left\\{{  \\right\\}}" 
    #st = f"a_{{{subletter}}} = \\left\\{{ t_{{3}} \\le 0.9 : max\\left(0,g_{{{subletter}}}-1 \\right) \\right\\}}"
    return arr



lis = [
    Line(Point(4.27,-4.193),Point(2,-1.4)),
    Line(Point(2,-1.4),Point(1.458,-1.153)),
    Line(Point(1.458,-1.153),Point(2,-1.4)),
    Line(Point(2,-1.4),Point(4.1,-3.6))
]
            

dia = Diagram(lis)

lol = returnletter("I","i",dia)

with open("letter.txt","w") as f:
    for x in lol:
        f.write(x)
        f.write("\n")
        
    