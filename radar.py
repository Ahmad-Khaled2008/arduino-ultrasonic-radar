import math
import sys
import pygame
import serial

# --- Configuration ---
SERIAL_PORT = "COM3"  # Change to your Arduino port
BAUD_RATE = 9600
MAX_RANGE_CM = 100  # Max distance represented on the radar radius

WIDTH, HEIGHT = 900, 540
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT - 50
RADIUS = min(WIDTH // 2 - 60, HEIGHT - 90)

# Colors (classic radar green theme)
BG_COLOR = (8, 16, 10)
GRID_COLOR = (25, 75, 35)
SWEEP_COLOR = (60, 255, 110)
OBJECT_COLOR = (255, 65, 65)
TEXT_COLOR = (140, 255, 170)

def open_serial(port, baud):
    try:
        ser = serial.Serial(port, baud, timeout=0.05)
        print(f"Connected to {port} at {baud} baud.")
        return ser
    except serial.SerialException as exc:
        print(f"Warning: Could not open {port} ({exc}). Running in demo sweep mode.")
        return None

def polar_to_screen(angle_deg, distance_cm):
    clamped_dist = max(0.0, min(float(distance_cm), float(MAX_RANGE_CM)))
    r = (clamped_dist / MAX_RANGE_CM) * RADIUS
    rad = math.radians(angle_deg)
    x = CENTER_X + int(r * math.cos(rad))
    y = CENTER_Y - int(r * math.sin(rad))
    return x, y

def draw_radar_grid(screen, font):
    # Range rings (25%, 50%, 75%, 100% of MAX_RANGE_CM)
    for frac in (0.25, 0.5, 0.75, 1.0):
        r = int(RADIUS * frac)
        pygame.draw.arc(
            screen,
            GRID_COLOR,
            (CENTER_X - r, CENTER_Y - r, r * 2, r * 2),
            0,
            math.pi,
            1,
        )
        dist_label = int(MAX_RANGE_CM * frac)
        label_surf = font.render(f"{dist_label}cm", True, GRID_COLOR)
        screen.blit(label_surf, (CENTER_X + r + 4, CENTER_Y - 16))

    # Angle lines every 30 degrees
    for angle in range(0, 181, 30):
        end_x, end_y = polar_to_screen(angle, MAX_RANGE_CM)
        pygame.draw.line(screen, GRID_COLOR, (CENTER_X, CENTER_Y), (end_x, end_y), 1)
        deg_x, deg_y = polar_to_screen(angle, MAX_RANGE_CM + 8)
        deg_surf = font.render(f"{angle}°", True, GRID_COLOR)
        screen.blit(deg_surf, (deg_x - 12, deg_y - 10))

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Ultrasonic Servo Radar")
    clock = pygame.time.Clock()
    font = pygame.font.SysFont("consolas", 16)
    hud_font = pygame.font.SysFont("consolas", 20, bold=True)

    ser = open_serial(SERIAL_PORT, BAUD_RATE)

    current_angle = 90
    current_distance = MAX_RANGE_CM
    # Store recent detections: angle -> (distance_cm, ttl_frames)
    detections = {}

    # Demo mode fallback state if Arduino port isn't connected
    demo_angle = 15
    demo_dir = 1

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        # Read incoming serial lines
        if ser and ser.is_open:
            while ser.in_waiting:
                try:
                    line = ser.readline().decode("utf-8", errors="ignore").strip()
                    if "," in line:
                        parts = line.split(",")
                        angle_val = int(parts[0])
                        dist_val = int(float(parts[1]))
                        if 0 <= angle_val <= 180:
                            current_angle = angle_val
                            current_distance = dist_val
                            if dist_val < MAX_RANGE_CM:
                                detections[angle_val] = [dist_val, 45]
                except ValueError:
                    pass
        else:
            # Simulated sweep when serial port is unavailable
            current_angle = demo_angle
            current_distance = 35 if 75 <= demo_angle <= 105 else MAX_RANGE_CM
            if current_distance < MAX_RANGE_CM:
                detections[demo_angle] = [current_distance, 35]
            demo_angle += demo_dir * 2
            if demo_angle >= 165:
                demo_angle = 165
                demo_dir = -1
            elif demo_angle <= 15:
                demo_angle = 15
                demo_dir = 1

        screen.fill(BG_COLOR)
        draw_radar_grid(screen, font)

        # Draw sweep beam
        sweep_x, sweep_y = polar_to_screen(current_angle, MAX_RANGE_CM)
        pygame.draw.line(screen, SWEEP_COLOR, (CENTER_X, CENTER_Y), (sweep_x, sweep_y), 3)

        # Draw detected objects and fade them out over time
        expired_angles = []
        for ang, data in detections.items():
            dist_cm, ttl = data
            obj_x, obj_y = polar_to_screen(ang, dist_cm)
            pygame.draw.circle(screen, OBJECT_COLOR, (obj_x, obj_y), 7)
            data[1] -= 1
            if data[1] <= 0:
                expired_angles.append(ang)

        for ang in expired_angles:
            del detections[ang]

        # HUD telemetry
        status_text = (
            f"Angle: {current_angle:3d} deg   |   "
            f"Distance: {current_distance:3d} cm   |   "
            f"Max Range: {MAX_RANGE_CM} cm"
        )
        hud_surf = hud_font.render(status_text, True, TEXT_COLOR)
        screen.blit(hud_surf, (20, 18))

        pygame.display.flip()
        clock.tick(60)

    if ser and ser.is_open:
        ser.close()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()