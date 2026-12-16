# Phaseplottdrawer script
This is a script that can numerically draw the phaseplot of any 2D system of differential equations of the form $\dot{x} = f(x)$, $x \in \R^2$ . Was orgininally made as a way to test the solutions to the course [TMA4160](https://www.ntnu.edu/studies/courses/TMA4165/2018/1#tab=omEmnet) at NTNU. 

The script relies on the SymPy library, and requires the input to follow this format. It also uses the scipy.integrate and numpy libraries for numrical analysis and the matplotlib library to plot the results. 

The nonlinsolve-function has some limitations on which systems it can algebraicly find the eqv. points for. Some limiations:
1. *Transcendental mixtures*. When algebraic and transcendental (trig, exp, log) terms are mixed in a non-separable way: "x + sin(x) - 1".
2. *Coupled trig equations*. When two trig equations share variables in a way that can't be reduced. 
3. *Systems with special functions*. [Bessel functions](https://en.wikipedia.org/wiki/Bessel_function), [the Gamma function](https://en.wikipedia.org/wiki/Gamma_function), [Lambert W](https://en.wikipedia.org/wiki/Lambert_W_function), etc.
4. *High-degree polynomial systems*. Generally works up to degree 4 (has closed-form solutions), but degree 5+ often fails due to the [Abel–Ruffini theorem](https://en.wikipedia.org/wiki/Abel%E2%80%93Ruffini_theorem).

The script prints an error when it is unable to find eqv. points. 

# Running the project
## Requirements
- Python 3.10 or newer
- Git (only required for step 1 of the download)

## 1. Download the project
From github:
```
git clone https://github.com/Pederaa/Faseplotttegner
cd Faseplottegner
```
Can also be downloaded as a zip-file and extracted. Remember to open a terminal there. 


## 2. Create a virtual environemt
Technically not necessarry, but generally recomended. Can be created and managed with the 'Python Envoronments' extension, or created with the command: 

```
python -m venv .venv
```

In either case, it needs to be activated. On Linux/macOS:
```
source .venv/bin/activate
```

On Windows:
```
.venv\Scripts\Activate.ps1
```

## 3. Install Dependencies
Installes numpy, matplotlib and sympy to the venv.
```
pip install -e .
```

# Running an example
Running any example in the Examples-folder can be done with the command
```
python Examples/1_basic_zeros.py
```

, and replace '1_basic_zeros.py' with the example you want to run. Using tab to autocomplete is recomended. 


To tweek the examples, or to make your own, you can replace 'dx = ...' and 'dy = ...' with your equations of state, and run the script. 