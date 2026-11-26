from Vec import Vec
import math


def distance(a: Vec, b: Vec):
    return math.sqrt(pow(abs(a.x - b.x), 2) + pow(abs(a.y - b.y), 2))


def isInBox(vec, rect):
    return (
        vec.x > rect[0]
        and vec.x < rect[0] + rect[2]
        and vec.y > rect[1]
        and vec.y < rect[1] + rect[3]
    )
