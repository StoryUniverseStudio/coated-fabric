"""Rebuilds Coated fabric.blend. Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

The materials use no pictures. Change the settings in LOOKS. Don't edit the .blend file by hand.
"""
import bpy, os
NAME = 'Coated fabric'
#        name: colour, shine, weave, leather-like grain
LOOKS = {'Blue coated nylon': ((.014, .038, .120), .40, .9, 0.),
         'Navy coated nylon': ((.012, .020, .055), .45, .8, 0.),
         'Grey coated nylon': ((.115, .120, .128), .45, .8, 0.),
         'Green coated nylon': ((.022, .095, .070), .45, .8, 0.),
         'Burgundy coated nylon': ((.105, .012, .022), .45, .8, 0.),
         'Blue vinyl': ((.022, .062, .165), .60, .0, 1.),
         'Black vinyl': ((.014, .014, .015), .60, .0, 1.)}
ATTRIBUTES = ('wear', 'cavity', 'grime', 'damp')
SETTINGS = (('Colour', 'Color', (.014, .038, .12, 1)), ('Shine', 'Float', .45), ('Weave', 'Float', .8), ('Grain', 'Float', 0.), ('Stains', 'Float', .15), ('Scuffs', 'Float', .35), ('Fading', 'Float', .25))


class Shade:   # short names for shader nodes
    def __init__(self, t): self.t, self.n = t, 0
    def N(self, kind, **k):
        n = self.t.nodes.new(kind); n.location = ((self.n % 14) * 190, -(self.n // 14) * 330); self.n += 1; [setattr(n, a, b) for a, b in k.items()]; return n
    def put(self, v, s): self.t.links.new(v, s) if hasattr(v, 'links') else setattr(s, 'default_value', v)
    def m(self, op, *a, clamp=False):
        n = self.N('ShaderNodeMath', operation=op, use_clamp=clamp); [self.put(v, n.inputs[i]) for i, v in enumerate(a)]; return n.outputs[0]
    def add(self, *a): return a[0] if len(a) == 1 else self.m('ADD', a[0], self.add(*a[1:]))
    def mul(self, *a): return a[0] if len(a) == 1 else self.m('MULTIPLY', a[0], self.mul(*a[1:]))
    def cl(self, v): return self.m('ADD', v, 0., clamp=True)
    def ramp(self, v, a, b, lo=0., hi=1.): n = self.N('ShaderNodeMapRange', interpolation_type='SMOOTHSTEP'); [self.put(x, n.inputs[i]) for i, x in enumerate((v, a, b, lo, hi))]; return n.outputs[0]
    def at(self, p, scale): n = self.N('ShaderNodeVectorMath', operation='MULTIPLY'); self.put(p, n.inputs[0]); n.inputs[1].default_value = scale if isinstance(scale, tuple) else (scale,) * 3; return n.outputs[0]
    def noise(self, p, scale, detail=3., rough=.55): n = self.N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.; n.inputs['Detail'].default_value = detail; n.inputs['Roughness'].default_value = rough; self.put(self.at(p, scale), n.inputs['Vector']); return n.outputs[0]
    def cells(self, p, scale, feature='F1'): n = self.N('ShaderNodeTexVoronoi', feature=feature); n.inputs['Scale'].default_value = 1.; self.put(self.at(p, scale), n.inputs['Vector']); return n
    def mix(self, f, a, b, kind='MIX'):
        n = self.N('ShaderNodeMix', data_type='RGBA', blend_type=kind); self.put(f, n.inputs[0]); c = [s for s in n.inputs if s.type == 'RGBA']; [self.put(v if hasattr(v, 'links') else (*v, 1.), s) for v, s in zip((a, b), c)]; return next(o for o in n.outputs if o.type == 'RGBA')


def group():
    g = bpy.data.node_groups.new(NAME, 'ShaderNodeTree'); I = g.interface
    for n, t, d in SETTINGS:
        s = I.new_socket(n, in_out='INPUT', socket_type='NodeSocket' + t); s.default_value = d
        if t == 'Float': s.min_value, s.max_value, s.subtype = 0., 1., 'FACTOR'
    for n, t in (('Colour', 'Color'), ('Roughness', 'Float'), ('Normal', 'Vector')): I.new_socket(n, in_out='OUTPUT', socket_type='NodeSocket' + t)
    q = Shade(g); gi = q.N('NodeGroupInput').outputs; out = q.N('NodeGroupOutput'); at = {a: q.N('ShaderNodeAttribute', attribute_name=a).outputs['Fac'] for a in ATTRIBUTES}
    uv = q.N('ShaderNodeUVMap', uv_map='UVMap').outputs[0]; ob = q.N('ShaderNodeObjectInfo').outputs['Random']; off = q.N('ShaderNodeVectorMath', operation='SCALE'); off.inputs[0].default_value = (17.3, 9.1, 2.7); q.put(ob, off.inputs['Scale']); j = q.N('ShaderNodeVectorMath', operation='ADD'); q.put(uv, j.inputs[0]); q.put(off.outputs[0], j.inputs[1]); p = j.outputs[0]
    part = lambda a, b: q.mul(q.add(a, -.5), b); wide, mid, fine = q.noise(p, 3.5, 4.), q.noise(p, 55., 4., .6), q.noise(p, 800., 2.)
    # a plain weave of paired threads, 0.45 mm apart, filled in by the coating
    x = q.N('ShaderNodeSeparateXYZ'); q.put(uv, x.inputs[0]); K = 1 / .00045; a, b = q.mul(x.outputs[0], K), q.mul(x.outputs[1], K); hump = lambda v: q.m('ABSOLUTE', q.m('SINE', q.mul(v, 3.14159))); over = q.m('GREATER_THAN', q.m('FLOORED_MODULO', q.add(q.m('FLOOR', a), q.m('FLOOR', b)), 2.), .5); weave = q.mul(q.add(q.mul(over, hump(b), q.add(.45, q.mul(hump(a), .55))), q.mul(q.add(1., q.mul(over, -1.)), hump(a), q.add(.45, q.mul(hump(b), .55)))), gi['Weave'])
    skin = q.mul(q.add(q.ramp(q.cells(p, 1100., 'DISTANCE_TO_EDGE').outputs[0], .0, .16), q.mul(q.ramp(q.cells(p, 520., 'DISTANCE_TO_EDGE').outputs[0], .0, .10), .7)), gi['Grain'], .6)
    # marks: rings and splashes that were wiped but not washed out, and shiny places where people sit
    edge = q.add(q.noise(p, 5.5, 5., .55), part(mid, .05)); pool = q.ramp(edge, .60, .63); rim = q.mul(pool, q.ramp(edge, .67, .63)); stain = q.mul(q.cl(q.add(q.mul(pool, .35), q.mul(rim, .65))), q.ramp(q.noise(p, 1.7, 1.), .46, .58), gi['Stains'])
    scuff = 0.
    for size, turn in (((10., 620., 1.), .1), ((700., 13., 1.), .4), ((560., 11., 1.), -.7)): t = q.N('ShaderNodeVectorRotate', rotation_type='Z_AXIS'); q.put(p, t.inputs['Vector']); t.inputs['Angle'].default_value = turn; scuff = q.m('MAXIMUM', scuff, q.mul(q.ramp(q.noise(t.outputs[0], size, 2.), .69, .78), q.ramp(q.noise(t.outputs[0], 7., 2.), .52, .68)))
    scuff = q.mul(q.cl(q.add(scuff, q.mul(q.ramp(q.add(at['wear'], part(mid, .7)), .45, .9), .8))), gi['Scuffs'])
    base = q.N('ShaderNodeHueSaturation'); base.inputs['Hue'].default_value = .5; q.put(q.add(1., q.mul(gi['Fading'], q.ramp(wide, .35, .7), -.35)), base.inputs['Saturation']); q.put(q.add(1., part(wide, .16), q.mul(q.add(weave, -.35), .22)), base.inputs['Value']); q.put(gi['Colour'], base.inputs['Color']); col = base.outputs[0]
    col = q.mix(q.mul(scuff, .13), col, (.42, .41, .40)); col = q.mix(q.mul(stain, .75), col, q.mix(.5, gi['Colour'], (.21, .155, .085))); dust = q.cl(q.add(q.mul(at['cavity'], .55), q.mul(at['grime'], q.add(.3, q.mul(mid, .8))))); col = q.mix(dust, col, (.075, .066, .056)); col = q.mix(q.mul(at['damp'], .5), col, (0., 0., 0.))
    dull = q.add(.68, q.mul(gi['Shine'], -.50), part(wide, .08), part(mid, .06), q.mul(stain, .16), q.mul(scuff, .22), q.mul(at['wear'], -.05), q.mul(dust, .22), q.mul(at['damp'], -.25)); high = q.add(q.mul(weave, .000045), q.mul(skin, .00007), q.mul(mid, .00006), q.mul(fine, .000006)); b = q.N('ShaderNodeBump'); b.inputs['Strength'].default_value = 1.; b.inputs['Distance'].default_value = 1.; q.put(high, b.inputs['Height'])
    for i, w in enumerate((col, q.cl(dull), b.outputs[0])): q.put(w, out.inputs[i])
    return g


def build():
    g = group()
    for name, vals in LOOKS.items():
        m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; bs = t.nodes['Principled BSDF']; n = t.nodes.new('ShaderNodeGroup'); n.node_tree = g; n.name = n.label = NAME; n.location = (-320, 200); m.diffuse_color = (*vals[0], 1)
        for s, w in zip(n.inputs, vals): s.default_value = (*w, 1) if isinstance(w, tuple) else w
        for s, d in zip(n.outputs, ('Base Color', 'Roughness', 'Normal')): t.links.new(s, bs.inputs[d])
        m.asset_mark(); m.use_fake_user = True


if __name__ == '__main__':
    HERE = os.path.dirname(os.path.abspath(__file__)); bpy.ops.wm.read_factory_settings(use_empty=True); build(); bpy.context.preferences.filepaths.save_version = 0
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.environ.get('OUT', os.path.dirname(HERE)), NAME + '.blend'), compress=True)
