from dataclasses import dataclass
from typing import List, Optional
from ScatterSearchTSP import ScatterSearcher, diversification, tsp_types, improveMethod
if __name__ == "__main__":
    print("hola mundo")

defaultParams = {
        "DIVERSIFICATION"   :"RANDOM",
        "IMPROVE_METHOD1"   :"LKH_C",
        "METHOD1_PARAMS"    :None,
        "IMPROVE_METHOD2"   :"LKH_C",
        "METHOD2_PARAMS"    :None,
        "REF_SETUPDATE"     :"MAXIMUM_DIVERSIFICATION",
        "B_SIZE"            :10,
        "D_SIZE"            :10,
        "SUBSET_GENERATION" :"SIMPLE",
        "COMBINATION_METHOD":"INMEDIATE",
        }
@dataclass
class SolverParams:
    diversificator     : str = "RANDOM"
    nInitialSolutions  : int|None =  10
    improver1      : str = "LKH_C"
    improver1Params       : str|None = None
    improver2      : str = "LKH_C"
    improver2Params       : str|None = None
    refSetUpdate        : str = "MAXIMUM_DIVERSIFICATION"
    bSize               : int = 10
    dSize               : int = 10
    subsetGenerator     : str = "SIMPLE"
    combinator          : str = "INMEDIATE"


def solve(problem_path:str, params: SolverParams|None = None):
    if params is None:
        params = SolverParams();

    problem = tsp_types.TSP.load(problem_path)
    #nInitialSolutions is optional
    diversificator = diversification.DiversificationFactory.create_diversificator(name=params.diversificator,problem_size=problem.dimension, number_of_problem_instances=params.nInitialSolutions)


    #same for improver, refSetUpdate ...
    return;
