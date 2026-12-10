\\ Fixed reference for the local scalar point y=+lambda*(2*theta-1).
\\ Input: verify_scalar_transfer19.py --pari-input and verify_middle19_minus.gp helpers.
\\ reference_verify(n,C,Y) compares the compact U=C+Y*theta to the geometric squareclass.
minimal_input(n) = {
  my(terms=transfer_reference_terms(n,minus_pencil(n)),den=terms[1],a=terms[2],t=terms[3],prec=terms[4],modulus=2^prec);
  \\ den²X = 2den(a-t) + 4den*t*theta. Removing a common rational square shrinks valuations.
  my(U=minus_integral_mod(n,2*den*(a-t),modulus),V=minus_integral_mod(n,4*den*t,modulus));
  my(s=2*(min(valuation(content(U),2),valuation(content(V),2))\2));
  [U/2^s,V/2^s,prec-s];
};

minimal_error(n,pr,nu,U,V,a,b)={
  my(bb=nfeltmul(n,b,b));
  min(nfeltval(n,U-nfeltmul(n,a,a)-nfeltmul(n,nu,bb),pr),nfeltval(n,V-2*nfeltmul(n,a,b)-bb,pr));
};

minimal_power(n,base,k,modulus)={
  my(z=nfalgtobasis(n,1));
  while(k,if(k%2,z=minus_product_mod(n,z,base,modulus)); k=k\2;if(k,base=minus_product_mod(n,base,base,modulus)));
  z;
};

minimal_reference_defect(n,pr,X,phi,nu)={
  my(U=X[1],V=X[2],prec=X[3],e=pr.e,v0=min(nfeltval(n,U,pr),nfeltval(n,V,pr)));
  if(v0%2 || v0+2*e>=prec*e,error("Odd reference valuation or insufficient precision"));
  \\ 1,theta are independent modulo pr over F4, so valuations are coefficientwise minima.
  my(one=nfalgtobasis(n,1),zero=U-U,ph=nfalgtobasis(n,phi),digits=[zero,one,ph,one+ph]);
  my(a=zero,b=zero,h=v0,modulus=2^prec);
  while(h<=v0+2*e && !(h%2),
    my(step=minimal_power(n,pr[2],h/2,modulus),steps=apply(d->minus_product_mod(n,step,d,modulus),digits),found=0);
    for(i=1,4,for(j=1,4,
      my(A=a+steps[i],B=b+steps[j],new_h=minimal_error(n,pr,nu,U,V,A,B));
      if(new_h>h,a=A;b=B;h=new_h;found=1;break(2));
    ));
    if(!found,if(h!=v0+2*e,error("Even defect below the unramified threshold"));break);
  );
  h-v0;
};

