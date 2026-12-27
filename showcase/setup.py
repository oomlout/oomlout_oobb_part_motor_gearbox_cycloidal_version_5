"""Arrange this project in millimetres. The studio supplies the Blender primitives."""
PART = ROOT / "parts" / "oobb_part_motor_gearbox_cycloidal_version_11_20_to_1_reduction"


def arrange(**kwargs):
    from mathutils import Matrix
    def installed(file, factor, transform=Matrix.Identity(4), subset=None):
        with bpy.data.libraries.load(str(file),link=False) as (src,dst):
            dst.scenes = [subset or src.scenes[0]]
        origin=dst.scenes[0]
        for item in origin.objects:
            if item.type!="MESH" or item.hide_render or "floor" in item.name.lower():
                continue
            clone=item.copy()
            clone.parent=None
            scene.collection.objects.link(clone)
            clone.matrix_world=transform @ Matrix.Scale(factor,4) @ item.matrix_world
        bpy.data.scenes.remove(origin)
    installed(ROOT/"presentation/scenes/gearbox.blend",1)
    bench(280,-56)
    box("Drive pedestal","dark",(0,0,-48),(105,105,16),3)
    disc("Centre drive","black",(0,0,-20),25,40,bevel=1.2)
    for i in range(6):
        disc("Cooling fin","dark",(0,0,-36+i*5),27,2,bevel=.4)
    for x in (-42,42):
        for y in (-42,42):hardware("cap12",(x,y,-40),shade="black")
    cable("Drive loom","wire",[(18,13,-31),(44,24,-23),(60,57,-43),(180,95,-53)],2.4)
    camera(282,(0,0,-5),(.73,-1.35,.86))
