#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x975edde0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_copilot.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Copilot, whose C is compiled and run, if there's a compiler."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import math  #3 (line in Coconut source)
import random  #4 (line in Coconut source)
import shutil  #5 (line in Coconut source)
import subprocess  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude import atan2  #11 (line in Coconut source)
from prelude import signum  #11 (line in Coconut source)
from prelude import sin  #11 (line in Coconut source)
from prelude import sqrt  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.Copilot import Core as C  #15 (line in Coconut source)
from prelude.Copilot.Compile.C99 import compiled  #16 (line in Coconut source)
from prelude.Copilot.Compile.C99 import compileWith  #16 (line in Coconut source)
from prelude.Copilot.Compile.C99 import CSettings  #16 (line in Coconut source)
from prelude.Copilot.Core import typeNameDefault  #17 (line in Coconut source)
from prelude.Copilot.Interpret import ArrayIdxOutofBounds  #18 (line in Coconut source)
from prelude.Copilot.Interpret import CSV  #18 (line in Coconut source)
from prelude.Copilot.Interpret import DivideByZero  #18 (line in Coconut source)
from prelude.Copilot.Interpret import evaluate  #18 (line in Coconut source)
from prelude.Copilot.Interpret import ExecTrace  #18 (line in Coconut source)
from prelude.Copilot.Interpret import interpret as interpretAs  #18 (line in Coconut source)
from prelude.Copilot.Interpret import NoExtsInterp  #18 (line in Coconut source)
from prelude.Copilot.Interpret import NotEnoughValues  #18 (line in Coconut source)
from prelude.Copilot.Interpret import Table  #18 (line in Coconut source)
from prelude.Copilot.Language import Operators as O  #29 (line in Coconut source)
from prelude.Copilot.Language.Reify import DifferentTypes  #30 (line in Coconut source)
from prelude.Copilot.Language.Reify import DropAppliedToNonAppend  #30 (line in Coconut source)
from prelude.Copilot.Language.Reify import DropIndexOverflow  #30 (line in Coconut source)
from prelude.Copilot.Language.Reify import TooMuchRecursion  #30 (line in Coconut source)
from prelude.Copilot.Library import LTL  #33 (line in Coconut source)
from prelude.Copilot.Library import MTL  #33 (line in Coconut source)
from prelude.Copilot.Library import PTLTL  #33 (line in Coconut source)
from prelude.Copilot.Library.Clocks import clk  #34 (line in Coconut source)
from prelude.Copilot.Library.Clocks import clk1  #34 (line in Coconut source)
from prelude.Copilot.Library.Clocks import period  #34 (line in Coconut source)
from prelude.Copilot.Library.Clocks import phase  #34 (line in Coconut source)
from prelude.Copilot.Library.RegExp import copilotRegexp  #35 (line in Coconut source)
from prelude.Copilot.Library.RegExp import copilotRegexpB  #35 (line in Coconut source)
from prelude.Copilot.Library.Stacks import stack  #36 (line in Coconut source)
from prelude.Copilot.Library.Stacks import stack_  #36 (line in Coconut source)
from prelude.Copilot.Library.StateMachines import StateMachine  #37 (line in Coconut source)
from prelude.Copilot.Library.StateMachines import stateMachine  #37 (line in Coconut source)
from prelude.Copilot.Library.StateMachines import stateMachineEnum  #37 (line in Coconut source)
from prelude.Copilot.Library.Statistics import max_  #40 (line in Coconut source)
from prelude.Copilot.Library.Statistics import mean  #40 (line in Coconut source)
from prelude.Copilot.Library.Statistics import meanNow  #40 (line in Coconut source)
from prelude.Copilot.Library.Statistics import min_  #40 (line in Coconut source)
from prelude.Copilot.Library.Statistics import sum_  #40 (line in Coconut source)
from prelude.Copilot.Library.Utils import case_  #41 (line in Coconut source)
from prelude.Copilot.Library.Utils import cycle  #41 (line in Coconut source)
from prelude.Copilot.Library.Utils import nfoldr1  #41 (line in Coconut source)
from prelude.Copilot.Library.Utils import nscanl1  #41 (line in Coconut source)
from prelude.Copilot.Library.Utils import nscanr  #41 (line in Coconut source)
from prelude.Copilot.Library.Utils import select  #41 (line in Coconut source)
from prelude.Copilot.Library.Utils import tails  #41 (line in Coconut source)
from prelude.Copilot.Library.Utils import take  #41 (line in Coconut source)
from prelude.Copilot.Library.Voting import aMajority  #44 (line in Coconut source)
from prelude.Copilot.Library.Voting import majority  #44 (line in Coconut source)
from prelude.Copilot.PrettyPrint import prettyPrint  #45 (line in Coconut source)
from prelude.Copilot.Theorem import _failing  #46 (line in Coconut source)
from prelude.Copilot.Theorem import CounterExample  #46 (line in Coconut source)
from prelude.Copilot.Theorem import Invalid  #46 (line in Coconut source)
from prelude.Copilot.Theorem import InvalidCex  #46 (line in Coconut source)
from prelude.Copilot.Theorem import prove  #46 (line in Coconut source)
from prelude.Copilot.Theorem import proveWithCounterExample  #46 (line in Coconut source)
from prelude.Copilot.Theorem import Unknown  #46 (line in Coconut source)
from prelude.Copilot.Theorem import UnknownCex  #46 (line in Coconut source)
from prelude.Copilot.Theorem import Valid  #46 (line in Coconut source)
from prelude.Copilot.Theorem import ValidCex  #46 (line in Coconut source)
from prelude.Ersatz.Solver import cdcl  #58 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.Copilot")  # NOQA (all of it is tested)  #59 (line in Coconut source)
from prelude.Language.Copilot import *  # NOQA (all of it is tested)  #59 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #59 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U2b_U2b  #60 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U26_U26  #60 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U7c_U7c  #60 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U3d_U3d_U3e  #60 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U21_U21  #60 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U3d_U2e  #60 (line in Coconut source)
from prelude.Language.Copilot import _coconut_op_U3d_U24  #60 (line in Coconut source)
from prelude.System.Environment import withArgs  #69 (line in Coconut source)
from prelude.tests.helpers import raised  #70 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("x", 'Int16'), ("y", 'Array[T.Literal[2], Word8]')]), Struct):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('x', 'y')  #73 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        x: Int16  #73 (line in Coconut source)
        y: Array[T.Literal[2], Word8]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #73 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #73 (line in Coconut source)
        __iter_getitem__ = None  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #73 (line in Coconut source)


class Body(_coconut.NamedTuple("Body", [("name", 'Word8'), ("at", 'Point'), ("mass", 'float')]), Struct):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('name', 'at', 'mass')  #76 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        name: Word8  #76 (line in Coconut source)
        at: Point  #76 (line in Coconut source)
        mass: float  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, at, mass,) = _coconut.data_field_getters(3)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #76 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #76 (line in Coconut source)
        __iter_getitem__ = None  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'at', 'mass'))  #76 (line in Coconut source)


compiler = ((shutil.which("clang") if (__coconut_none_coalesce_0__ := shutil.which("gcc")) is None else __coconut_none_coalesce_0__) if (__coconut_none_coalesce_1__ := shutil.which("cc")) is None else __coconut_none_coalesce_1__)  #79 (line in Coconut source)

needs_compiler = pytest.mark.skipif(compiler is None, reason="there's no C compiler")  #81 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def values(stream: O.Stream[T.Any], steps: int=6) -> T.List[T.Any]:  #84 (line in Coconut source)
    """What a stream has in its first steps."""  #85 (line in Coconut source)
    _coconut_where_trace_0 = evaluate(steps, reified(observer("x", stream)))  #87 (line in Coconut source)


    return _coconut_tail_call_of(list)(_coconut_where_trace_0.interpObservers[0][1])  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(values)  #84 (line in Coconut source)


def plain(stream: O.Stream[T.Any], steps: int=6) -> T.List[T.Any]:  #90 (line in Coconut source)
    """The same, as ints or bools."""  #91 (line in Coconut source)
    return [x if type(x) is bool else int(x) for x in values(stream, steps)]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #90 (line in Coconut source)


nats: O.Stream[Word32] = (_coconut_op_U2b_U2b)([Word32(0),], (lambda: nats + 1))  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def bools(text: str) -> O.Stream[bool]:  #98 (line in Coconut source)
    return _coconut_tail_call_of(externB)(text, [c == "1" for c in text])  #98 (line in Coconut source)


# What's in the specification of Haskell's Heater example:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bools)  #98 (line in Coconut source)


temp = externW8("temperature", [200, 130, 90, 170])  #104 (line in Coconut source)
celsius = unsafeCast(Float, temp) * (150.0 / 255.0) - 50.0  #105 (line in Coconut source)


@do  #108 (line in Coconut source)
@_coconut_lazy_annotated  #109 (line in Coconut source)
async def heater() -> Spec:  #109 (line in Coconut source)
    await trigger("heaton", celsius < 18.0, [celsius,])  #110 (line in Coconut source)
    return trigger("heatoff", celsius > 21.0, [celsius,])  #111 (line in Coconut source)



def test_heater():  #114 (line in Coconut source)
    spec = reified(heater())  #115 (line in Coconut source)
    assert interpretAs(CSV(), 4, spec) == (  #116 (line in Coconut source)
        "#\nheatoff,67.647064\n#\nheatoff,26.470589\n#\nheaton,2.9411774\n#\nheatoff,50.000008\n")  #117 (line in Coconut source)
    assert interpretAs(Table(), 2, spec).splitlines()[0].split() == [  #119 (line in Coconut source)
        "heaton:",  #120 (line in Coconut source)
        "heatoff:"]  #121 (line in Coconut source)
    assert prettyPrint(spec).startswith(  #123 (line in Coconut source)
        'trigger "heaton" = ((((cast) Ext_temperature * 0.5882353) - 50.0) < 18.0) [\n'  #124 (line in Coconut source)
        + "  arg (((cast) Ext_temperature * 0.5882353) - 50.0)\n  ]\n")  #125 (line in Coconut source)



