"""Base de Blender para las películas: materiales, tubos, ruedas, cielo y render."""
import bpy,math,os,random
from mathutils import Vector as V,noise
D=bpy.data
def limpia(cam=(4,-6,1.6),mira=(0,0,.6),lente=50,res=(1280,720),mu=24):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
    S.render.engine='CYCLES';c=S.cycles;c.device='CPU';c.samples=mu;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.use_adaptive_sampling=True;c.adaptive_threshold=.04;c.max_bounces=5;c.diffuse_bounces=2;c.glossy_bounces=3;c.transmission_bounces=4;c.transparent_max_bounces=6;c.caustics_reflective=False;c.caustics_refractive=False
    S.render.use_persistent_data=True;S.render.resolution_x,S.render.resolution_y=res;S.render.fps=30;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
    k=D.objects.new('cam',D.cameras.new('cam'));S.collection.objects.link(k);S.camera=k;apunta(k,cam,mira);k.data.lens=lente;k.data.sensor_width=36
    return S,k
def apunta(o,p,m,t=0):
    o.location=p;o.rotation_euler=(V(m)-V(p)).to_track_quat('-Z','Y').to_euler();
def liga(o,padre=None):bpy.context.scene.collection.objects.link(o);o.parent=padre;return o
def mat(n,c,ru=.5,me=0,ruido=None,capa=0,bump=0,esc=30,c2=None,trans=0,sub=0):
    """material con variación de color y rugosidad para que nada quede liso de plástico"""
    if n in D.materials:return D.materials[n]
    m=D.materials.new(n);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];h=lambda x:tuple(((int(x[i:i+2],16)/255)**2.2) for i in(1,3,5))+(1,)
    b.inputs['Roughness'].default_value=ru;b.inputs['Metallic'].default_value=me;b.inputs['Coat Weight'].default_value=capa;b.inputs['Coat Roughness'].default_value=.12;b.inputs['Transmission Weight'].default_value=trans
    tc=N.nodes.new('ShaderNodeTexCoord');no=N.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=esc;no.inputs['Detail'].default_value=6;N.links.new(tc.outputs['Object'],no.inputs['Vector'])
    mx=N.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=h(c);mx.inputs[7].default_value=h(c2 or c);r=N.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.42;r.color_ramp.elements[1].position=.66;N.links.new(no.outputs['Fac'],r.inputs[0]);N.links.new(r.outputs[0],mx.inputs[0]);N.links.new(mx.outputs[2],b.inputs['Base Color'])
    mr=N.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=max(.04,ru-.12);mr.inputs[4].default_value=min(1,ru+.16);N.links.new(no.outputs['Fac'],mr.inputs[0]);N.links.new(mr.outputs[0],b.inputs['Roughness'])
    if bump:q=N.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.004;N.links.new(no.outputs['Fac'],q.inputs['Height']);N.links.new(q.outputs[0],b.inputs['Normal'])
    return m
def madera(n,c,c2,esc=14):
    m=mat(n,c,.42,0,c2=c2,capa=.25,bump=.25,esc=esc);N=m.node_tree;mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,9,9);no=[x for x in N.nodes if x.type=='TEX_NOISE'][0];tc=[x for x in N.nodes if x.type=='TEX_COORD'][0];N.links.new(tc.outputs['Object'],mp.inputs[0]);N.links.new(mp.outputs[0],no.inputs['Vector']);return m
def suav(o,a=40):
    for p in o.data.polygons:p.use_smooth=True
    return o
def tubo(P,r,m,padre=None,r2=None,cierra=False,suave=True,res=10):
    """tubo por puntos 3D (curva de Bézier automática) con radio r→r2"""
    c=D.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=1;c.bevel_resolution=4;c.resolution_u=res;c.use_fill_caps=True
    s=c.splines.new('BEZIER' if suave and len(P)>2 else 'POLY');n=len(P);b=s.type=='BEZIER';Q=s.bezier_points if b else s.points;Q.add(n-1)
    for i,p in enumerate(P):
        q=Q[i];ra=r if r2 is None else r+(r2-r)*i/(n-1);q.radius=ra
        if b:q.co=p;q.handle_left_type=q.handle_right_type='AUTO'
        else:q.co=(*p,1)
    s.use_cyclic_u=cierra;c.materials.append(m);return liga(D.objects.new('t',c),padre)
