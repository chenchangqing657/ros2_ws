from setuptools import setup
from glob import glob

package_name = 'my_first_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='chen',
    maintainer_email='me@example.com',
    description='手写的最小 ROS2 包',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'hello = my_first_pkg.hello_node:main',
            'talker = my_first_pkg.talker_node:main',
            'listener = my_first_pkg.listener_node:main',
            'adder = my_first_pkg.adder_node:main',
            'client = my_first_pkg.client_node:main',
            'status_pub = my_first_pkg.status_pub_node:main',
            'status_sub = my_first_pkg.status_sub_node:main',
        ],
    },
)