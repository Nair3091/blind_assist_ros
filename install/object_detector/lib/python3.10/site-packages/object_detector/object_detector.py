import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
from ultralytics import YOLO

class ObjectDetector(Node):
    def __init__(self):
        super().__init__("object_detector")
        self.bridge = CvBridge()
        self.model = YOLO("/path/to/yolov8n.pt")

        self.subscription = self.create_subscription(
            Image, "/camera/image_raw", self.callback, 10)

        self.publisher = self.create_publisher(
            String, "/object_detection", 10)

    def callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        results = self.model(frame)

        detections = results[0].boxes

        for box in detections:
            cls = int(box.cls)
            conf = float(box.conf)
            if conf > 0.5:
                label = self.model.names[cls]
                self.publisher.publish(String(data=label))

def main():
    rclpy.init()
    node = ObjectDetector()
    rclpy.spin(node)
