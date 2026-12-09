"""Build, rig, animate, render and export the anatomical bench-press character.

Run from the repository root with Blender 4.3 or newer:
  blender -b -t 4 --python prototypes/blender/gerar_personagem_anatomico.py

The source mesh is the CC0 Human Muscle Figure GLB recorded in
assets/character/SOURCE_AND_LICENSES.md. The exercise motion is a visual
prototype, not a biomechanical or coaching validation.
"""
from array import array
from pathlib import Path
import math
import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "assets" / "character"
SOURCE = OUT / "source" / "human-muscle-figure-cc0.glb"
OUT.mkdir(parents=True, exist_ok=True)
if not SOURCE.exists():
    raise FileNotFoundError(f"Modelo CC0 não encontrado: {SOURCE}")

# Fresh, repeatable scene.
bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)
bpy.ops.import_scene.gltf(filepath=str(SOURCE))
mesh = next(o for o in bpy.context.scene.objects if o.type == "MESH")
mesh.name = "CHARACTER | Anatomia muscular CC0"
mesh.data.name = "Anatomia muscular | malha contínua"
bpy.ops.object.select_all(action="DESELECT")
mesh.select_set(True)
bpy.context.view_layer.objects.active = mesh
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
mesh.location = (0, 0, 0)
coords = [v.co for v in mesh.data.vertices]
min_z = min(v.z for v in coords)
max_z = max(v.z for v in coords)
height = max_z - min_z
xmax = max(abs(v.x) for v in coords)
z = lambda f: min_z + height*f
x = lambda f: xmax*f

# Re-map the supplied anatomy texture to the project's silver/red/orange palette
# while preserving its painted fibers and tendon detail.
source_mat = mesh.data.materials[0]
tex_node = next(n for n in source_mat.node_tree.nodes if n.type == "TEX_IMAGE" and n.image and n.image.name == "diffuse")
src_img = tex_node.image
src = array("f", [0.0]) * (src_img.size[0] * src_img.size[1] * 4)
src_img.pixels.foreach_get(src)
tex_width, tex_height = src_img.size[:]
variants = {}
for name, tint in (("silver", (.58,.63,.70)), ("target_red", (.98,.085,.065)), ("secondary_orange", (.98,.34,.045))):
    pix = array("f", [0.0]) * len(src)
    for i in range(0, len(src), 4):
        lum = max(0.0, min(1.0, .26*src[i] + .67*src[i+1] + .07*src[i+2]))
        detail = .24 + .76*lum
        pix[i] = min(1.0, detail*tint[0])
        pix[i+1] = min(1.0, detail*tint[1])
        pix[i+2] = min(1.0, detail*tint[2])
        pix[i+3] = src[i+3]
    image = bpy.data.images.new("Anatomia | textura " + name, tex_width, tex_height, alpha=False)
    image.pixels.foreach_set(pix)
    image.filepath_raw = str(OUT / ("texture_" + name + ".jpg"))
    image.file_format = "JPEG"
    image.save()
    variants[name] = image

materials = {}
for name, image in variants.items():
    mat = source_mat.copy()
    mat.name = {"silver":"Anatomia | prata", "target_red":"Alvo | vermelho", "secondary_orange":"Sinergistas | laranja"}[name]
    tex = next(n for n in mat.node_tree.nodes if n.type == "TEX_IMAGE" and n.image and n.image.name == "diffuse")
    tex.image = image
    materials[name] = mat
mesh.data.materials.clear()
for mat in materials.values():
    mesh.data.materials.append(mat)
for poly in mesh.data.polygons:
    c = poly.center
    ax = abs(c.x)
    # Approximate visible muscle zones on this source mesh. These are art
    # direction masks, not clinically verified muscle boundaries.
    pectoral = c.y < -.025 and z(.63) < c.z < z(.75) and .045 < ax < .28
    deltoid_biceps = c.y < -.005 and z(.50) < c.z < z(.76) and .29 < ax < .47
    triceps = c.y > .005 and z(.52) < c.z < z(.75) and .30 < ax < .47
    if pectoral:
        poly.material_index = 1
    elif deltoid_biceps or triceps:
        poly.material_index = 2
    else:
        poly.material_index = 0
    poly.use_smooth = True