def test_streams():  #129 (line in Coconut source)
    fib: O.Stream[Word32] = (_coconut_op_U2b_U2b)([Word32(1), Word32(1)], (lambda: fib + drop(1, fib)))  #130 (line in Coconut source)
    assert plain(fib, 8) == [1, 1, 2, 3, 5, 8, 13, 21]  #131 (line in Coconut source)
    assert plain(nats % 3) == [0, 1, 2, 0, 1, 2]  #132 (line in Coconut source)
    assert plain(drop(1, fib) + drop(1, constant(Word32(5)))) == [6, 7, 8, 10, 13, 18]  #133 (line in Coconut source)
    # (what's made from streams that start early enough can be dropped from too)
    assert plain(drop(1, fib * 2 - 1)) == [1, 3, 5, 9, 15, 25]  #135 (line in Coconut source)
    assert plain((_coconut_op_U3d_U3d_U3e)((nats > 2), (nats == 4))) == [True, True, True, False, True, False]  #136 (line in Coconut source)
    assert plain(mux(nats < 2, nats, 7)) == [0, 1, 7, 7, 7, 7]  #137 (line in Coconut source)
    assert plain(local(nats + 1, lambda x: x * x)) == [1, 4, 9, 16, 25, 36]  #138 (line in Coconut source)
    assert plain((_coconut_op_U26_U26)(O.not_((_coconut_op_U7c_U7c)((nats == 1), (nats == 2))), True), 4) == [  #139 (line in Coconut source)
        True,  #140 (line in Coconut source)
        False,  #141 (line in Coconut source)
        False,  #142 (line in Coconut source)
        True]  #143 (line in Coconut source)
    assert plain((_coconut_op_U2b_U2b)([True,], PTLTL.previous(nats == 0)), 4) == [True, False, True, False]  #145 (line in Coconut source)
    assert repr(fib) == "<Stream of Word32>"  #146 (line in Coconut source)



def test_numbers_wrap_around():  #149 (line in Coconut source)
    small: O.Stream[Word8] = (_coconut_op_U2b_U2b)([Word8(254),], (lambda: small + 1))  #150 (line in Coconut source)
    signed: O.Stream[Int8] = (_coconut_op_U2b_U2b)([Int8(126),], (lambda: signed + 1))  #151 (line in Coconut source)
    assert plain(small, 4) == [254, 255, 0, 1]  #152 (line in Coconut source)
    assert plain(signed, 4) == [126, 127, -128, -127]  #153 (line in Coconut source)
    assert plain(cast(Int32, signed) * 2, 3) == [252, 254, -256]  #154 (line in Coconut source)
    assert plain(unsafeCast(Word8, signed), 3) == [126, 127, 128]  #155 (line in Coconut source)
    assert values(cast(Word8, nats % 2 == 1), 2) == [Word8(0), Word8(1)]  #156 (line in Coconut source)



def test_division():  #159 (line in Coconut source)
    i: O.Stream[Int32] = (_coconut_op_U2b_U2b)([Int32(-7),], (lambda: i + 7))  #160 (line in Coconut source)
    assert plain(O.div(i, 2), 3) == [-3, 0, 3]  #161 (line in Coconut source)
    assert plain(i % 4, 3) == [1, 0, 3]  #162 (line in Coconut source)
    assert plain(O.mod(i, -4), 3) == [-3, 0, -1]  #163 (line in Coconut source)
    assert (isinstance)(raised(lambda: values(O.div(i, i), 2)), DivideByZero)  #164 (line in Coconut source)
    # (only what's needed is worked out, as in C)
    assert plain(mux(i == 0, 0, O.div(14, i)), 3) == [-2, 0, 2]  #166 (line in Coconut source)
    assert "division by zero" in str(raised(lambda: O.div(i, 0)))  #167 (line in Coconut source)



def test_floating():  #170 (line in Coconut source)
    d = constD(0.25)  #171 (line in Coconut source)
    x: O.Stream[float] = (_coconut_op_U2b_U2b)([0.5,], (lambda: x * 2))  #172 (line in Coconut source)
    assert values(sqrt(x * 2), 3) == [1.0, math.sqrt(2), 2.0]  #173 (line in Coconut source)
    assert values(sin(x), 2) == [math.sin(0.5), math.sin(1)]  #174 (line in Coconut source)
    assert values(O.floor(x) + O.ceiling(x), 2) == [1.0, 2.0]  #175 (line in Coconut source)
    assert values(atan2(x, 1.0), 1) == [math.atan2(0.5, 1),]  #176 (line in Coconut source)
    assert values(signum(x - 1), 3) == [-1.0, 0.0, 1.0]  #177 (line in Coconut source)
    assert values(O.logBase(2.0, x), 3) == [-1.0, 0.0, 1.0]  #178 (line in Coconut source)
    assert values(x**2.0 + d, 2) == [0.5, 1.25]  #179 (line in Coconut source)
    assert values(abs(-x) / 0.0, 1) == [math.inf,]  #180 (line in Coconut source)
    assert values(O.recip(x), 2) == [2.0, 1.0]  #181 (line in Coconut source)
    assert values(constF(0.1) + 0.2, 1) == [Float(0.3),]  #182 (line in Coconut source)
    assert str(Float(0.1)) == "0.1"  #183 (line in Coconut source)
    assert float(Float(0.1)) != 0.1  #184 (line in Coconut source)



def test_constants_are_folded():  #187 (line in Coconut source)
    def node(stream: T.Any) -> T.Any:  #188 (line in Coconut source)
        return stream.streamNode  #188 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(node, None, lambda: {"T": lambda: T})  #188 (line in Coconut source)


    x: T.Any = nats  #189 (line in Coconut source)
    assert [x + 0 is x, x * 1 is x, 1 * x is x, O.div(x, 1) is x] == [True,] * 4  #190 (line in Coconut source)
    assert node(x * 0) == O.Const(Word32(0))  #191 (line in Coconut source)
    assert node(constW8(3) * 4 + 1) == O.Const(Word8(13))  #192 (line in Coconut source)
    assert node(constW8(200)**2) == O.Const(Word8(40000 % 256))  #193 (line in Coconut source)
    assert node((_coconut_op_U26_U26)(false, (x == 1))) == O.Const(False)  #194 (line in Coconut source)
    assert node((_coconut_op_U7c_U7c)((x == 1), True)) == O.Const(True)  #195 (line in Coconut source)
    assert mux(True, x, 1) is x  #196 (line in Coconut source)
    assert plain(constW32(2)**x) == [1, 2, 4, 8, 16, 32]  #197 (line in Coconut source)



def test_bits():  #200 (line in Coconut source)
    assert plain((nats << 2) | 1, 3) == [1, 5, 9]  #201 (line in Coconut source)
    assert plain(nats >> 1, 4) == [0, 0, 1, 1]  #202 (line in Coconut source)
    assert plain((nats & 1) ^ 3, 2) == [3, 2]  #203 (line in Coconut source)
    assert plain(~cast(Word64, nats) & 15, 3) == [15, 14, 13]  #204 (line in Coconut source)
    assert plain(constW8(1) << nats * 4, 3) == [1, 16, 0]  #205 (line in Coconut source)
    assert plain(constI8(-128) >> nats * 4, 3) == [-128, -8, -1]  #206 (line in Coconut source)



def test_structs_and_arrays():  #209 (line in Coconut source)
    start = Body(Word8(1), Point(Int16(2), Array(Word8(3), Word8(4))), 0.5)  #210 (line in Coconut source)
    body: T.Any = (_coconut_op_U2b_U2b)([start,], (lambda: (_coconut_op_U3d_U24)(((_coconut_op_U21_U21)(  #211 (line in Coconut source)
        body, "at")),  #212 (line in Coconut source)
            (lambda at: (_coconut_op_U3d_U24)(((_coconut_op_U21_U21)(at, "y")), (lambda y: (_coconut_op_U3d_U2e)(((_coconut_op_U21_U21)(y, (nats % 2))), (at.y[0] + 1))))))))  #213 (line in Coconut source)
    assert values(body.at.y, 3) == [  #216 (line in Coconut source)
        Array(Word8(3), Word8(4)), Array(Word8(4), Word8(4)), Array(Word8(4), Word8(5))]  #217 (line in Coconut source)
    assert plain(((_coconut_op_U3d_U2e)((_coconut_op_U21_U21)(body.at, "x"), Int16(9))).x, 1) == [9,]  #219 (line in Coconut source)
    assert C.showWithType(Body, start) == "<name:1,at:<x:2,y:[3,4]>,mass:0.5>"  #220 (line in Coconut source)
    assert (isinstance)(raised(lambda: body.nothing), AttributeError)  #221 (line in Coconut source)
    assert (isinstance)(raised(lambda: body.at.y[2]), IndexError)  #222 (line in Coconut source)
    assert (isinstance)(raised(lambda: values(body.at.y[nats + 1], 2)), ArrayIdxOutofBounds)  #223 (line in Coconut source)
    assert [*map(typeNameDefault, ["BatteryPack", "Volts", "HTTPServer", "ABc"]),] == [  #224 (line in Coconut source)
        "battery_pack", "volts", "http_server", "a_bc"]  #225 (line in Coconut source)



