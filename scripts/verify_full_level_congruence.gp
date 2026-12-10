\\ Run with gp -q -f verify_full_level_congruence.gp. No curve database is needed.
check(label, actual, expected) = {
  if (actual != expected, error(label, ": got ", actual, ", expected ", expected));
}

run() = {
  my(X = 2^4, Y = 3^3, H = X+Y, q = 5);
  my(a = Y, b = X, raw = ellinit([0,b-a,0,-a*b,0]));
  my(E = ellchangecurve(raw,[2,0,1,0]), N = 129);
  check("primitive two powers and prime sum", [gcd(X,Y), H, isprime(H)], [1,43,1]);
  check("normalized signed terms", [a%4,valuation(b,2),a+b], [3,4,H]);
  check("integral model", E[1..5], [1,-3,0,-27,0]);
  check("conductor, c4 and discriminant", [ellglobalred(E)[1],E.c4,E.disc],
        [N,1417,3^6*43^2]);
  check("minimal at the bad primes", gcd(E.disc,E.c4), 1);
  check("excluded-prime product with nominal third label 7",
        gcd(q,N*4*3*7*valuation(E.disc,3)*valuation(E.disc,43)), 1);

  my(bound = mfsturm([N,2]), space = mfinit([N,2],0), orbits = mfeigenbasis(space));
  check("classical Sturm bound", bound, 29);
  check("exact newspace dimension", mfdim(space), 7);
  my(curvec = ellan(E,bound), rational_matches = 0, cubics = List());
  foreach(orbits, form,
    my(deg = poldegree(form.mod));
    if(deg == 1 && mfcoefs(form,bound) == concat([0],curvec), rational_matches++);
    if(deg == 3, listput(cubics,form));
  );
  check("rational Frey orbit and cubic orbit counts", [rational_matches,#cubics], [1,1]);
  my(g = cubics[1], coeff = mfcoefs(g,bound), w = coeff[3]+1);
  my(poly = 'x^3-'x^2-6*'x-2);
  check("minimal polynomial of a_2(g)+1", minpoly(w,'x), poly);
  check("unramified generator at 5", poldisc(poly), 568);
  my(K = nfinit(g.mod), primes = idealprimedec(K,q));
  my(linear = select(pr -> pr.f == 1, primes));
  check("number of degree-one primes at 5", #linear, 1);
  my(pr = nfmodprinit(K,linear[1]));
  check("specified residue of w", nfmodpr(K,w,pr), 2);
  my(residues = vector(bound,n,curvec[n]%q));
  for(n=1,bound,
    check(["Sturm coefficient",n], nfmodpr(K,coeff[n+1],pr), residues[n]));
  check("multiplicative signs on f", [ellap(E,3),ellap(E,43)], [1,-1]);
  check("multiplicative signs on g", [mfcoef(g,3),mfcoef(g,43)], [1,-1]);
  check("operator uses only primes away from the level", gcd(2*7,N), 1);
  check("coefficients on f at 2 and 7", [curvec[2],curvec[7]], [1,0]);
  check("T_7 + T_2^2 - 6 on g", coeff[8]+coeff[3]^2-6, 0);
  check("T_7 + T_2^2 - 6 on f", curvec[7]+curvec[2]^2-6, -q);
  print("N=129, q=5, w=a_2(g)+1 reduces to 2. Sturm residues a_1,...,a_29:");
  print(residues);
  print("Bad-prime signs (+1,-1); away-from-level operator values (f,g)=(-5,0).");
}

iferr(run(), err, print(err); quit(1));
quit(0);
