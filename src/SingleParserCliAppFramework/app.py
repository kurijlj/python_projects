# app.py

"""
Application module for the SingleParserCliAppFramework.
Provides the main entry point and core functionality.
"""


# =============================================================================
#
# Copyright (C) <yyyy> <Author Name> <author@mail.com>
#
# This file is part of <program name>.
#
# This program is free software: you can redistribute it and/or modify it under
# the terms of the GNU General Public License as published by the Free Software
# Foundation, either version 3 of the License, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful, but
# WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
# FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for
# more details.
#
# You should have received a copy of the GNU General Public License along with
# this program.  If not, see <http://www.gnu.org/licenses/>.
#
# =============================================================================


# =============================================================================
#
# <Put documentation here>
#
# <yyyy>-<mm>-<dd> <Author Name> <author@mail.com>
#
# * <programfilename>.py: created.
#
# =============================================================================


# =============================================================================
# TODO:
# - CLI requirements specification:
#   - Interfecae has to provide following information about the application:
#     - Name
#     - Description
#     - License
#     - Year of creation
#     - Author name
#     - Author contact information (e.g., email)
#     - List of command-line arguments and options, including:
#       - Argument/option name
#       - Description
#       - Type (e.g., string, integer, boolean)
#       - Default value (if applicable)
#       - Whether the argument/option is required or optional
#     - Example usage of the application with the specified arguments
#       and options.
#   - App interface have to provide short usage information for the application,
#     which can be displayed when the user runs the application with a
#     help flag (e.g., --help).
#   - App interface have to handle wrong usage of the application, such as
#     missing required arguments or providing invalid argument values, and
#     provide informative error messages to the user.
#   - Implementation has to provide sample application that demonstrates the
#     usage of argparse library with logging and one positional argument and
#     one optional argument.
#
# - argparse workflow:
#   - Instantiate an ArgumentParser object with a program nane, usage,
#     description, and epilog.
#   - Define argument groups to organize related arguments together.
#   - Define the command-line arguments and options using the
#     add_argument method.
#   - Implement a class that serves as a wrapper for the ArgumentParser and
#     argument groups, providing a clean and intuitive interface for defining
#     and managing command-line arguments.
#   - Implement a class that serves as a builder for the ArgumentParser,
#     allowing for a fluent interface to construct the parser with the defined
#     arguments and options.
#   - Parse the command-line arguments using the parse_args method.
#   - Parsed arguments are retrieved as dictionary using  the vars function.
#   - Arguments are passed to factory method that validates the arguments and
#     returns appropriate application action based on the provided arguments.
#   - Both factory method and application action are implemented as strategy
#     pattern, which allows for easy extension and maintenance
#     of the application.
# =============================================================================


# =============================================================================
# Import dependencies
# =============================================================================

import argparse
from abc import ABC, abstractmethod

class AppInfo:
    """
    A class to hold application information such as name, description, license,
    year of creation, author name, and author contact information.
    """

    def __init__(
            self,
            name: str,
            description: str,
            license: str,
            version: str,
            year: int,
            author_name: str,
            author_contact: str,
            epilog_addition: str
            ) -> None:
        self.name = name
        self.description = description
        self.license = license
        self.version = version
        self.year = year
        self.author_name = author_name
        self.author_contact = author_contact

        bug_mail: str = ""
        if self.author_contact:
            bug_mail = f"Report bugs to <{self.author_contact}>."

        if "" == epilog_addition and "" == bug_mail:
            self.epilog = ""
        elif "" == epilog_addition:
            self.epilog = bug_mail
        elif "" == bug_mail:
            self.epilog = epilog_addition
        else:
            self.epilog = f"{epilog_addition}\n\n{bug_mail}"

