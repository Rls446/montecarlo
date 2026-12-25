from collections.abc import Callable
from typing import Any
import numpy as np

class RandomInput:
    """every input must have a sample(rng) method
    """    
    def sample(self,rng:np.random.Generator)->Any:
        """draws one value, and each class below writes its own version

        Args:
            rng (np.random.Generator): random number generator

        Raises:
            NotImplementedError: 

        Returns:
            Any: one value
        """        
        raise NotImplementedError("sample() is missing")

class Constant(RandomInput):
    """An input that has the same value always

  
    """    
    def __init__(self,value: Any) -> None:
        """saves the variable

        Args:
            value (Any): the value thats is cosntant
        """        
        self.value=value

    def sample(self,rng:np.random.Generator)->Any:
        """returns the saved value


        Returns:
            Any: the value thats constant
        """        
        return self.value

class Empirical(RandomInput):
    """An input picked from a set of observations

    """    
    def __init__(self,observations: list | tuple | set) -> None:
        """saves the observations

        Args:
            observations (list | tuple | set): measured values
        """        
        self.observations=list(observations)
    
    def sample(self, rng:np.random.Generator)-> Any:
        """picks a observation at random

        Args:
            rng (np.random.Generator): rng again

        Returns:
            Any: one observation
        """        
        return rng.choice(self.observations)


class Model(RandomInput):
    """an input made from any function that takes an rng

    """    
    def __init__(self,model: Callable[[np.random.Generator], Any])-> None:
        """saves the function

        Args:
            model (Callable[[np.random.Generator], Any]): 
        """        
        self.model=model

    def sample(self,rng:np.random.Generator) -> Any:
        """calle the saved function

        Args:
            rng (np.random.Generator): rng again

        Returns:
            Any: the functions result
        """        
        return self.model(rng)


