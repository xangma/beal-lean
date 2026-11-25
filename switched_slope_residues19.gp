switched_slope_residues(n) = {
  my(basis=Mat(apply(z->nfalgtobasis(n,z),slopebasis)),xi=Mod(x,n.pol));
  if(denominator(basis)!=1 || abs(matdet(basis))!=1,error("Expected an ordered integral basis"));
  foreach([3,19],p,foreach(idealprimedec(n,p),pr,if(nfeltval(n,slopealpha,pr)%2,
    my(mp=nfmodprinit(n,pr),red=z->nfmodpr(n,z,mp),ep=red(slopeepsilon));
    if(p==3,
      if(pr.e!=1 || pr.f!=2 || ep!=2,error("Unexpected residue at 3"));
      my(w=sqrt(ep),digits=vector(9,j,(j-1)%3+w*((j-1)\3)));
      my(a=vector(54),b=vector(54));
      for(i=1,54,
        my(z=red(basis[,i]),pos=select(j->digits[j]==z,[1..9]));
        if(#pos!=1,error("Incorrect quadratic residue basis"));
        a[i]=(pos[1]-1)%3;b[i]=(pos[1]-1)\3;
      );
      print("ODD ",[3,2,a,b]),
      if(pr.f!=1,error("Unexpected residue degree at 19"));
      my(digit=z->lift(-polcoeff(minpoly(z,'v),0)));
      print("ODD ",[19,digit(ep),vector(54,i,digit(red(basis[,i])))]);
    );
  )));
  foreach(slopeprobes,rec,
    my(p=rec[1],r=rec[2]);
    if(p<=4314 || !isprime(p) || subst(n.pol,x,Mod(r,p)) || !subst(deriv(n.pol),x,Mod(r,p)),
       error("Expected a simple degree-one probe"));
    my(P=select(pr->nfeltval(n,xi-r,pr)>0,idealprimedec(n,p,1)));
    if(#P!=1,error("Ambiguous good prime"));
    my(mp=nfmodprinit(n,P[1]),digit=z->lift(-polcoeff(minpoly(nfmodpr(n,z,mp),'v),0)));
    print("GOOD ",[p,digit(slopeepsilon),digit(slopealpha),vector(54,i,digit(basis[,i]))]);
  );
  print("VERIFIED SLOPE RESIDUES");
};
iferr(switched_slope_residues(compactnf),err,print(err);quit(1));
