from fractions import Fraction
from math import comb


def series_bounds(argument, cutoff):
    if not 0 < argument < cutoff + 2:
        raise ValueError("Taylor tail ratio must be between zero and one")
    term = Fraction(1)
    sums = [term]
    terms = [term]
    for degree in range(1, cutoff + 1):
        term *= Fraction(argument, degree)
        terms.append(term)
        sums.append(sums[-1] + term)
    tail = term * Fraction(argument, cutoff + 1) / (
        1 - Fraction(argument, cutoff + 2)
    )
    return terms, sums, sums[-1] + tail


def difference_upper(order, argument, cutoff=40):
    terms, sums, upper = series_bounds(argument, cutoff)
    bound = Fraction(0)
    for shift in range(order + 1):
        index = 1 + shift
        coefficient = (-1) ** (order - shift) * comb(order, shift)
        denominator = (sums[-1] if coefficient > 0 else upper) - sums[index]
        if denominator <= 0:
            raise ArithmeticError("Nonpositive denominator bound")
        bound += coefficient * terms[index] / denominator
    return bound


def main():
    terms, sums, upper = series_bounds(1, 24)
    lower_decimal = Fraction("2.7182818283")
    upper_decimal = Fraction("2.7182818286")
    if not lower_decimal < sums[-1] < upper < upper_decimal:
        raise ArithmeticError("Bounds on exp(1) failed")
    ratio_thresholds = ["2.392211", "3.290617", "4.229025", "5.188239"]
    for index, threshold_text in enumerate(ratio_thresholds, start=1):
        threshold = Fraction(threshold_text)
        endpoint = lower_decimal if index % 2 == 0 else upper_decimal
        ratio = 1 + terms[index] / (endpoint - sums[index])
        if not (ratio < threshold if index % 2 == 0 else ratio > threshold):
            raise ArithmeticError(f"Ratio bound failed at index {index}")
    cases = [(3, 1, "-0.019196"), (4, 5, "-0.001"), (6, 4, "-0.00001"),
             (8, 3, "-0.00001"), (10, 3, "-0.00001"), (12, 2, "-0.000001")]
    for order, argument, threshold in cases:
        if not difference_upper(order, argument) < Fraction(threshold):
            raise ArithmeticError(f"Difference bound failed at order {order}")
        print(f"Delta^{order} g_1({argument}) < {threshold}")


if __name__ == "__main__":
    main()
