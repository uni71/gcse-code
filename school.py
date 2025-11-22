import time
import random
import keyboard

# Game settings
chick_position = 0
rock_position = 20  # distance from chick
score = 0
is_jumping = False
jump_time = 0

print("🐥 Chick Jump Game")
print("Press SPACE to jump. Avoid the rocks!")
print("--------------------------------------")

while True:
    time.sleep(0.1)

    # Detect jump
    if keyboard.is_pressed("space") and not is_jumping:
        is_jumping = True
        jump_time = 3  # frames of jump

    # Update jump status
    if is_jumping:
        jump_time -= 1
        if jump_time <= 0:
            is_jumping = False

    # Move rock closer
    rock_position -= 1

    # If rock passed, reset
    if rock_position <= 0:
        rock_position = random.randint(15, 25)
        score += 1

    # Collision detection
    if rock_position == 1 and not is_jumping:
        print(f"\n💥 GAME OVER! Final Score: {score}")
        break

    # Render screen
    line = " " * chick_position + ("🐥" if not is_jumping else "🐤") + \
           " " * (rock_position - chick_position) + "🪨"
    print(line)

print("Thanks for playing!")
