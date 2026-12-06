from vpython import *

# SafeWalk 3D Environment
scene.title = "SafeWalk - Walking Simulation"
scene.width = 1000
scene.height = 600
scene.background = color.cyan
scene.center = vector(0, 2, 0)

# Ground
ground = box(
    pos=vector(0, -0.2, 0),
    size=vector(20, 0.4, 25),
    color=color.green
)

# Road
road = box(
    pos=vector(0, 0.02, 0),
    size=vector(5, 0.05, 25),
    color=color.gray(0.4)
)

# Road markings
for z in range(-11, 12, 3):
    box(
        pos=vector(0, 0.06, z),
        size=vector(0.15, 0.03, 1.5),
        color=color.white
    )

# Trees
for x in [-7, 7]:
    for z in [-8, 0, 8]:
        cylinder(
            pos=vector(x, 0, z),
            axis=vector(0, 2, 0),
            radius=0.2,
            color=color.orange
        )
        sphere(
            pos=vector(x, 2.5, z),
            radius=1,
            color=color.green
        )

# Walking character
body = cylinder(
    pos=vector(0, 0.5, 0),
    axis=vector(0, 1, 0),
    radius=0.3,
    color=color.red
)

head = sphere(
    pos=vector(0, 1.8, 0),
    radius=0.3,
    color=color.white
)

# Movement
step = 0.5

def move(evt):
    key = evt.key

    if key == 'left' or key == 'a':
        body.pos.x -= step
        head.pos.x -= step

    elif key == 'right' or key == 'd':
        body.pos.x += step
        head.pos.x += step

    elif key == 'up' or key == 'w':
        body.pos.z -= step
        head.pos.z -= step

    elif key == 'down' or key == 's':
        body.pos.z += step
        head.pos.z += step

scene.bind('keydown', move)

print("SafeWalk Movement Started!")
print("Use Arrow Keys or WASD to move.")
