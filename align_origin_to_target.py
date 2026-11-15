bl_info = {
    "name": "Align Origin Axes to Cursor",
    "author": "Aisjam",
    "version": (1, 0, 0),
    "blender": (3, 6, 0),
    "location": "3D View > Object; F3 search",
    "description": "Point a chosen local axis at the 3D Cursor while keeping the mesh in place",
    "category": "Object",
}

import bpy
from mathutils import Matrix, Vector
from bpy.props import EnumProperty


class OBJECT_OT_align_origin_axes_to_cursor(bpy.types.Operator):
    bl_idname = "object.align_origin_axes_to_cursor"
    bl_label = "Align Origin Axes to Cursor"
    bl_description = "Rotate each selected object's local axes toward the 3D cursor without moving its visible mesh"
    bl_options = {'REGISTER', 'UNDO'}

    axis: EnumProperty(
        name="Axis Toward Cursor",
        items=[(a, a, "Point local " + a + " toward the 3D cursor")
               for a in ('X', '-X', 'Y', '-Y', 'Z', '-Z')],
        default='Z',
    )

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT' and any(o.type == 'MESH' for o in context.selected_objects)

    def execute(self, context):
        cursor = context.scene.cursor.location.copy()
        changed = 0
        skipped = 0
        for obj in context.selected_objects:
            if obj.type != 'MESH':
                skipped += 1
                continue
            old_world = obj.matrix_world.copy()
            direction = cursor - old_world.translation
            if direction.length_squared < 1e-12:
                skipped += 1
                continue

            # Aim the selected axis at the cursor while retaining original world position and scale.
            up = 'Y' if self.axis.strip('-') == 'Z' else 'Z'
            rotation = direction.to_track_quat(self.axis, up).to_matrix().to_4x4()
            _, _, scale = old_world.decompose()
            new_world = Matrix.Translation(old_world.translation) @ rotation @ Matrix.Diagonal((scale.x, scale.y, scale.z, 1.0))

            # Give linked meshes their own data, to avoid changing unselected users.
            if obj.data.users > 1:
                obj.data = obj.data.copy()

            # Compensate mesh coordinates for the changed object axes.
            obj.data.transform(new_world.inverted_safe() @ old_world)
            obj.matrix_world = new_world
            obj.data.update()
            changed += 1

        if changed == 0:
            self.report({'WARNING'}, "No mesh objects changed (cursor may be at the object origin)")
            return {'CANCELLED'}
        self.report({'INFO'}, f"Aligned {changed} object(s); skipped {skipped}")
        return {'FINISHED'}


def draw_object_menu(self, context):
    self.layout.operator(OBJECT_OT_align_origin_axes_to_cursor.bl_idname)


def register():
    bpy.utils.register_class(OBJECT_OT_align_origin_axes_to_cursor)
    bpy.types.VIEW3D_MT_object.append(draw_object_menu)


def unregister():
    bpy.types.VIEW3D_MT_object.remove(draw_object_menu)
    bpy.utils.unregister_class(OBJECT_OT_align_origin_axes_to_cursor)


if __name__ == "__main__":
    register()
