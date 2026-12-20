#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1dea77ce

# Compiled with Coconut version 3.3.1-post_dev12
# This file was compiled from ../../prelude-source/tests/test_text_system.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the Text.*, System.*, and Numeric modules."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev12', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)
import os  #4 (line in Coconut source)

from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.Numeric import showHex  #10 (line in Coconut source)
from prelude.Numeric import showOct  #10 (line in Coconut source)
from prelude.Numeric import showBin  #10 (line in Coconut source)
from prelude.Numeric import showFFloat  #10 (line in Coconut source)
from prelude.Numeric import showEFloat  #10 (line in Coconut source)
from prelude.Numeric import showGFloat  #10 (line in Coconut source)
from prelude.Numeric import showFFloatAlt  #10 (line in Coconut source)
from prelude.Numeric import showHFloat  #10 (line in Coconut source)
from prelude.Numeric import showSigned  #10 (line in Coconut source)
from prelude.Numeric import showInt  #10 (line in Coconut source)
from prelude.Numeric import readHex  #10 (line in Coconut source)
from prelude.Numeric import readOct  #10 (line in Coconut source)
from prelude.Numeric import readDec  #10 (line in Coconut source)
from prelude.Numeric import readBin  #10 (line in Coconut source)
from prelude.Numeric import readSigned  #10 (line in Coconut source)
from prelude.Numeric import readFloat  #10 (line in Coconut source)
from prelude.Numeric import floatToDigits  #10 (line in Coconut source)
from prelude.Text.Printf import printf  #29 (line in Coconut source)
from prelude.Text.Printf import printfString  #29 (line in Coconut source)
from prelude.Text.Printf import hPrintf  #29 (line in Coconut source)
from prelude.Text.Read import readMaybe  #30 (line in Coconut source)
from prelude.Text.Read import readEither  #30 (line in Coconut source)
from prelude.System.IO import withFile  #31 (line in Coconut source)
from prelude.System.IO import ReadMode  #31 (line in Coconut source)
from prelude.System.IO import WriteMode  #31 (line in Coconut source)
from prelude.System.IO import AppendMode  #31 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #31 (line in Coconut source)
from prelude.System.IO import hPrint  #31 (line in Coconut source)
from prelude.System.IO import hGetLine  #31 (line in Coconut source)
from prelude.System.IO import hGetContents  #31 (line in Coconut source)
from prelude.System.IO import hIsEOF  #31 (line in Coconut source)
from prelude.System.IO import stdout  #31 (line in Coconut source)
from prelude.System.IO import hFlush  #31 (line in Coconut source)
from prelude.System.IO import BlockBuffering  #31 (line in Coconut source)
from prelude.System.IO import readFile  #31 (line in Coconut source)
from prelude.System.Exit import exitWith  #46 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #46 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #46 (line in Coconut source)
from prelude.System.Exit import die  #46 (line in Coconut source)
from prelude.System.Environment import getArgs  #47 (line in Coconut source)
from prelude.System.Environment import withArgs  #47 (line in Coconut source)
from prelude.System.Environment import lookupEnv  #47 (line in Coconut source)
from prelude.System.Environment import setEnv  #47 (line in Coconut source)
from prelude.System.Environment import unsetEnv  #47 (line in Coconut source)
from prelude.System.Environment import getEnv  #47 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e_U3d  #48 (line in Coconut source)
from prelude import _coconut_op_U3e_U3e_U3e  #49 (line in Coconut source)


