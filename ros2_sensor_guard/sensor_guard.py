
# Copyright 2026 Gripen-628
# SPDX-License-Identifier: Apache-2.0

import math

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String


def classify_sensor_value(
    value,
    warning_threshold=50.0,
    error_threshold=80.0
):
    """Classify a sensor value based on configured thresholds."""
    if warning_threshold >= error_threshold:
        raise ValueError(
            'warning_threshold must be less than error_threshold'
        )

    if not math.isfinite(value):
        return 'INVALID'
    elif value < warning_threshold:
        return 'NORMAL'
    elif value < error_threshold:
        return 'WARNING'
    else:
        return 'ERROR'


class SensorGuard(Node):

    def __init__(self):
        super().__init__('sensor_guard')

        self.declare_parameter('warning_threshold', 50.0)
        self.declare_parameter('error_threshold', 80.0)

        self.warning_threshold = (
            self.get_parameter('warning_threshold').value
        )
        self.error_threshold = (
            self.get_parameter('error_threshold').value
        )

        if self.warning_threshold >= self.error_threshold:
            raise ValueError(
                'warning_threshold must be less than error_threshold'
            )

        self.subscription = self.create_subscription(
            Float32,
            '/sensor_value',
            self.sensor_callback,
            10
        )

        self.publisher = self.create_publisher(
            String,
            '/sensor_status',
            10
        )

        self.get_logger().info('Sensor Guard started.')

    def sensor_callback(self, msg):
        value = msg.data

        status = classify_sensor_value(
            value,
            self.warning_threshold,
            self.error_threshold
        )

        output = String()
        output.data = status
        self.publisher.publish(output)

        self.get_logger().info(
            f'Sensor value: {value:.2f}, Status: {status}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = SensorGuard()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
