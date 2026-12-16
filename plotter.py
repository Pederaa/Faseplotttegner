import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import numpy as np
from scipy.integrate import solve_ivp
import math

from sympy import lambdify
from sympy.core.containers import Tuple
from sympy.core.numbers import Number
import sympy

from zeroes import zeroes, classify_zero
import numpy as np

class plotter:
    def __init__(self, dim=(1,1)) -> None:
        self.dim = dim
        self.fig, self.ax = plt.subplots(dim[0], dim[1])


    def getRanges(self, zeroes):
        if len(zeroes) == 0:
            x_range = [-10, 10]
            y_range = [-10, 10]
            return x_range, y_range
        
        elif len(zeroes) == 1:
            x_range = [-10, 10]
            y_range = [-10, 10]
            return x_range, y_range
        
        x_range = [0.0, 0.0]
        y_range = [0.0, 0.0]

        for zero in zeroes:
            x = zero[0]
            if x < x_range[0]:
                x_range[0] = x
            elif x > x_range[1]:
                x_range[1] = x
            
            y = zero[1]
            if y < y_range[0]:
                y_range[0] = y
            elif y > y_range[1]:
                y_range[1] = y
        
        x_width = abs(x_range[1] - x_range[0])
        y_width = abs(y_range[1] - y_range[0])

        if x_width > y_width:
            y_range[0] -= (x_width - y_width)/2
            y_range[1] += (x_width - y_width)/2
            y_width = x_width
        else:
            x_range[0] -= (y_width - x_width)/2
            x_range[1] += (y_width - x_width)/2
            x_width = y_width

        margin = 1.4
        x_range[0] = float(x_range[0])*margin
        x_range[1] = float(x_range[1])*margin
        y_range[0] = float(y_range[0])*margin
        y_range[1] = float(y_range[1])*margin

        x_width = abs(x_range[1] - x_range[0])
        y_width = abs(y_range[1] - y_range[0])

        return x_range, y_range      
    
    
    def draw(self, equations, symbols, pos=(1,1), linetype="arrows", x_range=None, y_range=None, title=None):
        if 0 > pos[0] or pos[0] >= self.dim[0] or 0 > pos[1] or pos[1] >= self.dim[1]:
            raise ValueError(f"Position not accepted: {pos}, dimensions: {self.dim}")

        Ndim = equations.len()
        if Ndim != len(symbols):
            raise ValueError(f"Number of equations does not match symbols: {Ndim} != {len(symbols)}")
        
        if Ndim == 1:
             print("One dimensions is work in progress")

        elif Ndim == 2:
            self.draw2D(equations, symbols, pos=pos, linetype=linetype, x_range=x_range, y_range=y_range, title=None)
        
        elif Ndim == 3:
            print("Three dimensions is work in progress")
        
        else:
            raise ValueError(f"Cannot visualize {Ndim} dimensions")
        

    def draw2D(self, equations, symbols, pos=(1,1), linetype="arrows", x_range=None, y_range=None, title=None):
        zeros = zeroes() 
        z = zeros.getZeros(equations, symbols)
        colors = []
        zero_labels = []
        for zero in z:
            zero_label, color = classify_zero(zero, equations, symbols)
            colors.append(color)
            zero_labels.append(zero_label)

        x_range_from_zeros, y_range_frome_zeros = self.getRanges(z)
        if x_range == None:
            x_range = x_range_from_zeros
        if y_range == None:
            y_range = y_range_frome_zeros

        n = 30
        xGrid, yGrid = np.meshgrid(np.linspace(x_range[0], x_range[1], n), 
                            np.linspace(y_range[0], y_range[1], n)
                    )
        
        f = lambdify((symbols[0], symbols[1]), equations.dx, 'numpy')
        g = lambdify((symbols[0], symbols[1]), equations.dy, 'numpy')
        
        dx = f(xGrid, yGrid)
        dy = g(xGrid, yGrid)

        theta = np.atan2(dy, dx)
        length = 1.2

        magnitude = np.sqrt(dx**2 + dy**2)
        dx = np.cos(theta)*length
        dy = np.sin(theta)*length

        # dx, dy = dx/magnitude, dy/magnitude

        # Draw the graph
        x_zeroes = [float(p[0]) for p in z]
        y_zeroes = [float(p[1]) for p in z]
        self.ax[pos[0], pos[1]].scatter(x_zeroes, y_zeroes, marker='o', c=colors, s=50)

        match linetype:
            case "arrows":
                q = self.ax[pos[0], pos[1]].quiver(xGrid, yGrid, dx, dy, magnitude, pivot='mid', scale_units='xy', scale=40/(x_range[1]-x_range[0]), cmap='inferno')
                plt.colorbar(q)

            case "lines":
                # Solve and plot trajectories from various starting points
                #initial_conditions = [(1/np.pi, 0), (1/(2*np.pi), 0), (1/(3*np.pi), 0), (1/(4*np.pi), 0)]
                #t_span = [0, 20]
                #t_eval = np.linspace(*t_span, 1000)

                #for x0, y0 in initial_conditions:
                #    sol = solve_ivp(system, t_span, [x0, y0], t_eval=t_eval)
                #    ax.plot(sol.y[0], sol.y[1])
                pass
        
        # Plots everytning in a plot
        self.ax[pos[0], pos[1]].set_xlim(x_range)
        self.ax[pos[0], pos[1]].set_ylim(y_range)
        self.ax[pos[0], pos[1]].set_xlabel('x')
        self.ax[pos[0], pos[1]].set_ylabel('y')


        unique = dict(zip(zero_labels, colors))  # one entry per label
        handles = [Line2D([], [], marker='o', linestyle='', color=color, label=label)
           for label, color in unique.items()]
        self.ax[pos[0], pos[1]].legend(handles=handles, loc="upper right")
        
        if title == None:
            self.ax[pos[0], pos[1]].set_title('Phase portrait')
        else:
            self.ax[pos[0], pos[1]].set_title(title)



    def show(self):
        plt.show()
