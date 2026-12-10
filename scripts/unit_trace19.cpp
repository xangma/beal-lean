#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>

using Integer = std::int64_t;
constexpr int dimension = 54;
constexpr int cosets = 8;
using Vector = std::array<Integer, dimension>;
using Matrix = std::array<Vector, dimension>;

struct Probe {
    Integer prime;
    std::array<Integer, dimension> basis;
    std::array<Integer, cosets> offset;
    std::vector<bool> admissible;
};

Matrix triangular, columns, partial;
std::array<Vector, cosets> offsets;
Vector coefficients, radii;
std::vector<Probe> probes;
std::uint64_t leaves = 0, survivors = 0, nodes = 0;
int current_coset;

Integer floor_div(Integer a, Integer b) {
    return a >= 0 ? a / b : -((-a + b - 1) / b);
}

Integer integer_root(Integer n) {
    Integer root = static_cast<Integer>(std::sqrt(static_cast<double>(n)));
    while ((root + 1) * (root + 1) <= n) ++root;
    while (root * root > n) --root;
    return root;
}

void test_trace() {
    ++leaves;
    for (const Probe& probe : probes) {
        Integer value = probe.offset[current_coset];
        for (int i = 0; i < dimension; ++i) value += coefficients[i] * probe.basis[i];
        value %= probe.prime;
        if (value < 0) value += probe.prime;
        if (!probe.admissible[value]) return;
    }
    ++survivors;
    std::cout << "TRACE " << current_coset;
    for (Integer value : coefficients) std::cout << " " << value;
    std::cout << "\n";
}

// Each tail of R n + c satisfies its own integer squared-length bound.
void enumerate(int k, Integer used) {
    ++nodes;
    const Integer remaining = radii[dimension - 1 - k] - used;
    if (remaining < 0) return;
    const Integer offset = partial[k][k], diagonal = triangular[k][k];
    const Integer delta = integer_root(remaining);
    const Integer low = -floor_div(offset + delta, diagonal);
    const Integer high = floor_div(-offset + delta, diagonal);
    for (Integer x = low; x <= high; ++x) {
        coefficients[k] = x;
        if (k == 0) {
            test_trace();
        } else {
            const Integer next = offset + x * diagonal;
            for (int j = 0; j < k; ++j) partial[k-1][j] = partial[k][j] + x * columns[k][j];
            enumerate(k - 1, used + next * next);
        }
    }
}

int main(int argc, char** argv) {
    if (argc != 4) return 2;
    std::ifstream grid(argv[1]), bound_file(argv[2]);
    int n, c, count;
    grid >> n >> c >> count;
    if (n != dimension || c != cosets || count != 38) return 2;
    for (int i = 0; i < dimension; ++i) {
        Integer bound;
        bound_file >> bound;
        if (!bound_file || bound < 1 || bound > 100000) return 2;
        radii[i] = bound * (Integer{1} << 36);
        if (i > 0 && radii[i-1] > radii[i]) return 2;
    }
    for (auto& row : triangular) for (Integer& x : row) grid >> x;
    for (int k = 0; k < dimension; ++k) {
        if (triangular[k][k] <= 0) return 2;
        for (int j = 0; j < dimension; ++j) {
            if (j > k && triangular[j][k] != 0) return 2;
            columns[k][j] = triangular[j][k];
        }
    }
    for (auto& row : offsets) for (Integer& x : row) grid >> x;
    for (int j = 0; j < count; ++j) {
        Probe probe;
        Integer epsilon, disc;
        grid >> probe.prime >> epsilon >> disc;
        if (probe.prime <= 2 || probe.prime > 10000) return 2;
        for (Integer& x : probe.basis) grid >> x;
        for (Integer& x : probe.offset) grid >> x;
        probe.admissible.resize(probe.prime);
        std::vector<bool> squares(probe.prime);
        for (Integer r = 0; r < probe.prime; ++r) squares[r*r % probe.prime] = true;
        for (Integer r = 0; r < probe.prime; ++r) {
            Integer v = disc * (r*r - 4*epsilon) % probe.prime;
            if (v < 0) v += probe.prime;
            probe.admissible[r] = squares[v];
        }
        probes.push_back(probe);
    }
    if (!grid) return 2;
    const int shard = std::stoi(argv[3]);
    if (shard < 0 || shard >= 4) return 2;
    for (current_coset = shard; current_coset < cosets; current_coset += 4) {
        partial[dimension-1] = offsets[current_coset];
        enumerate(dimension - 1, 0);
        std::cout << "COSET " << current_coset << " total=" << leaves << " nodes=" << nodes
                  << " survivors=" << survivors << std::endl;
    }
}
