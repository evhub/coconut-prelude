#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4b150ae9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Test/Tasty/HUnit.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.HUnit: unit tests for tasty (the tasty-hunit package).

    main = defaultMain(testCase("arithmetic", 2 + 2 @?= 4))

A test case is an IO action that raises an AssertionError if it fails, so
Test.Hspec's expectations work too. A failure says where the assertion was
made, unless that was in the tail call of a function, which is optimized
away.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
import time as _time  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Control.Exception import displayException  #19 (line in Coconut source)
from prelude.Control.Exception import try_  #19 (line in Coconut source)
from prelude.Data.IORef import IORef  #20 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #20 (line in Coconut source)
from prelude.Data.IORef import newIORef  #20 (line in Coconut source)
from prelude.Data.IORef import readIORef  #20 (line in Coconut source)
from prelude.GHC.Stack import SrcLoc  #21 (line in Coconut source)
from prelude.Test.HUnit import Assertion  #22 (line in Coconut source)
from prelude.Test.HUnit import ExpectedButGot  #22 (line in Coconut source)
from prelude.Test.HUnit import HUnitFailure  #22 (line in Coconut source)
from prelude.Test.HUnit import assert_  #22 (line in Coconut source)
from prelude.Test.HUnit import assertionPredicate  #22 (line in Coconut source)
from prelude.Test.HUnit import formatFailureReason  #22 (line in Coconut source)
from prelude.Test.HUnit import _raise  #22 (line in Coconut source)
from prelude.Test.HUnit import _shown  #22 (line in Coconut source)
from prelude.Test.Hspec.Expectations import _call_site  #32 (line in Coconut source)
from prelude.Test.Hspec.Expectations import _failure  #32 (line in Coconut source)
from prelude.Test.Tasty.Options import OptionSet  #33 (line in Coconut source)
from prelude.Test.Tasty.Providers import IsTest  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import Progress  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import Result  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestTree  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import singleTest  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import testFailed  #34 (line in Coconut source)
from prelude.Test.Tasty.Providers import testPassed  #34 (line in Coconut source)


# Assertions:


