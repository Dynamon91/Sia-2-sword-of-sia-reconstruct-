#include <assert.h>
#include <stdio.h>
#include "../src/marine_v103_geometry.h"
int main(void){
 assert(v103_crate_floor(2055)==-1 && v103_crate_floor(2056)==61 && v103_crate_floor(2098)==61);
 assert(v103_guard_floor(2091)==-1 && v103_guard_floor(2092)==10 && v103_guard_floor(2222)==22);
 for(int a=0;a<16;a++){assert(v103_pull_x(a+1)>=v103_pull_x(a));assert(v103_pull_y(a+1)<=v103_pull_y(a));}
 assert(v103_pull_x(16)==2066&&v103_pull_y(16)==61);
 assert(v103_grab_contact(2052,90,1,0,1));
 assert(!v103_grab_contact(2052,90,1,1,1)&&!v103_grab_contact(2052,90,-1,0,1)&&!v103_grab_contact(2052,90,1,0,0));
 assert(!v103_grab_contact(2040,90,1,0,1)&&!v103_grab_contact(2052,70,1,0,1));
 puts("PASS: actual source crate hand contact, monotone pull and distinct platform geometry.");
 return 0;
}