# Derive reusable bone landmarks from the imported mesh dimensions.
bpy.ops.object.armature_add(enter_editmode=True, location=(0,0,0))
rig = bpy.context.object
rig.name = "RIG | Anatomia humana"
rig.data.name = "Esqueleto | supino reutilizável"
edit = rig.data.edit_bones
edit.remove(edit[0])
def add_bone(name, head, tail, parent=None, connected=False):
    b = edit.new(name)
    b.head, b.tail = head, tail
    b.parent = edit.get(parent) if parent else None
    b.use_connect = connected
    return b

add_bone("root", (0,0,z(.39)), (0,0,z(.50)))
add_bone("pelvis", (0,0,z(.42)), (0,0,z(.53)), "root")
add_bone("spine", (0,0,z(.48)), (0,0,z(.64)), "pelvis")
add_bone("chest", (0,0,z(.64)), (0,0,z(.76)), "spine", True)
add_bone("neck", (0,0,z(.76)), (0,0,z(.84)), "chest", True)
add_bone("head", (0,0,z(.84)), (0,0,z(.99)), "neck", True)
for side, s in (("L",-1),("R",1)):
    sh=(s*x(.53),0,z(.74)); el=(s*x(.76),0,z(.54)); wr=(s*x(.92),-.01,z(.36)); palm=(s*x(.94),-.02,z(.30))
    add_bone("clavicle."+side, (0,0,z(.74)), sh, "chest")
    add_bone("upper_arm."+side, sh, el, "clavicle."+side, True)
    add_bone("forearm."+side, el, wr, "upper_arm."+side, True)
    add_bone("hand."+side, wr, palm, "forearm."+side, True)
    hip=(s*x(.28),0,z(.43)); knee=(s*x(.34),0,z(.25)); ankle=(s*x(.34),0,z(.055)); toe=(s*x(.34),-.10,z(.025))
    add_bone("thigh."+side, hip, knee, "pelvis")
    add_bone("shin."+side, knee, ankle, "thigh."+side, True)
    add_bone("foot."+side, ankle, toe, "shin."+side, True)
bpy.ops.object.mode_set(mode="OBJECT")

# Bind the single continuous mesh. Heat weighting is attempted first, then
# replaced with deterministic nearest-bone weights because this source mesh
# contains narrow tendon and finger regions that can defeat Blender's heat solve.
bpy.ops.object.select_all(action="DESELECT")
mesh.select_set(True)
rig.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type="ARMATURE_AUTO")
for g in list(mesh.vertex_groups):
    mesh.vertex_groups.remove(g)
groups={b.name:mesh.vertex_groups.new(name=b.name) for b in rig.data.bones if b.use_deform}
bones=[(b.name,Vector(b.head_local),Vector(b.tail_local)) for b in rig.data.bones if b.use_deform]
def distance_sq(p,a,b):
    ab=b-a
    t=max(0.0,min(1.0,(p-a).dot(ab)/max(ab.length_squared,1e-9)))
    return (p-(a+ab*t)).length_squared
for vertex in mesh.data.vertices:
    ranked=sorted((distance_sq(vertex.co,a,b),name) for name,a,b in bones)[:4]
    d0=math.sqrt(ranked[0][0])
    raw=[(math.exp(-(math.sqrt(d)-d0)/.065),name) for d,name in ranked]
    total=sum(w for w,_ in raw) or 1.0
    accepted=[(weight,name) for weight,name in raw if weight/total>.025]
    accepted_total=sum(weight for weight,_ in accepted) or 1.0
    for weight,name in accepted:
        groups[name].add([vertex.index],weight/accepted_total,"REPLACE")
arm_mod=next((m for m in mesh.modifiers if m.type=="ARMATURE"),None)
if arm_mod is None:
    arm_mod=mesh.modifiers.new("Rig | deformação humana","ARMATURE")
arm_mod.object=rig
arm_mod.use_deform_preserve_volume=True

# Render materials and scene equipment.
def simple_mat(name, color, metallic=0, rough=.5):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value=(*color,1); bs.inputs["Metallic"].default_value=metallic; bs.inputs["Roughness"].default_value=rough
    return m
