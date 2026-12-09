"""Checks the generated rig, skin weights, and key poses in Blender background mode."""
import bpy
import math

scene=bpy.context.scene
mesh=next(o for o in scene.objects if o.name.startswith("CHARACTER") and o.type=="MESH")
rig=next(o for o in scene.objects if o.type=="ARMATURE")
assert len(rig.data.bones)>=20, f"Expected human rig; got {len(rig.data.bones)} bones"
assert len(mesh.vertex_groups)>=20, f"Expected weighted mesh; got {len(mesh.vertex_groups)} groups"
assert any(m.type=="ARMATURE" and m.object==rig for m in mesh.modifiers), "Mesh is not bound to rig"
assert len(mesh.data.materials)>=3, "Expected silver/red/orange material zones"
weighted=0
for v in mesh.data.vertices:
    weights=[g.weight for g in v.groups]
    assert weights, f"Vertex {v.index} has no skin weights"
    assert len(weights)<=4, f"Vertex {v.index} has {len(weights)} influences"
    assert abs(sum(weights)-1.0)<1e-4, f"Vertex {v.index} weights sum to {sum(weights)}"
    weighted+=1
frames=(1,13,25,37,49)
bounds=[]
for frame in frames:
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    evaluated=mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
    vertices=[evaluated.matrix_world @ v.co for v in evaluated.to_mesh().vertices]
    lo=tuple(min(v[i] for v in vertices) for i in range(3))
    hi=tuple(max(v[i] for v in vertices) for i in range(3))
    evaluated.to_mesh_clear()
    assert all(math.isfinite(x) for x in (*lo,*hi)), f"Non-finite bounds at frame {frame}"
    assert all(hi[i]-lo[i]>.05 for i in range(3)), f"Degenerate bounds at frame {frame}"
    bounds.append((frame,lo,hi))
    bar=next(o for o in scene.objects if o.name=="Barra olímpica")
    group_ids={g.name:g.index for g in mesh.vertex_groups}
    # Compare actual skinned hand vertices to the bar axis in the two viewable
    # dimensions. A close result catches IK-marker/palm offsets in the source.
    evaluated_mesh=mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
    temp=evaluated_mesh.to_mesh()
    for side in ("L","R"):
        group_index=group_ids["hand."+side]
        points=[evaluated_mesh.matrix_world @ temp.vertices[v.index].co for v in mesh.data.vertices if any(g.group==group_index and g.weight>.15 for g in v.groups)]
        distance=min(((p.y-bar.location.y)**2+(p.z-bar.location.z)**2)**.5 for p in points)
        print(f"frame {frame} hand {side}: distance to bar axis {distance:.3f} m")
        assert distance<.06, f"Hand {side} misses bar by {distance:.3f} m at frame {frame}"
    evaluated_mesh.to_mesh_clear()
print(f"OK: {weighted} weighted vertices; {len(rig.data.bones)} bones; {len(mesh.data.materials)} materials")
for frame,lo,hi in bounds:
    print(f"frame {frame}: bounds {tuple(round(x,3) for x in lo)} -> {tuple(round(x,3) for x in hi)}")
