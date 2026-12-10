\\ Replay with gp -fq < verify_fixed_companion_comparison.gp
check(ok, msg) = if(!ok, error(msg));
unitroot(t, k, m) = Mod(t,m)^lift(1/Mod(k,eulerphi(m)));
covariant(a,b,x,y) = ellinit([3*a*b*x*y, a*b*(a*x^3-b*y^3)]);

run() = {
  my(a=145, b=512*a-1, r=5, s=7, p=317, w=47, S=[2,3,5,11,17,29,397]);
  my(E=covariant(a,b,8,-1), f=[2,3,2,2,2,2,2], M=p^3);
  my(U,V,x,y,F,C,h);
  check(a==5*29 && b==11*17*397 && prod(i=1,#S,isprime(S[i])), "support");
  check(isprime(p) && isprime(w) && E.disc==-432*(a*b)^2, "reference discriminant");
  check(E.j==-2^17*3^3*a*b && ellglobalred(E)[1]==108*(a*b)^2, "reference level");
  V=lift(chinese([Mod(-1,8*a),Mod(1,b),Mod(1,w^2),
    unitroot(-1/Mod(b^2,9),s,9),unitroot(-1/Mod(b^2,M),s,M)]));
  \\ Enforce a simple divisor of F away from every prescribed local comparison.
  h=lift(unitroot(-b^7/Mod(a^10,w),3*r,w));
  if((a^10*h^(3*r)+b^7)%w^2==0,h+=w);
  U=lift(chinese([Mod(2,4),Mod(1,a),Mod(64,b),Mod(h,w^2),Mod(1,V),
    unitroot(8/Mod(a^3,9),r,9),unitroot(8/Mod(a^3,M),r,M)]));
  x=a^3*U^r; y=b^2*V^s; F=a*x^3+b*y^3;
  check(gcd(a*x,b*y)==1 && x>0 && y>0, "positive primitive control");
  check(a*x^3==(a^2*U^3)^r && b*y^3==(b*V^3)^s, "both companion powers");
  check(valuation(F,w)==1 && F%M==1, "global defect and residual-prime power test");
  check(x%4==0 && y%8==7 && x%9==8 && y%9==8, "small-place coordinates");
  check((y+1)%a==0 && (x-8)%b==0 && gcd(F,6*a*b)==1, "unit coordinates");
  C=covariant(a,b,x,y);
  check(C.disc==-432*(a*b*F)^2, "control discriminant");
  for(i=1,#S, check(elllocalred(E,S[i])[1]==f[i] && elllocalred(C,S[i])[1]==f[i],
    Str("conductor exponent at ",S[i])));
  print("a=",a,", b=",b,", conductor=",108*(a*b)^2,", local exponents=",f);
  print("primitive powers 5,7; F=1 mod 317^3; v_47(F)=1");
};
iferr(run(), err, print(err); quit(1))
