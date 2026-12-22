from pathlib import Path
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mos2_fet import MoS2FET
OUT=Path(__file__).resolve().parents[1]/"results"
OUT.mkdir(exist_ok=True)
dev=MoS2FET()
vgs=np.linspace(0,2,201); vds=np.linspace(0,1.5,151)
rows=[]
plt.figure()
for T in [250,300,350,400]:
    ids=dev.transfer_curve(vgs,0.1,T)
    plt.plot(vgs,ids*1e6,label=f"{T} K")
    rows += [{"temperature_K":T,"Vgs_V":x,"Id_uA":y*1e6} for x,y in zip(vgs,ids)]
plt.xlabel("Vgs (V)"); plt.ylabel("Id (uA)"); plt.title("MoS2 FET transfer characteristics")
plt.grid(alpha=.3); plt.legend(); plt.tight_layout()
plt.savefig(OUT/"transfer_temperature.png",dpi=180); plt.close()
pd.DataFrame(rows).to_csv(OUT/"transfer_temperature.csv",index=False)
rows=[]; plt.figure()
for vg in [0.8,1.0,1.2,1.5,1.8]:
    ids=dev.output_curve(vds,vg,300)
    plt.plot(vds,ids*1e6,label=f"Vgs={vg:.1f} V")
    rows += [{"Vgs_V":vg,"Vds_V":x,"Id_uA":y*1e6} for x,y in zip(vds,ids)]
plt.xlabel("Vds (V)"); plt.ylabel("Id (uA)"); plt.title("MoS2 FET output characteristics")
plt.grid(alpha=.3); plt.legend(); plt.tight_layout()
plt.savefig(OUT/"output_characteristics.png",dpi=180); plt.close()
pd.DataFrame(rows).to_csv(OUT/"output_characteristics.csv",index=False)
rcs=np.array([0,1e3,5e3,1e4,2e4,5e4,1e5]); currents=[]
for rc in rcs:
    currents.append(MoS2FET(Rc=rc).drain_current(1.5,.5,300)*1e6)
pd.DataFrame({"Rc_ohm":rcs,"Id_uA":currents}).to_csv(OUT/"contact_resistance_sweep.csv",index=False)
plt.figure(); plt.semilogx(np.maximum(rcs,1),currents,marker="o")
plt.xlabel("Contact resistance (ohm)"); plt.ylabel("Id (uA)")
plt.title("Contact resistance sensitivity"); plt.grid(which="both",alpha=.3); plt.tight_layout()
plt.savefig(OUT/"contact_resistance_sweep.png",dpi=180); plt.close()
print("Project 01 results:",OUT)
