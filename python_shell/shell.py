# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Python Shell (REPL) Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Python Shell (REPL) - A small command interpreter with variables and commands
#                       Skills: parsing, tokenization, REPL design
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# shell MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from python_shell.parser import Parser
from python_shell.executor import Executor
from python_shell.environment import Environment
from python_shell.commands import Commands


# --------------------------------------------------
# repl
# --------------------------------------------------
class REPL:
    def __init__(self):
        self.parser = Parser()
        self.executor = Executor()
        self.environment = Environment()
        self.commands = Commands()
    
    def start(self):
        print("Python Shell REPL. Type 'exit' to quit.")
        while True:
            try:
                user_input = input(">>> ")
                if user_input.strip().lower() == "exit":
                    print("Exiting Python Shell...")
                    break
                self.process_input(user_input)
            except Exception as e:
                print(f"Error: {e}")
    
    def process_input(self, user_input):
        tokens = self.parser.parse_input(user_input)
        result = self.executor.execute(tokens, self.environment)
        if result is not None:
            print(result)