def test_mistakes():  #229 (line in Coconut source)
    made = count()  #230 (line in Coconut source)

    @_coconut_tco  #232 (line in Coconut source)
    def growing() -> O.Stream[Word32]:  #232 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U2b_U2b))([Word32(next(iter(made)) * 0),],  #232 (line in Coconut source)
            (lambda: growing() + 1))  #233 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(growing, None, lambda: {"O": lambda: O, "Word32": lambda: Word32})  #232 (line in Coconut source)


    assert [type(raised(thunk)) for thunk in (  #236 (line in Coconut source)
        lambda: values(growing()),  #237 (line in Coconut source)
        lambda: values(drop(1, nats)),  #238 (line in Coconut source)
        lambda: values(drop(1, temp)),  #239 (line in Coconut source)
        lambda: values(externB("nothing")),  #240 (line in Coconut source)
        lambda: values(extern(bool, "few", Just([True,]))),  #241 (line in Coconut source)
        lambda: values((_coconut_op_U26_U26)((externB("x") == externB("y")), (externW8("x") == 1)))  #242 (line in Coconut source)
        )] == [  #243 (line in Coconut source)
        TooMuchRecursion,  #244 (line in Coconut source)
        DropIndexOverflow,  #245 (line in Coconut source)
        DropAppliedToNonAppend,  #246 (line in Coconut source)
        NoExtsInterp,  #247 (line in Coconut source)
        NotEnoughValues,  #248 (line in Coconut source)
        DifferentTypes]  #249 (line in Coconut source)
    assert [str(raised(thunk)) for thunk in (  #251 (line in Coconut source)
        lambda: constant(3),  #252 (line in Coconut source)
        lambda: nats + constW8(1),  #253 (line in Coconut source)
        lambda: nats + 1.5,  #254 (line in Coconut source)
        lambda: cast(Word8, nats),  #255 (line in Coconut source)
        lambda: O.and_(nats, True),  #256 (line in Coconut source)
        lambda: extern(int, "x"),  #257 (line in Coconut source)
        lambda: nats / 2  #258 (line in Coconut source)
        )] == [  #259 (line in Coconut source)
        "Copilot error: which type of numbers is 3 from? Write Word32(3), for example",  #260 (line in Coconut source)
        "Copilot error: this needs a stream of Word32, rather than of Word8; "  #261 (line in Coconut source)
        + "cast and unsafeCast make one from another",  #262 (line in Coconut source)
        "Copilot error: 1.5 isn't a Word32",  #263 (line in Coconut source)
        "Copilot error: Word32 can't always be turned into Word8: there's unsafeCast",  #264 (line in Coconut source)
        "Copilot error: this needs a stream of bool, rather than of Word32; "  #265 (line in Coconut source)
        + "cast and unsafeCast make one from another",  #266 (line in Coconut source)
        "Copilot error: int isn't a type of Copilot's: those are bool, Int8 to Int64, Word8 to "  #267 (line in Coconut source)
        + "Word64, Float, float, Array[T.Literal[n], t], and subclasses of Struct",  #268 (line in Coconut source)
        "Copilot error: / isn't for streams of Word32"]  #269 (line in Coconut source)
    assert (isinstance)(raised(lambda: bool(nats == 1)), TypeError)  #271 (line in Coconut source)
    assert (isinstance)(raised(lambda: list(nats)), TypeError)  #272 (line in Coconut source)



def test_properties():  #275 (line in Coconut source)
    @do  #276 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Spec": lambda: not TYPE_CHECKING and Spec})  #277 (line in Coconut source)
    async def spec() -> Spec:  #277 (line in Coconut source)
        ref = await prop("small", forAll(nats < 10))  #278 (line in Coconut source)
        return prop("not " + ref.propName, notProp(forAll(nats < 10)))  #279 (line in Coconut source)


    assert prettyPrint(reified(spec())) == (  #281 (line in Coconut source)
        '(Word32) s0 = [0] ++ (s0 + 1)\nproperty "small" = forall ((s0 < 10))\n'  #282 (line in Coconut source)
        + 'property "not small" = exists (not (s0 < 10))\n')  #283 (line in Coconut source)


# The libraries:



def test_clocks():  #290 (line in Coconut source)
    assert plain(clk(period(3), phase(1))) == [False, True, False, False, True, False]  #291 (line in Coconut source)
    assert plain(clk1(period(Word8(3)), phase(2))) == [  #292 (line in Coconut source)
        False,  #293 (line in Coconut source)
        False,  #294 (line in Coconut source)
        True,  #295 (line in Coconut source)
        False,  #296 (line in Coconut source)
        False,  #297 (line in Coconut source)
        True]  #298 (line in Coconut source)
    assert "phase must be less" in str(raised(lambda: clk(period(2), phase(2))))  #300 (line in Coconut source)



def test_utils():  #303 (line in Coconut source)
    numbers = cycle([*map(Word8, [3, 1, 2, 5]),])  #304 (line in Coconut source)
    assert [plain(s, 2) for s in take(3, numbers)] == [[3, 1], [1, 2], [2, 5]]  #305 (line in Coconut source)
    assert plain(next(iter(tails(numbers))), 2) == [3, 1]  #306 (line in Coconut source)
    assert plain(nfoldr1(3, (_coconut_minus), numbers), 2) == [4, 4]  #307 (line in Coconut source)
    assert [plain(s, 1) for s in nscanl1(3, (_coconut.operator.add), numbers)] == [[3,], [4,], [6,]]  #308 (line in Coconut source)
    assert [plain(s, 1) for s in nscanr(2, (_coconut.operator.add), constW8(10), numbers)] == [  #309 (line in Coconut source)
        [14,], [11,], [10,]]  #310 (line in Coconut source)
    assert (  #314 (line in Coconut source)
        plain(case_([nats == 1, nats == 2], [numbers, constW8(9), constW8(0)]), 4)  #315 (line in Coconut source)
        == [0, 1, 9, 0])  #316 (line in Coconut source)
    assert plain(select([nats, nats * 2, nats * 3], nats), 4) == [0, 2, 6, 9]  #318 (line in Coconut source)
    assert [plain(f(2, numbers), 3) for f in (sum_, max_, min_)] == [  #319 (line in Coconut source)
        [4, 3, 7],  #320 (line in Coconut source)
        [3, 2, 5],  #321 (line in Coconut source)
        [1, 1, 2]]  #322 (line in Coconut source)
    assert values(mean(2, cycle([1.0, 2.0])), 1) == [1.5,]  #324 (line in Coconut source)
    assert plain(meanNow([numbers, numbers + 2]), 2) == [4, 2]  #325 (line in Coconut source)



def test_voting():  #328 (line in Coconut source)
    votes = [nats, constW32(1), nats % 2]  #329 (line in Coconut source)
    chosen = majority(votes)  #330 (line in Coconut source)
    assert plain(chosen, 4) == [0, 1, 0, 1]  #331 (line in Coconut source)
    assert plain(aMajority(votes, chosen), 4) == [True, True, False, True]  #332 (line in Coconut source)



def test_stacks():  #335 (line in Coconut source)
    pops, pushes = bools("000111"), bools("111000")  #336 (line in Coconut source)
    assert plain(stack(3, Word32(99), pops, pushes, nats)) == [99, 0, 1, 2, 1, 0]  #337 (line in Coconut source)
    both = bools("111111")  #338 (line in Coconut source)
    assert plain(stack(3, Word32(99), both, both, nats), 3) == [99, 99, 99]  #339 (line in Coconut source)
    assert plain(stack_(3, Word32(99), both, both, nats), 3) == [99, 0, 1]  #340 (line in Coconut source)



def test_state_machines():  #343 (line in Coconut source)
    go = bools("010010")  #344 (line in Coconut source)
    machine = StateMachine(Word8(0), 1, O.not_(go), [(0, O.not_(go), 0), (0, go, 1)], 7)  #345 (line in Coconut source)
    assert plain(stateMachine(machine)) == [0, 1, 1, 1, 7, 7]  #346 (line in Coconut source)
    enum = StateMachine(  #347 (line in Coconut source)
        False, True, O.not_(go), [(False, O.not_(go), False), (False, go, True)], False)  #348 (line in Coconut source)
    assert plain(stateMachineEnum(enum)) == [0, 1, 1, 1, 0, 0]  #350 (line in Coconut source)



def test_regular_expressions():  #353 (line in Coconut source)
    numbers = externI8("numbers", [1, 1, 2, -3, 1, 2])  #354 (line in Coconut source)
    # (what's been matched is known in the next step)
    assert plain(copilotRegexp(numbers, "<1>+(<2>|<-3>)*", false)) == [  #356 (line in Coconut source)
        True, True, True, True, True, False]  #357 (line in Coconut source)
    assert plain(copilotRegexp(bools("11011"), "TRUE+", false), 5) == [  #359 (line in Coconut source)
        True, True, True, False, False]  #360 (line in Coconut source)
    # (after a reset it starts again with the next value)
    assert plain(copilotRegexp(bools("11011"), "1+", bools("00100")), 5) == [  #363 (line in Coconut source)
        True, True, True, False, False]  #364 (line in Coconut source)
    assert plain(copilotRegexpB("<a>(<b>)*", {"a": nats == 0, "b": nats < 3}, false), 5) == [  #366 (line in Coconut source)
        True, True, True, True, False]  #367 (line in Coconut source)
    assert [  #369 (line in Coconut source)
        phrase in str(raised(lambda: copilotRegexp(numbers, text, false)))  #370 (line in Coconut source)
        for text, phrase in [  #371 (line in Coconut source)
            ("<1>", "finite path"),  #372 (line in Coconut source)
            ("<1>*", "epsilon"),  #373 (line in Coconut source)
            ("<1", "parsing")]] == [True,  #374 (line in Coconut source)
        ] * 3  #376 (line in Coconut source)



def test_past_logic():  #379 (line in Coconut source)
    s, t = bools("0010010"), bools("1101111")  #380 (line in Coconut source)
    assert plain(PTLTL.previous(s), 7) == [False, False, False, True, False, False, True]  #381 (line in Coconut source)
    assert plain(PTLTL.alwaysBeen(t), 4) == [True, True, False, False]  #382 (line in Coconut source)
    assert plain(PTLTL.eventuallyPrev(s), 4) == [False, False, True, True]  #383 (line in Coconut source)



