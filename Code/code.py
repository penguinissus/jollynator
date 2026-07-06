# ... existing code ...
NUM_PIXELS = 30             # <-- change to match the length of your strip
BRIGHTNESS = 0.3            # 0.0 - 1.0

# ----------------------------------------------------------------------
# Boot beep settings — change these to taste
# ----------------------------------------------------------------------
BEEP_FREQ = 880            # Hz (pitch of the beep)
BEEP_DURATION = 0.15       # seconds


def play_tone(frequency, duration):
    """Play a single tone for the given duration (seconds)."""
    if frequency <= 0:
        time.sleep(duration)
        return
    buzzer = pwmio.PWMOut(PIEZO_PIN, frequency=int(frequency),
                          duty_cycle=0, variable_frequency=True)
    buzzer.duty_cycle = 2 ** 15  # 50% duty cycle -> audible tone
    time.sleep(duration)
    buzzer.deinit()
    time.sleep(0.02)  # small gap after the note


def wheel(pos):
# ... existing code ...
pixels = neopixel.NeoPixel(LED_PIN, NUM_PIXELS,
                           brightness=BRIGHTNESS, auto_write=False)

# 1. Play a short beep on boot
play_tone(BEEP_FREQ, BEEP_DURATION)

# 2. Rainbow forever
while True:
    rainbow_cycle(pixels, 0.01)