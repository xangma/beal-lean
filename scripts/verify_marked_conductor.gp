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

check_tripling() = {
  my(X=32,Y=49,H=X+Y,M=X*Y*H,t=6,n=M/t^3);
  my(E=ellinit([0,0,0,0,16*n^2]), P=[-4*X*Y/t^2,4*X*Y*(X-Y)/t^3]);
  my(Q=ellmul(E,P,3), U=446671, V=-696401, G=4993, W=27*M*G^3);
  if(!ellisoncurve(E,P) || (Q[2]-4*n)/(8*n)!=V^3/W || U^3-V^3!=W ||
     gcd(U,V)!=1 || gcd(W,U*V)!=1 || valuation(W,2)!=5 || valuation(W,7)!=2,
    error("Primitive triple of the third multiple"));
  my(K=bnfinit(y^3-4*n,1), root=Mod(y,K.pol), alpha=t^2*(P[1]+root^2));
  if(!bnfcertify(K) || #nfroots(K,x^2-(Q[1]+root^2)/(P[1]+root^2))!=2,
    error("Cubic field or square-class comparison"));
  foreach(factor(M*U*abs(V)*G)[,1],q,
    foreach(idealprimedec(K,q),v,
      if(!nfislocalpower(K,v,alpha,2),error("Splitting on the two supports at ",q))
    )
  );
  my(collisions=select(v->idealval(K,alpha,v)>0,idealprimedec(K,17)));
  if(#collisions!=1 || collisions[1].f!=1 || idealval(K,alpha,collisions[1])!=2 ||
     nfislocalpower(K,collisions[1],alpha,2),error("Degree-one ideal at 17"));
  my(factors=idealfactor(K,alpha), exponents=factors[,2]/2);
  if(denominator(exponents)!=1,error("Fractional valuation in the ideal square root"));
  my(halfideal=idealfactorback(K,factors[,1],exponents), c=bnfisprincipal(K,halfideal,0));
  if(!sum(i=1,#c,(K.cyc[i]%2==0 && c[i]%2)) || vecmax(bnfisprincipal(K,idealpow(K,halfideal,2),0))!=0,
    error("Expected a nonsquare class of order two"));
  print("Tripling, both prime supports, the inert collision at 17 and the nonsquare order-two ideal class passed.")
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
iferr(verify(); check_tripling(), E, print(E); quit(1));
quit(0);
