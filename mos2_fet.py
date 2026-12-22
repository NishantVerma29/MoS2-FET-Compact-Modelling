"""Transparent compact model for an n-type monolayer MoS2 FET."""
import numpy as np

Q=1.602176634e-19
EPS0=8.8541878128e-12
HBAR=1.054571817e-34
M0=9.1093837015e-31

class MoS2FET:
    def __init__(self,W=1e-6,L=1e-6,tox=10e-9,epsr=3.9,mstar=0.45,
                 gs=2,gv=2,mu0=35e-4,T0=300.0,gamma=1.3,Vth=0.5,Rc=2e4):
        self.W,self.L,self.tox,self.epsr=W,L,tox,epsr
        self.mstar,self.gs,self.gv=mstar,gs,gv
        self.mu0,self.T0,self.gamma=mu0,T0,gamma
        self.Vth,self.Rc=Vth,Rc
        self.Cox=EPS0*epsr/tox
        self.D2D=gs*gv*(mstar*M0)/(2*np.pi*HBAR**2)
        self.Cq=Q**2*self.D2D
        self.Ceff=1/(1/self.Cox+1/self.Cq)

    def mobility(self,T):
        return self.mu0*(T/self.T0)**(-self.gamma)

    def intrinsic_current(self,Vgs,Vds_int,T):
        vov=max(Vgs-self.Vth,0.0)
        if vov<=0 or Vds_int<=0: return 0.0
        beta=self.mobility(T)*self.Ceff*(self.W/self.L)
        if Vds_int<vov:
            return beta*(vov*Vds_int-0.5*Vds_int**2)
        return 0.5*beta*vov**2

    def drain_current(self,Vgs,Vds,T=300.0,max_iter=500,tol=1e-12):
        if Vds<=0: return 0.0
        current=0.0
        for _ in range(max_iter):
            vint=max(Vds-current*self.Rc,0.0)
            updated=self.intrinsic_current(Vgs,vint,T)
            if abs(updated-current)<tol: return updated
            current=0.5*current+0.5*updated
        return current

    def transfer_curve(self,vgs_values,Vds=0.1,T=300.0):
        return np.array([self.drain_current(v,Vds,T) for v in vgs_values])

    def output_curve(self,vds_values,Vgs=1.5,T=300.0):
        return np.array([self.drain_current(Vgs,v,T) for v in vds_values])
