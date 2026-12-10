import bpy

from ..preferences import get_prefs


class VIEW3D_PT_best_controls_tab_anchor(bpy.types.Panel):
    """Empty, header-less panel: Blender lists header-less panels first, which puts the
    Best Controls tab at the top of the sidebar however late this add-on loads."""
    bl_label = ""
    bl_idname = "VIEW3D_PT_best_controls_tab_anchor"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Best Controls"
    bl_options = {'HIDE_HEADER'}

    @classmethod
    def poll(cls, context):
        return get_prefs(context).keep_tab_on_top

    def draw(self, context):
        pass
