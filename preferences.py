import bpy


class BestControlsAssetEntry(bpy.types.PropertyGroup):
    name: bpy.props.StringProperty(name="Name", default="Asset")
    file_path: bpy.props.StringProperty(
        name="File",
        description="A .blend file containing a Geometry Nodes group marked as an asset",
        subtype='FILE_PATH',
    )


class BEST_UL_asset_entries(bpy.types.UIList):
    def draw_item(self, context, layout, data, item, icon, active_data, active_propname, index):
        row = layout.row(align=True)
        row.prop(item, "name", text="", emboss=False)
        row.prop(item, "file_path", text="")


class BEST_OT_add_asset_entry(bpy.types.Operator):
    bl_idname = "best.add_asset_entry"
    bl_label = "Add Asset Entry"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        prefs = get_prefs(context)
        entry = prefs.asset_entries.add()
        entry.name = "Asset"
        prefs.active_asset_index = len(prefs.asset_entries) - 1
        return {'FINISHED'}


class BEST_OT_remove_asset_entry(bpy.types.Operator):
    bl_idname = "best.remove_asset_entry"
    bl_label = "Remove Asset Entry"
    bl_options = {'REGISTER', 'UNDO'}

    @classmethod
    def poll(cls, context):
        return bool(get_prefs(context).asset_entries)

    def execute(self, context):
        prefs = get_prefs(context)
        prefs.asset_entries.remove(prefs.active_asset_index)
        prefs.active_asset_index = max(0, min(prefs.active_asset_index, len(prefs.asset_entries) - 1))
        return {'FINISHED'}


class BEST_OT_move_asset_entry(bpy.types.Operator):
    bl_idname = "best.move_asset_entry"
    bl_label = "Move Asset Entry"
    bl_options = {'REGISTER', 'UNDO'}

    direction: bpy.props.EnumProperty(
        items=(
            ('UP', "Up", ""),
            ('DOWN', "Down", ""),
        ),
    )

    @classmethod
    def poll(cls, context):
        return bool(get_prefs(context).asset_entries)

    def execute(self, context):
        prefs = get_prefs(context)
        index = prefs.active_asset_index
        new_index = index - 1 if self.direction == 'UP' else index + 1

        if 0 <= new_index < len(prefs.asset_entries):
            prefs.asset_entries.move(index, new_index)
            prefs.active_asset_index = new_index

        return {'FINISHED'}


def _redraw_3d_views(self, context):
    for window in context.window_manager.windows:
        for area in window.screen.areas:
            if area.type == 'VIEW_3D':
                area.tag_redraw()


class BestControlsPreferences(bpy.types.AddonPreferences):
    bl_idname = __package__

    asset_entries: bpy.props.CollectionProperty(type=BestControlsAssetEntry)
    active_asset_index: bpy.props.IntProperty()
    keep_tab_on_top: bpy.props.BoolProperty(
        name="Keep Best Controls tab at the top of the sidebar",
        description="Show the Best Controls tab above all other tabs in the 3D View sidebar, "
                    "however late Blender loads this add-on",
        default=True,
        update=_redraw_3d_views,
    )

    def draw(self, context):
        layout = self.layout
        layout.label(text="Geometry Nodes Assets")

        row = layout.row()
        row.template_list(
            "BEST_UL_asset_entries", "",
            self, "asset_entries",
            self, "active_asset_index",
        )

        col = row.column(align=True)
        col.operator("best.add_asset_entry", text="", icon='ADD')
        col.operator("best.remove_asset_entry", text="", icon='REMOVE')
        col.separator()
        col.operator("best.move_asset_entry", text="", icon='TRIA_UP').direction = 'UP'
        col.operator("best.move_asset_entry", text="", icon='TRIA_DOWN').direction = 'DOWN'

        layout.separator()
        layout.label(text="Sidebar")
        layout.prop(self, "keep_tab_on_top")


def get_prefs(context):
    return context.preferences.addons[__package__].preferences
