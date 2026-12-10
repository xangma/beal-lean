\\ One prescribed triple of labels; two normalized points, one per half ordering.
\\ Local tests certify the hypotheses of Hensel, without a precision cutoff.
mult_gcd(n) = if(n==1, 0, content(factor(n)[,2]));

check_element(P,Q,D,t,B,v) = {
  my(F=nfinit(x^2-D), z=P+Q*Mod(x,F.pol), count=0);
  foreach(concat(Vec(factor(2*B)[,1]),[v]), ell,
    my(places=idealprimedec(F,ell));
    if(ell==v && #places!=2, error("failure to split at v"));
    foreach(places, pr,
      if(nfeltval(F,z,pr)!=0, error("quadratic element is not a unit"));
      if(ell==v,
        if(pr.e!=1 || pr.f!=1 || gcd(t,v*(v-1))!=1, error("unit exponent at v"));
        my(residue=nfmodpr(F,z,pr), root=residue^lift(Mod(t,v-1)^(-1)));
        if(root^t!=residue, error("residue root at v")),
        my(seed=if(ell==2,1,-1));
        if(nfeltval(F,seed^t-z,pr)<=2*pr.e*valuation(t,ell), error("Hensel condition"))
      );
      count++;
    );
  );
  return(count);
};

check_order(u,expected_sign) = {
  my(e=5,r=7,s=11,B=1155,v=688067955907967249);
  if(!isprime(v) || gcd(2*u,v)!=1 || v%8!=1 || (v+1)%B^3!=0, error("prime or support"));
  if(Vec(factor(u)[,1])!=[3,5,7,11] || valuation(u,5)!=1, error("odd part of u"));
  my(P=v^e,Q=2^((e-3)/2)*u^e,O=P^2,K=2*Q^2,c=O+K,F=O-K,a=abs(F));
  if(sign(F)!=expected_sign || a<=1 || gcd(a,c)!=1, error("ordering or primitivity"));
  if(a^2+(2*(u*v)^2)^e!=c^2 || gcd(a*c,2*u*v)!=1, error("original equality"));
  my(k=valuation(K,2),j=(k+1)/2,m=mult_gcd(u));
  if([m,mult_gcd(v),mult_gcd(K),mult_gcd(2*K)]!=[1,1,1,2], error("power gcds"));
  if(mult_gcd(K)!=gcd(k,m) || mult_gcd(2*K)!=2*gcd(j,m), error("dyadic correction"));
  if(valuation(c,43)!=1 || valuation(a,127)!=1, error("missing global odd powers"));
  if([c-F,c+F]!=[2*K,2*O] || gcd(4*O,4*K)!=4, error("linear identities"));
  my(real_count=check_element(P,Q,2,r,B,v), imag_count=check_element(P,Q,-2,s,B,v));
  print("sign=",expected_sign,", maximal exponents (K,2K)=[",mult_gcd(K),", ",mult_gcd(2*K),
        "], v_43(c)=v_127(a)=1, Hensel places (real, imaginary)=[",real_count,", ",imag_count,"]");
};

check_order(1155,1);
check_order(1155*3^126,-1);
