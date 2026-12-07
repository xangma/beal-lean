\\ Exact chart and doubling checks. Run from the repository root with
\\ uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("verify_summand_gap_valuation.gp")'

check_gap_chart(X, Y, row, k) = {
  my(H = X + Y, g = X - Y, product = X*Y*H*g);
  my(N = core(product), V = sqrtint(product/N), curve = ellinit([-N^2, 0]));
  my(P = [N*X/Y, N^2*V/Y^2], delta = valuation(N, 2));
  my(shift = [[0], [0,0], [-N,0]][row], Q = elladd(curve, P, shift));
  my(expected = k - delta - (row == 3));
  if(X <= Y || gcd(X,Y) != 1 || product != N*V^2 || !ellisoncurve(curve, P),
     error("primitive point construction failed"));
  if(valuation([Y,X,H][row], 2) != k || expected < 2 || expected % 2 ||
     valuation(Q[1], 2) != -expected, error("dyadic pole mismatch"));
  if(elladd(curve, P, [0,0])[1] != -N*Y/X ||
     elladd(curve, P, [N,0])[1] != N*H/g ||
     elladd(curve, P, [-N,0])[1] != -N*g/H, error("two-torsion translate mismatch"));
  if(valuation(ellmul(curve,Q,2)[1],2) != -expected-2, error("duplication depth mismatch"));
};

{for(k = 3, 4,
  check_gap_chart(2^k+1, 2^k, 1, k);
  check_gap_chart(2^k, 2^k-1, 2, k);
  check_gap_chart(2^(k-1)+1, 2^(k-1)-1, 3, k)
)};
print("Verified all three even placements at depths 3 and 4, the three translates and doubling.");
