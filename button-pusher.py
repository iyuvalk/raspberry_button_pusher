from flask import Flask
import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)
SERVO_PIN = 18
GPIO.setup(SERVO_PIN, GPIO.OUT)

pwm = GPIO.PWM(SERVO_PIN, 50) # 50 Hz
pwm.start(90)
is_currently_pressed = False

def move_servo(angle):
    duty = 2 + (angle / 18)
    pwm.ChangeDutyCycle(duty)
    time.sleep(0.5)
    pwm.ChangeDutyCycle(0)

app = Flask(__name__)

@app.route("/press")
def press():
    global is_currently_pressed
    move_servo(0)
    time.sleep(1)
    move_servo(90)
    is_currently_pressed = not is_currently_pressed
    return "Pressed!"

@app.route("/on")
def turn_on():
    global is_currently_pressed
    if not is_currently_pressed:
        return press()
    else:
        return "Already on!"

@app.route("/off")
def turn_off():
    global is_currently_pressed
    if is_currently_pressed:
        return press()
    else:
        return "Already off!"

@app.route("/state")
def get_state():
    global is_currently_pressed
    return {
      True: "On",
      False: "Off"
    }[is_currently_pressed]

move_servo(90)
app.run(host="0.0.0.0", port=80)
