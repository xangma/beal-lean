\\ Exact valuations in both quadratic ratios' compositum, for each sign and place.
check_roots(X, w, simple_prime) = {
  my(Y=w^7, H=X+Y, g=X-Y, N=core(X*Y*H*g));
  if(g<=0 || gcd(X,Y)!=1 || !isprime(simple_prime) || valuation(H,simple_prime)!=1,
     error("primitive placement or failed third power"));
  if(N%3 || valuation(Y,3)!=7, error("odd divisor of the fixed square class"));
  my(d=core(g*X), f=core(H*X), fields=polcompositum(x^2-d,x^2-f,1));
  if(#fields!=1, error("expected independent quadratic generators in this control"));
  my(data=fields[1], K=nfinit(data[1]));
  my(a=sqrtint(g*X/d)*data[2]/X, c=sqrtint(H*X/f)*data[3]/X);
  if(a^2!=g/X || c^2!=H/X, error("incorrect ratio field generators"));
  my(above2=idealprimedec(K,2), above3=idealprimedec(K,3), k=valuation(Y,2));
  if(#above3!=4, error("3 does not split completely"));
  forprime(prime=2,3,
    my(places=if(prime==2,above2,above3));
    for(i=1,#places,
      my(place=places[i], e=place.e, depths=List(), mixed=0);
      forstep(sa=-1,1,2, forstep(sc=-1,1,2,
        my(u=sa*a-1, v=1-sc*c, t=sc*c-sa*a);
        my(F=ellinit([0,v-u,0,-u*v,0],K));
        if(F.disc!=16*(u*v*t)^2 || F.c4!=16*(u^2-v*t), error("Frey invariants"));
        my(depth=nfeltval(K,F.j,place));
        if(prime==2,
          listput(depths,depth/e),
          my(vs=vecsort(apply(z->nfeltval(K,z,place),[u,v,t])));
          if(vs==[0,0,7],
             if(depth!=-14 || nfeltval(K,F.c4,place)!=0 || nfeltval(K,F.disc,place)!=14, error("mixed signs at 3"));
             mixed++,
             if(vs!=[7,7,7], error("unmatched sign at 3"))));
      ));
      if(prime==2,
         my(expected=if(k,[6,12-2*k,12-2*k,10-2*k],[7,7,7,7]));
         if(vecsort(Vec(depths))!=vecsort(expected), error("dyadic valuation")),
         if(mixed!=3, error("expected three multiplicative choices at 3")));
    );
  );
  print("X=",X,", Y=",Y,", N=",N,": checked four signs at ",#above2,
        " dyadic and four triadic places; v_",simple_prime,"(H)=1");
};
check_roots(17^5,6,1699793);
check_roots(2^12,3,61);
check_roots(5^5,3,83);
