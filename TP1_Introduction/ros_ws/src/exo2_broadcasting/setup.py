from setuptools import find_packages, setup

package_name = 'exo2_broadcasting'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/exo2.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Esteban Peregrina',
    maintainer_email='contact.estebanperegrina@gmail.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'robot_broadcaster = exo2_broadcasting.robot_broadcaster:main',
            'sub_system = exo2_broadcasting.sub_system:main',
            'backup_broadcaster = exo2_broadcasting.backup_broadcaster:main',
        ],
    },
)
