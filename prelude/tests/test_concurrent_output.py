#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84135fa0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_concurrent_output.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.Console.Concurrent and System.Console.Regions."""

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



import io as _io  #3 (line in Coconut source)
import re as _re  #4 (line in Coconut source)
import sys as _sys  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from contextlib import redirect_stdout  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.foldable import mapM_  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently_  #16 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import swapTMVar  #17 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import newTVarIO  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  #18 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #19 (line in Coconut source)
from prelude.Control.Monad.Reader import runReaderT  #19 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #20 (line in Coconut source)
from prelude.System.Console.Concurrent import StdOut  #21 (line in Coconut source)
from prelude.System.Console.Concurrent import bufferOutputSTM  #21 (line in Coconut source)
from prelude.System.Console.Concurrent import createProcessConcurrent  #21 (line in Coconut source)
from prelude.System.Console.Concurrent import createProcessForeground  #21 (line in Coconut source)
from prelude.System.Console.Concurrent import errorConcurrent  #21 (line in Coconut source)
from prelude.System.Console.Concurrent import lockOutput  #21 (line in Coconut source)
from prelude.System.Console.Concurrent import outputConcurrent  #21 (line in Coconut source)
from prelude.System.Console.Concurrent import waitForProcessConcurrent  #21 (line in Coconut source)
from prelude.System.Console.Concurrent import withConcurrentOutput  #21 (line in Coconut source)
from prelude.System.Console.Regions import ConsoleRegion  #32 (line in Coconut source)
from prelude.System.Console.Regions import InLine  #32 (line in Coconut source)
from prelude.System.Console.Regions import Linear  #32 (line in Coconut source)
from prelude.System.Console.Regions import appendConsoleRegion  #32 (line in Coconut source)
from prelude.System.Console.Regions import calcLines  #32 (line in Coconut source)
from prelude.System.Console.Regions import calcLineUpdate  #32 (line in Coconut source)
from prelude.System.Console.Regions import changedLines  #32 (line in Coconut source)
from prelude.System.Console.Regions import closeConsoleRegion  #32 (line in Coconut source)
from prelude.System.Console.Regions import consoleWidth  #32 (line in Coconut source)
from prelude.System.Console.Regions import displayConsoleRegions  #32 (line in Coconut source)
from prelude.System.Console.Regions import finishConsoleRegion  #32 (line in Coconut source)
from prelude.System.Console.Regions import getConsoleRegion  #32 (line in Coconut source)
from prelude.System.Console.Regions import openConsoleRegion  #32 (line in Coconut source)
from prelude.System.Console.Regions import regionList  #32 (line in Coconut source)
from prelude.System.Console.Regions import setConsoleRegion  #32 (line in Coconut source)
from prelude.System.Console.Regions import tuneDisplay  #32 (line in Coconut source)
from prelude.System.Console.Regions import waitDisplayChange  #32 (line in Coconut source)
from prelude.System.Console.Regions import withConsoleRegion  #32 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #52 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #52 (line in Coconut source)
from prelude.System.IO import hPutStr  #53 (line in Coconut source)
from prelude.System.IO import stdout  #53 (line in Coconut source)
from prelude.System.Process import proc  #54 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #55 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #55 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #55 (line in Coconut source)
from prelude.Test.QuickCheck import listOf  #55 (line in Coconut source)

GREEN = "\x1b[92m"  #57 (line in Coconut source)
RED = "\x1b[91m"  #58 (line in Coconut source)
RESET = "\x1b[0m"  #59 (line in Coconut source)


# A terminal:


class Terminal(_coconut.NamedTuple("Terminal", [("rows", '_coconut.typing.Sequence[str]'), ("row", 'int'), ("column", 'int')])):  #65 (line in Coconut source)
    """What's on a terminal, and where its cursor is."""  #66 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('rows', 'row', 'column')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        rows: _coconut.typing.Sequence[str]  #65 (line in Coconut source)
        row: int  #65 (line in Coconut source)
        column: int  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rows, row, column,) = _coconut.data_field_getters(3)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rows', 'row', 'column'))  #65 (line in Coconut source)

_CODE = _re.compile("\x1b\\[([0-9;]*)([A-Za-z])|.", _re.DOTALL)  #69 (line in Coconut source)


def put_at(row: str, column: int, text: str) -> str:  #72 (line in Coconut source)
    return row.ljust(column)[:column] + text + row[column + len(text):]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put_at)  #72 (line in Coconut source)


