shader_type spatial;
render_mode cull_disabled, diffuse_burley;
uniform vec3 base_color : source_color = vec3(0.62,0.65,0.68);
uniform vec3 window_dark : source_color = vec3(0.08,0.12,0.18);
uniform vec3 window_lit : source_color = vec3(1.0,0.82,0.46);
uniform float lit_ratio : hint_range(0.0,1.0) = 0.0;
varying vec3 wpos;
varying vec3 wnormal;
void vertex(){ wpos=(MODEL_MATRIX*vec4(VERTEX,1.0)).xyz; wnormal=normalize(MODEL_NORMAL_MATRIX*NORMAL); }
float hash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
void fragment(){
 vec3 n=abs(normalize(wnormal));
 if(n.y>0.7){ALBEDO=base_color*0.6;ROUGHNESS=0.9;return;}
 vec2 uv=vec2(n.x>n.z?wpos.z:wpos.x,wpos.y);
 vec2 cell=fract(vec2(uv.x/2.5,uv.y/3.0));
 float window=step(0.26,cell.x)*step(cell.x,0.74)*step(0.22,cell.y)*step(cell.y,0.78);
 vec2 id=floor(vec2(uv.x/2.5,uv.y/3.0));
 float lit=window*step(1.0-lit_ratio,hash(id));
 ALBEDO=mix(base_color,mix(window_dark,window_lit,lit),window);
 ROUGHNESS=mix(0.85,0.15,window);
 EMISSION=window_lit*lit*1.6;
}