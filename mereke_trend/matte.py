import sys,cv2,numpy as np,onnxruntime as ort
k=int(sys.argv[1]);N=269;q=68
o=ort.SessionOptions();o.intra_op_num_threads=1
s=ort.InferenceSession('m/rvm.onnx',o,providers=['CPUExecutionProvider'])
r=[np.zeros((1,1,1,1),np.float32)]*4
a=k*q;b=min(N,a+q)
for i in range(max(0,a-8),b):
    im=cv2.imread(f'f/{i+1:04d}.jpg')[:,:,::-1].astype(np.float32)/255
    im=cv2.resize(im,(720,1280),interpolation=cv2.INTER_AREA)
    out=s.run(None,{'src':im.transpose(2,0,1)[None],'r1i':r[0],'r2i':r[1],'r3i':r[2],'r4i':r[3],'downsample_ratio':np.array([.4],np.float32)})
    r=out[2:]
    if i>=a: cv2.imwrite(f'a/{i+1:04d}.png',(out[1][0,0]*255).astype(np.uint8))
