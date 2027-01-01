#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10e31433

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_dotenv.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Configuration.Dotenv (the dotenv package), most of them that package's."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



import os  #3 (line in Coconut source)
import sys  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import ErrorCall  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Configuration.Dotenv import configParser  #11 (line in Coconut source)
from prelude.Configuration.Dotenv import defaultConfig  #11 (line in Coconut source)
from prelude.Configuration.Dotenv import load  #11 (line in Coconut source)
from prelude.Configuration.Dotenv import loadFile  #11 (line in Coconut source)
from prelude.Configuration.Dotenv import onMissingFile  #11 (line in Coconut source)
from prelude.Configuration.Dotenv import parseFile  #11 (line in Coconut source)
from prelude.Configuration.Dotenv.Environment import lookupEnv  #14 (line in Coconut source)
from prelude.Configuration.Dotenv.Environment import unsetEnv  #14 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import CommandInterpolation  #15 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import DoubleQuoted  #15 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import ParsedVariable  #15 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import SingleQuoted  #15 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import Unquoted  #15 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import VarInterpolation  #15 (line in Coconut source)
from prelude.Configuration.Dotenv.ParsedVariable import VarLiteral  #15 (line in Coconut source)
from prelude.tests.helpers import raised  #24 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #25 (line in Coconut source)

_text = VarLiteral  #27 (line in Coconut source)
_home = VarInterpolation("HOME")  #28 (line in Coconut source)
_parse = _coconut_partial(parse, configParser, "")  #29 (line in Coconut source)


@pytest.mark.parametrize("line, value", [  #32 (line in Coconut source)
    ("FOO=bar", Unquoted([_text("bar"),])),  #33 (line in Coconut source)
    ("FOO =bar", Unquoted([_text("bar"),])),  #34 (line in Coconut source)
    ("FOO =\t bar ", Unquoted([_text("bar"),])),  #35 (line in Coconut source)
    ('FOO="bar"', DoubleQuoted([_text("bar"),])),  #36 (line in Coconut source)
    ("FOO='bar' ", SingleQuoted([_text("bar"),])),  #37 (line in Coconut source)
    ('FOO="escaped\\"bar"', DoubleQuoted([_text('escaped"bar'),])),  #38 (line in Coconut source)
    ("FOO=", Unquoted([])),  #39 (line in Coconut source)
    ("FOO=$HOME", Unquoted([_home,])),  #40 (line in Coconut source)
    ("FOO=abc_$HOME", Unquoted([_text("abc_"), _home])),  #41 (line in Coconut source)
    ("FOO=${HOME}", Unquoted([_home,])),  #42 (line in Coconut source)
    ('FOO="abc_${HOME}"', DoubleQuoted([_text("abc_"), _home])),  #43 (line in Coconut source)
    ("FOO='$HOME'", SingleQuoted([_text("$HOME"),])),  #44 (line in Coconut source)
    ("FOO='abc_${HOME}'", SingleQuoted([_text("abc_${HOME}"),])),  #45 (line in Coconut source)
    ('FOO="bar\nbaz"', DoubleQuoted([_text("bar\nbaz"),])),  #46 (line in Coconut source)
    ("FOO=bar # this is foo", Unquoted([_text("bar"),])),  #47 (line in Coconut source)
    ('FOO="bar#baz" # comment', DoubleQuoted([_text("bar#baz"),])),  #48 (line in Coconut source)
    ("\n\t \n\n # HERE GOES FOO \nFOO=bar", Unquoted([_text("bar"),])),  #49 (line in Coconut source)
    ("FOO=$(command)", Unquoted([CommandInterpolation("command", []),])), (  #50 (line in Coconut source)
        "FOO=asdf_$(command)",  #52 (line in Coconut source)
        Unquoted([_text("asdf_"), CommandInterpolation("command", [])])), (  #53 (line in Coconut source)
        "FOO=$(foo-bar arg1 arg2)",  #56 (line in Coconut source)
        Unquoted([CommandInterpolation("foo-bar", ["arg1", "arg2"]),])), (  #57 (line in Coconut source)
        'FOO=$(foo.sh "arg 1"\narg2\n)',  #60 (line in Coconut source)
        Unquoted([CommandInterpolation("foo.sh", ["arg 1", "arg2"]),])),  #61 (line in Coconut source)
    ("FOO=$( )", Unquoted([_text(""),]))])  #63 (line in Coconut source)
@_coconut_lazy_annotated  #65 (line in Coconut source)
def test_values(line: str, value: T.Any) -> None:  #65 (line in Coconut source)
    assert _parse(line) == Right([ParsedVariable("FOO", value),])  #66 (line in Coconut source)



def test_lines() -> None:  #69 (line in Coconut source)
    two = [  #70 (line in Coconut source)
        ParsedVariable(name, Unquoted([_text(text),]))  #71 (line in Coconut source)
        for name, text in [("F_1", "a"), ("b", "c")]]  #72 (line in Coconut source)
    assert _parse("F_1=a\r\nb=c") == Right(two) == _parse("\n \t  \nF_1=a\n \nb=c\n")  #74 (line in Coconut source)
    assert _parse("") == Right([])  #75 (line in Coconut source)
    wrong = [  #76 (line in Coconut source)
        "lol$wut", "KEY=\nVALUE", "KEY\n=VALUE", "FOO-BAR=foobar", "45FOO_BAR=foobar",  #77 (line in Coconut source)
        "foo='bar'baz='buz'"]  #78 (line in Coconut source)
    assert all(((isinstance)(_parse(line), Left) for line in wrong))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lines)  #69 (line in Coconut source)


