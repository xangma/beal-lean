\\ gp -q -f verify_primitive_cubic_point.gp
verify() = {
  my(ds = [105,1575;1470,22050], expected = [[6],[3];[3,3],[3,3]]);
  for(i=1,2, for(j=1,2,
    my(n = 14^i * 15^j, d = ds[i,j], K = bnfinit(x^3-d,1));
    if(4*n != 8*d || K.cyc != expected[i,j] || !bnfcertify(K),
      error("Class group for ", [i,j]));
    if(i==1 && j==1,
      my(D = idealprimedec(K,23), ok = 0);
      for(k=1,#D, if(D[k].f == 1 && bnfisprincipal(K,D[k],0)[1]%2, ok=1));
      if(!ok, error("Class of the degree-one prime above 23"))
    );
    print("Exponents mod 3 ", [i,j], ", radicand ", d, ", certified group ", K.cyc)
  ));
  my(E = ellinit([0,0,0,0,16*210^2]), P = [-4*14,4*14*(1-14)], rk=ellrank(E));
  if(!ellisoncurve(E,P) || ellorder(E,P) != 0 || P[2]-4*210 != -8*14^2 ||
    rk[1]!=2 || rk[2]!=2, error("Positive-rank witness or rank bounds"));
  my(m=23^3, a=Mod(14,m), b=Mod(15,m));
  if(znorder(a)!=eulerphi(m) || znorder(b)!=eulerphi(m) || a^5989!=b ||
    !isprime(43711) || 43711%3!=1 || a^7!=b^43711, error("Cube-base congruence"));
  print("Rank 2, prescribed rational class, and full cube-base congruence verified.");

  my(n=498, K=bnfinit(x^3-249,1), D=idealprimedec(K,2), ok=0);
  if(K.cyc!=[2] || !bnfcertify(K) || 4*n!=8*249, error("Three noncubic terms"));
  for(k=1,#D, if(D[k].f==1 && bnfisprincipal(K,D[k],0)[1]%2, ok=1));
  if(!ok, error("Class at two"));
  E=ellinit([0,0,0,0,16*n^2]);
  P=[-4*2*81/3^2, 4*2*81*(2-81)/3^3];
  rk=ellrank(E);
  if(2+3*3^3!=83 || 2*81*83!=n*3^3 || !ellisoncurve(E,P) ||
    ellorder(E,P)!=0 || rk[1]!=2 || rk[2]!=2, error("Rank or witness at n=498"));
  if(znorder(Mod(2,83^2))!=82*83 || znorder(Mod(-3,83^2))!=82*83,
    error("Orders at the largest base"));
  print("Three noncubic exponents: certified class at two, rank 2, orders at 83.")
};
iferr(verify(), E, print(E); quit(1));
quit(0);
