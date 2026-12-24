import glob,struct,zlib,re,csv,io
from pathlib import Path
for file in glob.glob('cache/Dgroup*'):
 raw=Path(file).read_bytes();n=0
 while raw.startswith(b'PK\x03\x04') and len(raw)>76:
  a,b=struct.unpack_from('<HH',raw,26);name=raw[30:30+a].decode();z=zlib.decompressobj(-15)
  data=z.decompress(raw[30+a+b:]);rest=z.unused_data
  if not z.eof or len(rest)<16:break
  magic,crc,size,ulen=struct.unpack_from('<4I',rest)
  assert magic==0x08074b50 and crc==zlib.crc32(data) and len(data)==ulen
  id=re.search(r'\d{19}',name)[0]
  assert {i['source_id'] for i in csv.DictReader(io.StringIO(data.decode()))}=={id}
  Path('cache/Dref'+id).write_bytes(data);n+=1;raw=rest[16:]
 print(file,n)
