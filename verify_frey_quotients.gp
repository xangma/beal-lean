\\ PARI/GP 2.15.4. No database or external inputs.
ck(x,y) = if(x!=y,error([x,y]));
test(X,Y) = {
  my(H=X+Y,T=X*Y*H,n=valuation(T,2),R=factorback(factor(T)[,1]));
  my(a,b,N=R*if(n==3,4,if(n==4,1/2,1)),D=T^2*if(n==3,16,1/256));
  foreach([X,Y,-H],v,if(v%2==0,b=v,if(v%4==3,a=v)));
  my(E=ellinit([0,b-a,0,-a*b,0]),roots=[0,a,-b]);
  my(sig=if(vecsort(roots)-vector(3,i,vecmin(roots))==[0,X,H],1,-1));
  ck(vecsort(sig*roots)-vector(3,i,vecmin(sig*roots)),[0,X,H]);
  ck(ellglobalred(E)[1],N); ck(ellminimalmodel(E).disc,D);
  my(out=vector(3));
  for(i=1,3,
    my(v=roots[i],j=i%3+1,k=j%3+1,m=v-roots[j],l=v-roots[k]);
    my(w=abs(m-l),B=m*l,A=m+l,Q=ellinit([0,-2*A,0,w^2,0]));
    my(actual=ellinit(ellisogeny(E,[v,0],1)));
    ck(Q.disc,256*B*w^4); ck(Q.c4,16*(A^2+12*B));
    ck([actual.c4,actual.c6],[Q.c4,Q.c6]);
    my(md=sign(B)*if(n==3,256,1/16)*T*if(w%2,w,w/16)^3);
    ck(ellminimalmodel(actual).disc,md); ck(ellglobalred(actual)[1],N);
    if(w%2==0,
      my(F=ellchangecurve(Q,if(n==3,[2,0,0,0],[4,0,2,0])));
      ck(denominator(F[1..5]),1); ck(F.disc,md));
    out[i]=abs(md)
  );
  ck(prod(i=1,3,out[i]),D^3);
  ck(vecmax(out),if(n==3,256,1/16)*T*vecmax(select(z->z%2,[X,Y,H]))^3);
  [min(n,5)-2,if(X%2==0,1,if(Y%2==0,2,3)),if(sig==1,1,2)]
}
run() = {
  my(counts=vector(3,i,matrix(3,2)),total=0);
  for(H=3,256,for(X=1,H-1,if(gcd(X,H)==1 && X*(H-X)*H%8==0,
    my(p=test(X,H-X));
    counts[p[1]][p[2],p[3]]++; total++)));
  print(total," seeds, ",3*total," quotients; rows X,Y,H even, columns +,-");
  print(counts);
}
run()