def malla(nom,ve,fa,m,padre=None):
    me=D.meshes.new(nom);me.from_pydata(ve,[],fa);me.materials.append(m);return liga(D.objects.new(nom,me),padre)
def toro(R,perfil,m,padre=None,n=96):
    """revolución alrededor del eje Y: perfil=[(radio,y),...] cerrado"""
    k=len(perfil);ve=[((R+a)*math.cos(t),y,(R+a)*math.sin(t)) for i in range(n) for t in[i/n*math.tau] for a,y in perfil];fa=[(i*k+j,((i+1)%n)*k+j,((i+1)%n)*k+(j+1)%k,i*k+(j+1)%k) for i in range(n) for j in range(k)];return suav(malla('toro',ve,fa,m,padre))
aro=lambda r,n=10,ax=1,ay=1:[(r*ax*math.cos(i/n*math.tau),r*ay*math.sin(i/n*math.tau)) for i in range(n)]
def cil(p,q,r,m,padre=None,n=24,bis=0):
    p,q=V(p),V(q);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(q-p).length,vertices=n,location=(p+q)/2,rotation=(q-p).to_track_quat('Z','Y').to_euler());o=bpy.context.object;o.data.materials.append(m);o.parent=padre
    if bis:b=o.modifiers.new('b','BEVEL');b.width=bis;b.segments=2
    for f in o.data.polygons:f.use_smooth=len(f.vertices)==4
    return o
def caja(p,d,m,padre=None,bis=.01,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p,rotation=rot);o=bpy.context.object;o.scale=d;o.data.materials.append(m);o.parent=padre
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bis:b=o.modifiers.new('b','BEVEL');b.width=bis;b.segments=2
    return o
def cielo(cual='sunset',giro=0,fuerza=1,cam=None):
    """luz real de una foto de 360º (viene con Blender); cam=(arriba,horizonte) pinta el fondo con un degradado propio"""
    w=D.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;N=w.node_tree;bg=N.nodes['Background'];e=N.nodes.new('ShaderNodeTexEnvironment');p=os.path.join(bpy.utils.system_resource('DATAFILES'),'studiolights/world',cual+'.exr');e.image=D.images.load(p);tc=N.nodes.new('ShaderNodeTexCoord');mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,giro);N.links.new(tc.outputs['Generated'],mp.inputs[0]);N.links.new(mp.outputs[0],e.inputs[0]);N.links.new(e.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=fuerza
    if cam:
        h=lambda x:tuple(((int(x[i:i+2],16)/255)**2.2) for i in(1,3,5))+(1,);b2=N.nodes.new('ShaderNodeBackground');sx=N.nodes.new('ShaderNodeSeparateXYZ');N.links.new(tc.outputs['Generated'],sx.inputs[0]);r=N.nodes.new('ShaderNodeValToRGB');R=r.color_ramp;R.elements[0].position=0;R.elements[0].color=h(cam[1]);R.elements[1].position=.5;R.elements[1].color=h(cam[0]);
        if len(cam)>2:x=R.elements.new(.16);x.color=h(cam[2])
        N.links.new(sx.outputs[2],r.inputs[0]);N.links.new(r.outputs[0],b2.inputs[0]);lp=N.nodes.new('ShaderNodeLightPath');mx=N.nodes.new('ShaderNodeMixShader');N.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);N.links.new(bg.outputs[0],mx.inputs[1]);N.links.new(b2.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],N.nodes['World Output'].inputs[0])
def sol(az,al,f=3,c=(1,.86,.68),t=.02):
    l=D.lights.new('sol','SUN');l.energy=f;l.color=c;l.angle=t;o=liga(D.objects.new('sol',l));o.rotation_euler=(math.radians(90-al),0,math.radians(az));return o
def fotos(sal,F=None,pref='f'):
    S=bpy.context.scene;S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
    for f in F:S.frame_set(f);S.render.filepath=f'{sal}/{pref}{f:05d}.jpg';bpy.ops.render.render(write_still=True)
