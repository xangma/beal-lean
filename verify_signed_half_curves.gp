\\ Local model checks. The inputs specify reductions, not three-power solutions.
halfmodel(a,b) = ellinit([0,b-a,0,-a*b,0]);
same(label,got,want) = if(got!=want,error(label,": ",got," != ",want));

dyadic(d,root,k,sgn) = {
  my(o=d*root^2, b=sgn*2^k, twist=if(d==1,-1,1));
  my(raw=halfmodel(o,b), red=elllocalred(raw,2));
  same("raw conductor exponent",red[1],if(d==1,4,1));
  same("raw minimal depth",valuation(raw.disc,2)-12*valuation(red[3][1],2),
       if(d==1,4+2*k,2*k-8));
  my(g=ellchangecurve(halfmodel(twist*o,twist*b),[2,0,1,0]));
  same("integral model",denominator(g[1..5]),1);
  same("normalized c4",g.c4,o^2+o*b+b^2);
  same("normalized discriminant",g.disc,(o*b*(o+b))^2/256);
  same("normalized conductor exponent",elllocalred(g,2)[1],1);
  same("normalized split sign",ellap(g,2),if(d==1,1,-1));
}

atroot(d,ell,depth,branch,twist) = {
  my(t=if(branch==2,-1,1)*ell^depth, sgn=if(branch==1,1,-1));
  my(o=if(branch==3,d*(2*t+1)^2,d), k=sgn*(t-o));
  my(a=twist*o, b=twist*sgn*k, bad=halfmodel(a,b), good=halfmodel(a,-b));
  same("positive coprime halves",k>0 && gcd(o,k)==1 && k%2==0,1);
  same("own curve",elllocalred(bad,ell)[1],1);
  same("own discriminant depth",valuation(bad.disc,ell),2*depth);
  same("leading Tate unit",valuation((16*o/t)^2/bad.j-1,ell)>=depth,1);
  same("own split sign",ellap(bad,ell),kronecker(twist*d,ell));
  same("other curve",elllocalred(good,ell)[1],0);
  same("good j depth",valuation(good.j-1728,ell),2*depth+if(ell==3,4,0));
  same("good trace",ellap(good,ell),kronecker(twist*d,ell)*ellap(ellinit([0,0,0,-1,0]),ell));
}

athalf(ell,depth,on_odd,sgn) = {
  my(o=if(on_odd,ell^depth,1), k=if(on_odd,32,32*ell^depth));
  my(a=-o, b=-sgn*k, g=halfmodel(a,b), ratio=if(on_odd,o/k,k/o));
  same("half discriminant depth",valuation(g.disc,ell),2*depth);
  same("half split sign",ellap(g,ell),kronecker(if(on_odd,b,-a),ell));
  same("half Tate unit",valuation((16/ratio)^2/g.j-1,ell)>=depth,1);
}

signed_half_checks() = {
  my(dyadic_count=0, root_count=0, half_count=0);
  foreach([1,3],d,foreach([1,5],u,foreach([5,9],k,foreach([-1,1],sgn,
    dyadic(d,u,k,sgn); dyadic_count++))));
  foreach([3,5,7,13],ell,foreach([1,3],d,if(ell!=d,
    foreach([2,5],depth,for(branch=1,3,foreach([-1,1],twist,
      atroot(d,ell,depth,branch,twist); root_count++))))));
  foreach([3,5,7,13],ell,foreach([2,4],depth,foreach([0,1],on_odd,foreach([-1,1],sgn,
    athalf(ell,depth,on_odd,sgn); half_count++))));
  print(dyadic_count," dyadic, ",root_count," signed-root and ",half_count," common-half models passed");
}

signed_half_checks()