def test_future_logic():  #386 (line in Coconut source)
    s = (_coconut_op_U2b_U2b)([c == "1" for c in "0011101"], false)  #387 (line in Coconut source)
    assert plain(LTL.always(1, s), 6) == [False, False, True, True, False, False]  #388 (line in Coconut source)
    assert plain(LTL.eventually(1, s), 6) == [False, True, True, True, True, True]  #389 (line in Coconut source)
    assert plain(LTL.next_(s), 4) == [False, True, True, True]  #390 (line in Coconut source)
    assert plain(LTL.until(2, O.not_(s), s), 3) == [True, True, True]  #391 (line in Coconut source)
    assert plain(LTL.release(1, s, s), 3) == [False, False, True]  #392 (line in Coconut source)



@_coconut_tco  #395 (line in Coconut source)
def _naive(name: str, l: int, u: int, s: _coconut.typing.Sequence[bool], t: _coconut.typing.Sequence[bool], i: int) -> bool:  #395 (line in Coconut source)
    """What an operator says at a time, by its definition, for a clock that counts the steps."""  #396 (line in Coconut source)
    _coconut_where_later_0 = range(i + l, i + u + 1)  #407 (line in Coconut source)
    _coconut_where_earlier_0 = range(max(i - u, 0), i - l + 1)  #408 (line in Coconut source)


    if name == "until":  #398 (line in Coconut source)
        return _coconut_tail_call_of(any)((t[j] and all(s[i:j]) for j in _coconut_where_later_0))  #398 (line in Coconut source)
    if name == "since":  #399 (line in Coconut source)
        return _coconut_tail_call_of(any)((t[j] and all(s[j + 1:i + 1]) for j in _coconut_where_earlier_0))  #399 (line in Coconut source)
    if name == "matchingUntil":  #400 (line in Coconut source)
        return _coconut_tail_call_of(any)((t[j] and all(s[i:j + 1]) for j in _coconut_where_later_0))  #400 (line in Coconut source)
    if name == "matchingSince":  #401 (line in Coconut source)
        return _coconut_tail_call_of(any)((t[j] and all(s[j:i + 1]) for j in _coconut_where_earlier_0))  #401 (line in Coconut source)
    if name == "release":  #402 (line in Coconut source)
        return _coconut_tail_call_of(all)((t[j] or any(s[i:j]) for j in _coconut_where_later_0))  #402 (line in Coconut source)
    if name == "trigger":  #403 (line in Coconut source)
        return _coconut_tail_call_of(all)((t[j] or any(s[j + 1:i + 1]) for j in _coconut_where_earlier_0))  #403 (line in Coconut source)
    if name == "matchingRelease":  #404 (line in Coconut source)
        return _coconut_tail_call_of(all)((t[j] or any(s[i:j + 1]) for j in _coconut_where_later_0))  #404 (line in Coconut source)
    return _coconut_tail_call_of(all)((t[j] or any(s[j:i + 1]) for j in _coconut_where_earlier_0))  #405 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_naive)  #395 (line in Coconut source)


@pytest.mark.parametrize("name", [  #411 (line in Coconut source)
    "until",  #412 (line in Coconut source)
    "since",  #413 (line in Coconut source)
    "matchingUntil",  #414 (line in Coconut source)
    "matchingSince",  #415 (line in Coconut source)
    "release",  #416 (line in Coconut source)
    "trigger",  #417 (line in Coconut source)
    "matchingRelease",  #418 (line in Coconut source)
    "matchingTrigger"])  #419 (line in Coconut source)
def test_metric_logic(name):  #421 (line in Coconut source)
    def check(seed: int) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #422 (line in Coconut source)
        _coconut_where_rng_0 = random.Random(seed)  #426 (line in Coconut source)
        _coconut_where_l_0, _coconut_where_u_0 = _coconut_where_rng_0.choice([(0, 1), (0, 3), (1, 2), (2, 2)])  #427 (line in Coconut source)
        _coconut_where_s_0, _coconut_where_t_0 = ([_coconut_where_rng_0.random() < 0.6 for _ in range(14)] for _ in range(2))  #428 (line in Coconut source)
        # (long enough to look ahead)
        _coconut_where_clock_0: T.Any = (_coconut_op_U2b_U2b)([*map(Word32, range(10, 30)),], (lambda: _coconut_where_clock_0 + 20))  #430 (line in Coconut source)

        return (plain(getattr(MTL, name)(_coconut_where_l_0, _coconut_where_u_0, _coconut_where_clock_0, 1, (_coconut_op_U2b_U2b)(_coconut_where_s_0, false), (_coconut_op_U2b_U2b)(_coconut_where_t_0, false)), 9)[3:],  #423 (line in Coconut source)
            [_naive(name, _coconut_where_l_0, _coconut_where_u_0, _coconut_where_s_0, _coconut_where_t_0, i) for i in range(3, 9)])  #424 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "T": lambda: T})  #422 (line in Coconut source)


    found = list(map(check, range(40)))  #432 (line in Coconut source)
    assert [x for x, _ in found] == [y for _, y in found]  #433 (line in Coconut source)


# C:



_FORMATS = {  #439 (line in Coconut source)
    **{tp: "%lld" for tp in (bool, Int8, Int16, Int32, Int64)},  #440 (line in Coconut source)
    **{tp: "%llu" for tp in (Word8, Word16, Word32, Word64)},  #441 (line in Coconut source)
    Float: "%a",  #442 (line in Coconut source)
    float: "%a"}  #443 (line in Coconut source)


if TYPE_CHECKING:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def _written(tp: T.Any, x: T.Any) -> str:  #447 (line in Coconut source)
        """A value in C."""  #447 (line in Coconut source)

        _coconut_case_tp_0 = tp  #450 (line in Coconut source)
        _coconut_case_x_0 = x  #450 (line in Coconut source)
        if C.isArray(_coconut_case_tp_0) or C.isStruct(_coconut_case_tp_0):  #450 (line in Coconut source)
            return (f"{{{', '.join([_written(part, y) for part, _, y in _parts(_coconut_case_tp_0, _coconut_case_x_0)])}}}")  #451 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #453 (line in Coconut source)
        _coconut_case_x_1 = x  #453 (line in Coconut source)
        if C.isFloating(_coconut_case_tp_1):  #453 (line in Coconut source)
            return ("NAN" if math.isnan(_coconut_case_x_1) else f"{'-' if _coconut_case_x_1 < 0 else ''}INFINITY" if math.isinf(_coconut_case_x_1)  #454 (line in Coconut source)
                else float(_coconut_case_x_1).hex())  #455 (line in Coconut source)
        return f"({int(x) + 1}LL - 1)" if x < 0 else f"{int(x)}ULL"  #457 (line in Coconut source)


else:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"tp": 'T.Any', "x": 'T.Any', "return": 'str'})  #447 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #447 (line in Coconut source)
        """A value in C."""  #447 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #447 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #447 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #447 (line in Coconut source)
        if not _coconut_match_check_0:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #450 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #450 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #450 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #450 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #450 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #450 (line in Coconut source)
                if not _coconut_match_kwargs:  #450 (line in Coconut source)
                    _coconut_match_check_0 = True  #450 (line in Coconut source)
            if _coconut_match_check_0:  #450 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #450 (line in Coconut source)
                x = _coconut_match_set_name_x  #450 (line in Coconut source)
                if C.isArray(tp) or C.isStruct(tp):  #450 (line in Coconut source)

                    return (f"{{{', '.join([_written(part, y) for part, _, y in _parts(tp, x)])}}}")  #451 (line in Coconut source)
                else:  #450 (line in Coconut source)
                    _coconut_match_check_0 = False  #450 (line in Coconut source)

        if not _coconut_match_check_0:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #453 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #453 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #453 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #453 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #453 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #453 (line in Coconut source)
                if not _coconut_match_kwargs:  #453 (line in Coconut source)
                    _coconut_match_check_0 = True  #453 (line in Coconut source)
            if _coconut_match_check_0:  #453 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #453 (line in Coconut source)
                x = _coconut_match_set_name_x  #453 (line in Coconut source)
                if C.isFloating(tp):  #453 (line in Coconut source)

                    if math.isnan(x):  #454 (line in Coconut source)
                        return "NAN"  #454 (line in Coconut source)
                    if math.isinf(x):  #454 (line in Coconut source)
                        return f"{'-' if x < 0 else ''}INFINITY"  #454 (line in Coconut source)
                    return _coconut_tail_call_of(float(x).hex)()  #455 (line in Coconut source)
                else:  #453 (line in Coconut source)
                    _coconut_match_check_0 = False  #453 (line in Coconut source)

        if not _coconut_match_check_0:  #457 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #457 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #457 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #457 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #457 (line in Coconut source)
                if not _coconut_match_kwargs:  #457 (line in Coconut source)
                    _coconut_match_check_0 = True  #457 (line in Coconut source)
            if _coconut_match_check_0:  #457 (line in Coconut source)
                x = _coconut_match_set_name_x  #457 (line in Coconut source)

                return f"({int(x) + 1}LL - 1)" if x < 0 else f"{int(x)}ULL"  #457 (line in Coconut source)



        if _coconut_match_check_0 is False:  #447 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)




def _parts(tp: T.Any, x: T.Any) -> T.List[(_coconut.typing.Tuple[T.Any, str, T.Any])]:  #460 (line in Coconut source)
    """The elements or fields of a value, and how C gets each."""  #461 (line in Coconut source)
    return (  #462 (line in Coconut source)
        [(C.arrayParts(tp)[1], f"[{i}]", y) for i, y in enumerate(x)] if C.isArray(tp)  #463 (line in Coconut source)
        else [(field, f".{name}", y) for field, name, y in C.toValues(x)])  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #460 (line in Coconut source)


