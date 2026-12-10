import bpy

from ..preferences import get_prefs


class VIEW3D_PT_best_controls_tab_anchor(bpy.types.Panel):
    """Invisible panel that keeps the Best Controls tab at the top of the sidebar.

    Blender lists sidebar tabs in the order their panels were registered, and at startup it
    enables add-ons in the order they were first switched on, so Best Controls often lands at
    the bottom. Blender sorts header-less panels ahead of all others, so this empty header-less
    panel puts the tab first without touching any other add-on.
    """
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
