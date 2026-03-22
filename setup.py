from setuptools import setup, find_packages

setup(
    name="aetheris",
    version="1.0.0",
    description="Advanced Red Team Toolkit for Phishing Simulation",
    author="Aetheris Team",
    packages=find_packages(),
    install_requires=[
        "aiohttp>=3.8.0",
        "aiohttp-session>=2.11.0",
        "beautifulsoup4>=4.11.0",
        "click>=8.1.0",
        "cryptography>=41.0.0",
        "pyyaml>=6.0",
        "redis>=4.5.0",
        "requests>=2.28.0",
        "flask>=2.3.0",
        "flask-socketio>=5.3.0",
        "pyppeteer>=1.0.2",
        "curl_cffi>=0.5.10",
        "websockets>=12.0",
        "eth-utils>=2.3.0",
        "pymetasploit3>=1.0.3",
    ],
    extras_require={
        "ai": ["transformers>=4.36.0", "torch>=2.1.0"],
        "elastic": ["elasticsearch>=8.0.0"],
        "full": ["transformers>=4.36.0", "torch>=2.1.0", "elasticsearch>=8.0.0"],
    },
    entry_points={
        "console_scripts": ["aetheris=aetheris.cli:cli"],
    },
    include_package_data=True,
    package_data={"aetheris": ["reporting/dashboard/templates/*.html"]},
    python_requires=">=3.8",
)
