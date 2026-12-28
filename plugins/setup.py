from setuptools import setup, find_packages

setup(
    name='mkdocs-alpha-citations',
    version='0.1.0',
    packages=find_packages(),
    entry_points={
        'mkdocs.plugins': [
            'alpha_citations = alpha_citations:AlphaCitationsPlugin',
        ]
    },
    install_requires=['mkdocs>=1.0', 'pybtex'],
)
