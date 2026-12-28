exec(open(__import__('os').path.join(__import__('os').path.expanduser('~'),'Documents','Zirah Richard I','rb.py'),encoding='utf-8').read())
import time
def maju(obj_,sampai,detik=45):
    s=bpy.context.scene; t0=time.time()
    while s.frame_current<sampai and time.time()-t0<detik: s.frame_set(s.frame_current+1)
    e=bpy.data.objects[obj_].evaluated_get(bpy.context.evaluated_depsgraph_get()).data; X=np.empty(len(e.vertices)*3); e.vertices.foreach_get('co',X); X=B2S(X.reshape(-1,3)); return {'bingkai':s.frame_current,'min':X.min(0).round(3).tolist(),'max':X.max(0).round(3).tolist(),'s':round(time.time()-t0,1)}