def test_Numeric() -> None:  #52 (line in Coconut source)
    cases = [(showFFloat(Just(2), 3.14159), "3.14"), (showFFloat(Just(0), 2.5), "2"), (showFFloat(Just(2), 0.005), "0.00"), (showFFloat(Just(1), 0.96), "1.0"), (showFFloat(Just(3), -1.5), "-1.500"), (showFFloat(Just(1), 123.456), "123.5"), (showFFloat(nothing, 0.01), "0.01"), (showFFloat(nothing, 1e22), "10000000000000000000000.0"), (showFFloat(Just(2), float("nan")), "NaN"), (showFFloatAlt(Just(0), 3.0), "3."), (showEFloat(Just(2), 1234.5), "1.23e3"), (showEFloat(nothing, 1234.5), "1.2345e3"), (showEFloat(Just(0), 1234.5), "1e3"), (showEFloat(Just(1), 9.96), "1.0e1"), (showEFloat(nothing, 0.0), "0.0e0"), (showGFloat(Just(2), 0.05), "5.00e-2"), (showGFloat(nothing, 123.0), "123.0"), (showHex(255), "ff"), (showOct(8), "10"), (showBin(5), "101"), (showHFloat(-0.5), "-0x1p-1"), (showHFloat(212.21), "0x1.a86b851eb851fp7"), (showSigned(showInt, 7, -5), "(-5)"), (showSigned(showInt, 0, -5), "-5")]  #53 (line in Coconut source)
    for shower, expected in cases:  #79 (line in Coconut source)
        assert shower("") == expected, (shower(""), expected)  #80 (line in Coconut source)
    assert showHex(255)("!") == "ff!"  #81 (line in Coconut source)
    assert readHex("ff rest") == [(255, " rest"),]  #82 (line in Coconut source)
    assert readOct("17") == [(15, ""),]  #83 (line in Coconut source)
    assert readDec("12a") == [(12, "a"),]  #84 (line in Coconut source)
    assert readBin("101") == [(5, ""),]  #85 (line in Coconut source)
    assert readDec("x") == []  #86 (line in Coconut source)
    assert readSigned(readDec)("-12 x") == [(-12, " x"),]  #87 (line in Coconut source)
    assert readFloat("1.5e2 x") == [(150.0, " x"),]  #88 (line in Coconut source)
    assert floatToDigits(10, 0.3) == ([3,], 0)  #89 (line in Coconut source)
    assert floatToDigits(10, 1234.5) == ([1, 2, 3, 4, 5], 4)  #90 (line in Coconut source)
    assert floatToDigits(2, 0.75) == ([1, 1], 0)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Numeric)  #52 (line in Coconut source)


def test_Printf(capsys: T.Any) -> None:  #94 (line in Coconut source)
    cases = [(("%5.2f|%-4d|%s", 3.14159, 42, "hi"), " 3.14|42  |hi"), (("%d%%", 5), "5%"), (("%05d", -42), "-0042"), (("%x %X %#x %o %b", 255, 255, 255, 8, 5), "ff FF 0xff 10 101"), (("%e", 1234.5), "1.2345e3"), (("%.3e", 1234.5), "1.234e3"), (("%f", 3.14), "3.14"), (("%g", 1e-5), "1.0e-5"), (("%+d", 5), "+5"), (("% d", 5), " 5"), (("%c%c", "a", "b"), "ab"), (("%*d", 5, 1), "    1"), (("%-*d|", 3, 1), "1  |"), (("%.2s", "hello"), "he"), (("%v %v %v %v", 1, 1.5, "x", "xy"), "1 1.5 x xy"), (("%s", [1, 2]), "[1,2]"), (("%.3d", 7), "007"), (("%8.3f", -3.14159), "  -3.142")]  #95 (line in Coconut source)
    for args, expected in cases:  #115 (line in Coconut source)
        assert printfString(*args) == expected, (args, printfString(*args), expected)  #116 (line in Coconut source)
    for bad in [("%d",), ("%d", 1, 2), ("%y", 1), ("%",)]:  #117 (line in Coconut source)
        try:  #118 (line in Coconut source)
            printfString(*bad)  #119 (line in Coconut source)
        except Exception as err:  #120 (line in Coconut source)
            assert str(err).startswith("printf:")  #121 (line in Coconut source)
        else:  #122 (line in Coconut source)
            assert False, bad  #123 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)(printf("%s=%d\n", "x", 3), hPrintf(stdout, "%03d\n", 7)))  #124 (line in Coconut source)
    assert capsys.readouterr().out == "x=3\n007\n"  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Printf)  #94 (line in Coconut source)


