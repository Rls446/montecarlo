#i use the extension AutoDoc, so when i press i cmd, shift + 2 it creates a temmplate with args, raises and returns, and then i fill in the template myself.
import numpy as np
from collections.abc import Callable, Sequence
from montecarlo.kinds import RandomInput

def propagate(rng: np.random.Generator, inputs: list[RandomInput], function:Callable, n_samples:int) -> np.ndarray:
    """it draws random inputs and runs through a function and returns the results

    Args:
        rng (np.random.Generator): random number genereator
        inputs (inputs: list[RandomInput]): one input object pr argument of the function
        function (Callable): takes one input and returns an array
        n_samples (int): number of random draws (positive)

    Raises:
        ValueError: if samples isnt positive

    Returns:
        np.ndarray: the output for every draw
    """    

    if n_samples <=0: #checking if there even is any samples
        raise ValueError("Oh no, n_samples must be positive sooo you must have made a mistake somewhere")
    sampled_inputs = []

    #going thorugh all the specifications
    for specification in inputs:
        samples = np.array([specification.sample(rng) for _ in range(n_samples)])

        sampled_inputs.append(samples)

    results=function(*sampled_inputs)

    return np.asarray(results)

