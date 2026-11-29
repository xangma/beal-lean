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

\\ The constant after translating PVT's degree-h polynomial by its unique root mod h.
shifted_constant(h, c, X) = {
  my(U = Mod(-2*c^h - 4*X,h^2), constant = -U);
  for(i = 0, (h-1)/2,
    my(coeff = h*binomial(h-i,i)/(h-i));
    constant += (-1)^i * coeff * c^(2*i) * U^(h-2*i));
  constant;
}

check_eisenstein_test() = {
  my(count = 0);
  forprime(h = 5, 31, forprime(q = 5, 31, if(q != h,
    my(c = h, exceptional = 0);
    for(k = 0, h - 1,
      my(a = 1 + k*h, v = Mod(4*a^q,h^2), constant = shifted_constant(h,c,a^q));
      if(constant != v*(1-v^(h-1)), error("shifted constant mismatch", [h,q,k]));
      exceptional += (constant == 0);
      count++);
    if(exceptional != 1, error("exceptional digit count", [h,q])))));
  print(count, " shifted constant terms and all exceptional digit counts verified");
}

\\ For each pair of unit bases mod h, lift the same equality and evaluate both orderings.
check_unit_digits() = {
  my(count = 0);
  forprime(h = 5, 31,
    my(q = nextprime(h+1), p = nextprime(q+1));
    for(a = 1, h-1, for(b = 1, h-1,
      my(X0 = Mod(a,h^2)^q, Y0 = Mod(b,h^2)^p, c = lift(Mod(-lift(X0+Y0),h)));
      if(!c, next);
      my(Z = Mod(c,h^2)^h, initial = shifted_constant(h,c,X0), exceptions = 0);
      for(k = 0, h-1,
        my(X = Mod(a+k*h,h^2)^q, Y = -Z-X);
        my(j = lift(Mod(lift(Y-Y0)/h,h)/(p*Mod(b,h)^(p-1))));
        if(Mod(b+j*h,h^2)^p != Y, error("power digit not lifted", [h,a,b,k]));
        my(value = shifted_constant(h,c,X));
        if(value != -shifted_constant(h,c,Y) || value != initial+4*(X-X0) ||
           value != shifted_constant(h,c+h,X), error("unit digit or reflection", [h,a,b,k]));
        exceptions += (value == 0);
        count++);
      if(exceptions != 1, error("unit exception count", [h,a,b])))));
  print(count, " all-unit lifts with reflected and translated constants verified");
}

check_dyadic_twists() = {
  my(count = 0);
  for(n = 5, 24, forstep(u = -7, 7, 2,
    my(w = u*2^n, t = 1-w, split = ellinit([1,w/4,0,w/16,0]));
    if(elllocalred(split,2)[1] != 1 || ellap(split,2) != 1 ||
       valuation(split.disc,2) != 2*n-8, error("split multiplicative model", [n,u]));
    forstep(c = 1, 7, 2,
      my(E = ellinit([0,c*(1+t),0,c^2*t,0]));
      if(elllocalred(E,2)[1] != if(c%4==1,4,1), error("Legendre twist", [n,u,c]));
      count++)));
  print(count, " dyadic Legendre twists verified");
}

\\ Eigenvalue exponents lie in the 2-primary roots of unity of order dividing ell^2-1.
check_determinant_sign() = {
  my(count = 0);
  forprime(ell = 5, 131, if(ell%4 == 1,
    my(m = (ell-1)/2, N = 2^valuation(ell^2-1,2));
    for(i = 0, N-1, for(j = 0, N-1, if((i-j)*m % N == N/2,
      my(fixed = (ell*i-i)%N==0 && (ell*j-j)%N==0);
      my(swapped = (ell*i-j)%N==0 && (ell*j-i)%N==0);
      if(fixed || swapped,
        if(swapped || (i+j)*m % N != N/2, error("determinant sign", [ell,i,j]));
        count++))))));
  print(count, " Frobenius-stable pairs with required projective inertia verified");
}

\\ Minimal polynomial of zeta_n + 1/zeta_n from the reciprocal cyclotomic polynomial.
real_cyclotomic(n) = {
  my(phi = polcyclo(n), half = poldegree(phi)/2, result = polcoef(phi,half));
  my(previous = 2, current = x);
  for(i = 1, half,
    result += polcoef(phi,half+i)*current;
    my(following = x*current - previous);
    previous = current;
    current = following);
  if(x^half*subst(result,x,x+1/x) != phi, error("trace polynomial", n));
  result;
}

\\ A rotation of order de needs its trace in the coefficient residue field.
check_rotation_fields() = {
  my(same = 0, mixed = 0);
  forprime(e = 5, 17, forprime(d = e+1, 19,
    my(trace_poly = real_cyclotomic(d*e));
    forprime(p = 5, 43, if(p != d && p != e,
      my(oe = znorder(Mod(p,e)), od = znorder(Mod(p,d)));
      my(f = lcm(oe/gcd(oe,2),od/gcd(od,2)));
      my(opposite = (Mod(p,e)^f == 1) != (Mod(p,d)^f == 1));
      my(factors = factormod(trace_poly,p));
      for(i = 1, matsize(factors)[1],
        if(factors[i,2] != 1 || poldegree(factors[i,1]) != (1+opposite)*f,
          error("rotation field mismatch", [e,d,p,f])));
      if(opposite, mixed++, same++)))));
  print(mixed, " mixed and ", same, " equal torus signs verified by cyclotomic factorization");
}

iferr(run_checks(); check_eisenstein_test(); check_unit_digits(); check_dyadic_twists(); check_determinant_sign(); check_rotation_fields(), err, print(err); quit(1));
