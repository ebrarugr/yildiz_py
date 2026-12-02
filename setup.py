from setuptools import setup

package_name = 'yildiz_py'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ebrar Ugur',
    maintainer_email='student@example.com',
    description='Turtlesim ile bes koseli yildiz cizimi',
    license='UNLICENSED',
    entry_points={'console_scripts': ['yildiz = yildiz_py.yildiz:main']},
)
