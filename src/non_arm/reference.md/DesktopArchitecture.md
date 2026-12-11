## Ubuntu GNOME–Wayland display architecture

A typical Ubuntu desktop display path runs from GNOME applications down through the compositor and kernel graphics subsystem to the display connector:

GNOME applications and Shell -> GTK or another toolkit -> Wayland protocol -> Mutter -> EGL/GL and Mesa drivers -> DRM/KMS in the Linux kernel -> GPU and display controller -> HDMI or DSI -> screen

### Layers and roles
| Layer							| What it does	|
|-------------------------------|---------------------|
| GNOME applications and Shell	| Applications provide their content; the Shell provides the desktop, panels, and window controls. |
| GTK or another toolkit		| Helps applications draw their interfaces and prepare window content.
| Wayland protocol				| Carries requests and events between applications and the compositor.
| Mutter						| The GNOME compositor receives application buffers, combines windows into the desktop image, and manages display output. |
| EGL/GL and Mesa				| Provide graphics interfaces and userspace drivers used to render and compose content. |
| DRM/KMS and kernel drivers	| The kernel’s Direct Rendering Manager and Kernel Mode Setting manage graphics buffers, display modes, and scanout. Device-specific drivers control the GPU and display hardware. |
|Display controller and interface	| The controller sends the composed image over HDMI or DSI to the connected display. |
|-----------------------------------|----------------------------------------------------------------------------------------|

### How an image reaches the screen

- An application renders its window into a buffer using its toolkit and graphics stack.
- It communicates the buffer and updates to Mutter through Wayland.
- Mutter combines the windows into the desktop image and coordinates display output.
- Mesa and the kernel graphics drivers use the GPU and display controller to present the image.
- DRM/KMS configures the display mode and scanout; the HDMI or DSI link carries the video signal to the screen.

Note: The exact hardware and driver details depend on the computer or device, but this is the usual high-level path for a GNOME Wayland session.

### In context to virtual box below is the stack:

Ubuntu GUI apps
- GTK / application rendering
- Wayland protocols
- Mutter (GNOME Shell compositor)
- Mesa (OpenGL/EGL; VirtualBox SVGA3D path if enabled)
- Linux DRM/KMS
- vmwgfx kernel driver
- VirtualBox VMSVGA virtual graphics adapter
- VirtualBox display backend on the host
- host graphics stack / GPU
- host monitor

