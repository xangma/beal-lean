\\ Run with gp -q -f verify_witness_frobenius.gp.
check(ok, description) = if(!ok, error(description));

certificate() = {
  my(p=7, q=9157, zeta=Mod(387,q), model=[0,-131,0,384,0]);
  my(F=ellinit(model), Fq=ellinit(model,q), D=ellminimalmodel(F).disc);
  check(3+125 == 2^p && ellglobalred(F)[1] == 30, "control or conductor");
  check(mfdim(mfinit([30,2],0)) == 1, "weight-two newspace dimension");
  check(valuation(D,3) == 2 && valuation(D,5) == 6, "retained valuations");
  check(valuation(D,2) == 6, "dyadic valuation");
  check(isprime(q) && q%p == 1 && znorder(zeta) == p, "residue field");
  check(ellap(F,q) == -166 && valuation(ellcard(Fq),p) == 1, "Frobenius order");
  check(Mod(3/125,q)^((q-1)/p) == 1, "outside coefficient classes");
  check(Mod(3,q)^15 + 125*Mod(14,q)^21 == 0, "two outside powers at q");
  check(kronecker(-3^15,q) == 1, "split node at q");

  my(hE=znlog(Mod(48,q)^(-2*((q-1)/p)),zeta,p));
  check(hE == 5, "Tate parameter of the Frey curve");
  my(factors=factor(elldivpol(Fq,p))[,1], degrees=select(f->poldegree(f)==p,factors));
  check(#degrees > 0, "nonfixed torsion point");
  for(i=1,#degrees,
    my(t=ffgen(degrees[i]), G=ellinit(model,t), Q=[t,ellordinate(G,t)[1]]);
    my(R=ellsub(G,apply(x->x^q,Q),Q));
    check(ellmul(G,Q,p)==[0] && R!=[0] && apply(x->x^q,R)==R, "Jordan chain");
    my(e=ellweilpairing(G,R,Q,p), logs=select(h->e==lift(zeta^h)*t^0,[1..p-1]));
    check(#logs==1 && kronecker(logs[1],p)==1, "target Jordan square class");
  );
  check(kronecker(hE,p)==-1, "incompatible pairing at q");
  print("level 30, dimension 1; q=9157, trace -166; multiplier square at 3, nonsquare at q");
};

iferr(certificate(), err, print(err); quit(1));
