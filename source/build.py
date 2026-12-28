"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: ash, ash-bed, bark-oak, bark-sycamore, log, stone, stone-weathered, wood-charred and wood-oak.
Change the layout in campfire.py. Don't edit the .blend files by hand.
"""
import ast, bpy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import campfire as model
BESIDE = os.path.dirname(os.path.dirname(HERE)); GAP = 2.; PARTS = {'log': 'Log', 'stone': 'Stone', 'ash-bed': 'Ash bed'}


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Get it with asset_tool.py fetch, from the asset-format repository.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names or []) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        names = names or list(getattr(src, kind)); setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; return s


def materials(size):   # linked, so the pictures are only stored once
    m = {}
    for path, names in (('wood-oak/Oak wood' + size, ['Oak', 'Oak end grain']), ('bark-oak/Oak bark' + size, ['Oak bark']), ('bark-sycamore/Sycamore bark' + (size if size == ' - 1K' else ''), ['Sycamore bark']), ('stone-weathered/Weathered stone' + size, ['Weathered stone']), ('wood-charred/Charred wood', ['Charred wood', 'Glowing embers']), ('ash/Ash', ['Ash'])): m |= load(path, 'materials', names, True)
    return m


def choose(m, bark, glows):   # material socket or slot: material
    char = m['Glowing embers' if glows else 'Charred wood']; return {'Bark': m['Sycamore bark' if bark == 'sycamore' else 'Oak bark'], 'Wood': m['Oak'], 'End grain': m['Oak end grain'], 'Charred wood': char, 'Stone': m['Weathered stone'], 'Ash': m['Ash'], 'Charcoal': char}


def recipes():   # the settings of every ready-made piece, read from the build scripts that made them
    out = {}
    for repo, title in PARTS.items():
        tree = ast.parse(open(os.path.join(BESIDE, repo, 'source', 'build.py'), encoding='utf-8').read())
        rows = next(n.value for n in tree.body if isinstance(n, ast.Assign) and n.targets[0].id == 'READY_MADE')
        for i, row in enumerate(rows.elts): out[ast.literal_eval(row.elts[0])] = (title, {'Seed': i + 1, **{k.arg: ast.literal_eval(k.value) for k in row.elts[1].keywords}})
    return out


def setting(md, **k):
    ids = {s.name: s.identifier for s in md.node_group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items():
        n = n.replace('_', ' ')
        if n in ids: getattr(md.properties.inputs, ids[n]).value = v


def save(name): bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


# ---- the adjustable fires: every piece keeps its own modifier
s = fresh(); mats = materials(''); groups = {t: load(f'{r}/{t}', 'node_groups', [t], False)[t] for r, t in PARTS.items()}; how = recipes(); seen = {}
for g in groups.values(): g.asset_clear()
for i, fire in enumerate(model.FIRES):
    col, made = model.place(fire, s, i * GAP, lambda n: bpy.data.meshes.new(n)); col.asset_mark()
    for o, name, bark, glows in made:
        title, k = how[name]; md = o.modifiers.new(title, 'NODES'); md.node_group = groups[title]; m = choose(mats, bark, glows); setting(md, Detail='Standard', **{n.replace(' ', '_'): v for n, v in m.items()}, **k); seen.setdefault(name, o)
bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); same = {n: [v.co.copy() for v in o.evaluated_get(dg).data.vertices] for n, o in seen.items()}
for m in [m for m in bpy.data.materials if not m.library]: bpy.data.materials.remove(m)
save(model.NAME)
# ---- the light ones: the shapes stay in log, stone and ash-bed
for level, size in (('Hero', ''), ('Standard', ' - 4K'), ('Background', ' - 1K')):
    s = fresh(); mats = materials(size); need = {p[0] for f in model.FIRES.values() for p in model.RING + f[2]} | {f[0] for f in model.FIRES.values()}; shapes = {}
    for r, t in PARTS.items(): shapes |= load(f'{r}/{t} - {level}', 'meshes', sorted(n for n in need if how[n][0] == t), True)
    if level == 'Standard':
        for n, a in same.items():
            b = [v.co for v in shapes[n].vertices]
            if len(a) != len(b) or max((x - y).length for x, y in zip(a, b)) > 1e-5: sys.exit(f'{n}: the ready-made shape is not what its build script says')
    for i, fire in enumerate(model.FIRES):
        col, made = model.place(fire, s, i * GAP, shapes.get); col.asset_mark()
        for o, name, bark, glows in made:
            m = choose(mats, bark, glows)
            for slot, was in zip(o.material_slots, list(o.data.materials)): slot.link = 'OBJECT'; slot.material = m[was.name]
        print('FIRE', level, fire, len(made), 'pieces', sum(len(o.data.polygons) for o, *_ in made), 'faces')
    bpy.data.orphans_purge(do_recursive=True); own = [m.name for m in bpy.data.meshes if not m.library] + [m.name for m in bpy.data.materials if not m.library]
    if own: sys.exit(f'{level} has its own shapes or materials: {own}')
    save(model.NAME + ' - ' + level)
