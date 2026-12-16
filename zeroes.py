from typing import Iterable
from sympy import lambdify, FiniteSet, Interval, ProductSet, ImageSet, ComplexRegion, ConditionSet, Naturals, Naturals0, Integers, Reals, Complexes, EmptySet, ConditionSet
from sympy import diff, Derivative, Matrix, evalf
from sympy import re, im

from sympy.core.numbers import Zero, Rational
from sympy.core.mul import Mul

from sympy.solvers import solve, solveset, nonlinsolve
from scipy.integrate import solve_ivp
import numpy as np

zeros_classifications = {
    "Saddle": "Purple",
    "Stable Node": "Green",
    "Unstable Node": "Red",
    "Center": "Black",
    "Stable Focus": "Green",
    "Unstable Focus": "Red"
}

def classify_zero(zero, system, symbols):
    
    # Find the jacobian
    J = Matrix()
    for equation_index in range(system.rank):
        temp = []
        for symbol_index in range(len(symbols)):
            symbol = symbols[symbol_index]

            equation = -1
            match equation_index:
                case 0:
                    equation = system.dx
                case 1:
                    equation = system.dy
                case 2:
                    equation = system.dz

            deriv = diff(equation, symbol)
            subs = {
                symbols[0]: zero[0],
                symbols[1]: zero[1]
                }
            temp.append(deriv.evalf(subs=subs))

        J = J.row_insert(equation_index+1, Matrix([temp]))

    # Find the eigenvalues
    eigenvalues_dict = J.eigenvals()
    print(eigenvalues_dict.items())
    eigenvalues = []
    for eigenvalue, mulitplicity in eigenvalues_dict.items():
        for _ in range(mulitplicity):
            eigenvalues.append(eigenvalue)
    
    
    print(eigenvalues)

    # Identify type of zero from eigenvalues
    zero_type = "Undefined"
    complex = False
    positive = False
    negative = False

    for eigenvalue in eigenvalues:
        print(f"Value {re(eigenvalue)} \t Real part: {re(eigenvalue)}")
        if abs(re(eigenvalue)) < 1E-10:
            return "Center", zeros_classifications["Center"]
        elif re(eigenvalue) > 0:
            positive = True
        elif re(eigenvalue) < 0:
            negative = True

    if positive and negative:
        return "Saddle", zeros_classifications["Saddle"]

    if complex:
        if positive:
            return "Unstable Focus", zeros_classifications["Unstable Focus"]
        return "Stable Focus", zeros_classifications["Stable Focus"]
    
    else:
        if positive:
            return "Unstable Node", zeros_classifications["Unstable Node"]
        return "Stable Node", zeros_classifications["Stable Node"]


class zero:
    def __init__(self) -> None:
        self.x = None
        self.y = None
        self.z = None
    

class zeroes(list):
    def __init__(self, type_="Set") -> None:
        self.type_ = type_

    
    def getZeros(self, system, symbols):
        p = nonlinsolve(system.getList(), symbols)
        
        z = zeroes(type_="tuple")

        if isinstance(p, FiniteSet):
            for s in p:
                z.extend(self.iterateZero(s))
        
        elif p is EmptySet:
            return []
        
        else:
            z.extend(self.iterateZero(p))
        
        return z
    
    def iterateZero(self, s):       
        x = self.extractPointFromSet(s[0])
        y = self.extractPointFromSet(s[1])

        zeroes = []
        for i in x:
            for j in y:
                zeroes.append((i, j))
        return zeroes


    def extractPointFromSet(self, setToExtract):
        if isinstance(setToExtract, int) or isinstance(setToExtract, float) or isinstance(setToExtract, Zero) or isinstance(setToExtract, Rational) or isinstance(setToExtract, Mul):#  or isinstance(setToExtract, Number):
            return [setToExtract]
        
        if isinstance(setToExtract, ConditionSet):
            raise ValueError("Unhandled type of zeroes: ConditionSet", setToExtract)

        elif isinstance(setToExtract, FiniteSet):
            raise ValueError("Unhandled type of zeroes: FiniteSet", setToExtract)
        
        elif isinstance(setToExtract, Interval):
            raise ValueError("Unhandled type of zeroes: Interval", setToExtract)
        
        elif isinstance(setToExtract, ProductSet):
            raise ValueError("Unhandled type of zeroes: ProductSet", setToExtract)
        
        elif isinstance(setToExtract, ImageSet):
            values = []
            for i in range(-2, 3):
                values.append(setToExtract.lamda(i))
            return values
        
        elif isinstance(setToExtract, ComplexRegion):
            raise ValueError("Unhandled type of zeroes: ComplexRegion", setToExtract)
        
        # elif isinstance(s, Naturals):
        #     raise ValueError("Unhandled type of zeroes: Naturals", s)
        
        # elif isinstance(s, Naturals0):
        #     raise ValueError("Unhandled type of zeroes: Naturals0", s)
        
        # elif isinstance(s, Reals):
        #     raise ValueError("Unhandled type of zeroes: Reals", s)
        
        # elif isinstance(s, Complexes):
        #     raise ValueError("Unhandled type of zeroes: Complexes", s)
        
        # elif isinstance(setToExtract, EmptySet):
            pass 

        else:
            raise ValueError("Unidentified type of zeroes", setToExtract)  