def with_row(t: Terminal, text: str) -> _coconut.typing.Sequence[str]:  #76 (line in Coconut source)
    return tuple((text if i == t.row else row for i, row in enumerate(t.rows)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_row)  #76 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def run_code(t: Terminal, n: int, code: str) -> Terminal:  #80 (line in Coconut source)

        if code == "A":  #82 (line in Coconut source)
            return t._replace(row=max(0, t.row - n))  #82 (line in Coconut source)
        if code == "B":  #83 (line in Coconut source)
            return t._replace(row=min(len(t.rows) - 1, t.row + n))  #83 (line in Coconut source)
        if code == "C":  #84 (line in Coconut source)
            return t._replace(column=t.column + n)  #84 (line in Coconut source)
        if code == "G":  #85 (line in Coconut source)
            return t._replace(column=n - 1)  #85 (line in Coconut source)
        if code == "H":  #86 (line in Coconut source)
            return t._replace(row=0, column=0)  #86 (line in Coconut source)
        if n == 2 and code == "K":  #87 (line in Coconut source)
            return t._replace(rows=with_row(t, ""))  #87 (line in Coconut source)
        if code == "K":  #88 (line in Coconut source)
            return t._replace(rows=with_row(t, t.rows[t.row][:t.column]))  #88 (line in Coconut source)
        if code == "J":  #89 (line in Coconut source)
            return t._replace(  #89 (line in Coconut source)
                rows=(*t.rows[:t.row], t.rows[t.row][:t.column]))  #90 (line in Coconut source)
        if code == "m":  #92 (line in Coconut source)
            return t  #92 (line in Coconut source)
        return error(f"an unexpected code: {code}")  #93 (line in Coconut source)


else:  #80 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    @_coconut_match_params('0 t, n, code', {"t": 'Terminal', "n": 'int', "code": 'str', "return": 'Terminal'})  #80 (line in Coconut source)
    def run_code(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("t" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                if _coconut_match_args[2] == "A":  #82 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #82 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[1]  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                t = _coconut_match_set_name_t  #82 (line in Coconut source)
                n = _coconut_match_set_name_n  #82 (line in Coconut source)

                return _coconut_tail_call_of(t._replace)(row=max(0, t.row - n))  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("t" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                if _coconut_match_args[2] == "B":  #83 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #83 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[1]  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                t = _coconut_match_set_name_t  #83 (line in Coconut source)
                n = _coconut_match_set_name_n  #83 (line in Coconut source)

                return _coconut_tail_call_of(t._replace)(row=min(len(t.rows) - 1, t.row + n))  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("t" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                if _coconut_match_args[2] == "C":  #84 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #84 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[1]  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                t = _coconut_match_set_name_t  #84 (line in Coconut source)
                n = _coconut_match_set_name_n  #84 (line in Coconut source)

                return _coconut_tail_call_of(t._replace)(column=t.column + n)  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("t" not in _coconut_match_kwargs) and ("n" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                if _coconut_match_args[2] == "G":  #85 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #85 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[1]  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                t = _coconut_match_set_name_t  #85 (line in Coconut source)
                n = _coconut_match_set_name_n  #85 (line in Coconut source)

                return _coconut_tail_call_of(t._replace)(column=n - 1)  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("t" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                if _coconut_match_args[2] == "H":  #86 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                t = _coconut_match_set_name_t  #86 (line in Coconut source)

                return _coconut_tail_call_of(t._replace)(row=0, column=0)  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("t" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                if (_coconut_match_args[1] == 2) and (_coconut_match_args[2] == "K"):  #87 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                t = _coconut_match_set_name_t  #87 (line in Coconut source)

                return _coconut_tail_call_of(t._replace)(rows=with_row(t, ""))  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("t" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                if _coconut_match_args[2] == "K":  #88 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                t = _coconut_match_set_name_t  #88 (line in Coconut source)

                return _coconut_tail_call_of(t._replace)(rows=with_row(t, t.rows[t.row][:t.column]))  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("t" not in _coconut_match_kwargs):  #89 (line in Coconut source)
                if _coconut_match_args[2] == "J":  #89 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                t = _coconut_match_set_name_t  #89 (line in Coconut source)

                return _coconut_tail_call_of(t._replace)(  #89 (line in Coconut source)
                    rows=(*t.rows[:t.row], t.rows[t.row][:t.column]))  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("t" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                if _coconut_match_args[2] == "m":  #92 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_args[0]  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                t = _coconut_match_set_name_t  #92 (line in Coconut source)

                return t  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("code" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("code")  #93 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_0  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                code = _coconut_match_set_name_code  #93 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"an unexpected code: {code}")  #93 (line in Coconut source)



        if _coconut_match_check_0 is False:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def run_code', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)




@_coconut_tco  #96 (line in Coconut source)
def step(t: Terminal, m: _re.Match[str]) -> Terminal:  #96 (line in Coconut source)
    if m[2]:  #97 (line in Coconut source)
        return _coconut_tail_call_of(run_code)(t, int(m[1].split(";")[0] or 0), m[2])  #97 (line in Coconut source)
    return Terminal(  #98 (line in Coconut source)
            t.rows if t.row + 1 < len(t.rows) else (*t.rows, ""), t.row + 1, 0  #99 (line in Coconut source)
        ) if m[0] == "\n" else Terminal(  #100 (line in Coconut source)
            with_row(t, put_at(t.rows[t.row], t.column, m[0])), t.row, t.column + 1)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #96 (line in Coconut source)


def on_terminal(written: str, start: _coconut.typing.Sequence[str]=("",)) -> _coconut.typing.Sequence[str]:  #107 (line in Coconut source)
    """What a terminal shows, except for spaces at the ends of lines."""  #108 (line in Coconut source)
    _coconut_where_shown_0: Terminal = reduce(  #110 (line in Coconut source)
        step, _CODE.finditer(written), Terminal(tuple(start), len(start) - 1, 0))  #111 (line in Coconut source)


    return [row.rstrip() for row in _coconut_where_shown_0.rows]  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(on_terminal)  #107 (line in Coconut source)


class Tty(_io.StringIO):  #115 (line in Coconut source)
    """A terminal that nobody knows the size of."""  #116 (line in Coconut source)
    def isatty(self) -> bool:  #117 (line in Coconut source)
        return True  #117 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #117 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #117 (line in Coconut source)

@pytest.fixture  #120 (line in Coconut source)
@_coconut_lazy_annotated  #121 (line in Coconut source)
def tty(monkeypatch: pytest.MonkeyPatch) -> Tty:  #121 (line in Coconut source)
    monkeypatch.setenv("TERM", "xterm")  #122 (line in Coconut source)
    return Tty()  #123 (line in Coconut source)



def run_on(tty: Tty, io: IO[T.Any]) -> None:  #126 (line in Coconut source)
    """Runs displayConsoleRegions(io) on a terminal."""  #127 (line in Coconut source)
    with redirect_stdout(tty):  #128 (line in Coconut source)
        unIO(displayConsoleRegions(io))  #129 (line in Coconut source)


# Lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_on)  #126 (line in Coconut source)


def test_lines() -> None:  #135 (line in Coconut source)
    assert calcLines("", 5) == ["",]  #136 (line in Coconut source)
    assert list(calcLines("abcdefg", 3)) == ["abc", "def", "g"]  #137 (line in Coconut source)
    assert list(calcLines("abc", 3)) == ["abc",]  #138 (line in Coconut source)
    assert list(calcLines("ab\n\ncd", 3)) == ["ab", "", "cd"]  #139 (line in Coconut source)
    assert list(calcLines("ab\n", 3)) == ["ab",]  #140 (line in Coconut source)
    assert list(calcLines("abcd", 0)) == ["abcd",]  #141 (line in Coconut source)
    # wide characters, and ones with something on top of them
    assert list(calcLines("日本語", 5)) == ["日本", "語"]  #143 (line in Coconut source)
    assert list(calcLines("e\u0301e\u0301e", 2)) == ["e\u0301e\u0301", "e"]  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lines)  #135 (line in Coconut source)


def test_colored_lines() -> None:  #147 (line in Coconut source)
    assert list(calcLines(f"foo{RED}bar baz{RESET}", 7)) == [  #148 (line in Coconut source)
        f"foo{RED}bar {RESET}",  #149 (line in Coconut source)
        f"{RED}baz{RESET}"]  #150 (line in Coconut source)
    assert list(calcLines(f"{RED}a\nb{RESET}c", 9)) == [  #152 (line in Coconut source)
        f"{RED}a{RESET}",  #153 (line in Coconut source)
        f"{RED}b{RESET}c"]  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_colored_lines)  #147 (line in Coconut source)


def test_line_updates() -> None:  #158 (line in Coconut source)
    assert calcLineUpdate("same", "same") == ""  #159 (line in Coconut source)
    assert calcLineUpdate("Download 1 ...", "Download 2 ...") == "\x1b[9C2"  #160 (line in Coconut source)
    assert calcLineUpdate("abc", "abX") == "abX"  #161 (line in Coconut source)
    assert calcLineUpdate("abcdefgh", "abcdefg") == "\x1b[7C\x1b[0K"  #162 (line in Coconut source)
    # a color that changes, even if the text doesn't
    assert calcLineUpdate("abcdefgh", f"abcdef{RED}gh{RESET}") == (  #164 (line in Coconut source)
        f"\x1b[6C{RED}gh{RESET}")  #165 (line in Coconut source)
    assert calcLineUpdate("日本語日本語", "日本語日本人") == "\x1b[10C人"  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_line_updates)  #158 (line in Coconut source)


def test_changed_lines_draw_what_they_should() -> None:  #170 (line in Coconut source)
    lines = listOf(listOf(elements("ab c")).__fmap__("".join))  #171 (line in Coconut source)

    def drawn(old: _coconut.typing.Sequence[str], new: _coconut.typing.Sequence[str]) -> bool:  #173 (line in Coconut source)
        return on_terminal(changedLines(old, new), ["above", *old, ""]) == [  #174 (line in Coconut source)
            "above",  #175 (line in Coconut source)
            *(line.rstrip() for line in new),  #176 (line in Coconut source)
            *(["",] * max(1, len(old) - len(new) + 1))]  #177 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "bool": lambda: bool})  #173 (line in Coconut source)


    assertProperty(  #180 (line in Coconut source)
        forAll(lines, lambda old: forAll(lines, lambda new: drawn(old, new))))  #181 (line in Coconut source)


# Regions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changed_lines_draw_what_they_should)  #170 (line in Coconut source)


@do  #188 (line in Coconut source)
@_coconut_lazy_annotated  #189 (line in Coconut source)
async def _demo() -> IO[Unit]:  #189 (line in Coconut source)
    one = await openConsoleRegion(Linear())  #190 (line in Coconut source)
    two = await openConsoleRegion(Linear())  #191 (line in Coconut source)
    await waitDisplayChange(  #192 (line in Coconut source)
        (seqM)(setConsoleRegion(one, "one"), setConsoleRegion(two, f"{GREEN}two{RESET}")))  #193 (line in Coconut source)
    await outputConcurrent("hello\n")  #195 (line in Coconut source)
    await waitDisplayChange(appendConsoleRegion(one, "!"))  #196 (line in Coconut source)
    await finishConsoleRegion(two, "two is done")  #197 (line in Coconut source)
    return waitDisplayChange(pure(()))  #198 (line in Coconut source)



def test_regions(tty: Tty) -> None:  #201 (line in Coconut source)
    run_on(tty, _demo())  #202 (line in Coconut source)
    assert on_terminal(tty.getvalue())[:3] == ["hello", "two is done", "one!"]  #203 (line in Coconut source)
    assert f"{GREEN}two{RESET}" in tty.getvalue()  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_regions)  #201 (line in Coconut source)


def test_regions_without_a_terminal(capsys: pytest.CaptureFixture[str]) -> None:  #207 (line in Coconut source)
    unIO(displayConsoleRegions(_demo()))  #208 (line in Coconut source)
    assert capsys.readouterr().out == "hello\ntwo is done\n"  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_regions_without_a_terminal)  #207 (line in Coconut source)


def test_regions_in_regions(tty: Tty) -> None:  #212 (line in Coconut source)
    @do  #213 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ConsoleRegion": lambda: not TYPE_CHECKING and ConsoleRegion, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #214 (line in Coconut source)
    async def inside(r: ConsoleRegion) -> IO[Unit]:  #214 (line in Coconut source)
        await setConsoleRegion(r, "[")  #215 (line in Coconut source)
        a = await openConsoleRegion(InLine(r))  #216 (line in Coconut source)
        b = await openConsoleRegion(InLine(r))  #217 (line in Coconut source)
        await setConsoleRegion(b, "b]")  #218 (line in Coconut source)
        await setConsoleRegion(a, "a")  #219 (line in Coconut source)
        await tuneDisplay(r, lambda s: pure(s.upper()))  #220 (line in Coconut source)
        await waitDisplayChange(pure(()))  #221 (line in Coconut source)
        assert on_terminal(tty.getvalue()) == ["[AB]", ""]  #222 (line in Coconut source)
        await closeConsoleRegion(a)  #223 (line in Coconut source)
        await waitDisplayChange(pure(()))  #224 (line in Coconut source)
        assert on_terminal(tty.getvalue()) == ["[B]", ""]  #225 (line in Coconut source)
        assert (await getConsoleRegion(r)) == "["  #226 (line in Coconut source)
        return pure(())  #227 (line in Coconut source)


    run_on(tty, withConsoleRegion(Linear(), inside))  #229 (line in Coconut source)
    assert on_terminal(tty.getvalue()) == ["", ""]  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_regions_in_regions)  #212 (line in Coconut source)


def test_regions_from_stm(tty: Tty) -> None:  #233 (line in Coconut source)
    @do  #234 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #235 (line in Coconut source)
    async def counting() -> IO[Unit]:  #235 (line in Coconut source)
        count_var = await newTVarIO(1)  #236 (line in Coconut source)
        r = await openConsoleRegion(Linear())  #237 (line in Coconut source)
        await setConsoleRegion(r, readTVar(count_var).__fmap__(str))  #238 (line in Coconut source)
        await tuneDisplay(r, lambda s: consoleWidth.__fmap__(lambda w: s.rjust(w)))  #239 (line in Coconut source)
        await waitDisplayChange(writeTVar(count_var, 22))  #240 (line in Coconut source)
        assert on_terminal(tty.getvalue())[0].endswith(" 22")  #241 (line in Coconut source)
        # taken out for a while
        regions = await waitDisplayChange(swapTMVar(regionList, []))  #243 (line in Coconut source)
        assert on_terminal(tty.getvalue()) == ["", ""]  #244 (line in Coconut source)
        await waitDisplayChange(swapTMVar(regionList, regions))  #245 (line in Coconut source)
        assert on_terminal(tty.getvalue())[0].endswith(" 22")  #246 (line in Coconut source)
        return pure(())  #247 (line in Coconut source)


    run_on(tty, counting())  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_regions_from_stm)  #233 (line in Coconut source)


def test_regions_of_many_threads(tty: Tty) -> None:  #252 (line in Coconut source)
    @do  #253 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #254 (line in Coconut source)
    async def download(n: int) -> IO[Unit]:  #254 (line in Coconut source)
        r = await openConsoleRegion(Linear())  #255 (line in Coconut source)
        await setConsoleRegion(r, f"Download {n}")  #256 (line in Coconut source)
        await mapM_(lambda _: appendConsoleRegion(r, "."), range(5 * n))  #257 (line in Coconut source)
        return finishConsoleRegion(r, f"Downloaded {n}")  #258 (line in Coconut source)


    run_on(tty, mapConcurrently_(download, range(1, 9)))  #260 (line in Coconut source)
    assert sorted(on_terminal(tty.getvalue())) == sorted([  #261 (line in Coconut source)
        *(f"Downloaded {n}" for n in range(1, 9)),  #262 (line in Coconut source)
        *(["",] * (len(on_terminal(tty.getvalue())) - 8))])  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_regions_of_many_threads)  #252 (line in Coconut source)


def test_in_a_transformer(tty: Tty) -> None:  #267 (line in Coconut source)
    @do  #268 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #269 (line in Coconut source)
    async def app() -> T.Any:  #269 (line in Coconut source)
        name = await ask  #270 (line in Coconut source)
        await withConsoleRegion(  #271 (line in Coconut source)
            Linear(),  #272 (line in Coconut source)
            lambda r: (seqM)(setConsoleRegion(r, name), liftIO(waitDisplayChange(pure(())))))  #273 (line in Coconut source)
        return liftIO(outputConcurrent(name + "\n"))  #275 (line in Coconut source)


    with redirect_stdout(tty):  #277 (line in Coconut source)
        unIO(runReaderT(displayConsoleRegions(app()), "reader"))  #278 (line in Coconut source)
    assert on_terminal(tty.getvalue())[0] == "reader"  #279 (line in Coconut source)


# Output:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_in_a_transformer)  #267 (line in Coconut source)


def test_output_waits_for_the_lock(capsys: pytest.CaptureFixture[str]) -> None:  #285 (line in Coconut source)
    @do  #286 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #287 (line in Coconut source)
    async def writing() -> IO[Unit]:  #287 (line in Coconut source)
        await hPutStr(stdout, "a")  #288 (line in Coconut source)
        await outputConcurrent("c")  #289 (line in Coconut source)
        await errorConcurrent("e")  #290 (line in Coconut source)
        await atomically(bufferOutputSTM(StdOut(), "d\n"))  #291 (line in Coconut source)
        return hPutStr(stdout, "b")  #292 (line in Coconut source)


    unIO(withConcurrentOutput(lockOutput(writing())))  #294 (line in Coconut source)
    assert capsys.readouterr() == ("abcd\n", "e")  #295 (line in Coconut source)
    unIO(withConcurrentOutput(  #296 (line in Coconut source)
        mapConcurrently_(lambda n: outputConcurrent(f"{n}" * 50 + "\n"), range(10))))  #297 (line in Coconut source)
    assert sorted(capsys.readouterr().out.split()) == [f"{n}" * 50 for n in range(10)]  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_output_waits_for_the_lock)  #285 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _python(code: str) -> T.Any:  #302 (line in Coconut source)
    return _coconut_tail_call_of(proc)(_sys.executable, ["-c", code])  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python)  #302 (line in Coconut source)


def test_processes(capfd: pytest.CaptureFixture[str]) -> None:  #305 (line in Coconut source)
    @do  #306 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #307 (line in Coconut source)
    async def running() -> IO[T.Any]:  #307 (line in Coconut source)
        first = await createProcessConcurrent(  #308 (line in Coconut source)
            _python("import time; print('1a', flush=True); time.sleep(0.3); print('1b')"))  #309 (line in Coconut source)
        second = await createProcessConcurrent(  #311 (line in Coconut source)
            _python(  #312 (line in Coconut source)
                "import sys; print('2a'); print('2b'); print('é', file=sys.stderr); sys.exit(3)"))  #313 (line in Coconut source)
        code = await waitForProcessConcurrent(second[3])  #316 (line in Coconut source)
        await outputConcurrent("3\n")  #317 (line in Coconut source)
        return pure((code, first[1], second[1]))  #318 (line in Coconut source)


    code, *pipes = unIO(withConcurrentOutput(running()))  #320 (line in Coconut source)
    assert code == ExitFailure(3)  #321 (line in Coconut source)
    assert [len(tuple(pipe)) for pipe in pipes] == [0, 0]  #322 (line in Coconut source)
    lines = capfd.readouterr().out.split()  #323 (line in Coconut source)
    assert sorted(lines) == ["1a", "1b", "2a", "2b", "3"]  #324 (line in Coconut source)
    # what each writes is in one piece
    assert lines[lines.index("1a") + 1] == "1b"  #326 (line in Coconut source)
    assert lines[lines.index("2a") + 1] == "2b"  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_processes)  #305 (line in Coconut source)


