import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import onnxruntime as ort
import numpy as np

class StairsDetector(Node):
    def __init__(self):
        super().__init__("stairs_detector")
        self.bridge = CvBridge()

        self.session = ort.InferenceSession("/path/to/mobilenetv3_stairs.onnx")

        self.subscription = self.create_subscription(
            Image, "/camera/image_raw", self.callback, 10)

        self.publisher = self.create_publisher(
            String, "/stairs_detection", 10)

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        frame_resized = cv2.resize(frame, (224, 224))
        inp = np.expand_dims(frame_resized.transpose(2,0,1), axis=0).astype(np.float32)

        outputs = self.session.run(None, {"input": inp})
        label = int(np.argmax(outputs[0]))

        if label == 1:
            self.publisher.publish(String(data="Stairs Ahead"))

def main():
    rclpy.init()
    node = StairsDetector()
    rclpy.spin(node)