if TYPE_CHECKING:  #468 (line in Coconut source)
    def _flat(tp: T.Any, x: T.Any, name: str) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any, str])]:  #468 (line in Coconut source)
        """The numbers in a value, and how C prints them, and gets them from a variable."""  #468 (line in Coconut source)

        _coconut_case_tp_2 = tp  #471 (line in Coconut source)
        _coconut_case_x_2 = x  #471 (line in Coconut source)
        if C.isArray(_coconut_case_tp_2) or C.isStruct(_coconut_case_tp_2):  #471 (line in Coconut source)
            return [found for part, at, y in _parts(_coconut_case_tp_2, _coconut_case_x_2) for found in _flat(part, y, name + at)]  #472 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #474 (line in Coconut source)
        return [(_coconut_case_tp_3, x, name),]  #474 (line in Coconut source)


else:  #468 (line in Coconut source)
    @_coconut_match_params('0 tp, x, name', {"tp": 'T.Any', "x": 'T.Any', "name": 'str', "return": 'T.List[(_coconut.typing.Tuple[T.Any, T.Any, str])]'})  #468 (line in Coconut source)
    def _flat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)
        """The numbers in a value, and how C prints them, and gets them from a variable."""  #468 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #468 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #468 (line in Coconut source)
        if not _coconut_match_check_1:  #471 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #471 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)):  #471 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #471 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #471 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #471 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_5  #471 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #471 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_7  #471 (line in Coconut source)
                if not _coconut_match_kwargs:  #471 (line in Coconut source)
                    _coconut_match_check_1 = True  #471 (line in Coconut source)
            if _coconut_match_check_1:  #471 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #471 (line in Coconut source)
                x = _coconut_match_set_name_x  #471 (line in Coconut source)
                name = _coconut_match_set_name_name  #471 (line in Coconut source)
                if C.isArray(tp) or C.isStruct(tp):  #471 (line in Coconut source)

                    return [found for part, at, y in _parts(tp, x) for found in _flat(part, y, name + at)]  #472 (line in Coconut source)
                else:  #471 (line in Coconut source)
                    _coconut_match_check_1 = False  #471 (line in Coconut source)

        if not _coconut_match_check_1:  #474 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #474 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)):  #474 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #474 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #474 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #474 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_8  #474 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #474 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_10  #474 (line in Coconut source)
                if not _coconut_match_kwargs:  #474 (line in Coconut source)
                    _coconut_match_check_1 = True  #474 (line in Coconut source)
            if _coconut_match_check_1:  #474 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #474 (line in Coconut source)
                x = _coconut_match_set_name_x  #474 (line in Coconut source)
                name = _coconut_match_set_name_name  #474 (line in Coconut source)

                return [(tp, x, name),]  #474 (line in Coconut source)



        if _coconut_match_check_1 is False:  #468 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flat', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)




_CASTS = {"%lld": "(long long)", "%llu": "(unsigned long long)", "%a": "(double)"}  #477 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def _declared(tp: T.Any, name: str) -> str:  #480 (line in Coconut source)
    while True:  #480 (line in Coconut source)
        if C.isArray(tp):  #481 (line in Coconut source)
            try:  #481 (line in Coconut source)
                _coconut_tre_check_0 = _declared is _coconut_recursive_func_0  #481 (line in Coconut source)
            except _coconut.NameError:  #481 (line in Coconut source)
                _coconut_tre_check_0 = False  #481 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #481 (line in Coconut source)
                (tp, name,) = (C.arrayParts(tp)[1], f"{name}[{C.typeLength(tp)}]",)  #481 (line in Coconut source)
                continue  #481 (line in Coconut source)
            else:  #481 (line in Coconut source)
                return _coconut_tail_call_of(_declared)(C.arrayParts(tp)[1], f"{name}[{C.typeLength(tp)}]")  #481 (line in Coconut source)
        return f"struct {C.typeName(tp)} {name}" if C.isStruct(tp) else {  #482 (line in Coconut source)
            bool: "bool", Float: "float", float: "double"}.get(  #483 (line in Coconut source)
                tp, f"{('u' if tp.__name__[0] == 'W' else '')}int{getattr(tp, '_bits', 0)}_t"  #484 (line in Coconut source)
            ) + " " + name  #485 (line in Coconut source)
        return None  #480 (line in Coconut source)


_coconut_recursive_func_0 = _declared  #480 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declared)  #480 (line in Coconut source)


def _harness(steps: int, spec: C.Spec, trace: ExecTrace[T.Any]) -> str:  #489 (line in Coconut source)
    """A program for a specification, which prints what its triggers are called with."""  #490 (line in Coconut source)
    _coconut_where_externs_0 = {  #534 (line in Coconut source)
        x.name: (x.exprType, [C.conformed(x.exprType, y) for y in x.samples])  #535 (line in Coconut source)
        for expr in [  #536 (line in Coconut source)
            *(stream.streamExpr for stream in spec.specStreams),  #537 (line in Coconut source)
            *(trigger.triggerGuard for trigger in spec.specTriggers), *(  #538 (line in Coconut source)
                arg.uExprExpr  #540 (line in Coconut source)
                for trigger in spec.specTriggers  #541 (line in Coconut source)
                for arg in trigger.triggerArgs)]  #542 (line in Coconut source)
        for x in _everything(expr)  #545 (line in Coconut source)
        if (isinstance)(x, C.ExternVar)}  #546 (line in Coconut source)
    _coconut_where_examples_0 = {  #548 (line in Coconut source)
        name: next((args.x for args in calls if (isinstance)(args, Just)))  #549 (line in Coconut source)
        for name, calls in trace.interpTriggers}  #550 (line in Coconut source)


    return "\n".join([  #491 (line in Coconut source)
        "#include <stdio.h>",  #492 (line in Coconut source)
        "#include <stdint.h>",  #493 (line in Coconut source)
        "#include <stdbool.h>",  #494 (line in Coconut source)
        "#include <string.h>",  #495 (line in Coconut source)
        "#include <math.h>",  #496 (line in Coconut source)
        '#include "monitor_types.h"',  #497 (line in Coconut source)
        '#include "monitor.h"',  #498 (line in Coconut source)
        *(f"{_declared(tp, name)};" for name, (tp, _) in _coconut_where_externs_0.items()), *(  #499 (line in Coconut source)
            f"static {_declared(tp, f'{name}_samples[{steps}]')} = "  #501 (line in Coconut source)
            + f"{{{', '.join([_written(tp, _coconut_comp_x) for _coconut_comp_x in samples])}}};"  #502 (line in Coconut source)
            for name, (tp, samples) in _coconut_where_externs_0.items()), *(  #503 (line in Coconut source)
            f"void {trigger.triggerName}({', '.join(params) or 'void'}) {{\n"  #506 (line in Coconut source)
            + f'  printf("{trigger.triggerName}");\n'  #507 (line in Coconut source)
            + "".join(  #508 (line in Coconut source)
                [f'  printf(" {_FORMATS[_coconut_comp_tp]}", {_CASTS[_FORMATS[_coconut_comp_tp]]}{_coconut_comp_name});\n'  #509 (line in Coconut source)
                for _coconut_comp_i, _coconut_comp_arg in enumerate(trigger.triggerArgs)  #510 (line in Coconut source)
                for _coconut_comp_tp, _coconut_comp__, _coconut_comp_name in _flat(  #511 (line in Coconut source)
                    _coconut_comp_arg.uExprType,  #512 (line in Coconut source)
                    C.conformed(_coconut_comp_arg.uExprType, _coconut_where_examples_0[trigger.triggerName][_coconut_comp_i]),  #513 (line in Coconut source)
                    f"(*a{_coconut_comp_i})" if C.isStruct(_coconut_comp_arg.uExprType) else f"a{_coconut_comp_i}")])  #514 (line in Coconut source)
            + '  printf("\\n");\n}'  #517 (line in Coconut source)
            for trigger in spec.specTriggers  #518 (line in Coconut source)
            for params in ([  #519 (line in Coconut source)
                _declared(  #520 (line in Coconut source)
                    arg.uExprType, f"*a{i}" if C.isStruct(arg.uExprType) else f"a{i}")  #521 (line in Coconut source)
                for i, arg in enumerate(trigger.triggerArgs)],)),  #523 (line in Coconut source)
        "int main(void) {",  #526 (line in Coconut source)
        f"  for (int i = 0; i < {steps}; i++) {{", *(  #527 (line in Coconut source)
            f"    memcpy(&{name}, &{name}_samples[i], sizeof({name}));"  #529 (line in Coconut source)
            for name in _coconut_where_externs_0),  #530 (line in Coconut source)
        '    step();\n    printf("#\\n");\n  }\n  return 0;\n}\n'])  #532 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_harness)  #489 (line in Coconut source)


def _everything(expr: C.Expr) -> T.List[T.Any]:  #554 (line in Coconut source)
    return [expr, *(y for x in C.children(expr) for y in _everything(x))]  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_everything)  #554 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def _same(tp: T.Any, x: T.Any, text: str, tolerance: float) -> bool:  #558 (line in Coconut source)
    # Windows' C library writes -nan(ind) for a NaN.
    _coconut_where_y_0 = float.fromhex(text.split("(")[0]) if C.isFloating(tp) else 0.0  #564 (line in Coconut source)


    if not C.isFloating(tp):  #559 (line in Coconut source)
        return int(x) == int(text)  #559 (line in Coconut source)
    if TYPE_CHECKING:  #558 (line in Coconut source)
        return math.isnan(x) and math.isnan(_coconut_where_y_0) or x == _coconut_where_y_0 or math.isclose(x, _coconut_where_y_0, rel_tol=tolerance, abs_tol=tolerance)  #560 (line in Coconut source)
    else:  #560 (line in Coconut source)
        if math.isnan(x):  #560 (line in Coconut source)
            _coconut_tail_operand_0 = math.isnan(_coconut_where_y_0)  #560 (line in Coconut source)
            if _coconut_tail_operand_0:  #560 (line in Coconut source)
                return _coconut_tail_operand_0  #560 (line in Coconut source)
        _coconut_tail_operand_0 = x == _coconut_where_y_0  #561 (line in Coconut source)
        if _coconut_tail_operand_0:  #561 (line in Coconut source)
            return _coconut_tail_operand_0  #561 (line in Coconut source)
        return _coconut_tail_call_of(math.isclose)(x, _coconut_where_y_0, rel_tol=tolerance, abs_tol=tolerance)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #558 (line in Coconut source)


