# Copyright 2019-2020 Lawrence Livermore National Security, LLC and other
# Archspec Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import pathlib

import archspec


def test_version():
    assert archspec.__version__ == "0.2.9"
    with open("pyproject.toml") as fp:
        assert 'version = "' + archspec.__version__ + '"\n' in fp.read()


def test_py_typed():
    assert archspec.__file__ is not None
    py_typed = pathlib.Path(archspec.__file__).parent / "py.typed"
    assert py_typed.is_file()
