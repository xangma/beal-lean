\\ One previously published two-power sum. Its own squarefree support supplies the domain.
root_curve(a,b,c,K) = ellinit([0,-(a+b+c),0,a*b+b*c+c*a,-a*b*c],K);
endpoint_curve(t,K) = ellinit([0,2-t,0,-2*t,0],K);
{
  my(X=6^13,Y=5^14,H=X+Y,g=X-Y,N=core(X*Y*H*g),D=core(Y));
  if(gcd(X,Y)!=1 || valuation(H,31)!=1 || valuation(g,23)!=1 ||
     D!=1 || X%6 || valuation(X,2)!=13 || g%24!=23,error("primitive input"));
  my(primes=select(l->l>=5,Vec(factor(N)[,1])),signed=0,allpass=0);
  for(i=1,#primes,
    my(l=primes[i],atX=X%l==0,atH=H%l==0);
    my(f=if(atX,if(kronecker(-1,l)==1 && kronecker(D,l)==1,1,2),
          if(kronecker(2,l)==1 && (!atH || kronecker(-1,l)==1),1,2)));
    my(K=ffgen(l^f),one=K^0,A=sqrt(g*one),B=sqrt(X*one),C=sqrt(H*one));
    my(E0=ellinit([0,2,0,2,0],K),base=ellap(E0),passed=1,mags=Set([]));
    forstep(iA=-1,1,2,forstep(iB=-1,1,2,forstep(iC=-1,1,2,
      my(a=iA*A,b=iB*B,c=iC*C,d=-(a+c)/2,t=b/d);
      my(F=root_curve(a,b,c,K),chi=if(issquare(d),1,-1));
      my(expected=if(atX,base,ellap(endpoint_curve(t,K))));
      if(if(atX,t!=0,t^2!=2) || ellap(F)!=chi*expected,error("signed specialization"));
      if(expected!=base,passed=0);
      mags=setunion(mags,[abs(expected)]);
      signed++;
    )));
    if(l%16==7 && !atX && #mags!=2,error("two Frobenius magnitudes"));
    if(passed && !atX && (min(l%16,16-l%16)!=1 || !ispower(Mod(2,l),4)),error("necessary filter"));
    allpass+=passed;
  );
  my(l=23,t=Mod(5,23));
  if([ellap(ellinit([0,2,0,2,0],l)),ellap(endpoint_curve(t,l)),ellap(endpoint_curve(-t,l))]!=[-4,8,4],
     error("gap traces at 23"));
  print(#primes," eligible primes of the same N; ",signed," signed reductions; ",allpass,
        " primes match the specified twists for all signs. At 23 the traces are -4,8,4.");
}
{
  \\ The arbitrary-label CRT construction of the purely dyadic control, in one instance.
  my(r=13,s=17,q=19,Y=2^s,M=11^3);
  my(modulus=2*9*q^2*M, root=Mod(11^2-Y,M)^lift(Mod(r,eulerphi(M))^-1));
  my(x=lift(chinese([Mod(1,2), Mod(3,9), Mod(q,q^2),root]))+modulus);
  my(X=x^r,H=X+Y);
  if(X<=Y || gcd(X,Y)!=1 || valuation(X,3)!=r || valuation(X,q)!=r ||
     valuation(H,11)!=2 || valuation(Y,2)!=s,error("two global powers"));
  print("Dyadic control: least summand labels 13,17; 19 divides N; v_11(H)=2 so 11 is outside N.");
}