STEEL=simple_mat("Equipamento | aço escovado",(.26,.31,.38),.78,.25)
RUBBER=simple_mat("Anilhas | borracha",(.018,.023,.032),.02,.55)
PAD=simple_mat("Banco | estofado grafite",(.045,.055,.07),.0,.65)
FLOOR=simple_mat("Estúdio | fundo carvão",(.007,.009,.014),.0,.85)
def cube(name, loc, dims, mat, bevel=.03):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.dimensions=dims
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(mat)
    if bevel:
        b=o.modifiers.new("Arestas arredondadas","BEVEL"); b.width=bevel; b.segments=3
        o.modifiers.new("Normais ponderadas","WEIGHTED_NORMAL")
    return o
def cylinder(name, loc, radius, depth, mat, axis="Z"):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=radius,depth=depth,location=loc)
    o=bpy.context.object; o.name=name
    if axis=="X": o.rotation_euler[1]=math.pi/2
    elif axis=="Y": o.rotation_euler[0]=math.pi/2
    o.data.materials.append(mat); b=o.modifiers.new("Chanfro","BEVEL"); b.width=.01; b.segments=2
    o.modifiers.new("Normais ponderadas","WEIGHTED_NORMAL")
    return o

# Full-height static anatomy renders are captured before changing the rig pose.
scene=bpy.context.scene
bpy.ops.object.camera_add(location=(2.8,-4.8,2.35)); cam=bpy.context.object; cam.name="Camera | 3-4"
scene.camera=cam
def point_at(o, p): o.rotation_euler=(Vector(p)-o.location).to_track_quat("-Z","Y").to_euler()
point_at(cam,(0,0,z(.50))); cam.data.type="ORTHO"; cam.data.ortho_scale=2.2
def area(name, loc, power, color, size):
    bpy.ops.object.light_add(type="AREA",location=loc); l=bpy.context.object; l.name=name; l.data.energy=power; l.data.color=color; l.data.shape="DISK"; l.data.size=size; point_at(l,(0,0,z(.53)))
area("Key | softbox",(1,-4,4),1100,(.80,.87,1),4)
area("Fill | cool",(-4,-2,2),600,(.55,.68,1),3.5)
area("Rim | warm",(1,3,3),1300,(1,.32,.14),3)
bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.015)); ground=bpy.context.object; ground.name="Piso | estúdio"; ground.data.materials.append(FLOOR)
scene.render.engine="BLENDER_EEVEE_NEXT"; scene.eevee.taa_render_samples=32
scene.render.resolution_x=900; scene.render.resolution_y=1200; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="PNG"; scene.view_settings.view_transform="AgX"; scene.world.color=(.009,.011,.016)

# Keep only the body visible for the static inspection renders.
for o in list(scene.objects):
    if o not in {mesh,rig,cam} and o.type not in {"LIGHT"}:
        o.hide_render=True
scene.render.filepath=str(OUT/"anatomia_frontal.png")
cam.location=(0,-5.2,z(.52)); point_at(cam,(0,0,z(.50))); bpy.ops.render.render(write_still=True)
scene.render.filepath=str(OUT/"anatomia_3-4.png")
cam.location=(2.8,-4.8,z(.54)); point_at(cam,(0,0,z(.50))); bpy.ops.render.render(write_still=True)

# Bench and Olympic bar. Body is rotated into a supine position around the pelvis.
rig.location.z = .72
for o in scene.objects: o.hide_render=False
bench_top=.42
cube("Banco | almofada",(0,-.02,bench_top),(.62,1.72,.16),PAD,.07)
for yy in (-.48,.52):
    cube("Banco | coluna",(0,yy,.24),(.15,.14,.38),STEEL,.025)
    cube("Banco | base",(0,yy,.075),(.56,.16,.10),STEEL,.02)
bar_y=.66
for xx in (-.72,.72):
    cube("Suporte | coluna",(xx,bar_y,1.10),(.10,.12,1.10),STEEL,.02)
    cylinder("Suporte | gancho",(xx,bar_y,1.32),.065,.22,STEEL,"Y")
bar=cylinder("Barra olímpica",(0,bar_y,1.12),.032,1.95,STEEL,"X")
plates=[]
for xx in (-.79,.79):
    plates.append(cylinder("Anilha",(xx,bar_y,1.12),.205,.11,RUBBER,"X"))
    plates.append(cylinder("Aro de anilha",(xx,bar_y,1.12),.211,.016,STEEL,"X"))

