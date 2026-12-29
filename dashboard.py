"""ApnoMart dashboard: python dashboard.py  (CSV in the same folder)"""
import pandas as pd, matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, json
d = pd.read_csv("apnomart-sales-data.csv", parse_dates=["Order_Date"])
S, P, N = d.Sales.sum(), d.Profit.sum(), d.Order_ID.nunique()
L = lambda v: f"₹{v/1e5:.1f}L"
TITLE = "ApnoMart Q2 2026 Executive Dashboard | Navya"
SUB = "Data: 1 May to 28 Oct 2026 (all 1,200 orders)"
FOOT = "Built by Navya · ApnoAI Data Analytics Intern · October 2026"

fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
g = fig.add_gridspec(3, 3, height_ratios=[.35, 1, 1], left=.07, right=.97, top=.87, bottom=.07, hspace=.4, wspace=.35)
fig.suptitle(TITLE, fontsize=24, y=.975)
fig.text(.5, .91, SUB + "  |  Big thing: Electronics margin is far below every other category", ha="center", fontsize=14)
k = g[0, :].subgridspec(1, 4)
for i, (n, v) in enumerate([("Total Sales", L(S)), ("Total Profit", L(P)), ("Total Orders", f"{N:,}"), ("Profit Margin", f"{P/S:.1%}")]):
    a = fig.add_subplot(k[i]); a.set_xticks([]); a.set_yticks([]); a.set_facecolor("#eef3fa")
    a.text(.5, .62, v, ha="center", va="center", fontsize=28); a.text(.5, .18, n, ha="center", fontsize=13)
c = d.groupby("Category")[["Sales", "Profit"]].sum()
a = fig.add_subplot(g[1, 0]); s = c.Sales.sort_values(); a.barh(s.index, s/1e5, color="#2b6cb0"); a.set_title("Sales by category (₹ lakh)")
a = fig.add_subplot(g[1, 1]); m = d.groupby(d.Order_Date.dt.to_period("M")).Sales.sum()
a.plot([p.strftime("%b") + ("*" if p.month == 10 else "") for p in m.index], m/1e5, marker="o", color="#2b6cb0"); a.set_ylim(0, 33); a.set_title("Monthly sales (₹ lakh), *Oct till 28th")
a = fig.add_subplot(g[1, 2]); r = d.groupby("Region").Profit.sum().sort_values(); a.barh(r.index, r/1e5, color="#2f855a"); a.set_title("Profit by region (₹ lakh)")
a = fig.add_subplot(g[2, 0]); mg = (c.Profit/c.Sales*100).sort_values(); a.barh(mg.index, mg, color=["#c05621"] + ["#2f855a"]*4); a.set_title("Profit margin % by category")
a.bar_label(a.containers[0], fmt="%.1f%%", padding=3); a.set_xlim(0, 42)
a = fig.add_subplot(g[2, 1]); a.scatter(d.Discount, d.Profit, s=10, alpha=.4, c=["#c53030" if v < 0 else "#2f855a" for v in d.Profit]); a.set_title("Discount % vs profit per order (₹)")
x = d.groupby(["Region", "Category"])[["Sales", "Profit"]].sum(); h = (x.Profit/x.Sales*100).unstack()
a = fig.add_subplot(g[2, 2]); a.imshow(h, cmap="YlGn", aspect="auto"); a.set_title("Margin %: region × category")
a.set_xticks(range(5), [n.replace(" ", "\n") for n in h.columns], fontsize=9); a.set_yticks(range(5), h.index)
for i in range(5):
    for j in range(5): a.text(j, i, f"{h.iat[i,j]:.0f}", ha="center", va="center", color="white" if h.iat[i,j] > 32 else "black")
fig.text(.5, .015, FOOT, ha="center", fontsize=11)
fig.savefig("dashboard.png")

cols = ["Region", "Category", "Month", "Sales", "Profit"]
rows = d[cols].values.tolist()
html = """<!doctype html><meta charset="utf-8"><title>ApnoMart Dashboard</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/plotly.js/2.35.2/plotly.min.js"></script>
<style>body{font-family:sans-serif;margin:16px}.w{display:flex;flex-wrap:wrap;gap:12px}.k{background:#eef3fa;color:#111;padding:12px 24px;border-radius:8px}.c{flex:1 1 340px;height:340px}</style>
<h2>__T__</h2><p>__S__</p><label>Region <select id="r"></select></label> <label>Category <select id="c"></select></label>
<p class="w" id="k"></p><div class="w"><div class="c" id="a"></div><div class="c" id="b"></div><div class="c" id="e"></div></div><p>__F__</p>
<script>const D=__D__;
for(const[id,i]of[["r",0],["c",1]]){const s=document.getElementById(id);for(const v of["All",...new Set(D.map(x=>x[i]))])s.add(new Option(v));s.onchange=draw}
function sum(a,i,j){const o={};a.forEach(x=>o[x[i]]=(o[x[i]]||0)+x[j]);return Object.keys(o).sort().map(n=>[n,o[n]])}
function draw(){const a=D.filter(x=>(r.value=="All"||x[0]==r.value)&&(c.value=="All"||x[1]==c.value));
const S=a.reduce((t,x)=>t+x[3],0),P=a.reduce((t,x)=>t+x[4],0);
k.innerHTML=[["Total Sales","₹"+(S/1e5).toFixed(1)+"L"],["Total Profit","₹"+(P/1e5).toFixed(1)+"L"],["Orders",a.length],["Margin",(100*P/S).toFixed(1)+"%"]].map(v=>`<span class="k">${v[0]}<br><b>${v[1]}</b></span>`).join("");
for(const[id,i,j,t,type,col]of[["a",1,3,"Sales by category","bar","#2b6cb0"],["b",2,3,"Monthly sales (Oct till 28th)","scatter","#2b6cb0"],["e",0,4,"Profit by region","bar","#2f855a"]]){const g=sum(a,i,j);
Plotly.react(id,[{x:g.map(v=>v[0]),y:g.map(v=>v[1]),type,marker:{color:col}}],{title:t,xaxis:{type:"category"},yaxis:{rangemode:"tozero"}},{responsive:true})}}
draw()</script>"""
for a, b in [("__T__", TITLE), ("__S__", SUB), ("__F__", FOOT), ("__D__", json.dumps(rows))]: html = html.replace(a, b)
open("dashboard.html", "w").write(html)
