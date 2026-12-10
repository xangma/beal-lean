\\ PARI uses a fixed anti-uniformizer t at P. nfeltval returns x*t^v(x).
\\ Columns are valuation parity followed by unit logarithms modulo P^(2e+1).
local_word(n,pr,bid,x) = {
  my(unit,v=nfeltval(n,x,pr,&unit));
  my(logs=ideallog(n,nfeltreduce(n,unit,bid.mod[1]),bid),word=v%2);
  for(i=1,#logs,if(logs[i]%2,word+=2^i));
  word;
};

small_unit(n,pr,modulus,x) = {
  my(z=nfalgtobasis(n,x),unit);
  z*=denominator(z)^2;
  if(nfeltval(n,z,pr,&unit)%2,error("Odd dyadic Kummer valuation"));
  nfeltreduce(n,unit,modulus);
};

\\ Find the quadratic defect of a unit, trying all nonzero residue digits.
quadratic_defect(n,pr,modulus,b,digits) = {
  my(a=nfalgtobasis(n,0),e=pr.e);
  while(1,
    my(v=nfeltval(n,b-nfeltmul(n,a,a),pr));
    if(v>2*e || v%2,return([v,a]));
    my(step=nfeltpow(n,pr[2],v/2),found=0);
    foreach(digits,h,
      my(y=nfeltreduce(n,a+nfeltmul(n,h,step),modulus));
      if(nfeltval(n,b-nfeltmul(n,y,y),pr)>v,a=y;found=1;break);
    );
    if(!found,if(v!=2*e,error("Even quadratic defect below 2e"));return([v,a]));
  );
};

\\ In the ramified case exhibit a codimension-one space of actual norms.
norm_character(n,pr,bid,b,t,one,phi) = {
  my(e=pr.e,modulus=bid.mod[1],d=2+e*pr.f);
  my(defect=quadratic_defect(n,pr,modulus,b,[one,phi,one+phi]),m=defect[1],a=defect[2]);
  if(m>2*e,return(0));
  if(m==2*e,return(1));
  my(h=nfeltpow(n,t,(m-1)/2),tr=nfeltmul(n,2*a,h));
  my(nz=nfeltmul(n,nfeltmul(n,a,a)-b,nfeltmul(n,h,h)));
  if(denominator(tr)!=1 || denominator(nz)!=1 || nfeltval(n,nz,pr)!=1,error("Bad quadratic uniformizer"));
  my(words=List([local_word(n,pr,bid,nz)]));
  tr=nfeltreduce(n,tr,modulus); nz=nfeltreduce(n,nz,modulus);
  my(previous=2*one,current=tr,power=nz);
  for(k=1,4*e,
    foreach([one,phi],c,
      my(value=one+nfeltmul(n,c,current)+nfeltmul(n,nfeltmul(n,c,c),power));
      listput(words,local_word(n,pr,bid,value));
    );
    my(following=nfeltreduce(n,nfeltmul(n,tr,current)-nfeltmul(n,nz,previous),modulus));
    previous=current; current=following; power=nfeltreduce(n,nfeltmul(n,nz,power),modulus);
  );
  my(ker=lift(matker(Mod(matrix(#words,d,i,j,bittest(words[i],j-1)),2))));
  if(matsize(ker)!=[d,1],error("Norm samples did not span a hyperplane"));
  sum(j=1,d,ker[j,1]*2^(j-1));
};

dyadic_coordinates(n) = {
  my(one=nfalgtobasis(n,1),phi=nfalgtobasis(n,(1+rootfive)/2));
  my(c=lift(sqrt(-19/5+O(2^128))),precision=valuation(5*c^2+19,2)-1);
  my(b=nfalgtobasis(n,rootfive*gamma1),g=nfalgtobasis(n,gamma0)+c*b);
  my(reps=[-1,phi,3+2*rootfive,beta,g],gens=vector(8),off=0,oct=0,rat=0,ctx=List(),labels=List());
  foreach(idealprimedec(n,2),pr,
    my(e=pr.e,d=2+e*pr.f,modulus=idealpow(n,pr,2*e+1),bid=idealstar(n,modulus,2));
    if(pr.f!=2 || (e!=1 && e!=8) || #bid.cyc!=d-1 || sum(j=1,d-1,bid.cyc[j]%2),
      error("Unexpected dyadic unit group"));
    if(nfeltval(n,b,pr)+e*precision<=nfeltval(n,g,pr)+2*e,error("Insufficient rotation precision"));
    my(unit,v=nfeltval(n,pr[2],pr,&unit));
    if(v!=1,error("Expected a uniformizer"));
    my(t=nfeltdiv(n,unit,pr[2]),masks);
    if(e==8,
      my(label=select(j->nfeltval(n,Mod(x,n.pol)-[0,1,(1+rootfive)/2,(3+rootfive)/2][j+1],pr)>0,[0..3]));
      if(#label!=1,error("Ambiguous octic residue"));listput(labels,label[1]);
    );
    if(e==1,rat++;masks=[0,0,0,64,128],oct++;masks=[oct,4*oct,16*oct,64,128]);
    for(j=1,5,if(masks[j],
      my(s=small_unit(n,pr,modulus,reps[j]),ch=norm_character(n,pr,bid,s,t,one,phi));
      for(k=1,8,if(bittest(masks[j],k-1),gens[k]+=ch*2^off));
    ));
    listput(ctx,[pr,bid,off]); off+=d;
  );
  if([rat,oct,off]!=[3,3,66],error("Unexpected dyadic decomposition"));
  print("GENERATORS ",gens);
  print("DYADIC LABELS ",[Vec(labels),c%4]);
  Vec(ctx);
};

local_rows(n) = {
  my(dyad=dyadic_coordinates(n),threes=idealprimedec(n,3),nineteens=idealprimedec(n,19));
  my(maps=vector(#nineteens,j,nfmodprinit(n,nineteens[j])),xi=Mod(x,n.pol));
  if(#threes!=9 || #nineteens!=9,error("Wrong odd decompositions"));
  print("THREES ",vector(9,j,[threes[j].e,threes[j].f]));
  for(j=1,9,
    my(pr=nineteens[j],mp=maps[j],base=if(nfeltval(n,rootfive-9,pr)>0,9,-9));
    if(nfeltval(n,rootfive-base,pr)<=0,error("Unidentified base prime"));
    my(label=Vecrev(liftall(minpoly(nfmodpr(n,xi,mp),'t))),res=if(#label==2,(-label[1])%19,-1));
    my(unit,v=nfeltval(n,xi-8,pr,&unit));
    print("NINETEEN ",[base,pr.e,pr.f,res,v,!issquare(nfmodpr(n,unit,mp))]);
  );
  my(u=change_of_basis(n,certbasis));
  foreach(certelements,element,
    my(a=u*Col(element),two=0,three=0,v19=0,u19=0);
    foreach(dyad,t,two+=local_word(n,t[1],t[2],a)*2^t[3]);
    for(j=1,9,
      my(unit,v=nfeltval(n,a,nineteens[j],&unit));
      if(nfeltval(n,a,threes[j])%2,three+=2^(j-1));
      if(v%2,v19+=2^(j-1));
      if(!issquare(nfmodpr(n,unit,maps[j])),u19+=2^(j-1));
    );
    print("LOCAL ",two+2^66*(three+2^9*(v19+2^9*u19)));
  );
  print("LOCAL ELEMENTS ",#certelements);
};

\\ Set beal19_helpers_only=1 to reuse the field arithmetic in another certificate.
if(beal19_helpers_only!=1,iferr(local_rows(compactnf),failure,print(failure);quit(1)));