@pytest.fixture(autouse=True)  #83 (line in Coconut source)
def files(tmp_path, monkeypatch):  #84 (line in Coconut source)
    """The package's files, in a directory, and none of their variables."""  #85 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #86 (line in Coconut source)
    monkeypatch.setattr(os, "environ", os.environ.copy())  #87 (line in Coconut source)
    program = sys.executable.replace("\\", "\\\\")  #88 (line in Coconut source)
    texts = {  #89 (line in Coconut source)
        ".env": (  #90 (line in Coconut source)
            'DOTENV=true\nUNICODE_TEST=Manabí\nENVIRONMENT="$SOME_HOME"\nPREVIOUS="$DOTENV"\n'  #91 (line in Coconut source)
            + f'ME="$("{program}" -c \'print(6 * 7)\')"\nBLANK=\nQUOTED=\'$DOTENV\'\n'),  #92 (line in Coconut source)
        "dup": "FOO=first\nBAR=tender\nFOO=last\n",  #94 (line in Coconut source)
        "example": "DOTENV=\nUNICODE_TEST=\nANOTHER_ENV=\n",  #95 (line in Coconut source)
        "bad": "FOO-BAR=1\n"}  #96 (line in Coconut source)
    consume(map((lambda name: (tmp_path / name).write_text(texts[name], "utf-8")), texts))  #98 (line in Coconut source)



_look = _coconut_base_compose(lookupEnv, (unIO, 0, False))  #101 (line in Coconut source)


def test_load() -> None:  #104 (line in Coconut source)
    unIO(load(False, [("DOT_A", "first"), ("DOT_B", "second"), ("DOT_A", "third")]))  #105 (line in Coconut source)
    assert [_look("DOT_A"), _look("DOT_B")] == [Just("third"), Just("second")]  #106 (line in Coconut source)
    unIO(load(False, [("DOT_A", "new"),]))  #107 (line in Coconut source)
    assert _look("DOT_A") == Just("third")  #108 (line in Coconut source)
    unIO(load(True, [("DOT_A", "new"),]))  #109 (line in Coconut source)
    assert _look("DOT_A") == Just("new")  #110 (line in Coconut source)
    unIO(unsetEnv("DOT_A"))  #111 (line in Coconut source)
    assert _look("DOT_A") == nothing  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_load)  #104 (line in Coconut source)


def test_parse_file() -> None:  #115 (line in Coconut source)
    unIO(load(True, [("SOME_HOME", "/home/me"),]))  #116 (line in Coconut source)
    variables = [  #117 (line in Coconut source)
        ("DOTENV", "true"), ("UNICODE_TEST", "Manabí"), ("ENVIRONMENT", "/home/me"),  #118 (line in Coconut source)
        ("PREVIOUS", "true"), ("BLANK", ""), ("QUOTED", "$DOTENV")]  #119 (line in Coconut source)
    found = unIO(parseFile(".env"))  #121 (line in Coconut source)
    assert [(name, value) for name, value in found if name != "ME"] == variables  #122 (line in Coconut source)
    assert dict(found)["ME"].strip() == "42"  #123 (line in Coconut source)
    assert _look("DOTENV") == nothing  #124 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(parseFile("bad"))), ErrorCall)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_file)  #115 (line in Coconut source)


def test_load_file(capsys) -> None:  #128 (line in Coconut source)
    unIO(loadFile(defaultConfig))  #129 (line in Coconut source)
    assert _look("DOTENV") == Just("true") and _look("UNICODE_TEST") == Just("Manabí")  #130 (line in Coconut source)
    dup = defaultConfig._replace(configPath=["dup",])  #131 (line in Coconut source)
    error = raised(lambda: unIO(loadFile(dup._replace(allowDuplicates=False))))  #132 (line in Coconut source)
    assert "'FOO' is duplicated" in str(error) and _look("BAR") == nothing  #133 (line in Coconut source)
    assert capsys.readouterr().out == ""  #134 (line in Coconut source)
    unIO(loadFile(dup._replace(configVerbose=True)))  #135 (line in Coconut source)
    assert (_look("FOO"), _look("BAR")) == (Just("last"), Just("tender"))  #136 (line in Coconut source)
    assert capsys.readouterr().out == (  #137 (line in Coconut source)
        "[INFO]: Load env 'BAR' with value 'tender'\n[INFO]: Load env 'FOO' with value 'last'\n")  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_load_file)  #128 (line in Coconut source)


def test_examples() -> None:  #142 (line in Coconut source)
    config = defaultConfig._replace(configExamplePath=["example",])  #143 (line in Coconut source)
    error = raised(lambda: unIO(loadFile(config)))  #144 (line in Coconut source)
    assert str(error) == (  #145 (line in Coconut source)
        "The following variables are present in example, but not set in the current environment, "  #146 (line in Coconut source)
        + "or .env: ANOTHER_ENV")  #147 (line in Coconut source)
    unIO(load(True, [("ANOTHER_ENV", "hello"), ("DOTENV", "preset")]))  #149 (line in Coconut source)
    unIO(loadFile(config))  #150 (line in Coconut source)
    assert _look("DOTENV") == Just("preset")  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_examples)  #142 (line in Coconut source)


def test_missing_files() -> None:  #154 (line in Coconut source)
    missing = loadFile(defaultConfig._replace(configPath=[".foo",])).__fmap__(const(True))  #155 (line in Coconut source)
    assert unIO(onMissingFile(missing, IO.__pure__(False))) is False  #156 (line in Coconut source)
    there = loadFile(defaultConfig).__fmap__(const(True))  #157 (line in Coconut source)
    assert unIO(onMissingFile(there, IO.__pure__(False))) is True  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_missing_files)  #154 (line in Coconut source)
