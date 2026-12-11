#i use the extension AutoDoc, so when i press i cmd, shift + 2 it creates a temmplate with args, raises and returns, and then i fill in the template myself.
import numpy as np
from collections.abc import Callable, Sequence

def propagate(rng: np.random.Generator, inputs: Sequence[tuple], function:Callable, n_samples:int) -> np.ndarray:
    """it draws random inputs and runs through a function and returns the results

    Args:
        rng (np.random.Generator): random number genereator
        inputs (Sequence[tuple]): one tuple per input, and in the same order as the arugments of the function
        function (Callable): takes one input and returns an array
        n_samples (int): number of random draws (positive)

    Raises:
        ValueError: if n_smaples isnt positive
        ValueError: if i didnt type the function right (or misspelled)

    Returns:
        np.ndarray: the output for every draw
    """    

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

