import random
import math
import inspect
from typing import ClassVar
from abc import ABC, abstractmethod
from ScatterSearchTSP.tsp_types import Tour


class DiversificationGenerator(ABC):
    # def __init__(self) -> None:
    #     pass
    @abstractmethod
    def diversificate(self) -> set[Tour]:
        pass


# No se implementarlo ahora mismo


# devuelve la permutación k del array original O(n²)
def lehmer_Permutation(k: int, original_array: list) -> list:
    array_copy = original_array.copy()
    result = []
    for i in range(len(array_copy), 0, -1):
        fact = math.factorial(i - 1)
        p = k // fact
        result.append(array_copy.pop(p))
        k = k % fact

    return result


# O(n² * I)
class TSPLehmerDiversificator(DiversificationGenerator):
    def __init__(self, problem_size, number_of_problem_instances) -> None:
        self.n = problem_size
        self.instances = number_of_problem_instances
        super().__init__()

    def diversificate(self) -> set[Tour]:
        output_list = set()
        n_perms = math.factorial(self.n)
        distance = n_perms // self.instances
        original_array = list(range(self.n))
        i = 0
        while i < n_perms and len(output_list) < self.instances:
            instance = lehmer_Permutation(i, original_array)
            output_list.add(Tour(instance))
            i += distance

        if len(output_list) < self.instances:
            i = 0
            while i < n_perms and len(output_list) < self.instances:
                instance = lehmer_Permutation(i, original_array)
                output_list.add(Tour(instance))
                i += 1

        return output_list


# I * O(random.shuffle(n))  o así depende random.shuffle
class TSPRandomDiversification(DiversificationGenerator):
    def __init__(self, problem_size, number_of_problem_instances) -> None:
        self.instances = number_of_problem_instances
        self.n = problem_size
        super().__init__()

    def diversificate(self) -> set[Tour]:
        output_list = []
        city_list = list(range(self.n))
        for _ in range(self.instances):
            new_instance = city_list.copy()
            random.shuffle(new_instance)
            output_list.append(Tour(new_instance))
        return set(output_list)


# O(n²) o así
class IlustrativeTSPDiversification(DiversificationGenerator):
    def __init__(self, problem_size) -> None:
        self.n = problem_size
        super().__init__()

    def _sub_permutation(self, h, s):
        i = s
        result = []
        while i < self.n:
            result.append(i)
            i += h
        return result

    def _perm_h(self, h) -> list[int]:
        result = []
        for s in range(h - 1, -1, -1):
            result.extend(self._sub_permutation(h, s))

        # assert len(result) == self.n

        return result

    def diversificate(self) -> set[Tour]:
        output_list = []
        for i in range(1, self.n + 1):
            instance = self._perm_h(i)
            output_list.append(Tour(instance))
        return set(output_list)


class DiversificatorFactory:
    DIVERSIFICATOR_REGISTRY: ClassVar[dict[str, type[DiversificationGenerator]]] = {
        "RANDOM": TSPRandomDiversification,
        "LEHMER": TSPLehmerDiversificator,
        "ILUSTRATIVE": IlustrativeTSPDiversification,
    }

    @classmethod
    def create_diversificator(cls, name: str, **kwargs) -> DiversificationGenerator:
        name = name.upper()
        if name not in cls.DIVERSIFICATOR_REGISTRY:
            raise ValueError(
                f"unknown diversificator {name} please choose from {list(cls.DIVERSIFICATOR_REGISTRY)}"
            )
        target_class = cls.DIVERSIFICATOR_REGISTRY[name]

        # check and filter the relevant arguments for the specific constructor
        sig = inspect.signature(target_class)
        valid_params = sig.parameters.keys()
        filtered_args = {k: v for k, v in kwargs.items() if k in valid_params}
        return target_class(**filtered_args)
