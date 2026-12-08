import bpy
import math
from mathutils import Vector

# Blender CLI:
# blender -b -t 4 --python gerar_personagem_anatomico.py
# Output: personagem_anatomico_v01.blend and personagem_anatomico_v01.png

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

def material(name, color, metallic=0.0, roughness=0.42):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(*color,1); bs.inputs['Metallic'].default_value=metallic; bs.inputs['Roughness'].default_value=roughness
    return m
MAT_BODY=material('Anatomia | grafite perolado',(0.48,0.52,0.57),0.22,0.3)
MAT_CHEST=material('Músculos alvo | vermelho',(0.72,0.055,0.065),0.12,0.34)
MAT_SECONDARY=material('Músculos secundários | laranja',(0.95,0.27,0.055),0.08,0.38)
MAT_SHORTS=material('Shorts | preto fosco',(0.018,0.022,0.03),0.05,0.62)
MAT_EYE=material('Olhos | carvão',(0.012,0.014,0.018),0,0.22)
MAT_FLOOR=material('Fundo | carvão',(0.012,0.014,0.02),0,0.8)

def smooth(o):
    if o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
def ellipsoid(name,loc,scale,mat,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.rotation_euler=rot; o.data.materials.append(mat); smooth(o)
    sub=o.modifiers.new('Superfície orgânica','SUBSURF'); sub.levels=1; sub.render_levels=1
    return o
def capsule(name,a,b,radius,mat,depth_scale=1.0):
    A,B=Vector(a),Vector(b); d=B-A; mid=(A+B)*0.5
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=32,location=mid)
    o=bpy.context.object; o.name=name; o.scale=(radius,d.length*0.57,radius*depth_scale)
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((0,1,0)).rotation_difference(d.normalized())
    o.data.materials.append(mat); smooth(o); sub=o.modifiers.new('Volume muscular suave','SUBSURF'); sub.levels=1; sub.render_levels=1
    return o

# Character faces camera at -Y; X is left/right, Z is vertical.
ellipsoid('Pelvis',(0,0.02,3.12),(0.48,0.31,0.38),MAT_BODY)
ellipsoid('Abdômen central',(0,-0.015,3.72),(0.39,0.285,0.62),MAT_BODY)
ellipsoid('Caixa torácica',(0,0.015,4.38),(0.66,0.34,0.58),MAT_BODY)
ellipsoid('Peitoral esquerdo',(-0.325,-0.285,4.47),(0.34,0.15,0.255),MAT_CHEST,(0,-0.08,-0.08))
ellipsoid('Peitoral direito',(0.325,-0.285,4.47),(0.34,0.15,0.255),MAT_CHEST,(0,0.08,0.08))
ellipsoid('Oblíquo esquerdo',(-0.37,-0.19,3.77),(0.16,0.16,0.43),MAT_BODY,(0,-0.12,-0.12))
ellipsoid('Oblíquo direito',(0.37,-0.19,3.77),(0.16,0.16,0.43),MAT_BODY,(0,0.12,0.12))
for row,z in enumerate((4.08,3.83,3.58)):
    for side in (-1,1): ellipsoid(f'Reto abdominal {row+1} {side}',(side*0.115,-0.286,z),(0.105,0.055,0.105),MAT_BODY)
ellipsoid('Pescoço',(0,0.015,5.02),(0.205,0.205,0.30),MAT_BODY)
ellipsoid('Cabeça',(0,-0.005,5.48),(0.31,0.30,0.405),MAT_BODY)
ellipsoid('Mandíbula',(0,-0.17,5.29),(0.235,0.17,0.17),MAT_BODY)
for s in (-1,1):
    ellipsoid(f'Olho {s}',(s*0.115,-0.285,5.53),(0.035,0.022,0.024),MAT_EYE)
    ellipsoid(f'Orelha {s}',(s*0.305,-0.005,5.46),(0.055,0.075,0.105),MAT_BODY)