\\ Return coefficients reduced in O_E/8. Each dyadic division is by a square.
reference_normalized(n)={
  my(X=minimal_input(n),dec=Vec(idealprimedec(n,2)),vals=vector(#dec));
  foreach([1..#dec],i,
    my(pr=dec[i],e=pr.e,v=min(nfeltval(n,X[1],pr),nfeltval(n,X[2],pr)));
    if(v%2 || v+3*e>X[3]*e,error("Insufficient precision to normalize the reference modulo 8 at ",i));
    vals[i]=v/2;
  );
  my(D=idealappr(n,Mat([Col(dec),Col(vals)])),d2=nfeltmul(n,D,D));
  if(vector(#dec,i,nfeltval(n,D,dec[i]))!=vals,error("Wrong dyadic square normalizer"));
  my(pair=vector(2,i,nfeltdiv(n,X[i],d2)));
  if(denominator(pair)%2==0,error("Reference has a nonintegral dyadic coefficient"));
  apply(a->lift(Mod(a,8)),pair);
};

reference_multiply(n,nu,p,q)={
  my(t=nfeltmul(n,p[2],q[2]));
  [nfeltmul(n,p[1],q[1])+nfeltmul(n,nu,t),nfeltmul(n,p[1],q[2])+nfeltmul(n,p[2],q[1])+t];
};

reference_verify(n,c,y)={
  my(dec=Vec(idealprimedec(n,2)),phi=(1+rootfive)/2,nu=nfalgtobasis(n,2-3*phi),one=nfalgtobasis(n,1));
  my(U=nfalgtobasis(n,c),V=nfalgtobasis(n,y),Q=[U,V],barQ=[U+V,-V]);
  if(denominator([U,V])!=1,error("Nonintegral compact reference"));
  \\ X * bar(Q) * N(Q) differs from X/Q by N(Q)^2.
  my(NQ=reference_multiply(n,nu,Q,barQ),X=reference_normalized(n));
  if(NQ[2]!=0*one,error("Conjugate has the wrong norm"));
  my(R=apply(a->minus_product_mod(n,a,NQ[1],8),reference_multiply(n,nu,X,barQ)));
  my(rows=vector(#dec));
  for(i=1,#dec,
    my(pr=dec[i],e=pr.e);
    if(pr.f!=2 || nfeltval(n,phi^2+phi+1,pr)<1 || nfeltval(n,nfbasistoalg(n,nu)-phi,pr)<1,error("Incorrect relative residue-field extension"));
    if(nfeltval(n,U,pr)!=0 || nfeltval(n,V,pr)!=0 || nfeltval(n,NQ[1],pr)!=0,error("Nonunit compact reference"));
    my(h=minimal_reference_defect(n,pr,[R[1],R[2],3],phi,nu));
    if(h<=2*e,error("Compact reference has the wrong local squareclass at ",i));
    rows[i]=[e,min(h,3*e)];
  );
  rows=vecsort(rows);if(#rows!=6 || apply(z->z[1],rows)!=[1,1,1,8,8,8],error("Incomplete dyadic prime list"));rows;
};

\\ Conductors of the full scalar Kummer reference and the obstruction at the marked prime.
reference_conductors(n)={
  my(phi=(1+rootfive)/2,nu=nfalgtobasis(n,2-3*phi),xi=Mod(x,n.pol),one=nfalgtobasis(n,1),ph=nfalgtobasis(n,phi));
  my(X=[nfalgtobasis(n,referencec),nfalgtobasis(n,referencey),3],c=rho_norm(markedc+8*(2*phi-1),markedy+24));
  if(abs(nfeltnorm(n,c))!=pairingprime[1],error("Wrong marked-prime generator"));
  my(linear=0,octics=List());
  foreach(idealprimedec(n,2),pr,
    my(d=minimal_reference_defect(n,pr,X,phi,nu),s=rho_symbol(n,pr,c,smallbeta));
    if(pr.e==1,if(d<2 || s!=1,error("Incorrect linear conductor or Hilbert symbol"));linear++;next);
    if(pr.e!=8 || d!=13,error("Incorrect octic conductor"));
    my(modulus=idealpow(n,pr,17),digits=[one,ph,one+ph],base=[2,-1,phi,1+4*phi,smallbeta]);
    my(defects=apply(z->quadratic_defect(n,pr,modulus,small_unit(n,pr,modulus,z),digits)[1],base));
    if(apply(h->if(h>=16,0,17-h),defects)!=[12,2,4,0,4],error("Wrong conductors of base classes"));
    my(labels=select(i->nfeltval(n,xi-[0,phi,1+phi][i],pr)>0,[1,2,3]));
    if(#labels!=1,error("Ambiguous octic residue"));
    listput(octics,[labels[1],s,rho_symbol(n,pr,2,c)]);
  );
  if(linear!=3 || vecsort(Vec(octics))!=[[1,1,1],[2,-1,-1],[3,-1,1]],error("Incorrect marked-prime obstructions"));
  print("Verified the minimal scalar conductors 0,0,0,4,4,4 and the two marked-prime norm obstructions.");
};
