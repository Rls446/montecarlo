# The pseudocode:
#For every input specififcation:
    #if constant: then generate N copies og the value
    #if normal: then N normally distributed values
    #if possion: then n possion distributed values
     #and if empirical, then just random values from the data
    # and if uniform then N values equally likely between low and high
    #store it
#apply it
#and return the reulting values

import numpy as np
from collections.abc import Callable, Sequence

def propagate(rng: np.random.Generator, inputs: Sequence[tuple], function:Callable, n_samples:int) -> np.ndarray:
    #the propagate will return a numpy array containing the propagated output values

    if n_samples <=0: #checking if there even is any samples
        raise ValueError("Oh no, n_samples must be positive sooo you must have made a mistake somewhere")
    sampled_inputs = []

    #going thorugh all the specifications
    for specification in inputs:
        distribution=specification[0]
        # generationgsamples depending on constant, possion etc
        if distribution == "constant":

            value=specification[1]

            samples=np.full(n_samples, value)
        elif distribution == "normal":
            mean =specification[1]
            standard_deviation = specification[2]
            samples=rng.normal(mean,standard_deviation,n_samples)

        elif distribution == "poisson":

            mean =specification[1]
            samples =rng.poisson(mean,n_samples )

        elif distribution == "empirical":
            observations = specification[1]
            samples=rng.choice(observations, n_samples, replace=True)
            
        elif distribution =="uniform":
            low=specification[1]
            high=specification[2]
            samples =rng.uniform(low,high,n_samples)
        else:
            raise ValueError("It is not a distribution that i have programmed")

        sampled_inputs.append(samples)

    results=function(*sampled_inputs)

    return np.asarray(results)
#so this should word for all those four distributions now

