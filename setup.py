from setuptools import setup, find_packages

setup(
    name="iflow-mcp_aws-samples-mcp-mcp",
    version="0.1.0",
    description="MCP server for controlling Minecraft using the Model Context Protocol",
    py_modules=["minecraft", "logger"],
    packages=["tools"],
    package_data={"tools": ["*.py"]},
    include_package_data=True,
    install_requires=[
        "black>=25.1.0",
        "mcp[cli]>=1.8.0",
        "mcpi>=1.2.1",
    ],
    python_requires=">=3.11",
)