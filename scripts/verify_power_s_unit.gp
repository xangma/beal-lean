\\ Each fixture gives the signed ratio eps*a^n/D.  Its third term is
\\ |D-eps*a^n|.  These check local counts, not existence of a Beal equality.
check_ratio(n, a, D, eps) = {
  my(companion = abs(D - eps*a^n));
  if(gcd(a,D) != 1 || companion <= 1, error("Invalid fixture"));
  my(primes = factor(a*D*companion)[,1]);
  \\ Scaling a root by D/a gives an integral polynomial with the same fields.
  my(factors = factor(y^n - eps*D^(n-1))[,1], counts = List());
  foreach(factors, f,
    my(K = nfinit(polredbest(f)), signature = K.sign);
    my(orbits = 2 + matsize(nffactor(K, x^n-1))[1]);
    my(places = vecsum(signature), norm_two = 0);
    foreach(primes, ell,
      my(above = idealprimedec(K,ell));
      places += #above;
      if(ell == 2, norm_two = #select(v -> v.f == 1, above));
    );
    if(places < orbits || norm_two > if(n == 4, 4, 1),
      error("Place or norm-two bound failed for ", [n,a,D,eps,f]));
    listput(counts, [poldegree(f), orbits, places, norm_two]);
  );
  return(vecsort(Vec(counts)));
};

check_all() = {
  my(fixtures = [[3,2,5^5,1], [3,2,5^3,-1], [5,2,3^5,-1],
                 [5,3,5^7,-1], [7,3,2^5,1], [4,3,5^3,1],
                 [4,3,5^3,-1], [4,3,7^2,1], [4,3,5^2,-1],
                 [4,3,2^6,-1], [4,3,2^4,1], [4,3,2^4,-1]]);
  my(total = 0);
  foreach(fixtures, f,
    my(counts = check_ratio(f[1],f[2],f[3],f[4]));
    total += #counts;
    \\ At 81/49 the prime 2 splits in Q(sqrt(-7)); the real root field
    \\ is Q(sqrt(7)).  At -81/64 both quadratic factors give Q(i).
    if(f == [4,3,49,1] && !setsearch(Set(counts),[2,5,5,2]),
      error("Missing split dyadic exception"));
    if(f == [4,3,64,-1] && counts != [[2,6,7,1],[2,6,7,1]],
      error("Gaussian factor counts: ", counts));
    \\ -32/243 yields 275=25*11; 11 splits completely in Q(zeta_5).
    if(f == [5,2,243,-1] && !setsearch(Set(counts),[4,7,9,0]),
      error("Cyclotomic factor counts: ", counts));
  );
  print("Verified ", #fixtures, " signed ratios and ", total, " irreducible factors.");
};

iferr(check_all(), err, print(err); quit(1));
quit(0);
