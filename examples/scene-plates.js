(kind=>{
const board=document.createElement('canvas');board.width=1440;board.height=810;document.body.append(board)
const c=board.getContext('2d'),w=1440,h=810,tau=2*Math.PI
function fill(v){c.fillStyle=v;c.fillRect(0,0,w,h)}
function circle(x,y,r,color){c.beginPath();c.arc(x,y,r,0,tau);c.fillStyle=color;c.fill()}
function line(path,color,size){c.strokeStyle=color;c.lineWidth=size;c.stroke(path)}
if(kind==='pitch_deck'){
fill('#151329')
for(let j=0;j<3;j++){
 let y=j*200+200, colors=['#ff876a','#a494fc','#46f0dd']
 let g=c.createLinearGradient(170,0,1270,0)
 g.addColorStop(0,'#17132a');g.addColorStop(.24,colors[j]);g.addColorStop(.53,['#ffcf79','#e4dcff','#dbffe2'][j]);g.addColorStop(.7,colors[(j+1)%3]);g.addColorStop(1,'#151329')
 for(let i=-10;i<=10;i++){
 let p=new Path2D()
 p.moveTo(-20,y+i*4)
 p.bezierCurveTo(420,y+i*4,360,600-(j*200)+i*7,625,600-(j*200)+i*7)
 p.bezierCurveTo(885,600-(j*200)+i*7,721,175+(j*230)+i*4,964,175+(j*230)+i*4)
 p.bezierCurveTo(1140,175+(j*230)+i*4,1175,403+i*8,1460,403+i*8)
 line(p,'#151329',5);line(p,g,2.4)
 }
 for(let [x,yy] of [[625,600-j*200],[964,175+j*230]]){circle(x,yy,22,'#161325');circle(x,yy,17,colors[j]);circle(x,yy,6,'#19112d')}
}
}
if(kind==='research_report'){
fill('#062332')
for(let x=0;x<w;x+=28) for(let y=0;y<h;y+=28)circle(x,y,1,'#5387a563')
let pts=[]
for(let j=0;j<79;j++){
 let b=(j+1)*Math.PI/80
 for(let i=0;i<112;i++){
 let a=i*tau/112,t=Math.sin(b),u=295*t*Math.cos(a),v=295*Math.cos(b),z=t*Math.sin(a)
 let bump=1+.18*Math.cos(b*6+a*2)+.06*Math.sin(12*b-4*a)
 let x=(u*.87+v*.49)*bump,y=(v*.87-u*.49)*bump
 pts.push([x+720,y+405,z,2.7+2*z,Math.abs(Math.sin(a+2*b))<.115?'#ffb145':z<0?'#17556e':j%5===1?'#f4f0d9':'#7ff0ff'])
 }
}
pts.sort((a,b)=>a[2]-b[2]).forEach(([x,y,z,r,col])=>circle(x,y,r,col))
}
if(kind==='business_review'){
fill('#F1F0E5')
const xy=(x,y,z)=>[720+(x-y)*84,432+(x+y)*43-z*96]
function path(pts){let p=new Path2D();pts.forEach((e,i)=>p[i?'lineTo':'moveTo'](...xy(...e)));return p}
for(let k=-15;k<=15;k++)for(let axis=0;axis<2;axis++){
 let p=axis?[[k,-15,0],[k,15,0]]:[[-15,k,0],[15,k,0]]
 line(path(p),'#b8c3bc',1)
}
let route=[[-10,1,0],[-3,1,0],[-3,-2,0],[1,-2,0],[1,2,0],[3,2,0],[3,-10,0]]
line(path(route),'#13413d',14);line(path(route),'#b5fa45',9)
for(let i of [1,2,3,4,5]){
 let [x,y]=xy(...route[i]);circle(x,y,15,'#163c3b');circle(x,y,9,'#b5fa45')
}
function cube(x,y,h,cols){
 let f=(a,b,c,d,k)=>{let p=path([a,b,c,d]);p.closePath();c.fillStyle=cols[k];c.fill(p);line(p,'#193737',2)}
 let s=.88
 f([x,y+s,0],[x+s,y+s,0],[x+s,y+s,h],[x,y+s,h],1)
 f([x+s,y,0],[x+s,y+s,0],[x+s,y+s,h],[x+s,y,h],2)
 f([x,y,h],[x+s,y,h],[x+s,y+s,h],[x,y+s,h],0)
}
for(let y=-2;y<3;y++)for(let x=-2;x<4;x++){
if(y<2&&x!==1)cube(x+.05,y+.05, x===-1&&y===0?1.8:.5+((x+y+5)*7%4)*.19,x===-1&&y===0?['#ffb887','#fd612f','#a33c19']:x===3?['#e2fcb8','#a1cb6c','#387460']:['#ffffff','#a7c9bb','#628b86'])
}
}
return board.toDataURL('image/jpeg',.87).split(',')[1]
}

)