for s,label in ((-1,'E'),(1,'D')):
    shoulder=(s*0.67,0,4.61); elbow=(s*0.94,-0.005,3.94); wrist=(s*0.91,-0.10,3.34)
    ellipsoid(f'Deltoide {label}',(s*0.68,-0.005,4.58),(0.29,0.285,0.32),MAT_BODY,(0,s*0.12,s*0.12))
    capsule(f'Braço superior {label}',shoulder,elbow,0.205,MAT_BODY,0.92)
    ellipsoid(f'Bíceps {label}',(s*0.83,-0.205,4.20),(0.145,0.125,0.29),MAT_SECONDARY,(0,s*0.15,s*0.12))
    ellipsoid(f'Tríceps {label}',(s*0.89,0.15,4.20),(0.15,0.13,0.32),MAT_SECONDARY,(0,s*0.12,s*0.12))
    ellipsoid(f'Cotovelo {label}',elbow,(0.13,0.13,0.14),MAT_BODY)
    capsule(f'Antebraço {label}',elbow,wrist,0.145,MAT_BODY,0.9)
    ellipsoid(f'Flexores antebraço {label}',(s*0.94,-0.13,3.62),(0.13,0.105,0.24),MAT_BODY)
    ellipsoid(f'Mão {label}',(s*0.91,-0.12,3.27),(0.13,0.075,0.16),MAT_BODY)
    for finger in range(4):
        x=s*(0.82+finger*0.055); capsule(f'Dedo {label} {finger}',(x,-0.17,3.24),(x,-0.18,3.12),0.025,MAT_BODY,0.9)
    capsule(f'Polegar {label}',(s*0.80,-0.14,3.30),(s*0.75,-0.19,3.22),0.035,MAT_BODY)

ellipsoid('Shorts',(0,0.045,2.98),(0.51,0.34,0.40),MAT_SHORTS)
for s,label in ((-1,'E'),(1,'D')):
    knee=(s*0.34,-0.005,1.66); ankle=(s*0.35,-0.025,0.48)
    ellipsoid(f'Quadril {label}',(s*0.29,0.015,2.86),(0.30,0.30,0.36),MAT_BODY)
    capsule(f'Quadríceps {label}',(s*0.29,-0.12,2.75),(s*0.34,-0.10,1.88),0.245,MAT_BODY,0.92)
    ellipsoid(f'Vasto lateral {label}',(s*0.43,-0.17,2.38),(0.15,0.14,0.38),MAT_BODY,(0,s*0.08,s*0.05))
    ellipsoid(f'Joelho {label}',knee,(0.18,0.18,0.19),MAT_BODY)
    capsule(f'Panturrilha {label}',(s*0.34,0.04,1.57),(s*0.35,0.08,0.66),0.17,MAT_BODY,0.92)
    ellipsoid(f'Gastrocnêmio {label}',(s*0.35,0.12,1.22),(0.16,0.17,0.32),MAT_BODY)
    ellipsoid(f'Tornozelo {label}',ankle,(0.105,0.12,0.13),MAT_BODY)
    ellipsoid(f'Pé {label}',(s*0.35,-0.20,0.20),(0.17,0.34,0.12),MAT_BODY)

bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,0)); floor=bpy.context.object; floor.name='Piso infinito'; floor.data.materials.append(MAT_FLOOR)
bpy.ops.object.camera_add(location=(7.8,-12.8,5.4)); cam=bpy.context.object; cam.name='Camera | personagem 3-4'
target=Vector((0,0,2.85)); cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler(); cam.data.lens=58; bpy.context.scene.camera=cam
def area_light(name,loc,energy,color,size,target=(0,0,3)):
    bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.name=name; l.data.energy=energy; l.data.color=color; l.data.shape='DISK'; l.data.size=size
    l.rotation_euler=(Vector(target)-l.location).to_track_quat('-Z','Y').to_euler()
area_light('Key | softbox',(2,-7,9),1050,(0.82,0.88,1),5)
area_light('Fill | frontal',(-6,-4,5),650,(0.62,0.72,1),4)
area_light('Rim | recorte',(1,4,7),1300,(1,0.36,0.22),3)
scene=bpy.context.scene; scene.render.engine='BLENDER_EEVEE_NEXT'; scene.eevee.taa_render_samples=96
scene.render.resolution_x=1200; scene.render.resolution_y=1400; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'; scene.render.film_transparent=False; scene.world.color=(0.012,0.012,0.018)
scene.view_settings.view_transform='AgX'; scene.render.filepath='//personagem_anatomico_v01.png'
bpy.ops.wm.save_as_mainfile(filepath='//personagem_anatomico_v01.blend')
bpy.ops.render.render(write_still=True)
print('OK: personagem_anatomico_v01.blend e personagem_anatomico_v01.png gerados.')
