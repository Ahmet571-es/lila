import onnxruntime as ort,numpy as np,cv2,sys,time,os
so=ort.SessionOptions(); so.enable_cpu_mem_arena=False; so.intra_op_num_threads=2
S=ort.InferenceSession('model/ormbg.onnx',so,providers=['CPUExecutionProvider']); I=S.get_inputs()[0]; print(I.name,I.shape)
def net(rgb):
    h,w=rgb.shape[:2]; x=cv2.resize(rgb,(1024,1024),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    y=S.run(None,{I.name:x.transpose(2,0,1)[None]})[0]; y=np.squeeze(y); y=(y-y.min())/(y.max()-y.min()+1e-6)
    return cv2.resize(y,(w,h),interpolation=cv2.INTER_LINEAR)
def zemin(im):
    # kenar piksellerinden 2. derece yuzey
    h,w=im.shape[:2]; yy,xx=np.mgrid[0:h:16,0:w:16]; p=im[::16,::16].astype(np.float32)
    m=(xx<w*.07)|(xx>w*.93)|(yy<h*.03)
    X=xx/w-.5; Y=yy/h-.5; F=np.stack([np.ones_like(X),X,Y,X*Y,X*X,Y*Y],-1)
    A=F[m]; out=[]; ok=np.ones(len(A),bool)
    for _ in range(4):
        c,_r,_a,_b=np.linalg.lstsq(A[ok],p[m][ok],rcond=None); r=np.abs(A@c-p[m]).max(1); ok=r<max(6,2.5*np.median(r))
    yy,xx=np.mgrid[0:h,0:w]; X=xx/w-.5; Y=yy/h-.5; F=np.stack([np.ones_like(X),X,Y,X*Y,X*X,Y*Y],-1)
    return (F@c).astype(np.float32)
if __name__=='__main__':
    for f in sys.argv[1:]:
        t=time.time(); im=cv2.imread(f); a=net(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)); t1=time.time()-t
        B=zemin(im); d=np.abs(im.astype(np.float32)-B).max(2); n=os.path.basename(f)
        print(n,round(t1,1),'bg',B[10,10].round(),B[-10,10].round(),'gurultu',np.percentile(d[:200,:200],[50,95,99.5]).round(1))
        cv2.imwrite('mat/n_'+n,(a*255).astype(np.uint8)); cv2.imwrite('mat/d_'+n,(d*4).clip(0,255).astype(np.uint8))
