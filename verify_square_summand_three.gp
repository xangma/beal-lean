\\ The marked cubic in the residue field, with the global middle sign held fixed.
curve_from_roots(a,b,c,i) = ellinit([0,-(a+b+c),0,a*b+a*c+b*c,-a*b*c],i);
{
  my(i=ffgen(Mod(1,3)*(x^2+1),'i), roots=[0*i,1+0*i,i], count=0);
  forperm(3,perm, forstep(sa=-1,1,2, forstep(sc=-1,1,2,
    my(v=[sa*roots[perm[1]],roots[perm[2]],sc*roots[perm[3]]]);
    my(E=curve_from_roots(v[1],v[2],v[3],i), units=select(z->z!=0,v));
    my(delta=units[1]+units[2]);
    if(ellcard(E)!=8 || ellap(E)!=2 || issquare(delta),error("marked trace or twist"));
    my(T=ellinit([0,2*delta,0,2*delta^2,0],i));
    if(ellcard(T)!=8 || ellap(T)!=2,error("reference trace"));
    if(v[2]==0,
      my(d=-(v[1]+v[3])/2);
      if(E.a2!=2*d || E.a4!=2*d^2 || E.a6!=0,error("reference at the middle zero")));
    count++;
  )));
  my(F=ellinit([0,2,0,2,0]), I=ellinit([0,-4,0,-4,0]));
  if([F.disc,F.j,ellap(F,3),ellglobalred(F)[1]]!=[-256,128,2,128] ||
     I.disc!=8192 || I.j!=10976,error("rational reference"));
  print(count," marked signed placements over F9: trace +2, nonsquare unit sum; rational reference conductor 128");
}
{
  \\ r is the abscissa of a nonzero 3-torsion point on the rational reference.
  my(pol=x^4+8*x^3+36*x^2-108,K=nfinit(pol),r=Mod(x,pol)/3);
  if(3*r^4+8*r^3+12*r^2-4!=0,error("flex polynomial"));
  my(vs=idealprimedec(K,2));
  for(j=1,#vs,
    my(v=vs[j],e=v.e);
    if(2*nfeltval(K,r,v)!=e || 2*nfeltval(K,2+3*r,v)!=e ||
       nfeltval(K,r^3+2*r^2+2*r,v)!=2*e,error("good model depths")));
  print("Flex at every dyadic place: v2(r)=1/2, v2(slope)=1/4, v2(ordinate)=1");
}
check_control(X,Y,prime) = {
  if(X<=Y || gcd(X,Y)!=1 || !isprime(prime) || valuation(X+Y,prime)!=1,
     error("power control or primitive height"));
  if(X%3 || valuation(X,2)<8 || core(Y)!=1 || Y%3==0,
     error("matched-reference placement"));
  my(pol=Y^2*x^4-4*X^2*x^2+4*X^2);
  if(newtonpoly(pol,2)!=vector(4,j,(valuation(X,2)+1)/2) ||
     newtonpoly(pol,3)!=vector(4,j,valuation(X,3)/2),error("parameter depths"));
  print("X=",X,", Y=",Y,", v2(X)=",valuation(X,2),", v3(X)=",valuation(X,3),
        ", v_",prime,"(H)=1");
};
check_control(18^11,5^14,193);
check_control(6^13,5^14,31);
{
  \\ Even smaller-summand control. In this biquadratic field 2 splits four ways.
  my(X=3^6,Y=2^7,H=X+Y,g=X-Y);
  if(!isprime(g) || !isprime(H) || g%8!=1 || H%8!=1,error("even control"));
  my(data=polcompositum(x^2-g,x^2-H,1)[1],K=nfinit(data[1]),vs=idealprimedec(K,2));
  if(#vs!=4,error("dyadic splitting"));
  forstep(sa=-1,1,2,forstep(sc=-1,1,2,
    my(E=curve_from_roots(sa*data[2],27,sc*data[3],K));
    if(vecsort(vector(4,j,nfeltval(K,E.j,vs[j])))!=[-4,-2,-2,6],error("sign orbit"))));
  print("729+128=857: each global sign has dyadic j-valuations -4,-2,-2,6; 857 is prime");
}

{
  my(r=13,s=17,rr=lift(Mod(r,110)^-1),ss=lift(Mod(s,110)^-1));
  my(v=lift(chinese([Mod(3,121)^ss,Mod(1,2*3*5*7*13*17),Mod(19,19^2)])));
  my(modulus=6*121*v, u=lift(chinese([Mod(2,121)^(((1-r)/2)*rr),Mod(3,6),Mod(1,v)]))+modulus*v^2);
  my(X=(2*u^2)^r,Y=v^(2*s));
  if(X<=Y || gcd(X,Y)!=1 || valuation(X,2)!=r || valuation(Y,19)!=2*s ||
     gcd(v,2*3*5*7*11*13*17)!=1 || X%3 || X%121!=2 || Y%121!=9 ||
     valuation(X+Y,11)!=1,error("CRT power control"));
  print("CRT control: least labels 13 and 17, all primes of Y above 17, v_11(H)=1");
}
