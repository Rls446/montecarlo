# hello! This awesome python package is for uncertainty propagation

## Why this exists
This does monte carlo uncertainty propagation. So the user (or i guess you) can describe your uncertainty inputs, write your function and then get the distribution of the results,

## Installation
close the reporsitary, activate the conda enviroment adn install with pip:
pip install -e .

## Main API
- randomInput is the blueprint. Every input has a sample(rng) method
- constant(value): a constant value
- Empirical(observations) picks a observation at random
- Model(function) calls your own function with "rng"

## Minimal Example

import numpy as np 
from montecarlo import Normal, Empirical, propagate

def something(a, b):
    return a/b

rng= np.random.default_rng(10)
inputs= [Normal(150, 2), Empirical([19, 21, 20, 18, 22, 20])]
result= propagate(rng,inputs,something,100)

print(result.mean(), result.std())


