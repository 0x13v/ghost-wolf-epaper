from setuptools import setup, find_packages
from pathlib import Path

# Read requirements from requirements.txt
requirements_path = Path(__file__).parent / 'requirements.txt'
with open(requirements_path) as f:
    requirements = [line.strip() for line in f if line.strip() and not line.startswith('#')]

# Read long description from README.md
readme_path = Path(__file__).parent / 'README.md'
with open(readme_path, 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name='ghostwolf-epaper',
    version='0.1.0',
    description='Ghost-Wolf E-Paper Display Library',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='0x13v',
    author_email='ox13v@0x13v.com',
    url='https://github.com/0x13v/ghost-wolf-epaper',
    packages=find_packages(include=['ghostwolf_epaper*']),
    install_requires=requirements,
    python_requires='>=3.8',
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
    ],
    # Optional: Uncomment to add command-line tools
    # entry_points={
    #     'console_scripts': [
    #         'ghostwolf=ghostwolf_epaper.cli:main',
    #     ],
    # },
)