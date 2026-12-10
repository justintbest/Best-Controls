import bpy


class OBJECT_OT_add_decimate_modifier(bpy.types.Operator):
    bl_idname = "object.add_decimate_modifier"
    bl_label = "Add Decimate Modifier"
    bl_description = "Add a Decimate modifier to the active object with the given ratio"
    bl_options = {'REGISTER', 'UNDO'}

    ratio: bpy.props.FloatProperty(name="Ratio", default=0.5, min=0.0, max=1.0)

    @classmethod
    def poll(cls, context):
        return context.active_object is not None

    def execute(self, context):
        mod = context.active_object.modifiers.new(name="Decimate", type='DECIMATE')
        mod.ratio = self.ratio
        return {'FINISHED'}


class OBJECT_OT_flip_x(bpy.types.Operator):
    bl_idname = "object.flip_x"
    bl_label = "Flip X"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        for obj in context.selected_objects:
            obj.scale.x *= -1
        return {'FINISHED'}


class OBJECT_OT_flip_camera_x(bpy.types.Operator):
    bl_idname = "object.flip_camera_x"
    bl_label = "Flip Camera X"
    bl_description = "Flip the X scale of the active scene camera"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return context.scene.camera is not None

    def execute(self, context):
        cam = context.scene.camera
        cam.scale.x *= -1
        return {'FINISHED'}