def compare(  #567 (line in Coconut source)
    steps: int,  #568 (line in Coconut source)
    spec: C.Spec,  #569 (line in Coconut source)
    directory: T.Any,  #570 (line in Coconut source)
    tolerance: float=0.0,  #571 (line in Coconut source)
    warnings: _coconut.typing.Sequence[str]=()  #572 (line in Coconut source)
    ) -> None:  #573 (line in Coconut source)
    """Checks that C does what the interpreter does."""  #574 (line in Coconut source)
    trace = evaluate(steps, spec)  #575 (line in Coconut source)
    files = {  #576 (line in Coconut source)
        **compiled(CSettings(), "monitor", spec), "main.c": _harness(steps, spec, trace)}  #577 (line in Coconut source)
    consume(  #579 (line in Coconut source)
        ((directory / name).write_text(text, encoding="utf-8")  #580 (line in Coconut source)
        for name, text in files.items()))  #581 (line in Coconut source)
    built = subprocess.run([  #583 (line in Coconut source)
            ("cc" if compiler is None else compiler),  #585 (line in Coconut source)
            "-std=c99",  #586 (line in Coconut source)
            "-O1",  #587 (line in Coconut source)
            "-fwrapv",  #588 (line in Coconut source)
            "-ffp-contract=off",  #589 (line in Coconut source)
            *warnings,  #590 (line in Coconut source)
            "monitor.c", "main.c", "-lm", "-o", "monitor"],  #591 (line in Coconut source)
        cwd=directory,  #593 (line in Coconut source)
        capture_output=True,  #594 (line in Coconut source)
        encoding="utf-8")  #595 (line in Coconut source)
    assert built.returncode == 0, built.stderr  #597 (line in Coconut source)
    ran = subprocess.run(  #598 (line in Coconut source)
        [str(directory / "monitor"),], capture_output=True, encoding="utf-8")  #599 (line in Coconut source)
    assert ran.returncode == 0, ran.stderr  #601 (line in Coconut source)
    found: T.Any = [step.strip().split("\n") for step in ran.stdout.split("#\n")[:-1]]  #602 (line in Coconut source)
    wanted: T.Any = [[  #603 (line in Coconut source)
            (name, trigger.triggerArgs, T.cast(T.Any, calls[k]).x)  #605 (line in Coconut source)
            for (name, calls), trigger in zip(trace.interpTriggers, spec.specTriggers)  #606 (line in Coconut source)
            if (isinstance)(calls[k], Just)]  #607 (line in Coconut source)
        for k in range(steps)]  #609 (line in Coconut source)
    wrong = [  #611 (line in Coconut source)
        (k, name, tp, x, text)  #612 (line in Coconut source)
        for k, (lines, calls) in enumerate(zip(found, wanted))  #613 (line in Coconut source)
        for line, (name, args, values) in zip(lines, calls)  #614 (line in Coconut source)
        for (tp, x, _), text in zip([  #615 (line in Coconut source)
                flat  #617 (line in Coconut source)
                for arg, y in zip(args, values)  #618 (line in Coconut source)
                for flat in _flat(arg.uExprType, y, "")],  #619 (line in Coconut source)
            line.split()[1:])  #621 (line in Coconut source)
        if not _same(tp, x, text, tolerance)]  #623 (line in Coconut source)
    assert wrong == []  #625 (line in Coconut source)
    assert [[line.split()[0] for line in lines if line] for lines in found] == [  #626 (line in Coconut source)
        [name for name, _, _ in calls] for calls in wanted]  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compare)  #567 (line in Coconut source)


@needs_compiler  #631 (line in Coconut source)
def test_examples_in_c(tmp_path):  #632 (line in Coconut source)
    start = Body(Word8(1), Point(Int16(2), Array(Word8(3), Word8(4))), 0.5)  #633 (line in Coconut source)
    body: T.Any = (_coconut_op_U2b_U2b)([start,], (lambda: (_coconut_op_U3d_U24)(((_coconut_op_U21_U21)(  #634 (line in Coconut source)
        body, "at")),  #635 (line in Coconut source)
            (lambda at: (_coconut_op_U3d_U24)(((_coconut_op_U21_U21)(at, "y")), (lambda y: (_coconut_op_U3d_U2e)(((_coconut_op_U21_U21)(y, (nats % 2))), (at.y[0] + 1))))))))  #636 (line in Coconut source)
    grid: T.Any = (_coconut_op_U2b_U2b)([Array(Array(Int8(1), Int8(2)), Array(Int8(3), Int8(4))),], (lambda: (_coconut_op_U3d_U24)(((_coconut_op_U21_U21)(  #639 (line in Coconut source)
        grid, 1)), (lambda row: (_coconut_op_U3d_U2e)(((_coconut_op_U21_U21)(row, 0)), grid[0][nats % 2])))))  #640 (line in Coconut source)
    i: O.Stream[Int32] = (_coconut_op_U2b_U2b)([Int32(-5),], (lambda: i + 1))  #642 (line in Coconut source)

    @do  #644 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Spec": lambda: not TYPE_CHECKING and Spec})  #645 (line in Coconut source)
    async def spec() -> Spec:  #645 (line in Coconut source)
        await heater()  #646 (line in Coconut source)
        await trigger("structs", True, [body, body.at, body.at.y, grid, grid[1]])  #647 (line in Coconut source)
        # (only some of the steps can do these, and C has to leave them out in the others)
        await trigger("lazy", True, [  #649 (line in Coconut source)
            mux(i == 0, body, (_coconut_op_U3d_U2e)(((_coconut_op_U21_U21)(body, "name")), unsafeCast(Word8, O.div(20, i)))),  #650 (line in Coconut source)
            mux(i == 0, 0, local(O.div(20, i), lambda x: x + x)),  #651 (line in Coconut source)
            (_coconut_op_U26_U26)((i != 0), local(20 % i == 0, lambda x: (_coconut_op_U3d_U3d_U3e)(x, (i > 0)))), (_coconut_op_U7c_U7c)((i == 0),  #652 (line in Coconut source)
            local(20 % i == 0, lambda x: (_coconut_op_U26_U26)(x, (i < 0)))),  #653 (line in Coconut source)
            mux(i == 0, grid[0], (_coconut_op_U3d_U2e)(((_coconut_op_U21_U21)(grid[0], ((unsafeCast)(Word32, i % 2)))), 7))])  #654 (line in Coconut source)
        return trigger("vote", nats > 2, [  #656 (line in Coconut source)
            majority([nats, constW32(3), nats % 4]),  #657 (line in Coconut source)
            stack(3, Word32(99), nats % 3 == 2, nats % 3 != 2, nats),  #658 (line in Coconut source)
            copilotRegexp(nats % 3, "(<0><1><2>)+<0>*", false)])  #659 (line in Coconut source)


    compare(4, reified(spec()), tmp_path, warnings=["-Wall", "-Wextra", "-Werror"])  #662 (line in Coconut source)



_WHOLE = (Int8, Int16, Int32, Int64, Word8, Word16, Word32, Word64)  #665 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def _value(rng: random.Random, tp: T.Any) -> T.Any:  #668 (line in Coconut source)
    if tp is bool:  #669 (line in Coconut source)
        return rng.random() < 0.5  #669 (line in Coconut source)
    if tp is Point:  #672 (line in Coconut source)
        return Point(  #670 (line in Coconut source)
                *(_value(rng, field) for field in C.structFields(tp).values()))  #671 (line in Coconut source)
    if C.isArray(tp):  #674 (line in Coconut source)
        return _coconut_tail_call_of(Array)(*(_value(rng, C.arrayParts(tp)[1]) for _ in range(C.typeLength(tp))))  #673 (line in Coconut source)
    if C.isFloating(tp):  #684 (line in Coconut source)
        return _coconut_tail_call_of(tp)(rng.choice([  #675 (line in Coconut source)
                0.0,  #676 (line in Coconut source)
                1.0,  #677 (line in Coconut source)
                -1.0,  #678 (line in Coconut source)
                0.1,  #679 (line in Coconut source)
                rng.uniform(-5, 5),  #680 (line in Coconut source)
                rng.uniform(-1e6, 1e6),  #681 (line in Coconut source)
                1e30,  #682 (line in Coconut source)
                -1e-30]))  #683 (line in Coconut source)
    return _coconut_tail_call_of(rng.choice)([tp(0), tp(1), tp(-1), tp(rng.randrange(-9, 9)), tp(rng.getrandbits(64)),  #685 (line in Coconut source)
                         tp.__minBound__(), tp.__maxBound__()])  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #668 (line in Coconut source)


