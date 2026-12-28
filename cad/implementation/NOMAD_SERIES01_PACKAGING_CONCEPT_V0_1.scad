// PUI89 AI NOMAD Series 01 — suitcase packaging study
// Units mm. CONCEPT ONLY / NOT FOR MANUFACTURE. Internal geometry is provisional.
$fn=48;
W=350; D=250; H=550;
body_w=344; body_d=244; body_h=500; body_z=30;
wheel_d=50; wheel_w=20; wheel_x=25; wheel_y=10;
handle_rail_d=12; handle_rail_spacing=90;
module ref_envelope(){%color([0.1,0.35,0.7,0.08]) cube([W,D,H],center=false);}
module shell(){color([0.05,0.12,0.28,0.55]) difference(){
 translate([(W-body_w)/2,(D-body_d)/2,body_z]) cube([body_w,body_d,body_h]);
 for(x=[wheel_x,W-wheel_x]) for(y=[wheel_y,D-wheel_y])
  translate([x,y,25]) rotate([90,0,0]) cylinder(d=wheel_d+5,h=wheel_w+4,center=true);
}}
module wheel(x,y){color("dimgray") translate([x,y,25]) rotate([90,0,0]) cylinder(d=wheel_d,h=wheel_w,center=true);}
module wheel_set(){wheel(wheel_x,wheel_y);wheel(W-wheel_x,wheel_y);wheel(wheel_x,D-wheel_y);wheel(W-wheel_x,D-wheel_y);}
module cargo_volume(){%color([0.1,0.6,0.3,0.18]) translate([6,6,35]) cube([338,238,490]);}
module telescopic_handle(){color("silver"){
 translate([W/2-handle_rail_spacing/2,D-24,body_z+420]) cylinder(d=handle_rail_d,h=80);
 translate([W/2+handle_rail_spacing/2,D-24,body_z+420]) cylinder(d=handle_rail_d,h=80);
 translate([W/2-handle_rail_spacing/2,D-24,550-12]) cube([handle_rail_spacing,12,12]);
}}
module handle_keepout(){%color([0.7,0.5,0.1,0.15]) translate([W/2-60,D-35,body_z+390]) cube([120,35,160]);}
module assembly(){ref_envelope();shell();wheel_set();cargo_volume();telescopic_handle();handle_keepout();}
assembly();
// Dimensions are family targets, not a released product package.
// Internal cargo placeholder is gross geometry only; net usable volume requires CAD volume accounting.
// Motorization, brakes, steering, tracking sensors, battery, compute, handle strength and stability TBD.
