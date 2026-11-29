\\ Check the rational valuation table against Tate's algorithm with PARI/GP.
\\ Run gp -fq verify_adapted_frey.gp

check_local(X, Y, d, ell, expected_D, expected_f) = {
  my(E = ellinit([3*X*Y*d^2, 2*X*Y^2*d^3]));
  my(red = elllocalred(E, ell));
  my(D = valuation(E.disc, ell) - 12*valuation(red[3][1], ell));
  if(D != expected_D || red[1] != expected_f,
    error("local mismatch at ", [X,Y,d,ell], ": ", [D,red[1]],
          " expected ", [expected_D,expected_f]));
}

run_checks() = {
  my(count = 0);
  forprime(ell = 5, 19,
    for(n = 1, 24,
      for(delta = 0, 1,
        my(d = ell^delta, D = (2*n + 6*delta) % 12);
        check_local(ell^n, 1, d, ell, D, 2*(D != 0));
        D = (3*n + 6*delta) % 12;
        check_local(1, ell^n, d, ell, D, 2*(D != 0));
        check_local(1, ell^n - 1, d, ell, n + 6*delta, 1 + delta);
        check_local(1, 1, d, ell, 6*delta, 2*delta);
        count += 4)));
  print(count, " minimal discriminant and elliptic conductor pairs verified");
}

\\ Evaluate PVT's shifted degree-h polynomial from its integer coefficients.
\\ Check the test and the number of exceptional lifts in each exponent ordering.
check_eisenstein_test() = {
  my(count = 0);
  forprime(h = 5, 31, forprime(q = 5, 31, if(q != h,
    my(c = h, exceptional = 0);
    for(k = 0, h - 1,
      my(a = 1 + k*h, v = Mod(4*a^q,h^2), U = -2*c^h - v, constant = -U);
      for(i = 0, (h-1)/2,
        my(coeff = h*binomial(h-i,i)/(h-i));
        constant += (-1)^i * coeff * c^(2*i) * U^(h-2*i));
      if(constant != v*(1-v^(h-1)), error("shifted constant mismatch", [h,q,k]));
      exceptional += (constant == 0);
      count++);
    if(exceptional != 1, error("exceptional digit count", [h,q])))));
  print(count, " shifted constant terms and all exceptional digit counts verified");
}

iferr(run_checks(); check_eisenstein_test(), err, print(err); quit(1));