_PAIR = Array[T.Literal[2], Int16]  #690 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def _random(  #693 (line in Coconut source)
    rng: random.Random,  #694 (line in Coconut source)
    tp: T.Any,  #695 (line in Coconut source)
    depth: int,  #696 (line in Coconut source)
    known: _coconut.typing.Iterable[T.Any],  #697 (line in Coconut source)
    floating: bool=True  #698 (line in Coconut source)
    ) -> O.Stream[T.Any]:  #699 (line in Coconut source)
    """A random stream of a type, of operators whose results are the same everywhere."""  #700 (line in Coconut source)

    @_coconut_tco  #702 (line in Coconut source)
    def of(other: T.Any) -> O.Stream[T.Any]:  #702 (line in Coconut source)
        return _coconut_tail_call_of(_random)(  #702 (line in Coconut source)
            rng, other, depth - 1, known, floating)  #703 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(of, None, lambda: {"T": lambda: T, "O": lambda: O})  #702 (line in Coconut source)


    @_coconut_tco  #706 (line in Coconut source)
    def nonzero() -> O.Stream[T.Any]:  #706 (line in Coconut source)
        # (so that nothing is divided by 0, whatever it is)
        return _coconut_tail_call_of(local)(of(tp), lambda y: mux(y == 0, tp(3), y))  #708 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonzero, None, lambda: {"O": lambda: O, "T": lambda: T})  #706 (line in Coconut source)


    here = [x for x in known if x.streamType == tp]  #710 (line in Coconut source)
    if here and rng.random() < 0.3:  #711 (line in Coconut source)
        return _coconut_tail_call_of(rng.choice)(here)  #712 (line in Coconut source)
    if depth == 0:  #713 (line in Coconut source)
        return _coconut_tail_call_of(constant)(_value(rng, tp))  #714 (line in Coconut source)
    other = rng.choice((*_WHOLE, Float, float) if floating else _WHOLE)  #715 (line in Coconut source)
    whole = rng.choice(_WHOLE)  #716 (line in Coconut source)
    choices: T.List[_coconut.typing.Callable[[], O.Stream[T.Any]]] = [  #717 (line in Coconut source)
        lambda: mux(of(bool), of(tp), of(tp)),  #718 (line in Coconut source)
        lambda: local(of(other), lambda x: _random(rng, tp, depth - 1, [*known, x], floating))]  #719 (line in Coconut source)
    more: T.List[_coconut.typing.Callable[[], O.Stream[T.Any]]] = ([lambda: (_coconut_op_U26_U26)(  #721 (line in Coconut source)
            of(bool), of(bool)), lambda: (_coconut_op_U7c_U7c)(  #723 (line in Coconut source)
            of(bool), of(bool)),  #724 (line in Coconut source)
            lambda: O.not_(of(bool)),  #725 (line in Coconut source)
            lambda: of(bool) ^ of(bool), *[  #726 (line in Coconut source)
                lambda: rng.choice([(_coconut.operator.eq), (_coconut.operator.ne), (_coconut.operator.lt), (_coconut.operator.le), (_coconut.operator.gt), (_coconut.operator.ge)])(of(  #728 (line in Coconut source)
                    other), of(other)),] * 3  #729 (line in Coconut source)
        ] if tp is bool  #732 (line in Coconut source)
        else [lambda: of(tp) + of(tp), lambda: of(tp) - of(tp), lambda: of(tp) * of(tp),  #733 (line in Coconut source)
            lambda: abs(of(tp)),  #737 (line in Coconut source)
            lambda: of(tp).__signum__(),  #738 (line in Coconut source)
            lambda: O.div(of(tp), nonzero()),  #739 (line in Coconut source)
            lambda: O.mod(of(tp), nonzero()), lambda: of(tp) & of(tp), lambda: of(tp) | of(tp), lambda: ~of(tp),  #740 (line in Coconut source)
            lambda: of(tp) << (of(whole) & 63),  #744 (line in Coconut source)
            lambda: of(tp) >> (of(whole) & 63),  #745 (line in Coconut source)
            lambda: unsafeCast(tp, of(whole)),  #746 (line in Coconut source)
            lambda: of(_PAIR)[of(Word32) % 2] if tp is Int16 else of(tp),  #747 (line in Coconut source)
            lambda: of(Point).x if tp is Int16 else of(tp)  #748 (line in Coconut source)
        ] if C.isIntegral(tp)  #749 (line in Coconut source)
        else [lambda: of(tp) + of(tp), lambda: of(tp) - of(tp), lambda: of(tp) * of(tp), lambda: of(tp) / of(tp),  #750 (line in Coconut source)
            lambda: abs(of(tp)),  #755 (line in Coconut source)
            lambda: of(tp).__signum__(),  #756 (line in Coconut source)
            lambda: of(tp).__sqrt__(),  #757 (line in Coconut source)
            lambda: of(tp).__floor__(),  #758 (line in Coconut source)
            lambda: of(tp).__ceil__(),  #759 (line in Coconut source)
            lambda: O.recip(of(tp)),  #760 (line in Coconut source)
            lambda: unsafeCast(tp, of(whole))  #761 (line in Coconut source)
        ] if C.isFloating(tp)  #762 (line in Coconut source)
        else [lambda: (_coconut_op_U3d_U2e)(((_coconut_op_U21_U21)(  #763 (line in Coconut source)
            of(Point), "x")), of(Int16)), lambda: (_coconut_op_U3d_U24)(((_coconut_op_U21_U21)(  #764 (line in Coconut source)
            of(Point), "y")), (lambda ys: (_coconut_op_U3d_U2e)(((_coconut_op_U21_U21)(ys, (of(Word32) % 2))), of(Word8))))  #765 (line in Coconut source)
        ] if tp is Point  #766 (line in Coconut source)
        else [lambda: (_coconut_op_U3d_U2e)(((_coconut_op_U21_U21)(of(_PAIR), (of(Word32) % 2))), of(Int16)),])  #767 (line in Coconut source)
    return _coconut_tail_call_of(rng.choice([*choices, *more]))()  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_random)  #693 (line in Coconut source)


@needs_compiler  #772 (line in Coconut source)
@pytest.mark.parametrize("seed", range(10))  #773 (line in Coconut source)
def test_random_specifications_in_c(seed, tmp_path):  #774 (line in Coconut source)
    rng = random.Random(seed)  #775 (line in Coconut source)
    steps = 12  #776 (line in Coconut source)
    types = (bool, *_WHOLE, Float, float, Point, _PAIR)  #777 (line in Coconut source)
    externs = [  #778 (line in Coconut source)
        extern(tp, f"e{i}", [_value(rng, tp) for _ in range(steps)])  #779 (line in Coconut source)
        for i, tp in enumerate(types)]  #780 (line in Coconut source)
    # (streams that are defined by themselves and each other)
    if TYPE_CHECKING:  #783 (line in Coconut source)
        _coconut_lambda_0 = (lambda tp: ((_coconut_op_U2b_U2b)([_value(rng, tp) for _ in range(rng.randrange(1, 4))],  #784 (line in Coconut source)
                (lambda: _random(rng, tp, 2, [*externs, *streams])))))  #785 (line in Coconut source)
    else:  #783 (line in Coconut source)
        @_coconut_tco  #783 (line in Coconut source)
        def _coconut_lambda_0(tp):  #784 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U2b_U2b))([_value(rng, tp) for _ in range(rng.randrange(1, 4))],  #784 (line in Coconut source)
                    (lambda: _random(rng, tp, 2, [*externs, *streams])))  #785 (line in Coconut source)

    streams: T.List[O.Stream[T.Any]] = list(map(  #783 (line in Coconut source)
        (((lambda tp: ((_coconut_op_U2b_U2b)([_value(rng, tp) for _ in range(rng.randrange(1, 4))],  #784 (line in Coconut source)
            (lambda: _random(rng, tp, 2, [*externs, *streams]))))) if TYPE_CHECKING else _coconut_lambda_0)),  #785 (line in Coconut source)
        types))  #787 (line in Coconut source)

    @do  #790 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "Spec": lambda: not TYPE_CHECKING and Spec})  #791 (line in Coconut source)
    async def one(i: int) -> Spec:  #791 (line in Coconut source)
        return trigger(  #792 (line in Coconut source)
            f"t{i}",  #793 (line in Coconut source)
            True if i % 3 else (_coconut_op_U7c_U7c)(_random(rng, bool, 2, [*externs, *streams]), (  #794 (line in Coconut source)
                nats == 0)),  #795 (line in Coconut source)
            [_random(rng, tp, 3, [*externs, *streams]) for tp in rng.sample(types, 4)])  #797 (line in Coconut source)


    compare(steps, reified(mapM_(one, range(15))), tmp_path)  #800 (line in Coconut source)



@needs_compiler  #803 (line in Coconut source)
def test_functions_in_c(tmp_path):  #804 (line in Coconut source)
    def all_of(tp: T.Any) -> T.List[O.Stream[T.Any]]:  #805 (line in Coconut source)
        _coconut_where_x_0 = extern(  #822 (line in Coconut source)
            tp, f"x_{tp.__name__}", [0.5, 1.0, -1.0, 0.0, -2.5, 1000.0, -0.25])  #823 (line in Coconut source)
        _coconut_where_y_1 = extern(tp, f"y_{tp.__name__}", [2.0, 0.5, 3.0, -1.0, 2.0, 200.0, 0.5])  #825 (line in Coconut source)

        return [  #806 (line in Coconut source)
            _coconut_where_x_0.__exp__(),  #807 (line in Coconut source)
            _coconut_where_x_0.__log__(),  #808 (line in Coconut source)
            _coconut_where_x_0.__sin__(),  #809 (line in Coconut source)
            _coconut_where_x_0.__cos__(),  #810 (line in Coconut source)
            _coconut_where_x_0.__tan__(),  #811 (line in Coconut source)
            _coconut_where_x_0.__asin__(),  #812 (line in Coconut source)
            _coconut_where_x_0.__acos__(),  #813 (line in Coconut source)
            _coconut_where_x_0.__atan__(),  #814 (line in Coconut source)
            _coconut_where_x_0.__sinh__(),  #815 (line in Coconut source)
            _coconut_where_x_0.__cosh__(),  #816 (line in Coconut source)
            _coconut_where_x_0.__tanh__(),  #817 (line in Coconut source)
            _coconut_where_x_0.__asinh__(),  #818 (line in Coconut source)
            _coconut_where_x_0.__acosh__(),  #819 (line in Coconut source)
            _coconut_where_x_0.__atanh__(), _coconut_where_x_0**_coconut_where_y_1, _coconut_where_x_0.__atan2__(_coconut_where_y_1), O.logBase(_coconut_where_x_0, _coconut_where_y_1)]  #820 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_of, None, lambda: {"T": lambda: T, "O": lambda: O})  #805 (line in Coconut source)


    @do  #827 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Spec": lambda: not TYPE_CHECKING and Spec})  #828 (line in Coconut source)
    async def spec() -> Spec:  #828 (line in Coconut source)
        await trigger("singles", True, all_of(Float))  #829 (line in Coconut source)
        return trigger("doubles", True, all_of(float))  #830 (line in Coconut source)


    compare(7, reified(spec()), tmp_path, 1e-5)  #832 (line in Coconut source)



