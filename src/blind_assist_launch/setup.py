from setuptools import find_packages, setup

package_name = 'blind_assist_launch'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
	('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/blind_assist.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='fatweeb',
    maintainer_email='dhruv14nair@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'blind_launch = blind_assist_launch.blind_assist:generate_launch_description',
        ],
    },

)