@_coconut_tco  #42 (line in Coconut source)
def assertFailure(msg: str) -> IO[T.Any]:  #42 (line in Coconut source)
    """
    assertFailure :: HasCallStack => String -> IO a
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(_failure)(msg, _call_site())  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertFailure)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def assertBool(msg: str, cond: bool) -> Assertion:  #49 (line in Coconut source)
    """
    assertBool :: HasCallStack => String -> Bool -> Assertion
    """  #52 (line in Coconut source)
    if cond:  #53 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #53 (line in Coconut source)
    return _coconut_tail_call_of(_failure)(msg, _call_site())  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertBool)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def assertString(msg: str) -> Assertion:  #56 (line in Coconut source)
    """
    assertString :: HasCallStack => String -> Assertion
    -- fails with a message, unless it's empty
    """  #60 (line in Coconut source)
    if not msg:  #61 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #61 (line in Coconut source)
    return _coconut_tail_call_of(_failure)(msg, _call_site())  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertString)  #56 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _not_equal(  #64 (line in Coconut source)
    preface: str,  #65 (line in Coconut source)
    expected: T.Any,  #66 (line in Coconut source)
    actual: T.Any,  #67 (line in Coconut source)
    location: Maybe[SrcLoc]  #68 (line in Coconut source)
    ) -> Assertion:  #69 (line in Coconut source)
    _coconut_where_reason_0 = ExpectedButGot(  #71 (line in Coconut source)
        Just(preface) if preface else nothing, _shown(expected), _shown(actual))  #72 (line in Coconut source)


    return _coconut_tail_call_of(IO)(lambda: _raise(HUnitFailure(_coconut_where_reason_0, location)))  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_equal)  #64 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def assertEqual(preface: str, expected: T.Any, actual: T.Any) -> Assertion:  #76 (line in Coconut source)
    """
    assertEqual :: (Eq a, Show a, HasCallStack) => String -> a -> a -> Assertion
    """  #79 (line in Coconut source)
    if expected == actual:  #82 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #81 (line in Coconut source)
    return _coconut_tail_call_of(_not_equal)(preface, expected, actual, _call_site())  #83 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertEqual)  #76 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _coconut_op_U40_U3d_U3f(expected: T.Any, actual: T.Any) -> Assertion:  #92 (line in Coconut source)
    """
    (@=?) :: (Eq a, Show a, HasCallStack) => a -> a -> Assertion
    """  #95 (line in Coconut source)
    if expected == actual:  #98 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #97 (line in Coconut source)
    return _coconut_tail_call_of(_not_equal)("", expected, actual, _call_site())  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3d_U3f)  #92 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _coconut_op_U40_U3f_U3d(actual: T.Any, expected: T.Any) -> Assertion:  #103 (line in Coconut source)
    """
    (@?=) :: (Eq a, Show a, HasCallStack) => a -> a -> Assertion
    """  #106 (line in Coconut source)
    if expected == actual:  #109 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(())  #108 (line in Coconut source)
    return _coconut_tail_call_of(_not_equal)("", expected, actual, _call_site())  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3f_U3d)  #103 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def _coconut_op_U40_U3f(cond: T.Any, msg: str) -> Assertion:  #114 (line in Coconut source)
    """
    (@?) :: (AssertionPredicable t, HasCallStack) => t -> String -> Assertion
    """  #117 (line in Coconut source)
    _coconut_where_failure_0 = _failure(msg, _call_site())  #121 (line in Coconut source)


    # Test cases:


    return _coconut_tail_call_of((bind))(assertionPredicate(cond),  #118 (line in Coconut source)
        (lambda holds: IO.__pure__(()) if holds else _coconut_where_failure_0))  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3f)  #114 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    def _problem(exc: AssertionError) -> str:  #127 (line in Coconut source)
        """What to say about a failed assertion."""  #127 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(HUnitFailure, _coconut.typing.cast(HUnitFailure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #130 (line in Coconut source)
        if _coconut.is_instance(exc, _coconut_case_instance_0):  #130 (line in Coconut source)
            _coconut_case_exc_0 = exc  #130 (line in Coconut source)
            place = "".join(  #131 (line in Coconut source)
                [f"{loc.srcLocFile}:{loc.srcLocStartLine}:\n" for loc in _coconut_case_exc_0.location])  #132 (line in Coconut source)
            return place + formatFailureReason(_coconut_case_exc_0.reason)  #134 (line in Coconut source)
        return displayException(exc) or "assertion failed"  #135 (line in Coconut source)


else:  #127 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'AssertionError', "return": 'str'})  #127 (line in Coconut source)
    def _problem(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """What to say about a failed assertion."""  #127 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #130 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, HUnitFailure):  #130 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_0  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #130 (line in Coconut source)

                place = "".join(  #131 (line in Coconut source)
                    [f"{loc.srcLocFile}:{loc.srcLocStartLine}:\n" for loc in exc.location])  #132 (line in Coconut source)
                return place + formatFailureReason(exc.reason)  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #135 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_1  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #135 (line in Coconut source)

                return displayException(exc) or "assertion failed"  #135 (line in Coconut source)



        if _coconut_match_check_0 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _problem', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




class TestCase(_coconut.NamedTuple("TestCase", [("assertion", 'IO[str]')]), IsTest):  #138 (line in Coconut source)
    """
    newtype TestCase = TestCase (IO String)
    -- a test that gives a description if it passes
    """  #142 (line in Coconut source)

    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('assertion',)  #138 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        assertion: IO[str]  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (assertion,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #138 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #138 (line in Coconut source)
        __iter_getitem__ = None  #138 (line in Coconut source)

    @_coconut_tco  #144 (line in Coconut source)
    def __run__(self, options: OptionSet, report: _coconut.typing.Callable[[Progress], IO[T.Any]]) -> IO[Result]:  #144 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #145 (line in Coconut source)
            _coconut_partial(either, _coconut_base_compose(_problem, (testFailed, 0, False)), testPassed),  #146 (line in Coconut source)
            try_(self.assertion, AssertionError))  #145 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('assertion',))  #145 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def testCase(name: TestName, assertion: IO[T.Any]) -> TestTree:  #150 (line in Coconut source)
    """
    testCase :: TestName -> Assertion -> TestTree
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, TestCase((fmap)(const(""), assertion)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testCase)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def testCaseInfo(name: TestName, assertion: IO[str]) -> TestTree:  #157 (line in Coconut source)
    """
    testCaseInfo :: TestName -> IO String -> TestTree
    -- testCase, with a description of what happened
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, TestCase(assertion))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testCaseInfo)  #157 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    _Steps = _coconut.TypeAliasType("_Steps", '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]')  # type: _coconut.typing.TypeAlias  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    _Steps = _coconut_type_alias('_Steps', '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]', _coconut.globals())  #165 (line in Coconut source)



class TestCaseSteps(_coconut.NamedTuple("TestCaseSteps", [("assertion", '_coconut.typing.Callable[[_coconut.typing.Callable[[str], IO[Unit]]], IO[T.Any]]')]), IsTest):  #168 (line in Coconut source)
    """
    newtype TestCaseSteps = TestCaseSteps ((String -> IO ()) -> Assertion)
    """  #171 (line in Coconut source)

    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('assertion',)  #168 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #168 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #168 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        assertion: _coconut.typing.Callable[[_coconut.typing.Callable[[str], IO[Unit]]], IO[T.Any]]  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (assertion,) = _coconut.data_field_getters(1)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #168 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #168 (line in Coconut source)
        __iter_getitem__ = None  #168 (line in Coconut source)

    @do  #173 (line in Coconut source)
    @_coconut_lazy_annotated_method  #174 (line in Coconut source)
    async def __run__(  #174 (line in Coconut source)
        self,  #175 (line in Coconut source)
        options: OptionSet,  #176 (line in Coconut source)
        report: _coconut.typing.Callable[[Progress], IO[T.Any]]  #177 (line in Coconut source)
        ) -> IO[Result]:  #178 (line in Coconut source)
        steps: IORef[_Steps] = await newIORef([])  #179 (line in Coconut source)

        @do  #181 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #182 (line in Coconut source)
        async def step(msg: str) -> IO[Unit]:  #182 (line in Coconut source)
            now = _time.monotonic()  #183 (line in Coconut source)
            await report(Progress(msg, 0.0))  #184 (line in Coconut source)
            return atomicModifyIORef_(steps, lambda done: ([*done, (now, msg)], ()))  #185 (line in Coconut source)


        result: Either[AssertionError, T.Any] = await try_(  #187 (line in Coconut source)
            self.assertion(step), AssertionError)  #188 (line in Coconut source)
        done = await readIORef(steps)  #190 (line in Coconut source)
        lines = _describe_steps(done, _time.monotonic())  #191 (line in Coconut source)
        _coconut_case_match_to_0 = result  #192 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #193 (line in Coconut source)
        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #193 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #193 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #193 (line in Coconut source)
                _coconut_case_match_check_0 = True  #193 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
            return pure(testPassed("\n".join(lines)))  #194 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #195 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut.unmatched  #195 (line in Coconut source)
                exc = _coconut.unmatched  #195 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #195 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #195 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_3[0]  #195 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_case_match_check_0:  #195 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #195 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #195 (line in Coconut source)
                indentation = "  " if lines else ""  #196 (line in Coconut source)
                return pure(testFailed("\n".join(  #197 (line in Coconut source)
                    lines + [indentation + line for line in _problem(exc).splitlines()])))  #198 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #192 (line in Coconut source)
            if TYPE_CHECKING:  #192 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #192 (line in Coconut source)
                    _coconut.match_already_handled()  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #192 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #192 (line in Coconut source)
                assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #192 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('assertion',))  #197 (line in Coconut source)

def _describe_steps(steps: _Steps, end: float) -> T.List[str]:  #202 (line in Coconut source)
    """The steps, with how long each took if that was long enough to matter."""  #203 (line in Coconut source)
    _coconut_where_width_0 = min(62, max((len(msg) for _, msg in steps), default=0))  #208 (line in Coconut source)


    return [  #204 (line in Coconut source)
        f"{msg:<{_coconut_where_width_0}} ({after - before:.2f}s)" if after - before >= 0.01 else msg  #205 (line in Coconut source)
        for (before, msg), after in zip(steps, [*(start for start, _ in steps[1:]), end])]  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe_steps)  #202 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def testCaseSteps(  #211 (line in Coconut source)
    name: TestName,  #212 (line in Coconut source)
    assertion: _coconut.typing.Callable[[_coconut.typing.Callable[[str], IO[Unit]]], IO[T.Any]]  #213 (line in Coconut source)
    ) -> TestTree:  #214 (line in Coconut source)
    """
    testCaseSteps :: TestName -> ((String -> IO ()) -> Assertion) -> TestTree
    -- a test in several steps, which are shown up to the one that failed:

        @do
        async def copying(step) -> IO[Unit]:
            await step("writing")
            await writeFile("a", "text")
            await step("reading")
            return readFile("a") >>>= (@?= "text")

        testCaseSteps("copying", copying)
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(singleTest)(name, TestCaseSteps(assertion))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testCaseSteps)  #211 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "testCase",  #232 (line in Coconut source)
    "testCaseInfo",  #233 (line in Coconut source)
    "testCaseSteps",  #234 (line in Coconut source)
    "assertFailure",  #235 (line in Coconut source)
    "assertBool",  #236 (line in Coconut source)
    "assertEqual",  #237 (line in Coconut source)
    "assertString", "_coconut_op_U40_U3d_U3f", "_coconut_op_U40_U3f_U3d", "_coconut_op_U40_U3f",  #238 (line in Coconut source)
    "assertionPredicate",  #242 (line in Coconut source)
    "Assertion",  #243 (line in Coconut source)
    "HUnitFailure",  #244 (line in Coconut source)
    "assert_"]  #245 (line in Coconut source)
