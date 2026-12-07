\\ Exact finite controls for the signed quotient; the proof covers arbitrary p.
gap_charts(a,b) = {
  my(n=core(a*b*(a+b)*(a-b)),t=a/b);
  my(xs=[n*t,-n/t,n*(a+b)/(a-b),-n*(a-b)/(a+b)]);
  my(ds=[b,a,a-b,a+b]);
  for(i=1,4,
    my(r=xs[i]/n);
    my(inv=if(i==1,r,if(i==2,-1/r,if(i==3,(r+1)/(r-1),(1-r)/(1+r)))));
    if(inv!=t || ds[i]%denominator(xs[i]) || !issquare(xs[i]*(xs[i]^2-n^2)),
       error("gap chart, denominator or primitive reconstruction"));
  );
};

norm_gap(p,L,M) = {
  my(k=(p-1)/2,h=L-M,C=L+M, V=1,U=1);
  if(C%2!=1 || gcd(L,M)!=1 || h==0,error("invalid test parameters"));
  for(i=1,k, my(oldV=V); V=h*oldV-2*M*U; U=2*L*oldV+h*U);
  my(X=L*V^2,Y=M*U^2,g=X-Y);
  my(W=sum(i=0,k,binomial(p,2*i)*h^(p-1-2*i)*(-4*L*M)^i));
  if(X+Y!=C^p || gcd(X,Y)!=1 || h*W!=g || W%8!=1,error("norm or signed gap"));
  if(valuation(V,p)!=(L%p==0) || valuation(U,p)!=(M%p==0),error("prefactor correction"));
  return([X,Y,g,W]);
};

check_cofactor(p,L,M) = {
  my(h=L-M,C=L+M,r=norm_gap(p,L,M),X=r[1],Y=r[2],g=r[3],W=r[4]);
  my(d=(h%p==0),N=core(abs(X*Y*C^p*g)),NN=core(abs(L*M*C*h)));
  if(gcd(W,h)!=p^d || valuation(W,p)!=d || gcd(W,2*X*Y*C)!=1,error("common support"));
  my(J=1);
  foreach(factor(core(abs(g)))[,1],ell,if((p*h)%ell, J*=ell));
  if(core(abs(W))!=p^d*J || NN!=core(N*p^d*J),error("square classes"));
  my(T=[h,-2*L*M;2,h]); \\ multiplication by h+2 sqrt(-LM)
  foreach(factor(abs(W))[,1],ell,
    if(ell==p,next);
    my(dep=valuation(W,ell),nn=ell-kronecker(-L*M,ell),Id=matid(2));
    my(t=Mod(1,ell)*T/C);
    if(nn%(4*p) || t^(2*p)!=-Id || t^4==Id,error("ordinary order"));
    if(valuation(g,ell)!=dep || (Mod(1,ell^dep)*T/C)^nn!=Id ||
       (Mod(1,ell^(dep+1))*T/C)^nn==Id,error("lifted depth"));
  );
  gap_charts(max(L,M),min(L,M));
  gap_charts(max(X,Y),min(X,Y));
};

rows=[[11,1,2],[11,1,12],[11,11,2],[11,2,11],[11,3,8],[7,8,1],[17,18,1]];
foreach(rows,row,check_cofactor(row[1],row[2],row[3]));
print("Seven exact norms: both prefactors, height and gap at the index; ordinary orders, signed square classes and all four inverse charts.");

\\ Order 28 at 29, with a prescribed second digit in a genuine Gaussian norm.
{
  my(ell=29,p=7,xi=Mod(2,ell^3)^(ell^2),ii=xi^p,t=xi*(1+ell^2));
  my(f=lift(chinese(Mod(0,2),ii*(t+1)/(t-1))),r=norm_gap(p,f^2,1));
  if(ii^2!=-1 || f!=4618 || Mod(lift(t),ell)^(2*p)!=-1 || Mod(lift(t),ell)^4==1 ||
     valuation(r[4],ell)!=2 || valuation(r[3],ell)!=2 || r[3]<=0 ||
     ispower(r[1])!=2 || ispower(r[2])!=2,error("order-28 control or whole powers"));
  print("At (4618+i)^7 the first order is 28 and v_29(W)=v_29(g)=2; both original summands have maximal exponent two.");
}

\\ At even height the conjugate ratio retains the correction at both primes over 2.
{
  my(K=nfinit(x^2+15), a=Mod(x,K.pol), t=(25+a)/(25-a), places=idealprimedec(K,2));
  if(5^3+3!=2^7 || #places!=2 || vecsort(vector(2,i,nfeltval(K,t,places[i])))!=[-5,5],
     error("split dyadic correction"));
  print("For 125+3=2^7 the two valuations of the oriented ratio are -5 and 5; the summand 3 has no higher power.");
}
