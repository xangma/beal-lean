\\ uv run --python 3.13 --with cypari==2.5.7 python -B -c 'from cypari import pari; pari.read("verify_summand_gap_doubling.gp")'

\\ Recover the positive identity-component placement, and certify the four
\\ square classes without factoring the numerators of large multiples.
check_coset_point(W, h) = {
  my(t=W[1]/34, X=numerator(t), Y=denominator(t), H=X+Y, g=X-Y);
  if(X<=Y || gcd(X,Y)!=1 || valuation(W[1],2)!=-2*h ||
     valuation(Y,2)!=2*h+1, error("wrong placement or depth"));
  if(!issquare(X) || !issquare(Y/2) || !issquare(H) || !issquare(g/17),
     error("squarefree allocation changed"));
  if(!issquare(W[1]/17) || !issquare(W[1]-34) || !issquare((W[1]+34)/17),
     error("rational halving class changed"));
  if(denominator(W[1])!=Y/gcd(Y,34) || denominator(-34*Y/X)!=X/gcd(X,34) ||
     denominator(-34*g/H)!=H/gcd(H,34), error("chart denominator mismatch"));
};

check_scale(N,W,b,u,f) = {
  my(target=ellinit([-N^2*b^4,0]), scaled=[b^2*W[1], b^3*W[2]]);
  if(!ellisoncurve(target,scaled) || denominator(scaled[1])!=u^(2*f),
     error("scaled model or reduced denominator"));
};

{
  my(curve=ellinit([-34^2,0]), Q=[833/16,18207/64], P=[153/4,867/8]);
  if(!ellisoncurve(curve,Q) || !ellisoncurve(curve,P) || valuation(P[1],2)!=-2,
     error("point or minimal logarithm depth"));
  if(Q[1]/34!=49/32 || 49+2^5!=3^4 || valuation(49,7)!=2,
     error("two-power control"));
  check_coset_point(Q,2);
  check_scale(34,Q,4,1,5);
  check_scale(34,elladd(curve,Q,[-34,0]),1,3,2);
  for(h=2,5,
    my(found=0);
    for(j=0,2^(h-1)-1,
      my(W=elladd(curve,Q,ellmul(curve,P,2*j)));
      if(valuation(W[1],2)==-2*h, check_coset_point(W,h); found=1; break)
    );
    if(!found, error("missing logarithm depth ",h))
  );
  my(other=ellinit([-6^2,0]), R=[-3,9]);
  if(!ellisoncurve(other,R) || ellmul(other,R,2)[1]!=25/4,
     error("shallow full-group double"));
}
print("Verified 49+32=81, its two scaled denominators, square classes at depths 2 through 5, and the shallow double at N=6.");
