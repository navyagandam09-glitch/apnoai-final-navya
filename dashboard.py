"""ApnoMart Profit Command Center. Run: python dashboard.py (CSV in same folder) -> dashboard.html"""
import pandas as pd, json
d = pd.read_csv("apnomart-sales-data.csv")
cols = ["Order_ID", "Month", "Region", "Category", "Product", "Customer_Segment", "Payment_Method", "Sales", "Profit", "Discount"]
T = r"""<!doctype html><meta charset="utf-8"><title>ApnoMart Profit Command Center</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/plotly.js/2.35.2/plotly.min.js"></script>
<style>body{font-family:Segoe UI,sans-serif;margin:0;background:#f4f6fb;color:#172033}header{background:#172554;color:#fff;padding:14px 24px}h1{margin:0;font-size:24px}main{padding:16px 24px}
.w{display:flex;flex-wrap:wrap;gap:12px;margin-bottom:12px}.k,.c,.n{background:#fff;border-radius:10px;padding:12px}.k{flex:1;font-size:22px;font-weight:600;border-top:4px solid #2563eb}.k small{display:block;font-size:12px;font-weight:400}
#g{display:grid;grid-template-columns:repeat(auto-fit,minmax(400px,1fr))}#g:has(>:nth-child(3)){grid-template-columns:repeat(3,minmax(0,1fr))}.c{min-width:0;height:420px;overflow:hidden}.n{border-left:5px solid #f59e0b;margin-bottom:12px}button{padding:8px 16px;border:0;border-radius:20px;background:#fff;cursor:pointer}button.on{background:#2563eb;color:#fff}
table{border-collapse:collapse;width:100%;background:#fff}td,th{padding:6px 10px;border-bottom:1px solid #ddd;text-align:left}</style>
<header><h1>ApnoMart Q2 2026 Executive Dashboard | Navya</h1>Profit Command Center · Data: 1 May to 28 Oct 2026<br><b>The one big thing: Electronics earns 18.9% margin, far below the 27.2% average.</b></header><main>
<div class="w"><label>Region <select id="f2"></select></label><label>Category <select id="f3"></select></label><label>Month <select id="f1"></select></label><button id="dl">Download filtered CSV</button></div>
<div class="w" id="k"></div><div class="n" id="ins"></div><div class="w" id="nav"></div>
<div class="n" id="sim">Category <select id="sc"></select> Target margin <input id="t" type="range" min="15" max="40" value="25"> <b id="o"></b></div>
<div class="w" id="g"></div><div id="tb"></div><p>Built by Navya · ApnoAI Data Analytics Intern · October 2026</p></main>
<script>const H=__H__,D=__D__,$=i=>document.getElementById(i);let page="Overview",A=D;
const sum=(a,i)=>a.reduce((t,x)=>t+x[i],0),mg=a=>100*sum(a,8)/sum(a,7),L=v=>"₹"+(v/1e5).toFixed(2)+"L",uniq=i=>[...new Set(D.map(x=>x[i]))].sort();
function by(a,i,f){const o={};a.forEach(x=>(o[x[i]]=o[x[i]]||[]).push(x));return Object.keys(o).sort((p,q)=>p.localeCompare(q,"en",{numeric:true})).map(n=>[n,f(o[n])])}
function chart(title,i,f,color,type="bar",a=A){const e=document.createElement("div");e.className="c";$("g").append(e);const v=by(a,i,f);requestAnimationFrame(()=>
Plotly.newPlot(e,[{x:v.map(p=>p[0]),y:v.map(p=>p[1]),type,marker:{color},customdata:v.map(p=>{const m=v.reduce((t,q)=>t+q[1],0)/v.length,z=100*(p[1]/m-1);return `${Math.abs(z).toFixed(1)}% ${z<0?"below":"above"} average`}),hovertemplate:"%{x}: %{y:,.1f}<br>%{customdata}<extra></extra>"}],{title,margin:{l:60,r:10,t:40,b:70},yaxis:{rangemode:"tozero"},xaxis:{type:"category"}},{responsive:true}))}
const sales=a=>sum(a,7),profit=a=>sum(a,8);
const P={Overview(){chart("Sales by category",3,sales,"#2563eb");chart("Monthly sales (Oct till 28th)",1,sales,"#2563eb","scatter");chart("Profit by region",2,profit,"#16a34a")},
"Loss Detector"(){const l=A.filter(x=>x[8]<0);if(!l.length){$("tb").textContent="Ee filter lo loss orders levu.";return}
chart("Loss amount by product (₹)",4,a=>-profit(a),"#dc2626","bar",l);chart("Loss orders by discount %",9,a=>a.length,"#dc2626","bar",l);
$("tb").innerHTML="<h3>Top 10 loss orders</h3><table><tr><th>Order</th><th>Region</th><th>Product</th><th>Discount</th><th>Loss</th></tr>"+[...l].sort((a,b)=>a[8]-b[8]).slice(0,10).map(x=>`<tr><td>${x[0]}</td><td>${x[2]}</td><td>${x[4]}</td><td>${x[9]}%</td><td>₹${Math.round(-x[8])}</td></tr>`).join("")+"</table>"},
"Profit & What-if"(){const s=A.filter(x=>x[3]==$("sc").value),t=+$("t").value;
$("o").textContent=s.length?`${t}% (ippudu ${mg(s).toFixed(1)}%) → profit change ${L(sales(s)*t/100-profit(s))}, sales same ga unte`:"Ee filter lo data ledu";chart("Profit margin % by category",3,mg,"#16a34a");deep()},
Customers(){chart("Sales by segment",5,sales,"#2563eb");chart("Average order value",5,a=>sales(a)/a.length,"#7c3aed");chart("Sales by payment method",6,sales,"#0891b2");donut()}};
function plot(title,data,extra={}){const e=document.createElement("div");e.className="c";$("g").append(e);requestAnimationFrame(()=>Plotly.newPlot(e,data,{title,margin:{l:100,r:10,t:40,b:60},...extra},{responsive:true}))}
function deep(){plot("Discount % vs profit per order (₹)",[{x:A.map(x=>x[9]),y:A.map(x=>x[8]),mode:"markers",type:"scatter",marker:{color:A.map(x=>x[8]<0?"#dc2626":"#16a34a"),size:6},text:A.map(x=>x[4]),hovertemplate:"%{text}<br>Discount %{x}%, profit ₹%{y:,.0f}<extra></extra>"}]);
const rs=[...new Set(A.map(x=>x[2]))].sort(),cs=[...new Set(A.map(x=>x[3]))].sort();
plot("Margin %: region × category",[{type:"heatmap",x:cs,y:rs,colorscale:"YlGn",reversescale:true,texttemplate:"%{z}",z:rs.map(r=>cs.map(c=>{const q=A.filter(x=>x[2]==r&&x[3]==c);return q.length?+mg(q).toFixed(1):null}))}])}
function donut(){const v=by(A,6,a=>a.length);plot("Payment methods (orders)",[{type:"pie",hole:.5,labels:v.map(p=>p[0]),values:v.map(p=>p[1])}])}
function draw(){A=D.filter(x=>[1,2,3].every(i=>$("f"+i).value=="All"||x[i]==$("f"+i).value));
for(const e of $("g").children)Plotly.purge(e);$("g").innerHTML="";$("tb").innerHTML="";$("sim").hidden=page!="Profit & What-if";
for(const b of $("nav").children)b.className=b.textContent==page?"on":"";
if(!A.length){$("k").innerHTML="";$("ins").textContent="Ee filter lo data ledu.";return}
$("k").innerHTML=[["Total Sales",L(sales(A))],["Total Profit",L(profit(A))],["Total Orders",A.length],["Profit Margin",mg(A).toFixed(1)+"%"]].map(v=>`<div class="k"><small>${v[0]}</small>${v[1]}</div>`).join("");
const c=by(A,3,mg).sort((a,b)=>b[1]-a[1]),l=A.filter(x=>x[8]<0);
$("ins").textContent=`Auto insight: best margin ${c[0][0]} (${c[0][1].toFixed(1)}%), weakest ${c.at(-1)[0]} (${c.at(-1)[1].toFixed(1)}%). ${l.length} loss orders, total loss ${L(-profit(l))}.`;P[page]()}
H.forEach((n,i)=>{if(i>0&&i<4){for(const v of["All",...uniq(i)])$("f"+i).add(new Option(v));$("f"+i).onchange=draw}});
for(const v of uniq(3))$("sc").add(new Option(v,v,false,v=="Electronics"));$("sc").value="Electronics";$("sc").onchange=$("t").oninput=draw;
for(const n in P){const b=document.createElement("button");b.textContent=n;b.onclick=()=>{page=n;draw()};$("nav").append(b)}
$("dl").onclick=()=>{const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([[H,...A].map(r=>r.join(",")).join("\n")],{type:"text/csv"}));a.download="filtered.csv";a.click()};
draw()</script>"""
open("dashboard.html", "w", encoding="utf-8").write(T.replace("__H__", json.dumps(cols)).replace("__D__", json.dumps(d[cols].values.tolist())))
