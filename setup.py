from setuptools import find_packages , setup
from typing import List

HYPHEN_E_DOT = '-e .'

def get_requirements(file_path : str) -> List[str]:
    requirements = []
    with open(file_path) as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace('\n','')  for req in requirements]

        if HYPHEN_E_DOT in requirements:
            requirements.remove(HYPHEN_E_DOT)

        return requirements

setup(
    name = 'Credit Card Fraud Detection',
    version = '0.0.1',
    author = 'Anmol Gokhan',
    author_email = 'anmolgokhan02@gmail.com',
    install_requires = get_requirements('requirements.txt'), #list of dependenies that are required to run the project, can be left empty if there are no dependencis 
    packages = find_packages() #finds all the packages in the project and includes them in the distribution 
)