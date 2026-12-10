\\ The Python driver and the compact and strict-class verifiers initialize this model.
norm_unit_set(n) = {
  my(place_map=Map(), count=0, S=[2,3,5,19], bound=4314);
  forprime(p=2,bound,
    if(setsearch(S,p),next);
    my(P=idealprimedec(n,p,logint(bound,p)));
    if(#P,mapput(place_map,p,[count,P]);count+=#P);
  );
  if(count!=587,error("Unexpected outside prime count"));
  foreach(S,p,my(P=idealprimedec(n,p));mapput(place_map,p,[count,P]);count+=#P);
  if(count!=614,error("Unexpected total prime count"));
  place_map;
};

norm_unit_valuations(n,places,p,a) = {
  my(data=mapget(places,p), weight=0, row=List());
  for(i=1,#data[2],
    my(pr=data[2][i],v=nfeltval(n,a,pr));
    if(v,listput(row,[data[1]+i-1,v]);weight+=v*pr.f);
  );
  [weight,Vec(row)];
};

norm_unit_atom(n,places,a) = {
  my(norm=abs(nfeltnorm(n,a)), row=List());
  if(!norm || denominator(a)!=1,error("Expected an integral element"));
  my(f=factor(norm));
  for(i=1,matsize(f)[1],my(r=norm_unit_valuations(n,places,f[i,1],a));
    if(r[1]!=f[i,2],error("Incomplete principal divisor"));
    foreach(r[2],entry,listput(row,entry));
  );
  Vec(row);
};

norm_unit_symbols(n,kap,primes,real_places,a) = {
  my(word=0,signs=nfeltsign(n,a));
  for(i=1,#primes,if(nfhilbert(n,kap,a,primes[i])<0,word+=2^(i-1)));
  for(i=1,#real_places,if(signs[real_places[i]]<0,word+=2^(#primes+i-1)));
  word;
};

norm_unit_probe_matrix(n,probes) = {
  my(xi=Mod(x,n.pol), id=matid(54), rows=List(), local_data=List());
  for(i=1,#probes,
    my(p=probes[i][1],r=probes[i][2]);
    if(if(i<=30,p<=4314,p>311) || setsearch([2,3,5,19],p) || !isprime(p) ||
       subst(n.pol,x,Mod(r,p)) || !subst(deriv(n.pol),x,Mod(r,p)),
      error("Expected a simple degree-one residue"));
    my(P=idealprimedec(n,p,1));
    my(places=select(pr->nfeltval(n,xi-r,pr)>0,P));
    if(#places!=1 || places[1].e!=1 || places[1].f!=1,error("Ambiguous unit residue"));
    my(red=nfmodprinit(n,places[1]));
    listput(local_data,[places[1],red]);
    listput(rows,vector(54,i,lift(-polcoeff(minpoly(nfmodpr(n,id[,i],red),'z),0))));
  );
  [Mat(apply(Col,Vec(rows)))~,Vec(local_data)];
};

norm_unit_probe_word(n,a,m,probes) = {
  my(v=m[1]*a,w=0);
  for(i=1,#probes,my(s=kronecker(v[i],probes[i][1]));
    if(!s,
      my(p=probes[i][1],pr=m[2][i][1],k=nfeltval(n,a,pr));
      if(i<=30 || k<1,error("Unexpected probe valuation"));
      my(residue=nfmodpr(n,a/p^k,m[2][i][2]));
      if(!residue,error("Zero normalized residue"));
      s=if(issquare(residue),1,-1);
    );
    if(s<0,w+=2^(i-1));
  );
  w;
};

norm_unit_verify(n) = {
  my(u=change_of_basis(n,certbasis), places=norm_unit_set(n), S=[2,3,5,19]);
  my(beta=u*Col(unitbetacoords), kap=u*Col(unitkapcoords), g=u*Col(unitnumer)/unitdenom);
  my(v=nfeltmul(n,beta,nfeltpow(n,g,2)), f=idealfactor(n,beta));
  my(epsilon=u*Col(ordinaryunit),multiplier=u*Col(ordinarynum)/ordinaryden);
  if(denominator(epsilon)!=1 || nfeltnorm(n,epsilon)!=1 ||
     nfeltmul(n,beta,nfeltpow(n,multiplier,2))!=epsilon,error("Incorrect ordinary unit"));
  if(vecmin(nfeltsign(n,beta))!=1 || nfhilbert(n,kap,beta)!=1,error("Invalid norm target"));
  if(vecmax(apply(e->e%2,Vec(f[,2]))) || denominator(v)!=1,error("Wrong square ideal"));
  my(norm=abs(nfeltnorm(n,v)));foreach(S,p,norm/=p^valuation(norm,p));
  if(norm!=vecprod([599,929,1931,2999,3389])^2,error("Incorrect reduction of the target"));
  my(outside=norm_unit_atom(n,places,v));
  if(vecmax(apply(x->x[2]%2,outside)),error("Odd target valuation"));
  print("TARGET ",outside);
  f=idealfactor(n,kap);
  my(primes=Vec(select(i->f[i,2]%2,[1..matsize(f)[1]])));
  primes=apply(i->f[i,1],primes);
  my(real_places=select(i->nfeltsign(n,kap)[i]<0,[1..n.r1]));
  if(#primes!=4 || #real_places!=3 || Set(apply(pr->pr.p,primes))!=[3,19],error("Wrong ramified places"));
  my(probes=unitprobes);
  if(#probes!=30,error("Expected 30 unit probes"));
  if(type(principalunitprobes)=="t_VEC",
    if(#principalunitprobes!=30 || #Set(principalunitprobes)!=30,error("Expected 30 distinct principal probes"));
    probes=concat(probes,principalunitprobes);
  );
  my(pm=norm_unit_probe_matrix(n,probes));
  print("UNITCOORD ",norm_unit_probe_word(n,epsilon,pm,probes)%2^30);
  for(i=1,#certelements,
    my(a=u*Col(certelements[i]));
    print("UNITROW ",[norm_unit_atom(n,places,a),norm_unit_symbols(n,kap,primes,real_places,a),norm_unit_probe_word(n,a,pm,probes)]);
  );
  my(fb=bnfinit(unitsubpol,1), count=0, image=unitsuby);
  if(subst(unitsubpol,x,image)!=0 || poldegree(unitsubpol)!=18,error("Wrong embedded subfield"));
  if(n.r1!=6 || fb.r1!=6 || sum(i=1,#S,#idealprimedec(fb,S[i]))!=12,
    error("Wrong signatures or subfield prime count for the S-unit ranks"));
  forprime(p=2,4314,
    if(!mapisdefined(places,p),next);
    my(P=if(setsearch(S,p),idealprimedec(fb,p),idealprimedec(fb,p,logint(4314,p))));
    for(j=1,#P,
      my(pr=P[j],gen=bnfisprincipal(fb,pr,3)[2]);
      if(idealhnf(fb,gen)!=idealhnf(fb,pr),error("Subfield generator does not generate the prime"));
      my(a=nfalgtobasis(n,subst(lift(nfbasistoalg(fb,gen)),x,image)));
      if(abs(nfeltnorm(n,a))!=p^(3*pr.f),error("Wrong embedded norm"));
      my(r=norm_unit_valuations(n,places,p,a));
      if(r[1]==3*pr.f,print("UNITROW ",[r[2],norm_unit_symbols(n,kap,primes,real_places,a),norm_unit_probe_word(n,a,pm,probes)]);count++);
    );
  );
  if(count!=113,error("Unexpected subfield relation count"));
  foreach(concat([-1],Vec(fb.fu)),gen,
    my(a=nfalgtobasis(n,subst(lift(gen),x,image)));
    if(abs(nfeltnorm(n,a))!=1 || denominator(a)!=1,error("Not an integral unit"));
    print("UNITSIGN ",[norm_unit_symbols(n,kap,primes,real_places,a),norm_unit_probe_word(n,a,pm,probes)]);
  );
  print("VERIFIED NORM UNIT ROWS");
};
iferr(norm_unit_verify(compactnf),failure,print(failure);quit(1));
