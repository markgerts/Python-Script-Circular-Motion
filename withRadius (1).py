import math

# Match your RTL
PIVOT_X = 320
PIVOT_Y = 160
SCREEN_W = 640
SCREEN_H = 480
OBJ_HALF = 16          # 32x32 object

# Center bounds so the object stays fully on screen
X_MIN = OBJ_HALF
X_MAX = SCREEN_W - OBJ_HALF
Y_MAX = SCREEN_H - OBJ_HALF

print("    always_comb begin")
print("        case (angle)")

for angle in range(0, 181):  # 0..180 inclusive
    # Angle convention:
    # 0   -> LEFT
    # 90  -> DOWN
    # 180 -> RIGHT
    # Screen coordinates: +x right, +y down
    theta = math.radians(angle) + math.pi
    dx = math.cos(theta)
    dy = -math.sin(theta)

    t_candidates = []

    # LEFT / RIGHT edges
    if dx < -1e-9:
        t_candidates.append((X_MIN - PIVOT_X) / dx)
    elif dx > 1e-9:
        t_candidates.append((X_MAX - PIVOT_X) / dx)

    # BOTTOM edge only (never TOP)
    if dy > 1e-9:
        t_candidates.append((Y_MAX - PIVOT_Y) / dy)

    # Nearest forward intersection
    t = min(t for t in t_candidates if t > 0)

    # Center position
    center_x = PIVOT_X + t * dx
    center_y = PIVOT_Y + t * dy

    # Convert to top-left
    topLeftX = center_x - OBJ_HALF
    topLeftY = center_y - OBJ_HALF

    # LUT outputs are offsets relative to pivot
    delta_x = int(round(topLeftX - PIVOT_X))
    delta_y = int(round(topLeftY - PIVOT_Y))

    # Compute actual radius (center distance)
    dx_center = int(round(center_x - PIVOT_X))
    dy_center = int(round(center_y - PIVOT_Y))
    radius = int(round(math.sqrt(dx_center*dx_center + dy_center*dy_center)))

    # SystemVerilog formatting
    dx_sv = f"-11'sd{abs(delta_x)}" if delta_x < 0 else f"11'sd{delta_x}"
    dy_sv = f"-11'sd{abs(delta_y)}" if delta_y < 0 else f"11'sd{delta_y}"

    print(
        f"            8'd{angle}: begin "
        f"delta_x = {dx_sv}; "
        f"delta_y = {dy_sv}; "
        f"radius  = 11'd{radius}; "
        f"end"
    )

print("            default: begin delta_x = 11'sd0; delta_y = 11'sd0; radius = 11'd0; end")
print("        endcase")
print("    end")
