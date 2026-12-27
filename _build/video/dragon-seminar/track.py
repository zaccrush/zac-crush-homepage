import cv2,sys,json,numpy as np,onnxruntime as ort,time
R=json.load(open('regions.json'))
o=ort.SessionOptions(); o.intra_op_num_threads=2; S=ort.InferenceSession('yolo11s.onnx',o); nm=S.get_inputs()[0].name
TK={l.split()[0]:(l.split()[1],float(l.split()[2]),float(l.split()[3])) for l in open('takes.tsv')}
def det(f):
    im=np.full((640,640,3),114,np.uint8); im[140:500]=cv2.resize(f,(640,360),interpolation=cv2.INTER_AREA)
    p=S.run(None,{nm:(im[:,:,::-1].transpose(2,0,1)[None]/255).astype(np.float32)})[0][0]; c=p[4]; k=c>.3; b=p[:4,k]; c=c[k]
    x=(b[0]-b[2]/2)*3; y=(b[1]-b[3]/2-140)*3; w=b[2]*3; h=b[3]*3
    i=cv2.dnn.NMSBoxes(np.stack([x,y,w,h],1).tolist(),c.tolist(),.3,.6); return [[float(x[j]),float(y[j]),float(x[j]+w[j]),float(y[j]+h[j])] for j in np.array(i).flatten()]
for k in sys.argv[1:]:
    t0=time.time(); x0,x1,y0,y1=R[k]; n,a,b=TK[k]; c=cv2.VideoCapture(f'src/{n}.mov'); c.set(cv2.CAP_PROP_POS_MSEC,a*1000); N=int((b-a)*30); i=0; out=[]
    while i<N and c.grab():
        if i%8==0:
            ok,f=c.retrieve(); f=cv2.resize(f,(1920,1080),interpolation=cv2.INTER_AREA) if f.shape[1]!=1920 else f; r=det(f)
            s=[[round(v) for v in b] for b in r if x0<(b[0]+b[2])/2<x1 and y0<b[3]<=y1 and (b[3]-b[1])*(b[2]-b[0])>14000]
            g=cv2.cvtColor(f[300:1000:2,400:1500:2],cv2.COLOR_BGR2GRAY); out.append([i/30,s,round(float(cv2.Laplacian(g,cv2.CV_64F).var()),1)])
        i+=1
    json.dump(out,open(f'mz/{k}.trk.json','w')); n=[len(q[1]) for q in out]; sh=np.array([q[2] for q in out])
    print(k,i,'frames',round(time.time()-t0),'s; people',np.bincount(n),'sharp',np.median(sh),'soft at',[round(q[0],1) for q in out if q[2]<.6*np.median(sh)][:40],flush=True)
