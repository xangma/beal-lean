\\ The Python driver supplies the field, reference basis and integral elements.
power_columns(m) = {
  my(n=matsize(m)[1], v=matid(n)[,1], cols=vector(n));
  for(j=1,n, cols[j]=v; v=m*v);
  Mat(cols);
};

change_of_basis(n,cols) = {
  my(d=poldegree(n.pol), id=matid(d), xi=Mod(x,n.pol));
  my(ref=Mat(vector(d,j,Col(cols[j]))));
  my(cur=Mat(vector(d,j,nfalgtobasis(n,nfeltmul(n,xi,id[,j])))));
  if(nfalgtobasis(n,1)!=id[,1] || charpoly(ref)!=n.pol, error("Invalid reference basis"));
  my(u=matsolve(power_columns(ref)~,power_columns(cur)~)~);
  if(denominator(u)!=1 || abs(matdet(u))!=1, error("Reference basis is not integral unimodular"));
  u;
};

check_span(n,bound,cols,elements,{labels=0}) = {
  my(u=change_of_basis(n,cols), places=Map(), count=0, inverted=[2,3,5,19],xi=Mod(x,n.pol));
  forprime(p=2,bound,
    if(setsearch(inverted,p), next);
    my(primes=idealprimedec(n,p,logint(bound,p)));
    if(labels, for(j=1,#primes,
      print("PLACE ",[count+j-1,p,Vecrev(liftall(minpoly(nfmodpr(n,xi,primes[j]),'t)))])));
    if(#primes, mapput(places,p,[count,primes]); count+=#primes);
  );
  print("COLUMNS ",count);
  for(i=1,#elements,
    my(a=u*Col(elements[i]), norm=abs(nfeltnorm(n,a)), word=0);
    if(!norm || denominator(a)!=1, error("Invalid integral witness ",i));
    foreach(inverted,p, norm/=p^valuation(norm,p));
    my(fac=factor(norm));
    for(k=1,matsize(fac)[1],
      my(p=fac[k,1], data, weight=0);
      if(!mapisdefined(places,p,&data), error("Witness ",i," contains a prime outside the bound"));
      for(j=1,#data[2],
        my(pr=data[2][j], v=nfeltval(n,a,pr));
        weight+=pr.f*v;
        if(v%2, word+=2^(data[1]+j-1));
      );
      if(weight!=fac[k,2], error("Incomplete factorization of witness ",i," at ",p));
    );
    print("ROW ",word);
  );
  print("ELEMENTS ",#elements);
};

iferr(check_span(compactnf,certbound,certbasis,certelements,certlabels==1),failure,print(failure);quit(1));