scene.frame_start=1; scene.frame_end=49; scene.render.fps=24
root=rig.pose.bones["root"]; root.rotation_mode="XYZ"
ik_targets={}
for side,sign in (("L",-1),("R",1)):
    target=bpy.data.objects.new("IK target | mão "+side,None)
    scene.collection.objects.link(target)
    target.empty_display_type="SPHERE"
    target.empty_display_size=.035
    target.hide_render=True
    ik=rig.pose.bones["forearm."+side].constraints.new("IK")
    ik.name="IK | mão acompanha a barra"
    ik.target=target
    ik.chain_count=2
    ik.use_stretch=False
    ik_targets[side]=(target,sign)
for frame in (1,13,25,37,49):
    scene.frame_set(frame)
    root.rotation_euler=(-math.pi/2,0,0)
    root.keyframe_insert(data_path="rotation_euler",frame=frame,group="Corpo | posição supina")
    # Controlled lockout -> chest touch -> return. Both hands remain attached
    # to the moving bar by keyed IK targets, instead of approximate joint angles.
    target_height={1:1.27,13:1.10,25:.93,37:1.10,49:1.27}[frame]
    for target,sign in ik_targets.values():
        target.location=(sign*.42,bar_y,target_height)
        target.keyframe_insert(data_path="location",frame=frame,group="Mãos | contato com a barra")
    # Align the bar to the evaluated palm mesh for this pose. Source hand-bone
    # tails are offset from the visible palms, so a bone-only target leaves a gap.
    bpy.context.view_layer.update()
    depsgraph=bpy.context.evaluated_depsgraph_get()
    evaluated_mesh=mesh.evaluated_get(depsgraph)
    temp_mesh=evaluated_mesh.to_mesh()
    hand_indices={g.name:g.index for g in mesh.vertex_groups}
    palm_points=[]
    for side in ("L","R"):
        index=hand_indices["hand."+side]
        palm_points.extend(evaluated_mesh.matrix_world @ temp_mesh.vertices[v.index].co
                           for v in mesh.data.vertices
                           if any(g.group==index and g.weight>.15 for g in v.groups))
    evaluated_mesh.to_mesh_clear()
    bar_y=sum(p.y for p in palm_points)/len(palm_points)
    zbar=sum(p.z for p in palm_points)/len(palm_points)
    bar.location.y=bar_y; bar.location.z=zbar
    bar.keyframe_insert(data_path="location",frame=frame,group="Barra | trajetória")
    for p in plates:
        p.location.y=bar_y; p.location.z=zbar
        p.keyframe_insert(data_path="location",frame=frame,group="Barra | trajetória")
scene.frame_set(1)
for action_owner in (rig,bar,*[x[0] for x in ik_targets.values()]):
    action=action_owner.animation_data.action if action_owner.animation_data else None
    if action:
        for fc in action.fcurves:
            for key in fc.keyframe_points:
                key.interpolation="BEZIER"; key.handle_left_type="AUTO_CLAMPED"; key.handle_right_type="AUTO_CLAMPED"
for p in plates:
    if p.animation_data and p.animation_data.action:
        for fc in p.animation_data.action.fcurves:
            for key in fc.keyframe_points:
                key.interpolation="BEZIER"; key.handle_left_type="AUTO_CLAMPED"; key.handle_right_type="AUTO_CLAMPED"

cam.location=(3.3,-4.4,2.55); point_at(cam,(0,-.10,.88)); cam.data.ortho_scale=2.65
scene.render.resolution_x=1000; scene.render.resolution_y=900
scene.render.filepath=str(OUT/"supino_preview.png")
bpy.context.scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/"personagem_supino_v01.blend"))
bpy.ops.render.render(write_still=True)
scene.frame_set(25)
scene.render.filepath=str(OUT/"supino_base.png")
bpy.ops.render.render(write_still=True)
scene.frame_set(1)

# Export only the visible character, rig and bench assembly; no cameras/lights.
bpy.ops.object.select_all(action="DESELECT")
export_objects=[mesh,rig]+[o for o in scene.objects if o.type=="MESH" and o.name.startswith(("Banco","Suporte","Barra","Anilha","Aro de anilha"))]
for o in export_objects: o.select_set(True)
bpy.context.view_layer.objects.active=rig
bpy.ops.export_scene.gltf(filepath=str(OUT/"personagem_supino_v01.glb"),export_format="GLB",use_selection=True,export_animations=True,export_skins=True,export_yup=True)
print("OK: renders estáticos, rig, loop de supino e GLB exportados para",OUT)
