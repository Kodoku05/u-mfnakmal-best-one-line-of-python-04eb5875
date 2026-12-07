import math as m;S,K,T,r,s=100,100,1,.05,.2;N=lambda x:(1+m.erf(x/2**.5))/2;d1=(m.log(S/K)+(r+s*s/2)*T)/(s*T**.5);print(S*N(d1)-K*m.exp(-r*T)*N(d1-s*T**.5))
