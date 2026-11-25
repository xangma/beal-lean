\\ The driver supplies the integral points, the marked bitangent pencil and the dyadic adjoint.
transfer_phi(z) = z[1]+z[2]*(1+rootfive)/2;

transfer_field(n) = {
  my(phi=(1+rootfive)/2,d=9-12*phi,quartic=y^4-2*y^3+y-11);
  if(phi^2*d!=-3*(1+5*phi) || nfdisc(quartic)!=-4275,error("Wrong scalar field"));
  my(kap=-3*(1+5*phi));
  foreach([[smallbeta,beta,smallbetapoly,143],[smallkappa,kap,smallkappapoly,156]],data,
    my(a=nfalgtobasis(n,data[1]),ratio=nfeltdiv(n,a,data[2]),r,p=Polrev(data[3],'z));
    if(denominator(a)!=1 || !nfeltispower(n,ratio,2,&r) || nfeltpow(n,r,2)!=ratio,
       error("Incorrect integral squareclass representative"));
    if(poldegree(p)!=54 || minpoly(data[1],'z)!=p || !polisirreducible(subst(p,'z,'z^2)) ||
       logint(vecmax(apply(abs,Vec(p))),2)+1!=data[4],error("Invalid quadratic field model"));
  );
  if(polsturm(subst(Polrev(smallkappapoly,'z),'z,'z^2))!=6,error("Wrong scalar field signature"));
  if(nfeltnorm(n,smallbeta)!=2^28*15114461^2*102535261^2 || nfhilbert(n,kap,smallbeta)!=1,
     error("Wrong norm or Hilbert obstruction"));
  my(expected=[[[1,2,1],[8,2,1]],[[1,2,2],[2,4,1]],[[2,9,1]],[[1,1,0],[2,1,0],[3,1,2],[6,1,0],[8,1,0],[8,2,0]]]);
  my(sizes=[6,9,3,9],disc=1);
  for(j=1,4,
    my(prime=[2,3,5,19][j],dec=idealprimedec(n,prime),rows=List());
    foreach(dec,pr,
      my(v=nfeltval(n,d,pr),kind=if(v%2,2,!nfislocalpower(n,pr,d,2)));
      if(kind==2,disc*=prime^pr.f);
      listput(rows,[pr.e,pr.f,kind]);
    );
    if(#dec!=sizes[j] || Set(Vec(rows))!=expected[j],error("Wrong scalar base change at ",prime));
  );
  my(fac=idealfactor(n,d),J=idealfactorback(n,fac[,1],apply(v->v\2,fac[,2])),J2=idealpow(n,J,2));
  if(disc!=3^6*19 || idealnorm(n,idealdiv(n,d,J2))!=disc ||
     denominator(idealdiv(n,57,J))!=1 || denominator(idealdiv(n,810+3*phi,J2))!=1,
     error("Incorrect relative maximal order"));
  print("Verified the degree-108 scalar field, its 156-bit equation and relative discriminant norm ",disc,".");
};

transfer_reduce(n,x,modulus) = nfbasistoalg(n,minus_integral_mod(n,x,modulus));

transfer_odd_place(n,pr,M,P,precision) = {
  my(p=pr.p,modpr=nfmodprinit(n,pr),kap=(-21-15*rootfive)/2,pu);
  if(nfeltval(n,pr[2],pr,&pu)!=1,error("Invalid uniformizer"));
  my(tau=nfbasistoalg(n,pu)/nfbasistoalg(n,pr[2]));
  my(v=vecmin(vector(16,i,nfeltval(n,M[(i-1)\4+1,(i-1)%4+1],pr))),scale=tau^v,modulus=p^precision);
  my(A=matrix(4,4,i,j,transfer_reduce(n,scale*M[i,j],modulus)));
  my(D=A[1,2]^2-A[1,1]*A[2,2],h=nfeltval(n,D,pr),X=A[1,],U=A[1,2]*X-A[1,1]*A[2,]);
  if(h%2 || h>=pr.e*precision,error("Undetermined splitting discriminant"));
  my(b=h/2,root=minus_unit_root(n,pr,modpr,tau^h*D,precision),ref=apply(minus_base,lref));
  my(line=(p*tau)^b*U,conjugate=p^b*root*X,atP=ref*P~);
  foreach([1,-1],signum,
    my(L=apply(z->transfer_reduce(n,z,modulus),line+signum*conjugate));
    my(values=[atP,ref[4],L*P~,L[4]]);
    if(vecmax(apply(z->nfeltval(n,z,pr),values))>=pr.e*precision-h,error("Insufficient point or plane precision"));
    my(a=vecprod(values));
    if(!nfislocalpower(n,pr,a,2) && !nfislocalpower(n,pr,a*kap,2),error("Nonsquare reference after base change"));
  );
};

transfer_reference_odd(n,M) = {
  my(count=0,phi=(1+rootfive)/2,kap=-3*(1+5*phi));
  foreach([3,19],p,
    my(P=if(p==3,apply(transfer_phi,point3),apply(minus_base,cuspR)));
    foreach(idealprimedec(n,p),pr,
      if(if(p==3,pr.e==1,nfeltval(n,rootfive+9,pr)>0),
        if(!nfislocalpower(n,pr,kap*if(p==3,6*phi,-19),2),error("Reference scalar mismatch"));
        if(p==3 && digits3<48,error("Insufficient Hensel precision"));
        transfer_odd_place(n,pr,M,P,48);count++;
      );
    );
  );
  if(count!=8,error("Incomplete odd reference check"));
  print("Verified both tritangents at three primes above 3 and all five primes above 19 minus.");
};

transfer_section(raw,P) = {
  my(i=0);
  sum(a=1,4,sum(b=a,4,i++;minus_base(raw[i])*P[a]*P[b]));
};

transfer_reference_terms(n,M) = {
  my(P=apply(transfer_phi,point2),O=[0,0,0,1],ref=apply(minus_base,lref));
  if(vecmin(vector(16,i,denominator(nfalgtobasis(n,M[(i-1)\4+1,(i-1)%4+1]))==1))!=1,error("Nonintegral pencil"));
  my(an=P*M*O~*ref[4],ad=M[4,4]*(ref*P~));
  my(line=[1,-slope,-ordn/ordd]);line*=lcm(vector(3,i,denominator(nfalgtobasis(n,line[i]))));
  my(sp=apply(row->transfer_section(row,P),sectionsraw),so=apply(row->transfer_section(row,O),sectionsraw));
  my(bn=(line*sp~)*so[1],bd=(line*so~)*sp[1],lambda=transfer_phi(lambdaphi));
  my(precision=min(digits2,lambdadigits),modulus=2^precision);
  my(red=z->transfer_reduce(n,z,modulus),den=red(ad*bd),an0=red(an*bd),tn0=red(bn*ad*lambda));
  [den,an0,tn0,precision];
};

transfer_reference_two(n,M) = {
  my(terms=transfer_reference_terms(n,M),den=terms[1],an0=terms[2],tn0=terms[3],precision=terms[4]);
  my(u=3+2*rootfive,disc=9-12*transfer_phi([0,1]),nr=rho_norm(adjointc,adjointy));
  my(lambda=transfer_phi(lambdaphi),modulus=2^precision,red=z->transfer_reduce(n,z,modulus));
  my(total=1,conjtotal=1,negative=0);
  foreach(idealprimedec(n,2),pr,
    my(e=pr.e,bid=idealstar(n,idealpow(n,pr,2*e+1),2));
    if(nfeltval(n,disc*lambda^2-u,pr)<e*(lambdadigits+1),error("Wrong scalar root"));
    foreach([1,-1],sg,
      my(tn=sg*tn0,h=red(an0^2-disc*tn^2),v=red((2*adjointc+adjointy)*tn-adjointy*an0));
      \\ For rho=aX+b, the integral words below represent b and -a/b modulo squares.
      my(left=red(2*tn*v),right=red(-2*adjointy*den*v));
      if(vecmax(apply(z->nfeltval(n,z,pr),[h,left,right]))+2*e>=precision*e,
         error("Insufficient dyadic reference precision"));
      if(local_word(n,pr,bid,h)!=local_word(n,pr,bid,smallbeta),error("Wrong reference norm"));
      my(s=rho_symbol(n,pr,left,smallbeta)*rho_symbol(n,pr,right,nr));
      if(sg==1,total*=s;if(s==-1,negative++),conjtotal*=s);
    );
  );
  if(total!=-1 || conjtotal!=-1 || negative!=1,error("Wrong dyadic reference product"));
  print("Both choices of the dyadic scalar root give reference Hilbert product -1.");
};

transfer_pairing_prime(n) = {
  my(phi=(1+rootfive)/2,a=adjointc+8*(2*phi-1),b=adjointy+24);
  if(denominator(nfalgtobasis(n,a))!=1 || denominator(nfalgtobasis(n,b))!=1,
     error("Nonintegral prime generator"));
  my(nr=rho_norm(a,b),p=abs(nfeltnorm(n,nr)));
  if(p!=pairingprime[1] || logint(p,2)+1!=735 || !isprime(p),error("Wrong prime norm"));
  my(ff=Mod(1,p),root=gcd(ff*n.pol,ff*lift(nr)));
  if(poldegree(root)!=1,error("Ambiguous bitangent residue"));
  my(xi=-polcoeff(root,0)/polcoeff(root,1),atprime=z->subst(lift(z),x,xi));
  if(!atprime(b),error("Vanishing theta coefficient"));
  my(h=atprime(phi),t=-atprime(a)/atprime(b));
  if([lift(xi),lift(t)]!=pairingprime[2..3] || t^2-t!=2-3*h || h^2-h!=1,
     error("Wrong prime residues"));
  if(kronecker(lift(atprime(smallbeta)),p)!=1,error("Wrong connecting character at the prime"));
  print("Verified the degree-one pairing prime of 735-bit norm and its two generator residues.");
};

verify_scalar_transfer(n) = {
  transfer_field(n);
  transfer_pairing_prime(n);
  my(M=minus_pencil(n));
  transfer_reference_odd(n,M);
  transfer_reference_two(n,M);
  print("VERIFIED SCALAR TRANSFER");
};
if(beal19_conic_helpers!=1,iferr(verify_scalar_transfer(compactnf),failure,print(failure);quit(1)));
