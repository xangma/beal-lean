\\ gp -fq -s 128M scripts/verify_ramified_classes.gp
\\ Verify the ideal support before relying on subgroup ranks.
support(B,u,p)={
  my(M=Map());
  for(j=1,matsize(u)[1],
    my(H=idealfactor(B,u[j,1]));
    for(i=1,matsize(H)[1],
      if(H[i,1].p!=p,
        my(key=idealhnf(B,H[i,1]),a=0);
        mapisdefined(M,key,&a);
        mapput(M,key,a+H[i,2]*u[j,2])
      )
    )
  );
  if(#M && Mat(M)[,2]!=vectorv(#M),error("unexpected support"))
};

\\ Logarithmic derivative X*u'/u in F_m[X]/X^k, using factored S-units.
unitlog(B,u,m,k,s,p)={
 support(B,u,p);
 my(t=Mod(1,m),l=0,depth=0);
 for(j=1,matsize(u)[1],
   my(a=lift(nfbasistoalg(B,u[j,1])),
      v=vecmin(vector(k,i,if(polcoef(a,i-1),k*valuation(polcoef(a,i-1),m)+i-1,oo))),
      h=v%k,n=(v-h)/k,
      w=sum(i=0,k-1,polcoef(a,i)*x^((i-h)%k)/(m^n*if(i<h,s*m,1))));
   depth+=u[j,2]*v;
   l+=u[j,2]*Mod(t*x*deriv(w),t*x^k)/Mod(t*w,t*x^k));
 if(depth,error("nonunit at m"));
 return(liftall(l))
};

\\ Quartic, even Z, projected rows 1 and 2. A solution can only
\\ come from a=3 if its third row is nonzero.
splitcheck(B,T,v)={
  my(q=389,R=polrootsmod(x^4-97,q),n=#v,
     U=vector(n,j,lift(nfbasistoalg(B,nffactorback(B,T[j])))),
     G=vector(4,i,prod(l=1,n,subst(U[l],x,R[i])^lift(v[l]))^4));
  if(!isprime(q) || q-1!=4*97 || lift(R)!=[57,58,331,332]~,error("split prime"));
  if(lift(G)!=[159,221,252,345] && lift(G)!=[345,252,221,159],error("characters"));
  for(z=0,q,
    my(h=0,good=1);
    for(i=1,4,
      my(w=if(z==q,Mod(1,q),z-R[i]^3));
      if(w,
        my(t=w^4/G[i]);
        if(!h,h=t,if(h!=t,good=0;break))
      )
    );
    if(good,error("survivor at 389",z))
  );
  print("m=97: roots ",lift(R),", characters ",lift(G),", 0/390 survivors")
};

evencheck(B,m,s)={
  my(S=idealprimedec(B,2),T=bnfunits(B,S)[1],n=#T-1,
     w=vector(n,j,unitlog(B,T[j],m,4,s,2)),
     A=matrix(3,n,i,j,Mod(polcoef(w[j],i),m)),
     U=vector(n,j,nffactorback(B,T[j])),
     D=matrix(3,n,i,j,Mod(idealval(B,U[j],S[i]),m)),
     C=matconcat([D;vecextract(A,[1,2],[1..n])]),tested=0);
  if(#S!=3 || n!=B.sign[1]+B.sign[2]+2 || matrank(C)!=n,error("dyadic rank"));
  for(j=1,3,if(S[j].e==1,
    my(y=Mod([1-3*(j==1),1-3*(j==2),1-3*(j==3),0,0]~,m),
       v=matinverseimage(C,y));
    tested++;
    if(#v,
      if(m!=97 || s!=1 || C*v!=y || (A*v)[3]==0,error("unresolved twist"));
      splitcheck(B,T,v),
      if(m==97 || matrank(matconcat([C,y]))<=n,error("inconsistency"))
    )
  ));
  if(tested!=2,error("dyadic splitting"))
};

checkfield(k,m,s)={
  my(B=bnfinit(x^k-s*m,1),S=if(k==4,[],idealprimedec(B,k)),
     T=bnfunits(B,S)[1],n=#T-1,w=vector(n,j,unitlog(B,T[j],m,k,s,if(k==4,0,k))),
     A=matrix(k-1,n,i,j,Mod(polcoef(w[j],i),m)),rank=n-(k!=4));
  if(!isprime(m) || m<=2*k+binomial(k,2) || B.no%m==0 || bnfcertify(B,1)!=1,error("class test",k,m,s));
  if(n!=B.sign[1]+B.sign[2]+#S-1 || matrank(A)!=rank,error("full rank",k,m,s));
  for(e=3,k-1,if(gcd(e,k)==1,
    my(rows=select(j->j%e!=0,[1..k-1]));
    if(matrank(vecextract(A,rows,[1..n]))!=rank,error("projection",k,m,s,e))
  ));
  if(k==4 && (s*m)%16==1,evencheck(B,m,s));
  \\ At e=k+1 the lower bound on d_0 exceeds m^(1/7).
  if(m^((7*(m-k-1)-8*k)*(k-1))<=k^(7*k*(m-2*k))*2^(7*k*(k-1)*(k+3)),error("height"));
  print([k,m,s]," class multiple ",B.no,", required ranks ",rank," passed")
};

{
  my(rows=[[3,19,101],[4,29,101],[5,37,101],[7,53,73]],pairs=0);
  for(i=1,#rows,
    my(k=rows[i][1]);
    forprime(m=rows[i][2],rows[i][3],
      checkfield(k,m,1);
      if(k==4,checkfield(k,m,-1));
      pairs++
    )
  );
  if(pairs!=57,error("pair count"));
  print(pairs," pairs certified including both quartic signs")
}
quit;
