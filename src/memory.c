/* ARM7TDMI freestanding helpers for compiler-emitted small struct copies. */
void *memcpy(void *d,const void*s,unsigned n){unsigned char*p=d;const unsigned char*q=s;for(unsigned i=0;i<n;i++)p[i]=q[i];return d;}
void *memset(void*d,int v,unsigned n){unsigned char*p=d;for(unsigned i=0;i<n;i++)p[i]=(unsigned char)v;return d;}
