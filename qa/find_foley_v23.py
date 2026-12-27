"""Locate matching passages in the supplied audio. No external soundtrack."""
from pathlib import Path
import numpy as np,subprocess,json
from scipy.signal import correlate,find_peaks,resample_poly
P=Path(__file__).resolve().parent.parent;sr=16384
raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(P.parent/'reference/videoplayback.mp4'),'-vn','-ar',str(sr),'-ac','2','-f','s16le','-'])
st=np.frombuffer(raw,'<i2').reshape(-1,2).astype(np.float32)
a=st.mean(1);al=resample_poly(a,1,4);R=sr//4
def match(t,d,flank=.35):
 # Use pre- and post-event flank separately, preserving gap.
 x0=round((t-flank)*R);x1=round(t*R);x2=round((t+d)*R);x3=round((t+d+flank)*R);q=al[x0:x3]
 m=np.zeros(len(q),np.float32);m[:x1-x0]=1;m[x2-x0:]=1
 n=len(q)
 cc=correlate(al,q*m,mode='valid',method='fft')
 pp=correlate(al*al,m,mode='valid',method='fft')
 cc=cc/np.sqrt(np.maximum(pp*np.sum(q*q*m),1e-8))
 cc[max(0,x0-2*R):x0+2*R]=0;cc[:110*R]=0;cc[365*R:]=0
 pk,_=find_peaks(cc,distance=int(.20*R));pk=sorted(pk,key=lambda i:cc[i],reverse=True)[:8]
 out=[]
 for k in pk:
  off=(k-x0)/R
  # Fine alignment over entire event flank at native rate.
  ii=round((t-flank)*sr);jj=round((t+d+flank)*sr);x=a[ii:jj];mask=np.zeros(len(x),np.float32);mask[:round(flank*sr)]=1;mask[-round(flank*sr):]=1
  at=round(ii+off*sr);pad=32;y=a[at-pad:at+len(x)+pad]
  cs=correlate(y,x*mask,mode='valid',method='fft');ps=correlate(y*y,mask,mode='valid',method='fft');s=cs/np.sqrt(np.maximum(ps*np.sum(x*x*mask),1e-8));j=int(s.argmax());offset=(at-pad+j-ii)/sr
  y=y[j:j+len(x)]
  gain=float(np.dot(x*mask,y)/max(np.dot(y*mask,y),1));r=x-gain*y
  a0=round(flank*sr);a1=len(x)-a0
  def corr(q,w):return float(np.dot(q,w)/max(np.linalg.norm(q)*np.linalg.norm(w),1))
  def rms(q):return float(np.sqrt(np.mean(q*q)))
  out.append(dict(offset=offset,donor=t+offset,score=float(s[j]),before=corr(x[:a0],y[:a0]),after=corr(x[a1:],y[a1:]),res_event=rms(r[a0:a1]),res_before=rms(r[:a0]),res_after=rms(r[a1:]),gain=gain))
 return out
events=[('sword1',158.20,.26),('sword2',161.30,.26),('sword3',161.43,.30),('checkpoint',205.05,.60),('checkpoint2',206.05,.6),('water-rise',257.17,.75),('water-impact',259.2,.65),('companion',272.5,.4),('gem',157.30,.26),('orb',156.38,.36)]
report={}
for name,t,d in events:
 matches=match(t,d);report[name]=dict(t=t,duration=d,matches=matches);print(name,t,d,[(round(x['donor'],4),round(x['score'],3),round(x['before'],3),round(x['after'],3),round(x['res_event']),round(x['res_before']),round(x['res_after'])) for x in matches[:5]],flush=True)
(P/'qa/foley-v23/matches.json').write_text(json.dumps(report,indent=2))
