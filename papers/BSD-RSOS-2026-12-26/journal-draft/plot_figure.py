from pathlib import Path
import csv, math
from fractions import Fraction
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
plt.rcParams.update({"font.family":"DejaVu Serif","font.size":10,"axes.spines.top":False,"axes.spines.right":False,"figure.dpi":170})
if p.name=="JRMS":
    g=Fraction(101,10)
    rows=[]
    for j in range(1,50):
        x=Fraction(j,100); A=Fraction(1,4)+x*x+g*g
        d=2*x*x*(1+A)/((1+A)**2-x*x)
        b=math.atanh(float(x/A))
        rows.append((float(x),float(g),float(d),b))
    with (p/"figure_data.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["synthetic_x","synthetic_gamma","d_pair","b_pair"]);w.writerows(rows)
    fig,ax=plt.subplots(figsize=(5.5,3.1),layout="constrained")
    ax.plot([r[0] for r in rows],[r[3] for r in rows],label="b: logarithmic contribution",color="#172d46")
    ax.plot([r[0] for r in rows],[r[2] for r in rows],label="d: quadratic contribution",color="#407c71",linestyle="--")
    ax.set(xlabel="Hypothetical horizontal displacement x",ylabel="Pair contribution",title="Synthetic reflection pair; γ = 10.1")
    ax.legend(frameon=False);ax.grid(axis="y",alpha=.18)
else:
    rows=[(32,3168,2.275810,2.490733),(128,12672,2.356638,2.410361)]
    with (p/"figure_data.csv").open("w",newline="") as f:
        w=csv.writer(f);w.writerow(["mesh_J","cells","lower","upper"]);w.writerows(rows)
    fig,ax=plt.subplots(figsize=(5.5,2.6),layout="constrained")
    for j,_,lo,hi in rows:
        ax.hlines(j,lo,hi,color="#355e6f",lw=3);ax.scatter([lo,hi],[j,j],color="#355e6f",s=24)
        ax.annotate(f"{lo:.6f}",(lo,j),xytext=(0,8),textcoords="offset points",ha="center",fontsize=8)
        ax.annotate(f"{hi:.6f}",(hi,j),xytext=(0,8),textcoords="offset points",ha="center",fontsize=8)
    ax.set(xlabel="Certified numerical interval for μ₂",ylabel="Mesh J",yticks=[32,128],ylim=(0,160),xlim=(2.24,2.53))
    ax.grid(axis="x",alpha=.18)
fig.savefig(p/"research_figure.png",dpi=300,bbox_inches="tight")
fig.savefig(p/"research_figure.pdf",bbox_inches="tight")
