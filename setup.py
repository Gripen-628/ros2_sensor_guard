
from setuptools import find_packages, setup

package_name = 'ros2_sensor_guard'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Gripen-628',
    maintainer_email='[ymt.furu@gmail.com]',
    description='A ROS 2 package for monitoring sensor data.',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'sensor_guard = ros2_sensor_guard.sensor_guard:main',
        ],
    },
)
