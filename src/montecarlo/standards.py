import numpy as np
from montecarlo.kinds import RandomInput

class Normal(RandomInput):
    """Normal distrinbution

    """    
    def __init__(self,mean:float, std:float) -> None:
        """saves the mean and std

        Args:
            mean (float): mean
            std (float): standard deviation
        """        
        self.mean=mean
        self.std=std

    def sample(self, rng:np.random.Generator) -> float:
        """draws one value

        Args:
            rng (np.random.Generator): rng

        Returns:
            float: one value
        """        
        return rng.normal(self.mean,self.std)

class Uniform(RandomInput):
    """all the values between low and high are the same likelihood

    """    
    def __init__(self,low:float, high:float) -> None:
        """saves the two limits

        Args:
            low (float): lower limit
            high (float): higher limit
        """        
        self.low =low
        self.high=high

    def sample(self,rng:np.random.Generator) -> float:
        """draws a value between the limits

        Args:
            rng (np.random.Generator): rng

        Returns:
            float: one value
        """        
        return rng.uniform(self.low, self.high)


class Poisson(RandomInput):
    """counts random events

    """    
    def __init__(self, mean:float) -> None:
        """saves it

        Args:
            mean (float): mean
        """        
        self.mean=mean

    def sample(self, rng:np.random.Generator) -> int:
        """draws the number of events

        Args:
            rng (np.random.Gnerator): rng

        Returns:
            int: number of events
        """        
        return rng.poisson(self.mean)