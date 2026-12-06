# Align Origin Axes to Cursor — Blender Add-on

[← Back to Aisjam's Blender Tools](https://github.com/Aisjam/Blender)

A small Blender add-on for pointing the **local axis of multiple mesh objects toward the 3D Cursor**, individually, **without moving their visible geometry**.

I built this for a fairly specific edge case in a Unity project. I needed to move multiple objects **to and from a particular point**, but each object had its own position and direction. I didn't want to manually align every object, and I was feeling too lazy to write the vector-direction movement logic in Unity. So I made a Blender tool to set up the local axes in one go instead.



## What it does

- Aims a chosen local axis (`X`, `-X`, `Y`, `-Y`, `Z`, or `-Z`) of **each selected mesh** toward the **3D Cursor**.
- Keeps each object's **visible mesh in the same world-space position** by compensating its mesh coordinates for the changed object orientation.
- Retains the object's world location and scale, while replacing its local orientation.
- Works on multiple selected mesh objects, calculating a **separate direction for every object**.
- Makes a mesh-data copy if it's shared with another object, so the operation won't unexpectedly affect that other object.
- Supports Blender's Undo.

**Important:** The add-on changes object transforms/origins and the underlying mesh vertex coordinates; it isn't just a viewport display change. Make a backup of important scenes, especially where modifiers, parenting, shape keys, or export workflows depend on object transforms. This is not the same as moving the origin's *position* to the cursor.

## Why this helped in Unity

Imagine objects placed around a common target point. Each object's local `Z` (or other chosen axis) can be set to face that target. If your export pipeline retains the intended transforms, you can then use the local axis as a convenient reference for movement in Unity, instead of manually constructing a different direction vector for each object. The objects do not move when the Blender operation runs: it prepares their axes for later use.

Check the imported axes in Unity before relying on them: Blender-to-Unity coordinate conversion, transform application, and FBX export settings can affect the result.

## Installation

### Blender 4.2 and newer (legacy add-on)

1. Download `align_origin_axes_to_cursor.py` from this repository.
2. In Blender, open **Edit → Preferences → Add-ons**.
3. Open the upper-right menu and choose **Install from Disk...**.
4. Select the `.py` file and install it.
5. Find **Align Origin Axes to Cursor** in Add-ons and **enable its checkbox**.

### Blender 3.6 / older Add-ons interface

1. Open **Edit → Preferences → Add-ons → Install...**.
2. Select `align_origin_axes_to_cursor.py`.
3. Enable **Align Origin Axes to Cursor**.

The script declares Blender **3.6+** in its metadata; later Blender versions have not been fully tested here.

## Usage

1. In **Object Mode**, put the **3D Cursor** at the target point (for example, select the target location and use **Shift+S → Cursor to Selected**).
2. Select the mesh objects whose local axes you want to aim at that point.
3. Press **F3**, search for **Align Origin Axes to Cursor**, and run it. You can also find the command in **3D View → Object**.
4. In the **Adjust Last Operation** panel (**F9**), choose **Axis Toward Cursor** (`X`, `-X`, `Y`, `-Y`, `Z`, or `-Z`). The default is `Z`.
5. To inspect the outcome, enable object **Axes** in the viewport overlays/object viewport display as appropriate for your Blender version.

Each selected mesh points its chosen local axis at the *same cursor position* from its *own object origin*. Objects with origins already at the cursor are skipped, as are non-mesh objects.

## How it works

For every selected mesh object, the add-on:

1. Reads the object's world transform and the current 3D Cursor world position.
2. Computes `direction = cursor_position - object_world_position`.
3. Creates a rotation that tracks the chosen positive or negative local axis along that direction.
4. Builds a new world transform using the **original location and scale** and the **new rotation**.
5. Applies an inverse transform to the mesh's vertices (`inverse(new_world) @ old_world`), compensating for the object's new orientation so the mesh stays visually in place.
6. Assigns the new object transform and updates the mesh.

That is the useful trick here: **the object axes turn, but the object geometry stays put**.

## Limitations

- Mesh objects only; non-mesh selections are skipped.
- Objects whose origin coincides with the cursor cannot form a direction and are skipped.
- This is a one-time operation, not a live tracking constraint. Moving the cursor afterward does not automatically update axes.
- Local vertex coordinates are changed, so inspect downstream modifiers, shape keys, rigs, linked data and exporters carefully.
- There are no dedicated automated tests in this repository; test with a copy of your scene first.

## Files

- [`align_origin_to_target.py`](align_origin_to_target.py) — single-file Blender add-on.

## Author

Created by **Aisjam** for a practical Unity project workflow.


## Version

**1.0.0** — original add-on script.

---

## Support & Connect

If you find this tool useful, consider giving the repository a ⭐ on GitHub. It helps others discover the project and supports the continued development of free creative tools.

- [Website](https://aisjam.com.au/)
- [GitHub](https://github.com/Aisjam)
- [YouTube — Aisjam](https://www.youtube.com/@Aisjam)
- [YouTube — Aisjam 3D](https://www.youtube.com/@aisjam3D)
- [YouTube — Aisjam Immersive](https://www.youtube.com/@AisjamImmersive)
- [Explore more Blender tools](https://github.com/Aisjam/Blender)

Created by [Aisjam](https://aisjam.com.au/)
