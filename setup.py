from setuptools import find_packages, setup
from typing import List

HYPEN_E_DOT = '-e .'

def get_requirements(file_path: str) -> List[str]:
    '''
    this function will return the list of requirements
    '''
    requirements = []
    with open(file_path) as file_obj:
        # Read lines and immediately strip whitespace/newlines
        requirements = [line.strip() for line in file_obj.readlines()]

        # Remove empty lines and the '-e .' trigger
        requirements = [req for req in requirements if req and req != HYPEN_E_DOT]
            
    return requirements

setup(
    name='mlproject',
    version='0.0.1',
    author='Harish',
    author_email='getintouchwithharish@gmail.com',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt')
)