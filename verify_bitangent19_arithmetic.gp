\\ Read the equations exported by verify_bitangent19_tower.py --pari-input first.
default(parisizemax, 805306368);

local_invariants(t,p) = {
  my(n=1024, factors=factorpadic(t,p,n), count=matsize(factors)[1], records=List());
  for(i=1,count,
    my(g=factors[i,1]);
    if(factors[i,2]!=1, error("Unexpected repeated local factor"));
    if(valuation(pollead(g),p), g=polrecip(g));
    if(valuation(pollead(g),p), error("Expected integral roots after reversal"));
    my(h=lift(g/pollead(g)), discval=valuation(poldisc(h),p));
    if(2*discval>=n, error("Precision insufficient to identify a local field"));
    listput(records,[poldegree(h),valuation(nfdisc([h,[p]]),p)]);
  );
  vecsort(Vec(records));
};

maximal_basis(t,disc,primes) = {
  my(delta=poldisc(t), index=sqrtint(delta/disc), orderdisc);
  if(delta!=disc*index^2, error("Incorrect discriminant squareclass"));
  \\ Pass a partial factorization of the index, including its large composite cofactor.
  \\ Buchmann-Lenstra produces an order. Its discriminant certifies maximality.
  my(parts=Set(concat(primes,Vec(factor(index,5000)[,1]))));
  my(basis=nfbasis([t,parts],&orderdisc));
  my(computedindex=vecprod([denominator(pollead(b)) | b<-basis]));
  if(orderdisc!=disc || computedindex!=index, error("Maximal order not reached"));
  basis;
};

check_fields() = {
  my(primes=[2,3,5,19], polys=[blockpol,bitpol]);
  my(expected=[
    [[[2,0],[16,24]],[[2,0],[8,4],[8,4]],[[6,3],[6,3],[6,3]],[[1,0],[3,2],[6,5],[8,7]]],
    [[[2,0],[2,0],[2,0],[16,24],[16,24],[16,24]],[[2,0],[2,0],[2,0],[8,4],[8,4],[8,4],[8,4],[8,4],[8,4]],[[18,9],[18,9],[18,9]],[[1,0],[2,1],[3,2],[6,5],[6,5],[6,5],[6,5],[8,7],[16,14]]]
  ], discs=[1,1], counts=[0,0]);
  for(k=1,2, for(j=1,#primes,
    my(p=primes[j], data=local_invariants(polys[k],p));
    if(data!=expected[k][j], error("Unexpected local degrees or discriminants at ",p));
    discs[k] *= p^vecsum([row[2] | row<-data]);
    counts[k] += #data;
  ));
  if(counts!=[12,27] || discs[2]!=discs[1]^3*19^2, error("Incorrect relative discriminant"));
  \\ The signed absolute discriminants here are positive by the certified signatures.
  if(nfdisc(smallblock)!=discs[1], error("The small block polynomial defines a different field"));
  Fbasis=maximal_basis(blockpol,discs[1],primes);
  Ebasis=maximal_basis(monicbit,discs[2],primes);
  print("Verified the 12 and 27 exceptional places, their local degrees and discriminants.");
  print("Both maximal orders verified. The relative discriminant has norm 19^2.");
};
check_boundary(n) = {
  my(v=nfalgtobasis(n,beta), d=denominator(v), twist=nfalgtobasis(n,3+2*rootfive));
  v *= d^2;
  my(twisted=nfeltmul(n,v,twist), records=List(), oddcount=0);
  foreach([2,3,5,19],p,
    foreach(idealprimedec(n,p),pr,
      my(unit, k=nfeltval(n,v,pr,&unit));
      if(k%2, error("Unexpected odd boundary valuation"));
      if(p==2,
        if(nfislocalpower(n,pr,twist,2), error("Unramified dyadic twist must be nonsquare"));
        listput(records,[pr.e,pr.f,nfislocalpower(n,pr,v,2),nfislocalpower(n,pr,twisted,2)]),
        if(!issquare(nfmodpr(n,nfbasistoalg(n,unit),pr)), error("Nonsquare boundary at ",p));
        oddcount++;
      );
    );
  );
  my(expected=[[1,2,0,1],[1,2,0,1],[1,2,1,0],[8,2,0,0],[8,2,0,0],[8,2,0,0]]);
  if(oddcount!=21 || vecsort(Vec(records))!=expected, error("Boundary place counts differ"));
  print("Boundary verified at all 27 exceptional primes. Over 2: one split, two unramified quadratic, three ramified quadratic.");
};

check_compact() = {
  my(d=2^72*3^24*5^27*19^44, basis=maximal_basis(compactbit,d,[2,3,5,19]));
  compactnf=nfinit([compactbit,basis]);
  if(compactnf.disc!=d, error("Compact field discriminant mismatch"));
  print("Verified the maximal order in the compact bitangent field.");
  if(type(beta)=="t_POLMOD", check_boundary(compactnf));
};

iferr(if(poldegree(compactbit)==54,check_compact(),check_fields()),failure,print(failure);quit(1));
