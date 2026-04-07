#src folder  contains the StatEngine class that performs all statistical calculations.
#contains the main statistical engine class which calculates central tendency, dispersion, and outliers from raw data.
import math
from collections import Counter
from typing import List, Union, Optional

class StatEngine:
    def __init__(self, data: List[Union[int, float]]):
        self.raw_data = self._clean_data(data)
        if not self.raw_data:
            raise ValueError("Data list is empty after cleaning.")

    def _clean_data(self, data: List) -> List[float]:
        cleaned = []
        for item in data:
            if isinstance(item, (int, float)):
                cleaned.append(float(item))
            elif isinstance(item, str):
                try:
                    cleaned.append(float(item))
                except ValueError:
                    continue # Skip non-numeric strings
        return cleaned

    def get_mean(self) -> float:
        return sum(self.raw_data) / len(self.raw_data)

    def get_median(self) -> float:
        n = len(self.raw_data)
        sorted_data = sorted(self.raw_data)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        return sorted_data[mid]

    def get_mode(self) -> Union[List[float], str]:
        counts = Counter(self.raw_data)
        max_freq = max(counts.values())
        
        if max_freq == 1 and len(self.raw_data) > 1:
            return "All values are unique; no mode exists."
        
        modes = [val for val, freq in counts.items() if freq == max_freq]
        return modes

    def get_variance(self, is_sample: bool = True) -> float:
        mean = self.get_mean()
        n = len(self.raw_data)
        
        # Implementation of Population Variance vs Sample Variance (Bessel's Correction)
        # Population: σ² = Σ(x - μ)² / N
        # Sample: s² = Σ(x - x̄)² / (n - 1)
        sum_sq_diff = sum((x - mean) ** 2 for x in self.raw_data)
        
        denominator = (n - 1) if is_sample else n
        if denominator <= 0:
            raise ZeroDivisionError("Cannot calculate sample variance for a single data point.")
            
        return sum_sq_diff / denominator

    def get_standard_deviation(self, is_sample: bool = True) -> float:
        return math.sqrt(self.get_variance(is_sample))

    def get_outliers(self, threshold: float = 2.0) -> List[float]:
        mean = self.get_mean()
        std_dev = self.get_standard_deviation()
        return [x for x in self.raw_data if abs(x - mean) > (threshold * std_dev)]