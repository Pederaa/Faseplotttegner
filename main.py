from plotter import plotter
from diffEquations import diffEquations
from sympy import symbols, sin

from sympy import sin #Import all 
x, y, z = symbols('x y z')

sys1 = diffEquations(
    dx = x,
    dy = -y
)

sys2= diffEquations(
    dx = -y,
    dy = x
)

sys3= diffEquations(
    dx = -y - x,
    dy = x
)

sys4= diffEquations(
    dx = x*(x+1),
    dy = y*(y-1)
)


if __name__ == "__main__":
    pl = plotter(dim=(2, 2))
    
    pl.draw(sys1, [x, y], pos=(0, 0))
    pl.draw(sys2, [x, y], pos=(0, 1))
    pl.draw(sys3, [x, y], pos=(1, 0))
    pl.draw(sys4, [x, y], pos=(1, 1))
    pl.show()
