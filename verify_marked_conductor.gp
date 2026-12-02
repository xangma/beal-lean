\\ gp -q -f verify_marked_conductor.gp
check_triple(X, Y, certify_odd_class) = {
  my(D=X*Y, H=X+Y, m=valuation(D*H,2), c=X-Y);
  my(cubic=y^3-4*D*H, quartic=x^4-4*c*x^3-18*D*x^2-27*D^2);
  if(min(X,Y)<1 || gcd(X,Y)!=1 || m<3 || !polisirreducible(cubic) || !polisirreducible(quartic),
    error("Expected a primitive full-image control with dyadic valuation at least three"));
  my(K=nfinit(cubic), alpha=Mod(y,cubic)^2-4*D);
  my(relative_disc=rnfdisc(K,x^2-alpha)[1], missing_three=(D*H%3!=0));
  my(ratio=4^(m==3)*9^missing_three);
  if(idealnorm(K,relative_disc)!=ratio || nfdisc(quartic)!=K.disc*ratio,
    error("Field discriminants for ",[X,Y]));
  foreach(factor(6*D*H)[,1], q,
    foreach(idealprimedec(K,q), v,
      my(exponent=if(q==2, 2*(m==3), (q==3 && missing_three)));
      my(split=if(q==2, m>=5, !(q==3 && missing_three)));
      if(idealval(K,relative_disc,v)!=exponent || nfislocalpower(K,v,alpha,2)!=split,
        error("Local conductor or splitting for ",[X,Y,q,v.e,v.f]));
      if(q==3 && missing_three && v.e==1 && !nfislocalpower(K,v,3*alpha,2),
        error("Rational ternary component for ",[X,Y]))
    )
  );
  if(certify_odd_class,
    my(B=bnfinit(cubic,1));
    if(!bnfcertify(B) || B.no%2!=1, error("Ordinary class number for ",[X,Y]))
  )
};

verify() = {
  \\ The even term occupies both sides. These are additive controls.
  for(m=3,5,
    check_triple(1,2^m-1,m==3 || m==5);
    check_triple(1,2^m,m==3 || m==4)
  );
  my(k=29, K=nfinit(y^3-(k^3+1)), epsilon=Mod(y,K.pol)-k);
  my(primes=idealprimedec(K,2));
  if(norm(epsilon)!=1 || #primes!=1 || idealval(K,epsilon-1,primes[1])!=1,
    error("Dyadic unit in the excluded family"));
  print("Six conductor and field-discriminant checks passed, including certified odd class numbers in every ramified profile and the obstructing unit.")
};
iferr(verify(), E, print(E); quit(1));
quit(0);
