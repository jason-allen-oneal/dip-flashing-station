// Mega ISP | P5, four KM3 x 8 countersunk screws. P4 electronics geometry retained.
// openscad --export-format binstl -D 'part="base"' -o Base.stl Mega-ISP.scad
part="assembly"; // base, lid, gauge, deckcheck, assembly, exploded
W=60; L=105; wall=2; floorH=2.4; postH=6; stack=15.5; gap=3.7; roof=2.4;
board=[50,70]; pitch=[46,66]; boardFront=12; // estimates from 2.54 mm grid
pilot=2.1; smallPilot=1.7; seam=23.2;
$fn=48; e=.05;
w=W+2*wall; l=L+2*wall; seat=floorH+postH; green=seat+stack; top=green+gap+roof;
bx=(w-53.34)/2; by=(l+101.6)/2;
deck=[w/2,boardFront+board.y/2];
// Photo orientation. X distances are taken LEFTWARD from the RIGHT perfboard edge.
right=deck.x+board.x/2;
sockW=10.7; sockTop=boardFront+25.5; play=.5;
sockX=[for(d=[41,20.2]) right-d+sockW/2];
sockBottom=boardFront+3; // allow for unmeasured lower edge, not a socket-length claim
ledLeftFromRight=43.2; // board right edge to LEFT edge of far-left LED
ledInset=9.5; // board right edge to RIGHT edge of far-right LED
ledSpan=ledLeftFromRight-ledInset; web=7.5; ledW=(ledSpan-2*web)/3;
ledLow=sockTop+15; ledHigh=sockTop+22;
ledX=[for(i=[0:2])right-ledLeftFromRight+ledW/2+i*(ledW+web)];
assert(is_num(ledInset) && ledInset>=0 && ledInset+ledSpan<=board.x);
function ref(p)=[bx+p.y,by-p.x];
// Arduino A000067 MEGA2560_Rev3e.brd, normalized rounded nominal inch grid.
mounts=[for(p=[[13.97,2.54],[15.24,50.80],[96.52,2.54],[90.17,50.80],[66.04,7.62],[66.04,35.56]])ref(p)];
perf=[for(i=[-1,1],j=[-1,1]) deck+[i*pitch.x/2,j*pitch.y/2]];
ears=[for(x=[-3,w+3],y=[10,l-10])[x,y]];
ports=[[bx+8.17,12.4],[bx+38.10,15.6]]; // jack X1 offset footprint, USB-B X2
low=seat+.6;
assert(top-roof>seam && seam>seat+13.6 && green>seam);
assert(W>=53.34+1 && L>=101.6+1);
module at(p,z=0){translate([p.x,p.y,z])children();}
module roundrect(a,b,r){offset(r=r)square([a-2*r,b-2*r],center=true);}
module panel(z,h){at([w/2,l/2],z)linear_extrude(h) roundrect(w,l,2);}
module rim(z,h){
 difference(){
  union(){
   panel(z,h);
   for(p=ears)at(p,z)linear_extrude(h) hull(){
    circle(d=9.6);translate([p.x<0?4.4:-4.4,0])square([2.8,9],center=true);
   }
  }
  translate([wall,wall,z-e])cube([W,L,h+2*e]);
 }
}
module portcut(){
 for(p=ports)translate([p.x-p.y/2,l-wall-e,low])cube([p.y,wall+2*e,seam-low+2*e]);
}
module feet(){
 for(p=mounts)at(p,floorH-e){
  cylinder(d1=6.4,d2=4.6,h=postH-1+e);
  translate([0,0,postH-1])cylinder(d=4.6,h=1+e);
 }
}
module beam(a,b,d=4.2){hull()for(p=[a,b])at(p)cylinder(h=floorH,d=d);}
module jig(){
 for(ij=[[0,1],[0,5],[5,2],[1,4],[4,3],[5,4],[2,3],[0,4],[4,2]]) beam(mounts[ij.x],mounts[ij.y]);
 for(p=mounts) at(p)cylinder(h=floorH,d=7);
 for(i=[0,1]) beam(mounts[i],[mounts[i].x,l-3]);
 translate([0,l-5,0])cube([w,5,floorH]);
 translate([0,l-wall,0])cube([w,wall,seam]);
 for(x=[0,w-wall])translate([x,l-9,0])cube([wall,9,seam]);
 // The socket end provides an independent end stop and lateral witnesses.
 translate([0,0,0])cube([w,wall,seat+2]);
 cube([w,5,floorH]);
 for(i=[2,3])beam(mounts[i],[mounts[i].x,3]);
 for(x=[0,w-wall])translate([x,0,0])cube([wall,9,seat+2]);
}
module base(test=false){
 difference(){
  union(){
   if(test)jig();else {panel(0,floorH);rim(0,seam);}
   feet();
  }
  for(p=mounts)at(p,seat-6.4)cylinder(d=pilot,h=6.4+e);
  if(!test)for(p=ears)at(p,seam-7)cylinder(d=2.6,h=7+e);
  portcut();
 }
}
module windows(){
 for(x=sockX)at([x,(sockBottom+sockTop+play)/2],-e)
  linear_extrude(roof+2*e)roundrect(sockW+2*play,sockTop+play-sockBottom,.65);
 for(x=ledX)at([x,(ledLow+ledHigh)/2],-e)
  linear_extrude(roof+2*e)roundrect(ledW,ledHigh-ledLow,2.5);
}
module label(pos,s,size){
 at(pos,top-.6) linear_extrude(.6+e)text(s,size=size,font="Liberation Sans:style=Bold",halign="center",valign="center");
}
module letters(){
 label([w/2,80],"AVR   ISP",5.6);
 label([w/2,70],"M E G A    2 5 6 0",2.65);
 for(x=sockX){
  label([x,sockTop+6.8],x<w/2?"A   8 PIN":"B   14 PIN",2.45);
  at([x,sockTop+1.5],top-.6)linear_extrude(.6+e) polygon([[-1.8,0],[1.8,0],[0,2.2]]);
 }
}
module lid(){
 difference(){
  union(){
   rim(seam,top-seam);
   panel(top-roof,roof);
   for(p=perf)at(p,green)cylinder(h=gap+e,d1=4,d2=4.8);
  }
  translate([0,0,top-roof])windows();
  for(p=perf)at(p,green-e)cylinder(d=smallPilot,h=gap+1.1+e);
  for(p=ears){
   at(p,seam-e)cylinder(d=3.4,h=top-seam+2*e);
   // Recess the head, not the whole lid: 8 mm screws reach 5+ mm into the base.
   at(p,seam+1.7)cylinder(d1=3.4,d2=6.4,h=1.5);
   at(p,seam+3.2)cylinder(d=6.4,h=top-seam-3.2+e);
  }
  letters();
 }
}
module deckcheck(){
 difference(){
  at(deck)linear_extrude(1)roundrect(board.x,board.y,1);
  windows();
  for(p=perf)at(p,-e)cylinder(d=2.3,h=2);
 }}
