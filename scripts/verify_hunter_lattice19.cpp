// Enumerate the signed pairs for the certified lower form in HunterLattice19.json.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <iostream>

using Integer = long long;
using Wide = __int128;
constexpr int dimension = 54;
constexpr int bound = 400;
Integer scale, weight[dimension], lower[dimension][dimension];
Integer coordinate[dimension], centre[dimension], nodes, leaves;

Integer ceiling_division(Integer numerator, Integer denominator) {
    return numerator >= 0 ? (numerator + denominator - 1) / denominator
                          : -((-numerator) / denominator);
}

Integer integer_root(std::uint64_t number) {
    Integer result = static_cast<Integer>(std::sqrt(static_cast<long double>(number)));
    while (Wide(result + 1) * (result + 1) <= number) ++result;
    while (Wide(result) * result > number) --result;
    return result;
}

// At index i the budget is the remaining squared norm, multiplied by scale^3.
void enumerate(int i, Wide budget, bool sign_chosen) {
    ++nodes;
    if (i < 0) {
        ++leaves;
        for (int j = 0; j < dimension; ++j)
            std::cout << coordinate[j] << (j + 1 < dimension ? ' ' : '\n');
        return;
    }
    const Integer shift = centre[i];
    const Integer radius = integer_root(static_cast<std::uint64_t>(budget / weight[i]));
    Integer low = ceiling_division(-shift - radius, scale);
    const Integer high = -ceiling_division(shift - radius, scale);
    if (!sign_chosen) low = std::max(0LL, low);
    for (Integer k = low; k <= high; ++k) {
        coordinate[i] = k;
        if (k) {
            for (int j = 0; j < i; ++j) centre[j] += k * lower[i][j];
        }
        const Integer offset = scale * k + shift;
        enumerate(i - 1, budget - Wide(weight[i]) * offset * offset, sign_chosen || k != 0);
        if (k) {
            for (int j = 0; j < i; ++j) centre[j] -= k * lower[i][j];
        }
    }
}

int main() {
    std::cin >> scale;
    for (auto& entry : weight) std::cin >> entry;
    for (auto& row : lower) for (auto& entry : row) std::cin >> entry;
    if (!std::cin || scale != (1LL << 25)) return 1;
    enumerate(dimension - 1, Wide(bound) * scale * scale * scale, false);
    std::cerr << "Visited " << nodes << " nodes and found " << leaves << " vectors up to sign.\n";
    return nodes == 1265901072 && leaves == 21 ? 0 : 2;
}
