\\ Read the exporter output, then verify_bitangent19_arithmetic.gp, then this file.
minus_base(pair) = pair[1] + pair[2]*rootfive;

minus_pencil(n) = {
  my(sd=denominator(nfalgtobasis(n,slope)), ss=sd*slope);
  my(d=lcm(denominator(nfalgtobasis(n,ordn)),denominator(nfalgtobasis(n,ordd))));
  my(nn=d*ordn, dd=d*ordd, q=apply(row->apply(minus_base,row),qconics));
  \\ Restrict q to (ss*u+nn*v, sd*u, dd*v). Denominators are cleared projectively.
  my(a=vector(4,i,q[i][1]*ss^2+q[i][2]*ss*sd+q[i][4]*sd^2)~);
  my(b=vector(4,i,nn*(2*q[i][1]*ss+q[i][2]*sd)+dd*(q[i][3]*ss+q[i][5]*sd))~);
  my(c=vector(4,i,q[i][1]*nn^2+q[i][3]*nn*dd+q[i][6]*dd^2)~);
  my(H=matrix(4,4,i,j,minus_base(gramraw[i][j])), R=matrix(4,4,i,j,minus_base(adjraw[i][j])));
  if(H*R!=minus_base(detraw)*matid(4),error("Incorrect quadric adjugate"));
  my(q00=a~*R*a, q01=a~*R*b, q11=b~*R*b);
  my(M=(q01^2-q00*q11)*H+minus_base(detraw)*q00*(b*b~-2*(a*c~+c*a~)));
  my(D=M[1,2]^2-M[1,1]*M[2,2], X=M[1,], U=M[1,2]*X-M[1,1]*M[2,]);
  if(!D || !M[1,1] || U~*U-D*X~*X!=-D*M[1,1]*M,error("Rank-two pencil identity failed"));
  M;
};

minus_integral_mod(n,x,modulus) = {
  my(col=nfalgtobasis(n,x));
  if(denominator(col)!=1,error("Expected an integral maximal-order representative"));
  lift(Mod(col,modulus));
};

minus_product_mod(n,x,y,modulus) = lift(Mod(nfeltmul(n,x,y),modulus));

minus_unit_root(n,pr,modpr,D,precision) = {
  my(modulus=pr.p^precision, one=nfalgtobasis(n,1), localprec=pr.e*precision);
  if(nfeltval(n,D,pr)!=0,error("The normalized pencil discriminant must be a unit"));
  my(res=nfmodpr(n,D,modpr));
  if(!issquare(res),error("The local tritangent pair failed to split"));
  my(y=nfalgtobasis(n,nfmodprlift(n,1/sqrt(res),modpr)), b=minus_integral_mod(n,D,modulus));
  \\ Newton iteration for y = 1/sqrt(D), starting from its residue.
  for(i=1,logint(localprec,2)+1,
    my(y2=minus_product_mod(n,y,y,modulus));
    my(step=minus_product_mod(n,y,3*one-minus_product_mod(n,b,y2,modulus),modulus));
    y=lift(Mod(((modulus+1)/2)*step,modulus));
  );
  my(root=nfbasistoalg(n,minus_product_mod(n,b,y,modulus)));
  if(nfeltval(n,root^2-D,pr)<localprec,error("Insufficient square-root precision"));
  root;
};

minus_evaluate(L,contacts) = matdet(sum(i=1,4,L[i]*contacts[i]))*L[4];

minus_place(n,pr,M,contacts,reference,precision) = {
  my(modpr=nfmodprinit(n,pr), xi=Mod(x,n.pol));
  my(base=if(nfeltval(n,rootfive+9,pr)>0,-9,9));
  if(nfeltval(n,rootfive-base,pr)<=0,error("Unexpected base field residue"));
  my(label=Vecrev(liftall(minpoly(nfmodpr(n,xi,modpr),'z))));
  if(#label==2,label=[lift(Mod(-label[1],19))]);
  my(code=if(base==-9 && label==[8],3,if(base==-9 && label==[6],2,1)));
  my(want=[1,-1,xi-8][code]);
  if(code==3 && (nfeltval(n,want,pr)!=1 || nfhilbert(n,want,want,pr)!=-1),error("Wrong uniformizer symbol"));

  \\ The fixed anti-uniformizer tau has valuation -1 here and is integral at every other prime.
  my(pu, v=nfeltval(n,pr[2],pr,&pu));
  if(v!=1,error("Expected a uniformizer from idealprimedec"));
  my(tau=nfbasistoalg(n,pu)/nfbasistoalg(n,pr[2]));
  my(common=vecmin(vector(16,i,nfeltval(n,M[(i-1)\4+1,(i-1)%4+1],pr))));
  my(exact=tau^common*M, modulus=19^precision);
  my(A=matrix(4,4,i,j,nfbasistoalg(n,minus_integral_mod(n,exact[i,j],modulus))));
  my(D=A[1,2]^2-A[1,1]*A[2,2], X=A[1,], U=A[1,2]*X-A[1,1]*A[2,]);
  my(root=minus_unit_root(n,pr,modpr,D,precision));
  foreach([1,-1],signum,
    my(L=apply(t->nfbasistoalg(n,minus_integral_mod(n,t,modulus)),U+signum*root*X));
    my(value=minus_evaluate(L,contacts));
    if(nfeltval(n,value,pr)>=pr.e*precision,error("Insufficient contact evaluation precision"));
    if(!nfislocalpower(n,pr,value*reference*want,2),error("Incorrect contact squareclass at ",[base,label]));
  );
  [base,label,pr.e,pr.f,code];
};

verify_middle_minus(n) = {
  my(M=minus_pencil(n), contacts=vector(4,k,matrix(3,3,i,j,minus_base(cmats[k][i][j]))));
  my(reference=minus_evaluate(apply(minus_base,lref),contacts));
  if(!reference,error("The reference plane meets a contact or the cusp"));
  my(rows=vecsort(apply(pr->minus_place(n,pr,M,contacts,reference,192),idealprimedec(n,19))));
  \\ Labels are [xi mod pr] or the ascending coefficients of its irreducible quadratic.
  my(expected=[[-9,[4],6,1,1],[-9,[6],6,1,2],[-9,[8],6,1,3],[-9,[8],6,1,3],[-9,[12],3,1,1],
               [9,[12],1,1,1],[9,[13],2,1,1],[9,[16],8,1,1],[9,[12,3,1],8,2,1]]);
  if(rows!=vecsort(expected),error("Expected the nine specified bitangent factors over 19"));
  foreach(Set(rows),row,
    my(count=sum(j=1,#rows,rows[j]==row));
    print("sqrt5=",row[1]," xi=",row[2]," e=",row[3]," f=",row[4]," places=",count," class=",["1","-1","xi-8"][row[5]]);
  );
};

\\ Set beal19_helpers_only=1 to reuse the field arithmetic in another certificate.
if(beal19_helpers_only!=1,iferr(verify_middle_minus(compactnf),failure,print(failure);quit(1)));
