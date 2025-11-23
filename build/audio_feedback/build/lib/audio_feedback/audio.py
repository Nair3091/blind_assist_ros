import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from gtts import gTTS
import os
import sounddevice as sd
import soundfile as sf

class AudioFeedback(Node):
    def __init__(self):
        super().__init__("audio_feedback")

        self.subscription1 = self.create_subscription(
            String, "/stairs_detection", self.speak, 10)

        self.subscription2 = self.create_subscription(
            String, "/object_detection", self.speak, 10)

    def speak(self, msg):
        tts = gTTS(msg.data)
        tts.save("alert.mp3")

        data, fs = sf.read("alert.mp3")
        sd.play(data, fs)
        sd.wait()

def main():
    rclpy.init()
    node = AudioFeedback()
    rclpy.spin(node)