class AppInfoBuilder:
    """
    A builder class for constructing an AppInfo object with a fluent interface.
    """

    def __init__(self) -> None:
        self._name: str = "application"
        self._description: str = "Framework for developing CLI Python "\
            + "applications using argparse library for parsing\n"\
            + "command line options.\n\n"\
            + "Mandatory arguments to long options are mandatory for short "\
            + "options too."
        self._license: str = "License GPLv3+: GNU GPL version 3 or later "\
            + "<http://gnu.org/licenses/gpl.html>\n"\
            + "This is free software: you are free to change and "\
            + "redistribute it.\n"\
            + "There is NO WARRANTY, to the extent permitted by law."
        self._version: str = "i.i.i"
        self._year: str = "yyyy"
        self._author_name: str = "Author Name"
        self._author_contact: str = "author@mail.com"
        self._epilog_addition: str = ""

    def set_name(self, name: str) -> 'AppInfoBuilder':
        self._name = name
        return self

    def set_description(self, description: str) -> 'AppInfoBuilder':
        self._description = description
        return self

    def set_license(self, license: str) -> 'AppInfoBuilder':
        self._license = license
        return self

    def set_version(self, version: str) -> 'AppInfoBuilder':
        self._version = version
        return self
    
    def set_year(self, year: str) -> 'AppInfoBuilder':
        self._year = year
        return self

    def set_author_name(self, author_name: str) -> 'AppInfoBuilder':
        self._author_name = author_name
        return self

    def set_author_contact(self, author_contact: str) -> 'AppInfoBuilder':
        self._author_contact = author_contact
        return self

    def set_epilog_addition(self, epilog_addition: str) -> 'AppInfoBuilder':
        self._epilog_addition = epilog_addition
        return self

    def build(self) -> AppInfo:
        return AppInfo(
            name=self._name,
            description=self._description,
            license=self._license,
            version=self._version,
            year=self._year,
            author_name=self._author_name,
            author_contact=self._author_contact,
            epilog_addition=self._epilog_addition
        )

class CompoundArgumentParser:
    """
    A wrapper class for argparse.ArgumentParser that provides a clean and
    intuitive interface for defining and managing command-line arguments.
    """

    def __init__(
            self,
            app_info: AppInfo
            ) -> None:
        self._parser = argparse.ArgumentParser(
            prog=app_info.name,
            description=app_info.description,
            epilog=app_info.epilog,
            formatter_class=argparse.RawDescriptionHelpFormatter
        )
        self._group: dict[str, argparse._ArgumentGroup] = {}
        self.add_argument(
            "optional arguments",
            '-V', '--version',
            action='store_true',
            help='print program version',
            dest='version',
            )
        self.add_argument(
            "optional arguments",
            '--usage',
            action='store_true',
            help='give a short usage message',
            dest='usage',
            )

    def add_group(self, group_name: str, description: str = "") -> None:
        if group_name not in self._group and group_name != "optional arguments":
            self._group[group_name] = self._parser.add_argument_group(
                group_name,
                description
            )

    def add_argument(self, group_name: str, *args, **kwargs) -> None:
        if group_name == "optional arguments":
            self._parser.add_argument(*args, **kwargs)
        elif group_name in self._group:
            self._group[group_name].add_argument(*args, **kwargs)
        else:
            self.add_group(group_name)
            self._group[group_name].add_argument(*args, **kwargs)

    def parse_args(self):
        return self._parser.parse_args()


class AbstractAppAction(ABC):
    """
    An abstract base class for an application action that can be executed based
    on parsed command-line arguments.
    """

    @abstractmethod
    def execute(self) -> None:
        pass

class AbstractAppActionFactory(ABC):
    """
    An abstract base class for a factory that creates application actions based
    on parsed command-line arguments.
    """

    @abstractmethod
    def create_action(self, args: dict) -> 'AbstractAppAction':
        pass

    def execute_action(self, args: dict) -> None:
        action = self.create_action(args)
        action.execute()


# =============================================================================
# Main application code
# =============================================================================

def main() -> None:
    """
    Main entry point for the application.
    """

    app_info = AppInfoBuilder().build()

    parser = CompoundArgumentParser(app_info)

    parsed_args = vars(parser.parse_args())

    print("Hello, World! This is the SingleParserCliAppFramework.")
    for arg, value in parsed_args.items():
        print(f"{arg}: {value}")


# =============================================================================
# Main execution block
# =============================================================================

if __name__ == "__main__":
    main()


# End of app.py
