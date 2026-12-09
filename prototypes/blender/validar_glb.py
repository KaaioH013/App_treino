"""Dependency-free structural checks for a binary glTF 2.0 file."""
import json
import struct
import sys
from pathlib import Path

path=Path(sys.argv[1] if len(sys.argv)>1 else "assets/character/personagem_supino_v01.glb")
data=path.read_bytes()
assert data[:4]==b"glTF", "Missing GLB magic"
version,total=struct.unpack_from("<II",data,4)
assert version==2 and total==len(data), f"Invalid GLB header: version={version}, total={total}"
json_len,chunk_type=struct.unpack_from("<II",data,12)
assert chunk_type==0x4E4F534A, "First GLB chunk is not JSON"
gltf=json.loads(data[20:20+json_len].decode("utf-8").rstrip(" \t\r\n\0"))
assert gltf.get("asset",{}).get("version")=="2.0"
assert gltf.get("skins"), "No glTF skin/rig found"
assert len(gltf.get("animations",[]))>=2, "No character/equipment animation found"
assert any("JOINTS_0" in p.get("attributes",{}) and "WEIGHTS_0" in p.get("attributes",{}) for m in gltf.get("meshes",[]) for p in m.get("primitives",[])), "No skinned mesh attributes"
assert any("POSITION" in p.get("attributes",{}) for m in gltf.get("meshes",[]) for p in m.get("primitives",[])), "No mesh positions"
print(f"OK: {path} | {len(data):,} bytes | {len(gltf.get('nodes',[]))} nodes | {len(gltf.get('skins',[]))} skins | {len(gltf.get('animations',[]))} animation clips")
