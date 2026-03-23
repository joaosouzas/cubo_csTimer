from ursina import *
import random
import time

app = Ursina()

is_turning = False

cube_colors = [color.orange, color.red, color.white, color.yellow, color.blue, color.green]

combine_parent = Entity(enabled=False)
for i, direction in enumerate((Vec3.right, Vec3.up, Vec3.forward)):
    Entity(parent=combine_parent, model='plane', origin_y=-.5, texture='white_cube', color=cube_colors[i*2]).look_at(direction, Vec3.up)
    Entity(parent=combine_parent, model='plane', origin_y=-.5, texture='white_cube', color=cube_colors[i*2+1]).look_at(-direction, Vec3.up)
combine_parent.combine()

cubes = []
for x in range(-1, 2):
    for y in range(-1, 2):
        for z in range(-1, 2):
            e = Entity(model=copy(combine_parent.model), position=Vec3(x, y, z), scale=0.95)
            cubes.append(e)

rotation_helper = Entity()

def rotate_side(axis, direction=1, speed=0.18):
    global is_turning
    if is_turning: return
    is_turning = True

    if axis == 'R': pieces = [e for e in cubes if e.x > 0.4]
    elif axis == 'L': pieces = [e for e in cubes if e.x < -0.4]
    elif axis == 'U': pieces = [e for e in cubes if e.y > 0.4]
    elif axis == 'D': pieces = [e for e in cubes if e.y < -0.4]
    elif axis == 'F': pieces = [e for e in cubes if e.z > 0.4]
    elif axis == 'B': pieces = [e for e in cubes if e.z < -0.4]

    for e in pieces: e.world_parent = rotation_helper

    angle = 90 * direction
    if axis in 'RL':   rotation_helper.animate('rotation_x', angle, duration=speed, curve=curve.linear)
    elif axis in 'UD': rotation_helper.animate('rotation_y', angle, duration=speed, curve=curve.linear)
    elif axis in 'FB': rotation_helper.animate('rotation_z', -angle, duration=speed, curve=curve.linear)

    invoke(reset_helper, delay=speed + 0.05)

def reset_helper():
    global is_turning
    for e in cubes:
        e.world_parent = scene
        e.position = Vec3(round(e.x), round(e.y), round(e.z))
        e.rotation_x = round(e.rotation_x / 90) * 90
        e.rotation_y = round(e.rotation_y / 90) * 90
        e.rotation_z = round(e.rotation_z / 90) * 90
    rotation_helper.rotation = (0, 0, 0)
    is_turning = False

def instant_rotate(axis, direction):
    global is_turning
    if is_turning: return
    is_turning = True
    if axis == 'R': pieces = [e for e in cubes if e.x > 0.4]
    elif axis == 'L': pieces = [e for e in cubes if e.x < -0.4]
    elif axis == 'U': pieces = [e for e in cubes if e.y > 0.4]
    elif axis == 'D': pieces = [e for e in cubes if e.y < -0.4]
    elif axis == 'F': pieces = [e for e in cubes if e.z > 0.4]
    elif axis == 'B': pieces = [e for e in cubes if e.z < -0.4]

    angle = 90 * direction
    if axis in 'RL':   [setattr(e, 'rotation_x', e.rotation_x + angle) for e in pieces]
    elif axis in 'UD': [setattr(e, 'rotation_y', e.rotation_y + angle) for e in pieces]
    elif axis in 'FB': [setattr(e, 'rotation_z', e.rotation_z - angle) for e in pieces]
    reset_helper()

window.color = color.rgb(5, 5, 15)   

timer_text = Text(y=-0.35, origin=(0,0), scale=4.8, color=color.lime, text="0.00")
scramble_text = Text(y=0.42, origin=(0,0), scale=1.7, color=color.cyan)
controls_text = Text(
    "Horário:  W=U  S=D  A=L  D=R  Q=F  E=B\n"
    "Anti:     Z=U' X=D' C=L' V=R' F=F' R=B'",
    y=-0.43, origin=(0,0), scale=1.4, color=color.light_gray)

start_time = None
is_running = False

def generate_scramble():
    faces = ['R','L','U','D','F','B']
    scramble = []
    last = None
    for _ in range(25):
        face = random.choice([f for f in faces if f != last])
        last = face
        scramble.append(face + random.choice(["", "'", "2"]))
    return " ".join(scramble)

def apply_scramble(scramble_str):
    move_map = {'R':('R',1), 'R\'':('R',-1), 'R2':('R',2),
                'L':('L',1), 'L\'':('L',-1),
                'U':('U',1), 'U\'':('U',-1),
                'D':('D',1), 'D\'':('D',-1),
                'F':('F',1), 'F\'':('F',-1),
                'B':('B',1), 'B\'':('B',-1)}
    for m in scramble_str.split():
        if m in move_map:
            axis, d = move_map[m]
            times = 2 if m.endswith('2') else 1
            for _ in range(times):
                instant_rotate(axis, d)

def input(key):
    global start_time, is_running
    if key == 'space':
        if not is_running:
            sc = generate_scramble()
            scramble_text.text = sc
            apply_scramble(sc)
            start_time = time.perf_counter()
            is_running = True
            timer_text.color = color.lime
        else:
            is_running = False
            timer_text.color = color.yellow

    axis_map_clock = {'w':'U', 's':'D', 'a':'L', 'd':'R', 'q':'F', 'e':'B'}
    axis_map_anti  = {'z':'U', 'x':'D', 'c':'L', 'v':'R', 'f':'F', 'r':'B'}

    if key.lower() in axis_map_clock:
        axis = axis_map_clock[key.lower()]
        rotate_side(axis, 1)
    elif key.lower() in axis_map_anti:
        axis = axis_map_anti[key.lower()]
        rotate_side(axis, -1)

def update():
    if is_running and start_time:
        timer_text.text = f"{time.perf_counter() - start_time:.2f}"

def novo_scramble():
    sc = generate_scramble()
    scramble_text.text = sc
    apply_scramble(sc)

Button(text='Novo Scramble', color=color.azure, position=(0.75, -0.38), on_click=novo_scramble).fit_to_text()

window.color = color.black  
window.borderless = False   
window.vsync = True

scene.fog_density = 0
scene.ambient = color.black

EditorCamera()
camera.clip_plane_far = 100
camera.fov = 90

app.run()