def test_compiling_mistakes():  #835 (line in Coconut source)
    @_coconut_tco  #836 (line in Coconut source)
    def message(spec: Spec) -> str:  #836 (line in Coconut source)
        return _coconut_tail_call_of(str)(  #836 (line in Coconut source)
            raised(lambda: compiled(CSettings(), "x", reified(spec))))  #837 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(message, None, lambda: {"Spec": lambda: Spec, "str": lambda: str})  #836 (line in Coconut source)


    assert "empty specification" in message(observer("x", nats))  #840 (line in Coconut source)
    assert "conflicting trigger" in message(  #841 (line in Coconut source)
        trigger("x", True, [nats,]).__bind__(lambda _: trigger("x", True, [nats == 1,])))  #842 (line in Coconut source)
    assert [message(spec) for spec in (  #844 (line in Coconut source)
        trigger("double", True), trigger("a b", True), trigger("x", externB("while"))  #845 (line in Coconut source)
        )] == [  #846 (line in Coconut source)
        f"Copilot error: {name!r} can't be a name in C"  #847 (line in Coconut source)
        for name in ("double", "a b", "while")]  #848 (line in Coconut source)
    # (the same trigger can have several guards)
    twice = compiled(CSettings("tick"), "x", reified(  #851 (line in Coconut source)
        trigger("t", nats == 1, [nats,]).__bind__(lambda _: trigger("t", nats == 3, [nats,]))))  #852 (line in Coconut source)
    assert twice["x.h"].split("\n") == [  #854 (line in Coconut source)
        "void t(uint32_t t_arg0);",  #855 (line in Coconut source)
        "void tick(void);",  #856 (line in Coconut source)
        ""]  #857 (line in Coconut source)
    assert "t_1_guard" in twice["x.c"], TYPE_CHECKING or _coconut_assert_msg('"t_1_guard" in twice["x.c"]', 'twice["x.c"]', twice["x.c"])  #859 (line in Coconut source)



def test_program(tmp_path, capsys):  #862 (line in Coconut source)
    main = defaultMain(  #863 (line in Coconut source)
        lambda directory, found: compileWith(CSettings("step", directory), "heater", found),  #864 (line in Coconut source)
        heater())  #865 (line in Coconut source)
    unIO(withArgs(["-p", "-i", "1", "-o", str(tmp_path / "out")], main))  #867 (line in Coconut source)
    shown = capsys.readouterr().out  #868 (line in Coconut source)
    assert (  #869 (line in Coconut source)
        [x in shown for x in ('trigger "heaton"', "heatoff:", "(67.647064)")]  #870 (line in Coconut source)
        == [True,] * 3)  #871 (line in Coconut source)
    assert sorted((path.name for path in (tmp_path / "out").iterdir())) == [  #873 (line in Coconut source)
        "heater.c", "heater.h", "heater_types.h"]  #874 (line in Coconut source)
    unIO(csv(1, heater()))  #876 (line in Coconut source)
    assert capsys.readouterr().out == (  #877 (line in Coconut source)
        "Note: CSV format does not output observers.\n#\nheatoff,67.647064\n")  #878 (line in Coconut source)


# Proofs:



def proved(*props: O.Stream[bool]) -> T.List[T.Any]:  #885 (line in Coconut source)
    """What can be found out about properties."""  #886 (line in Coconut source)
    _coconut_where_spec_0 = mapM_((lambda i: prop(str(i), forAll(props[i]))), range(len(props)))  #888 (line in Coconut source)


    return [result for _, result in unIO(proveWithCounterExample(cdcl, reified(_coconut_where_spec_0)))]  #887 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(proved)  #885 (line in Coconut source)


def test_proofs():  #891 (line in Coconut source)
    counter: O.Stream[Word8] = (_coconut_op_U2b_U2b)([Word8(0),], (lambda: mux(counter < 9, counter + 1, 0)))  #892 (line in Coconut source)
    fib: O.Stream[Word8] = (_coconut_op_U2b_U2b)([Word8(1), Word8(1)], (lambda: fib + drop(1, fib)))  #893 (line in Coconut source)
    parity: O.Stream[bool] = (_coconut_op_U2b_U2b)([False, False, True], (lambda: parity))  #894 (line in Coconut source)
    a, b = externI8("a"), externI8("b")  #895 (line in Coconut source)
    x = externD("x")  #896 (line in Coconut source)
    assert proved(  #897 (line in Coconut source)
        counter < 10,  #898 (line in Coconut source)
        parity == (fib % 2 == 0),  #899 (line in Coconut source)
        O.not_((_coconut_op_U26_U26)((celsius < 18.0), (celsius > 21.0))),  #900 (line in Coconut source)
        a + b == b + a,  #901 (line in Coconut source)
        (_coconut_op_U7c_U7c)((b == 0), (O.div(a, b) * b + (a - O.div(a, b) * b) == a)),  #902 (line in Coconut source)
        (_coconut_op_U7c_U7c)((b <= 0), ((_coconut_op_U26_U26)((a % b >= 0), (a % b < b)))), (_coconut_op_U3d_U3d_U3e)(  #903 (line in Coconut source)
        PTLTL.alwaysBeen(a > 3), PTLTL.eventuallyPrev(a > 2)),  #904 (line in Coconut source)
        O.not_((_coconut_op_U26_U26)((x < 1.0), (x >= 1.0))),  #905 (line in Coconut source)
        (_coconut_op_U3d_U3d_U3e)((a > 0), (abs(a) == a)), (_coconut_op_U7c_U7c)(  #906 (line in Coconut source)
        (abs(x).__signum__() >= 0.0), (x != x))  #907 (line in Coconut source)
        ) == [ValidCex(),] * 10  #908 (line in Coconut source)



def test_counterexamples():  #911 (line in Coconut source)
    counter: O.Stream[Word8] = (_coconut_op_U2b_U2b)([Word8(0),], (lambda: mux(counter < 9, counter + 1, 0)))  #912 (line in Coconut source)
    a = externI8("a")  #913 (line in Coconut source)
    small, smallest, number = proved(  #914 (line in Coconut source)
        counter < 9, abs(a) >= 0, (externD("x") == externD("x")))  #915 (line in Coconut source)
    assert small == InvalidCex(CounterExample(9, {}))  #917 (line in Coconut source)
    assert smallest == InvalidCex(CounterExample(0, {"a": [Int8(-128),]}))  #918 (line in Coconut source)
    assert math.isnan(number.counterExample.concreteExternValues["x"][0])  #919 (line in Coconut source)
    # (the third time in a row that it's large)
    large = a > 100  #921 (line in Coconut source)
    twice = (_coconut_op_U2b_U2b)([False,], ((_coconut_op_U26_U26)(large, ((_coconut_op_U2b_U2b)([False,], large)))))  #922 (line in Coconut source)
    assert proved(O.not_((_coconut_op_U26_U26)(large, twice)))[0].counterExample.failingStep == 2  #923 (line in Coconut source)
    # (it's not known that 2 * 0.5 is 1)
    assert proved(constF(2.0) * externF("half") != 1.0) == [UnknownCex(),]  #925 (line in Coconut source)
    # (and it would take 300 steps to see this)
    assert proved(nats != 300) == [UnknownCex(),]  #927 (line in Coconut source)



def test_proof_mistakes():  #930 (line in Coconut source)
    assert unIO(prove(cdcl, reified(prop("p", forAll(nats >= 0))))) == [("p", Valid()),]  #931 (line in Coconut source)
    assert unIO(prove(cdcl, reified(prop("p", forAll(nats == 0))))) == [("p", Invalid()),]  #932 (line in Coconut source)
    assert unIO(prove(cdcl, reified(prop("p", forAll(nats != 30))))) == [  #933 (line in Coconut source)
        ("p", Unknown()),]  #934 (line in Coconut source)
    assert unIO(prove(cdcl, reified(prop("p", forAll(nats != 30))), depth=40)) == [  #936 (line in Coconut source)
        ("p", Invalid()),]  #937 (line in Coconut source)
    assert str(raised(lambda: unIO(prove(cdcl, reified(prop("p", exists(nats == 1))))))) == (  #939 (line in Coconut source)
        "the property 'p' is existential, and can't be proved")  #940 (line in Coconut source)



@pytest.mark.parametrize("seed", range(30))  #944 (line in Coconut source)
def test_proofs_agree_with_the_interpreter(seed):  #945 (line in Coconut source)
    """What the interpreter gives is also what a solver says that there can only be."""  #946 (line in Coconut source)
    rng = random.Random(seed)  #947 (line in Coconut source)
    types = (bool, *_WHOLE, Point, _PAIR)  #948 (line in Coconut source)
    streams = [  #949 (line in Coconut source)
        cycle([_value(rng, tp) for _ in range(rng.randrange(2, 5))]) for tp in types]  #950 (line in Coconut source)
    kinds = rng.sample((bool, *_WHOLE), 4)  #952 (line in Coconut source)
    found = [_random(rng, tp, 3, streams, False) for tp in kinds]  #953 (line in Coconut source)
    wanted = [cycle(values(x, 5)) for x in found]  #954 (line in Coconut source)
    assert [  #955 (line in Coconut source)
        unIO(_failing(cdcl, spec, spec.specProperties[0].propertyProp.expr, step))  #956 (line in Coconut source)
        for x, y in zip(found, wanted)  #957 (line in Coconut source)
        for spec in (reified(prop("same", forAll(x == y))),)  #958 (line in Coconut source)
        for step in range(5)  #959 (line in Coconut source)
        ] == [None,] * 20  #960 (line in Coconut source)
