from plotter import plotter
from diffEquations import diffEquations
from sympy import symbols, sin

from sympy import sin #Import all 
x, y, z = symbols('x y z')

sys1 = diffEquations(
    dx = x,
    dy = -y
)

if __name__ == "__main__":
    pl = plotter(dim=(2, 2))
    
    pl.draw(sys1, [x, y], pos=(0, 0))
    pl.show()
