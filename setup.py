from glob import glob
import os

from setuptools import setup

package_name = 'kki_asv_sim'

setup(
    name=package_name,
    version='0.1.0',
    description='ROS 2 mission controller and Gazebo Harmonic simulation for the KKI robot navigation project',
    packages=[],
    py_modules=['course', 'planner', 'mission'],
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name],
        ),
        ('share/' + package_name, ['package.xml']),
        (
            os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py'),
        ),
        (
            os.path.join('share', package_name, 'config'),
            glob('config/*.yaml'),
        ),
        (
            os.path.join('share', package_name, 'worlds'),
            ['kki_asv_world.sdf'],
        ),
        (
            os.path.join('share', package_name, 'rviz'),
            ['kki.rviz'],
        ),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aisyalavisas-ux',
    maintainer_email='aisyalavisas@gmail.com',
    license='UNLICENSED',
    entry_points={
        'console_scripts': [
            'kki_mission = mission:main',
        ],
    },
)
