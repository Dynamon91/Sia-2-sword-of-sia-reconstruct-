"""Remove baked-in recorder overlay without retaining a black rectangular mask.
Only unoccluded source pixels are sampled; missing pixels are a deterministic
spatial continuation from source boundaries, NOT confirmed original artwork.
Unoccluded pixels remain unchanged. No external/generated assets.
"""
import numpy as np
from scipy.ndimage import distance_transform_edt, gaussian_filter
MASK=np.zeros((160,240),dtype=bool)
MASK[:13]=True
MASK[13:32,206:]=True
_,nearest=distance_transform_edt(MASK,return_indices=True)
def fill_overlay(a):
 a=np.asarray(a,dtype=np.uint8)
 assert a.shape==(160,240,3)
 out=a.copy()
 # Start with nearest *exposed* source pixel, never sample the recorder.
 vals=a[nearest[0],nearest[1]]
 out[MASK]=vals[MASK]
 # Smooth only the recovered area with constrained boundary pixels.
 # Gaussian mixing removes nearest-neighbor ridges while keeping observed
 # RGB exact. Interior samples are inferred from the same image, not art.
 f=out[:34].astype(np.float32)
 m=MASK[:34]
 for sigma in (1.25,2.25,2.25):
  q=gaussian_filter(f,sigma=(sigma,sigma,0),mode='nearest')
  f[m]=q[m]
 out[:34][m]=np.clip(np.round(f[m]),0,255).astype(np.uint8)
 assert np.array_equal(out[~MASK],a[~MASK])
 return out
