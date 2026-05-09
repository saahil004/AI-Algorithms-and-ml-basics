"""
Implement a Genetic Algorithm (GA) to find the maximum value of the function .
f(x) = 2x + 1
within the range [0, 31].
Each possible solution should be represented as a 5-bit binary string (since 25=322^5 = 3225=32,

covering values from 0 to 31). The algorithm should begin with a random population of binary-
encoded values and evaluate their fitness using f(x) = x2 + x. It should then apply natural selection to

retain the fittest individuals, followed by single-point crossover to generate new offspring. After
crossover, each offspring should undergo single-bit mutation, where one randomly selected bit is
flipped with a small probability. The process should continue for a fixed number of generations or
until convergence, returning the best x value that maximizes f(x) along with the function’s maximum
value.
"""

import random

# def func(x):
#     return 2 * x + 1

def fitness(x):
    return x ** 2 + x

# between 0 to 31 inclusive
def generateChromosome(bits):
    choice = ['0', '1']
    chr = ""
    for i in range(bits):
        chr = chr + choice[random.randint(0, 1)]
    return chr
