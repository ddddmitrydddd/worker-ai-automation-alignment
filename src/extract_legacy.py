from thrift.protocol.TCompactProtocol import TCompactProtocol
from thrift.transport.TTransport import TMemoryBuffer
from thrift.Thrift import TType
import struct,ctypes as C, pandas as pd, numpy as np
from pathlib import Path
from thrift.protocol.TCompactProtocol import TCompactProtocol
from thrift.transport.TTransport import TMemoryBuffer
from thrift.Thrift import TType
from pathlib import Path
import struct

def read(p,t):
 if t==TType.STRUCT:
  d={};p.readStructBegin()
  while True:
   _,typ,i=p.readFieldBegin()
   if typ==TType.STOP:break
   d[i]=read(p,typ);p.readFieldEnd()
  p.readStructEnd();return d
 if t in (TType.LIST,TType.SET):
  typ,n=p.readListBegin();a=[read(p,typ) for _ in range(n)];p.readListEnd();return a
 return {TType.BOOL:p.readBool,TType.BYTE:p.readByte,TType.I16:p.readI16,TType.I32:p.readI32,TType.I64:p.readI64,TType.DOUBLE:p.readDouble,TType.STRING:p.readBinary}[t]()

lib=C.CDLL('libsnappy.so.1'); lib.snappy_uncompress.argtypes=[C.c_char_p,C.c_size_t,C.c_void_p,C.POINTER(C.c_size_t)]
def decompress(b,n):
 out=C.create_string_buffer(n); size=C.c_size_t(n); assert lib.snappy_uncompress(b,len(b),out,C.byref(size))==0 and size.value==n; return out.raw

def hybrid(b,w,n):
 pos=0; out=[]
 while len(out)<n:
  h=0;s=0
  while True:
   v=b[pos];pos+=1;h|=(v&127)<<s;s+=7
   if v<128:break
  assert h>0
  if h&1:
   k=(h>>1)*8; size=k*w//8; x=int.from_bytes(b[pos:pos+size],'little');pos+=size;mask=(1<<w)-1
   out.extend((x>>(i*w))&mask for i in range(k))
  else:
   size=(w+7)//8;x=int.from_bytes(b[pos:pos+size],'little');pos+=size;out.extend([x]*(h>>1))
 return out[:n]
def plain(b,t,n):
 if t==6:
  out=[];p=0
  for _ in range(n):
   k=struct.unpack_from('<I',b,p)[0];p+=4;out.append(b[p:p+k].decode());p+=k
  assert p==len(b);return out
 if t==0:return [(b[i//8]>>(i%8))&1 for i in range(n)]
 return np.frombuffer(b,dtype={2:'<i8',5:'<f8'}[t],count=n).tolist()
def decode(path,cols):
 data=Path(path).read_bytes();n=struct.unpack_from('<I',data,len(data)-8)[0];meta=read(TCompactProtocol(TMemoryBuffer(data[-8-n:-8])),TType.STRUCT);result={}
 for c in meta[4][0][1]:
  m=c[3];name=m[3][0].decode();t=m[1]
  if name not in cols:continue
  pos=m.get(11,m[9]);end=pos+m[7];out=[];dictionary=None
  while pos<end:
   buf=TMemoryBuffer(data[pos:min(pos+65536,end)]);h=read(TCompactProtocol(buf),TType.STRUCT);pos+=buf._buffer.tell();b=decompress(data[pos:pos+h[3]],h[2]);pos+=h[3]
   if h[1]==2:dictionary=plain(b,t,h[7][1]);continue
   assert h[1]==0,h
   ph=h[5];count=ph[1];assert ph[3]==3; k=struct.unpack_from('<I',b)[0];levels=hybrid(b[4:4+k],1,count);v=b[4+k:];nn=sum(levels)
   if ph[2] in (8,2):values=[dictionary[i] for i in hybrid(v[1:],v[0],nn)]
   else:assert ph[2]==0;values=plain(v,t,nn)
   it=iter(values);out.extend(next(it) if l else None for l in levels)
  assert pos==end and len(out)==meta[3],(name,pos,end,len(out));result[name]=out;print(name,len(out),sum(x is None for x in out),out[:3],flush=True)
 return pd.DataFrame(result)
if __name__=='__main__':
 p=Path(__file__).resolve().parents[1]; raw=p/'data/raw'; work=p/'data/work'; work.mkdir(exist_ok=True)
 a=decode(str(raw/'train-00000-of-00001.parquet'),['task_id','tool_id','mcp_id','match_quality','cosine_similarity']);a.to_csv(work/'17_matches.csv.gz',index=False);print(a.match_quality.value_counts(dropna=False));print('unique tasks/tools/servers',a.task_id.nunique(),a.tool_id.nunique(),a.mcp_id.nunique())
 b=decode(str(raw/'ate_tasks.parquet'),['task_id','task_text','soc_code','software_performable','sfi_score']);b.to_csv(work/'17_tasks.csv.gz',index=False)
