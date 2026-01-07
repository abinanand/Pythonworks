"""
Abstraction
    Hiding implementation details
    abc.py => class ABC, abstract method

"""

from abc import ABC
from abc import abstractmethod

class Editor(ABC):

    @abstractmethod
    def create_module_and_package(self):
        pass

    @abstractmethod
    def edit(self):
        pass

    @abstractmethod
    def execute(self):
        pass

    @abstractmethod
    def debug(self):
        pass

class Vscode(Editor):

    def create_module_and_package(self):
        print("Vscode create module and packages")

    def edit(self):
        print("Vscode edit")

    def execute(self):
        print("Vscode execute")

    def debug(self):
        print("Vscode debug")

vscode_instance = Vscode()
vscode_instance.create_module_and_package()
vscode_instance.edit()
vscode_instance.execute()
vscode_instance.debug()