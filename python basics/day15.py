import time
import sys

def type_text(text, speed=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

print("\n Now Playing...\n")
time.sleep(1.5)


print()
type_text("You are my sunshine...", 0.035)
time.sleep(0.8)

type_text("My only sunshine...", 0.035)
time.sleep(0.8)

type_text("You make me happy...", 0.035)
time.sleep(0.8)

type_text("When skies are gray...", 0.035)
time.sleep(1.2)

type_text("You'll never know dear...", 0.035)
time.sleep(1)

type_text("How much I love you...", 0.035)
time.sleep(1)

type_text("Please don't take...", 0.035)
time.sleep(0.8)

type_text("My sunshine away...", 0.035)
time.sleep(1.5)

print("\n End")