def test_Read() -> None:  #128 (line in Coconut source)
    assert readMaybe("12") == Just(12)  #129 (line in Coconut source)
    assert readMaybe("x") == nothing  #130 (line in Coconut source)
    assert readMaybe("1", float) == Just(1.0)  #131 (line in Coconut source)
    assert readEither("[1,") == Left("Prelude.read: no parse")  #132 (line in Coconut source)
    assert readEither("Just 1") == Right(Just(1))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_Read)  #128 (line in Coconut source)


def test_System_IO(tmp_path: T.Any, capsys: T.Any) -> None:  #136 (line in Coconut source)
    path = str(tmp_path / "f.txt")  #137 (line in Coconut source)
    unIO(withFile(path, WriteMode(), lambda h: (_coconut_op_U3e_U3e_U3e)(hPutStrLn(h, "line1"), hPrint(h, Just(1)))))  #138 (line in Coconut source)
    unIO(withFile(path, AppendMode(), lambda h: hPutStrLn(h, "line3")))  #139 (line in Coconut source)
    result = unIO(withFile(path, ReadMode(), lambda h: (_coconut_op_U3e_U3e_U3e_U3d)(hGetLine(h), (lambda l1: (_coconut_op_U3e_U3e_U3e_U3d)(hIsEOF(h), (lambda eof: (_coconut_op_U3e_U3e_U3e_U3d)(hGetContents(h), (lambda rest: (_coconut_op_U3e_U3e_U3e_U3d)(hIsEOF(h), (lambda eof2: pure((l1, eof, rest, eof2))))))))))))  #140 (line in Coconut source)
    assert result == ("line1", False, "Just 1\nline3\n", True)  #146 (line in Coconut source)
    assert unIO(readFile(path)) == "line1\nJust 1\nline3\n"  #147 (line in Coconut source)
    unIO((_coconut_op_U3e_U3e_U3e)(hPutStrLn(stdout, "to stdout"), hFlush(stdout)))  #148 (line in Coconut source)
    assert capsys.readouterr().out == "to stdout\n"  #149 (line in Coconut source)
    assert show(BlockBuffering(Just(10))) == "BlockBuffering (Just 10)"  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_System_IO)  #136 (line in Coconut source)


def test_System_Exit(capsys: T.Any) -> None:  #153 (line in Coconut source)
    for action, code in [(exitWith(ExitFailure(3)), 3), (exitSuccess, 0), (die("oops"), 1)]:  #154 (line in Coconut source)
        try:  #155 (line in Coconut source)
            unIO(action)  #156 (line in Coconut source)
        except SystemExit as err:  #157 (line in Coconut source)
            assert err.code == code, _coconut_assert_msg('err.code == code', 'err.code', err.code, 'code', code)  #158 (line in Coconut source)
        else:  #159 (line in Coconut source)
            assert False  #160 (line in Coconut source)
    assert capsys.readouterr().err == "oops\n"  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_System_Exit)  #153 (line in Coconut source)


def test_System_Environment() -> None:  #164 (line in Coconut source)
    assert unIO(withArgs(["a", "b"], getArgs)) == ["a", "b"]  #165 (line in Coconut source)
    name = "COCONUT_PRELUDE_TEST_VAR"  #166 (line in Coconut source)
    assert unIO(lookupEnv(name)) == nothing  #167 (line in Coconut source)
    assert unIO((_coconut_op_U3e_U3e_U3e)(setEnv(name, "1"), lookupEnv(name))) == Just("1")  #168 (line in Coconut source)
    assert unIO(getEnv(name)) == "1"  #169 (line in Coconut source)
    unIO(unsetEnv(name))  #170 (line in Coconut source)
    assert name not in os.environ, _coconut_assert_msg('name not in os.environ', 'name', name, 'os.environ', os.environ)  #171 (line in Coconut source)
    try:  #172 (line in Coconut source)
        unIO(getEnv(name))  #173 (line in Coconut source)
    except OSError:  #174 (line in Coconut source)
        pass  #175 (line in Coconut source)
    else:  #176 (line in Coconut source)
        assert False  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_System_Environment)  #164 (line in Coconut source)
