import board
import digitalio
import time

# Collect all GPIO pins that can be used for input
possible_pins = [
    getattr(board, name)
    for name in dir(board)
    if name.startswith("GP")  # only GPIOs
]

# Initialize each pin as input with pull-up
pins = []
for p in possible_pins:
    try:
        dio = digitalio.DigitalInOut(p)
        dio.direction = digitalio.Direction.INPUT
        dio.pull = digitalio.Pull.UP
        pins.append((p, dio))
    except Exception as e:
        pass  # skip pins that can't be used

print("Monitoring GPIO pins for button presses... (Ctrl+C to stop)")
print("Press a button and watch the serial console.")

last_states = {p: dio.value for p, dio in pins}

while True:
    for p, dio in pins:
        current = dio.value
        if current != last_states[p]:
            state = "PRESSED" if not current else "RELEASED"
            print(f"{p}: {state}")
            last_states[p] = current
    time.sleep(0.05)
 