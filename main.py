from plotter import plotter
from diffEquations import diffEquations
from sympy import symbols, sin

from sympy import sin #Import all 
x, y, z = symbols('x y z')

sys1 = diffEquations(
    dx = (y-x)*(y+x),
    dy = x*(x+1)
)


a = 4
b = 1
c = 1
sys2 = diffEquations(
    dx = -a*x - y**2,
    dy = b*x*y + c*y
)

rabbit_fox = diffEquations(
    dx = x*(63 - 5*y),
    dy = -y*(457 - 6*x)
)

system_b = diffEquations(
    dx = -x - y**2,
    dy = 2*x*y - y**3
)


if __name__ == "__main__":
    pl = plotter(dim=(2, 2))
    # pl.draw(sys2, [x, y], x_range=[-0.75, -1.25], y_range=[1.75, 2.75])
    
    pl.draw(sys1, [x, y], pos=(0, 0))
    pl.draw(sys2, [x, y], pos=(0, 1))
    pl.draw(rabbit_fox, [x, y], pos=(1, 0))
    pl.draw(system_b, [x, y], pos=(1, 1))

    pl.show()
