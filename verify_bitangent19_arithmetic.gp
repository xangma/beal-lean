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

check_rotation(n) = {
  my(u=lift(sqrt(-19/5+O(2^128))), digits=valuation(5*u^2+19,2)-1);
  my(a=nfalgtobasis(n,gamma0), b=nfalgtobasis(n,rootfive*gamma1));
  my(twist=nfalgtobasis(n,3+2*rootfive), classes=[nfalgtobasis(n,beta),a+u*b,a-u*b]);
  my(rational=List(), octic=0);
  foreach(idealprimedec(n,2),pr,
    my(bound=nfeltval(n,b,pr)+pr.e*digits);
    for(i=2,3, if(bound<=nfeltval(n,classes[i],pr)+2*pr.e, error("Insufficient dyadic precision")));
    my(split=vector(3,i,nfislocalpower(n,pr,classes[i],2)));
    my(unram=vector(3,i,nfislocalpower(n,pr,nfeltmul(n,classes[i],twist),2)));
    if(pr.e==1,
      if(split+unram!=[1,1,1],error("Unexpected ramification at a rational bitangent"));
      listput(rational,split),
      if(pr.e!=8 || split!=[0,0,0] || unram!=[0,0,0],error("Unexpected octic squareclasses"));
      octic++;
    );
    if(!nfislocalpower(n,pr,nfeltmul(n,classes[1],nfeltmul(n,classes[2],classes[3])),2),
      error("The three conjugate classes must multiply to a square"));
  );
  if(octic!=3 || vecsort(Vec(rational))!=[[0,0,1],[0,1,0],[1,0,0]],error("Dependent rational evaluations"));
  print("Verified three distinct split coordinates, three ramified octic factors and the conjugate product at 2.");
};

check_principals(n,nums) = {
  my(xi=Mod(x,n.pol), der=Mod(deriv(n.pol),n.pol), decompositions=Map());
  foreach(nums,g,
    my(a=nfalgtobasis(n,Mod(Polrev(g),n.pol)/der), row=List());
    if(denominator(a)!=1,error("Nonintegral principal-ideal witness"));
    my(norm=abs(nfeltnorm(n,a)));
    if(!norm,error("Zero principal-ideal witness"));
    my(factors=factor(norm));
    for(i=1,matsize(factors)[1],
      my(p=factors[i,1], primes, weight=0);
      if(setsearch([2,3,5,19],p),next);
      if(!mapisdefined(decompositions,p,&primes),
        primes=idealprimedec(n,p); mapput(decompositions,p,primes));
      for(j=1,#primes,
        my(pr=primes[j], v=nfeltval(n,a,pr));
        weight+=pr.f*v;
        if(v,
          my(label=Vecrev(liftall(minpoly(nfmodpr(n,xi,pr),'t))));
          listput(row,[p,j,label,v]);
        );
      );
      if(weight!=factors[i,2],error("Incomplete principal-ideal factorization at ",p));
    );
    print("PRINCIPAL ",[norm,Vec(row)]);
  );
};

check_compact() = {
  my(d=2^72*3^24*5^27*19^44, basis=maximal_basis(compactbit,d,[2,3,5,19]));
  compactnf=nfinit([compactbit,basis]);
  if(compactnf.disc!=d, error("Compact field discriminant mismatch"));
  print("Verified the maximal order in the compact bitangent field.");
  if(type(beta)=="t_POLMOD", check_boundary(compactnf));
  if(type(gamma0)=="t_POLMOD", check_rotation(compactnf));
  if(type(principalnums)=="t_VEC", check_principals(compactnf,principalnums));
};

iferr(if(poldegree(compactbit)==54,check_compact(),check_fields()),failure,print(failure);quit(1));
