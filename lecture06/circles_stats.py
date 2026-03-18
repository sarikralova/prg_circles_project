import math
def radius_sum(r1, r2):
    return r1 + r2



def euclid_distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


if __name__ == "__main__":
    print(radius_sum(2, 3) == 5)
