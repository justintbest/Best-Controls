bl_info = {
    "name": "Best Controls",
    "author": "Justin Best",
    "version": (1, 0),
    "blender": (4, 3, 0),
    "location": "View3D > Sidebar > Best Controls",
    "description": "Best Controls panel: transforms, mesh tools, cleanup, and collections",
    "category": "3D View",
}

import bpy

from . operators import (
    OBJECT_OT_move_to_active_collection,
    OBJECT_OT_move_to_active_object_collection,
    OBJECT_OT_add_copy_transforms_constraint,
    OBJECT_OT_copy_transforms_no_constraint,
    OBJECT_OT_reset_transforms,
    MESH_OT_set_crease_one,
    MESH_OT_set_crease_zero,
    BEST_OT_remap_duplicates,
    OBJECT_OT_make_single_user_quick,
    OBJECT_OT_flip_x,
    OBJECT_OT_flip_camera_x,
    OBJECT_OT_uv_active_quads,
    OBJECT_OT_uv_active_quads_full,
    OBJECT_OT_add_single_vertex,
    OBJECT_OT_add_single_plane,
    OBJECT_OT_add_single_cube,
    OBJECT_OT_add_single_empty,
    OBJECT_OT_add_point_light,
    OBJECT_OT_add_area_light,
    OBJECT_OT_add_sun_light,
    OBJECT_OT_add_gp_stroke,
    OBJECT_OT_add_decimate_modifier,
    OBJECT_OT_add_geo_nodes_asset,
)
from .panels import (
    VIEW3D_PT_move_to_active_collection,
    VIEW3D_PT_scene_custom_props_filtered,
    VIEW3D_PT_best_objects,
    VIEW3D_PT_best_primitives,
    VIEW3D_PT_best_assets,
    VIEW3D_PT_best_controls_tab_anchor,
)
from .preferences import (
    BestControlsAssetEntry,
    BEST_UL_asset_entries,
    BEST_OT_add_asset_entry,
    BEST_OT_remove_asset_entry,
    BEST_OT_move_asset_entry,
    BestControlsPreferences,
)

classes = (
    OBJECT_OT_move_to_active_collection,
    OBJECT_OT_move_to_active_object_collection,
    OBJECT_OT_add_copy_transforms_constraint,
    OBJECT_OT_copy_transforms_no_constraint,
    OBJECT_OT_reset_transforms,
    MESH_OT_set_crease_one,
    MESH_OT_set_crease_zero,
    BEST_OT_remap_duplicates,
    OBJECT_OT_make_single_user_quick,
    OBJECT_OT_flip_x,
    OBJECT_OT_flip_camera_x,
    OBJECT_OT_uv_active_quads,
    OBJECT_OT_uv_active_quads_full,
    OBJECT_OT_add_single_vertex,
    OBJECT_OT_add_single_plane,
    OBJECT_OT_add_single_cube,
    OBJECT_OT_add_single_empty,
    OBJECT_OT_add_point_light,
    OBJECT_OT_add_area_light,
    OBJECT_OT_add_sun_light,
    OBJECT_OT_add_gp_stroke,
    OBJECT_OT_add_decimate_modifier,
    OBJECT_OT_add_geo_nodes_asset,
    VIEW3D_PT_move_to_active_collection,
    VIEW3D_PT_scene_custom_props_filtered,
    VIEW3D_PT_best_objects,
    VIEW3D_PT_best_primitives,
    VIEW3D_PT_best_assets,
    VIEW3D_PT_best_controls_tab_anchor,
    BestControlsAssetEntry,
    BEST_UL_asset_entries,
    BEST_OT_add_asset_entry,
    BEST_OT_remove_asset_entry,
    BEST_OT_move_asset_entry,
    BestControlsPreferences,
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
