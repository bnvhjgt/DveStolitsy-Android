shader_type sky;
uniform vec3 sky_top : source_color = vec3(0.27,0.49,0.81);
uniform vec3 sky_horizon : source_color = vec3(0.76,0.83,0.92);
uniform float cloud_cover : hint_range(0.0,1.0) = 0.45;
uniform float cloud_speed = 0.008;
uniform float time_of_day : hint_range(0.0,1.0) = 0.5;
float hash(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
float noise(vec2 p){vec2 i=floor(p);vec2 f=fract(p);f=f*f*(3.0-2.0*f);return mix(mix(hash(i),hash(i+vec2(1.0,0.0)),f.x),mix(hash(i+vec2(0.0,1.0)),hash(i+vec2(1.0,1.0)),f.x),f.y);}
void sky(){vec3 d=normalize(EYEDIR);float h=max(d.y,0.0);vec3 col=mix(sky_horizon,sky_top,h);if(d.y>0.08){vec2 p=d.xz/max(d.y,0.12)*1.6+vec2(TIME*cloud_speed,0.0);float c=noise(p)*0.6+noise(p*2.1)*0.4;float a=smoothstep(0.55-cloud_cover*0.3,0.77-cloud_cover*0.2,c);col=mix(col,vec3(0.95),a*0.85);}float daylight=smoothstep(-0.15,0.15,cos((time_of_day-0.5)*6.2831853));COLOR=col*mix(0.10,1.0,daylight);}