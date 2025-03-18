"""Setup script for my_project."""

import importlib
import os
import subprocess
import sys

import packaging.version
import pybind11
from setuptools import Extension, setup
from setuptools.command.build_ext import build_ext

version_module_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), "my_project", "version.py")
spec = importlib.util.spec_from_file_location("version", version_module_path)  # type: ignore
version_module = importlib.util.module_from_spec(spec)  # type: ignore
sys.modules["version"] = version_module
spec.loader.exec_module(version_module)  # type: ignore
version_content = version_module.__version__
package_version = packaging.version.parse(version_content)
setup.version = str(package_version)


class CMakeExtension(Extension):
    """CMake extension for my_project."""

    def __init__(self, name, sourcedir=""):
        """Initialize the CMake extension.

        Args:
            name (str): The name of the extension.
            sourcedir (str): The source directory of the extension.
        """
        Extension.__init__(self, name, sources=[])
        self.sourcedir = os.path.abspath(os.path.dirname(__file__))


class CMakeBuild(build_ext):
    """CMake build for my_project."""

    def build_extension(self, ext):
        """Build the extension.

        Args:
            ext (CMakeExtension): The extension to build.
        """
        extdir = os.path.abspath(os.path.dirname(self.get_ext_fullpath(ext.name)))

        build_temp = os.path.join(self.build_temp, "build")

        os.makedirs(build_temp, exist_ok=True)
        os.makedirs(extdir, exist_ok=True)

        # 현재 실행 중인 Python 인터프리터의 정보를 가져옴

        cmake_args = [f"-DCMAKE_LIBRARY_OUTPUT_DIRECTORY={extdir}", "-DCMAKE_BUILD_TYPE=Release"]
        # Add pybind11 path to CMAKE_PREFIX_PATH
        pybind11_cmake_dir = pybind11.get_cmake_dir()
        cmake_args.append(f"-Dpybind11_DIR={pybind11_cmake_dir}")

        subprocess.check_call(["cmake", ext.sourcedir] + cmake_args, cwd=build_temp)

        subprocess.check_call(["cmake", "--build", "."], cwd=build_temp)


setup(
    name="my_project",
    packages=["my_project"],
    version=setup.version,
    ext_modules=[CMakeExtension("my_project.lib.my_project_core")],
    cmdclass={"build_ext": CMakeBuild},
    zip_safe=False,
    package_data={
        "my_project": ["lib/*.so", "lib/*.pyd", "lib/*.pyi"],
    },
    include_package_data=True,
)