module mock(){
 color("#266682")translate([bx,by-101.6,seat])cube([53.34,101.6,1.6]);
 color("#252831")translate([bx+3.3,by-11.7,seat+1.6])cube([9,13.5,11]);
 color("#bdc9cb")translate([bx+32.2,by-9.4,seat+1.6])cube([11.8,15.7,11]);
 color("#237364")at(deck,green-.8)cube([board.x,board.y,1.6],center=true);
 for(x=sockX){
  color("#191c24")at([x,sockTop-10.2],green+2.4)cube([sockW,20.4,4.8],center=true);
  for(i=[0:7],j=[-1,1])color("#a1a9b0")at([x+j*3.81,sockTop-19.09+i*2.54],green+4.8)cylinder(d=1.45,h=.3);
 }
 for(i=[0:2])color(["#e6bd48","#57cb86","#f06152"][i])at([ledX[i],(ledLow+ledHigh)/2],green+3) sphere(d=3.6);
}
if(part=="base")base();
if(part=="gauge")base(true);
if(part=="lid")translate([w,0,top])rotate([0,180,0])lid();
if(part=="deckcheck")deckcheck();
if(part=="assembly" || part=="exploded"){
 color("#2c445d")base();
 translate([0,0,part=="exploded"?13:0])mock();
 // Preview-only paint fill for legibility; the print has single-material recesses.
 translate([0,0,part=="exploded"?33:0]){
  color("#c5dadb")lid();
  color("#152e42")translate([0,0,-.16])letters();
 }
}