def test_processes_in_the_foreground(capfd: pytest.CaptureFixture[str]) -> None:  #330 (line in Coconut source)
    @do  #331 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #332 (line in Coconut source)
    async def running() -> IO[T.Any]:  #332 (line in Coconut source)
        _, _, _, h = await createProcessForeground(_python("print('first')"))  #333 (line in Coconut source)
        await outputConcurrent("second\n")  #334 (line in Coconut source)
        return waitForProcessConcurrent(h)  #335 (line in Coconut source)


    assert unIO(withConcurrentOutput(running())) == ExitSuccess()  #337 (line in Coconut source)
    assert capfd.readouterr().out.split() == ["first", "second"]  #338 (line in Coconut source)
    # one that can't be started doesn't keep the lock
    with pytest.raises(OSError):  #340 (line in Coconut source)
        unIO(createProcessForeground(proc("/there/is/no/such/program", [])))  #341 (line in Coconut source)
    unIO(withConcurrentOutput(outputConcurrent("third\n")))  #342 (line in Coconut source)
    assert capfd.readouterr().out == "third\n"  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_processes_in_the_foreground)  #330 (line in Coconut source)


def test_processes_above_regions(tty: Tty) -> None:  #346 (line in Coconut source)
    @do  #347 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #348 (line in Coconut source)
    async def running() -> IO[Unit]:  #348 (line in Coconut source)
        r = await openConsoleRegion(Linear())  #349 (line in Coconut source)
        await setConsoleRegion(r, "region")  #350 (line in Coconut source)
        _, _, _, h = await createProcessConcurrent(_python("print('out'); print('put')"))  #351 (line in Coconut source)
        await waitForProcessConcurrent(h)  #352 (line in Coconut source)
        return pure(())  #353 (line in Coconut source)


    run_on(tty, running())  #355 (line in Coconut source)
    unIO(withConcurrentOutput(pure(())))  #356 (line in Coconut source)
    assert [line for line in on_terminal(tty.getvalue()) if line][-3:] in [  #357 (line in Coconut source)
        ["out", "put", "region"], ["region", "out", "put"]]  #358 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_processes_above_regions)  #346 (line in Coconut source)
