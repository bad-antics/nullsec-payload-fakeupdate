from setuptools import setup,find_packages
setup(name="nullsec-payload-fakeupdate",version="2.0.0",author="bad-antics",description="WiFi captive portal fake update page simulation",packages=find_packages(where="src"),package_dir={"":"src"},python_requires=">=3.8")
