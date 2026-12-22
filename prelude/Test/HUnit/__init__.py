#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3f81568f

# Compiled with Coconut version 3.4.0-post_dev13
# This file was compiled from ../../../prelude-source/Test/HUnit/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.HUnit (the HUnit package): unit tests as values.

    tests = TestList([
        TestLabel("addition", 1 + 1 ~?= 2),
        TestLabel("reading", TestCase(readFile("x") `bind` (s => s @?= "hello"))),
    ])
    runTestTT(tests)    # Cases: 2  Tried: 2  Errors: 0  Failures: 0

An Assertion is an IO action that raises an HUnitFailure (which is an
AssertionError, so that these work inside pytest and unittest too) if it fails.

HUnit's (~:) can't be a custom operator, since those can't have colons, so it's
label: label("name", t) makes a Test out of t, as test does, and names it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev13', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import sys as _sys  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)
import collections.abc as _abc  #19 (line in Coconut source)

from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.show import show  #23 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  #25 (line in Coconut source)
from prelude.Control.Exception import throwIO  #25 (line in Coconut source)
from prelude.Control.Exception import try_  #25 (line in Coconut source)
from prelude.Data.Foldable import foldlM  #26 (line in Coconut source)
from prelude.Data.Foldable import mapM_  #26 (line in Coconut source)
from prelude.System.Exit import exitFailure  #27 (line in Coconut source)
from prelude.System.Exit import exitSuccess  #27 (line in Coconut source)


class HUnitFailure(AssertionError):  #30 (line in Coconut source)
    """
    data HUnitFailure = HUnitFailure (Maybe SrcLoc) FailureReason
    """  #33 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    Assertion: _coconut.typing.TypeAlias = 'IO[Unit]'  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    Assertion = _coconut_type_alias('Assertion', 'IO[Unit]', _coconut.globals())  #36 (line in Coconut source)



# Assertions:


@_coconut_tco  #42 (line in Coconut source)
def assertFailure(msg: str) -> IO[T.Any]:  #42 (line in Coconut source)
    """
    assertFailure :: String -> IO a
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _fail(msg))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertFailure)  #42 (line in Coconut source)


def _fail(msg: str) -> T.NoReturn:  #49 (line in Coconut source)
    raise HUnitFailure(msg)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #49 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def assertBool(msg: str, cond: bool) -> Assertion:  #53 (line in Coconut source)
    """
    assertBool :: String -> Bool -> Assertion
    -- fails with msg if cond is False
    """  #57 (line in Coconut source)
    if cond:  #58 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #58 (line in Coconut source)
    return _coconut_tail_call_of(assertFailure)(msg)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertBool)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def assertString(msg: str) -> Assertion:  #61 (line in Coconut source)
    """
    assertString :: String -> Assertion
    -- fails with msg if it isn't empty
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(assertBool)(msg, msg == "")  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertString)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def assertEqual(preface: str, expected: T.Any, actual: T.Any) -> Assertion:  #69 (line in Coconut source)
    """
    assertEqual :: (Eq a, Show a) => String -> a -> a -> Assertion
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(assertBool)("{_coconut_format_0}\nexpected: {_coconut_format_1}\n but got: {_coconut_format_2}".format(_coconut_format_0=(preface), _coconut_format_1=(_shown(expected)), _coconut_format_2=(_shown(actual))).lstrip("\n"), actual == expected)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertEqual)  #69 (line in Coconut source)


def _shown(x: T.Any) -> str:  #76 (line in Coconut source)
    _coconut_where_shown_0 = safe_call(show, x)  #78 (line in Coconut source)


    return T.cast(str, repr(x) if _coconut_where_shown_0.error else _coconut_where_shown_0.result)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #76 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def assertionPredicate(cond: T.Any) -> IO[bool]:  #81 (line in Coconut source)
        """
    assertionPredicate :: AssertionPredicable t => t -> IO Bool
    """  #81 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 cond', {"cond": 'T.Any', "return": 'IO[bool]'})  #84 (line in Coconut source)
    def assertionPredicate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """
    assertionPredicate :: AssertionPredicable t => t -> IO Bool
    """  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #81 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_sentinel  #86 (line in Coconut source)
                cond = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #86 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, IO):  #86 (line in Coconut source)
                    _coconut_match_set_name_cond = _coconut_match_temp_0  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #86 (line in Coconut source)

                return _coconut_tail_call_of((bind))(cond, assertionPredicate)  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_sentinel  #87 (line in Coconut source)
                cond = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #87 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_temp_1  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #87 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(pure(bool(cond)), _none)  #87 (line in Coconut source)



        if _coconut_match_check_0 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def assertionPredicate:', _coconut_match_args)  #81 (line in Coconut source)




_none: IO[T.Any] = IO(lambda: None)  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def assert_(t: T.Any) -> Assertion:  #93 (line in Coconut source)
        """
    assert :: Assertable t => t -> Assertion
    -- t can be (), a bool, a message (which passes if it's empty), a list of
    --  those, or an action that gives one of them
    """  #93 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'Assertion'})  #98 (line in Coconut source)
    def assert_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    assert :: Assertable t => t -> Assertion
    -- t can be (), a bool, a message (which passes if it's empty), a list of
    --  those, or an action that gives one of them
    """  #93 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        if TYPE_CHECKING:  #93 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #93 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #100 (line in Coconut source)
                t = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #100 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, str):  #100 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_2  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                t = _coconut_match_set_name_t  #100 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(assertString(t), _none)  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #101 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 0):  #101 (line in Coconut source)
                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                        _coconut_match_check_1 = True  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #101 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def assert_:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(pure(()), _none)  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #102 (line in Coconut source)
                t = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #102 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, IO):  #102 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_4  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_1 = True  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                t = _coconut_match_set_name_t  #102 (line in Coconut source)

                return _coconut_tail_call_of((bind))(t, assert_)  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #103 (line in Coconut source)
                t = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #103 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, list):  #103 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_5  #103 (line in Coconut source)
                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                        _coconut_match_check_1 = True  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                t = _coconut_match_set_name_t  #103 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(mapM_(assert_, t), _none)  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #104 (line in Coconut source)
                t = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #104 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_6  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                t = _coconut_match_set_name_t  #104 (line in Coconut source)

                return _coconut_tail_call_of((asTypeOf))(assertBool("", bool(t)), _none)  #104 (line in Coconut source)


# Tests:



        if _coconut_match_check_1 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def assert_:', _coconut_match_args)  #93 (line in Coconut source)




class _coconut_union_Test(_coconut.union_base):  #110 (line in Coconut source)
    """
    data Test = TestCase Assertion | TestList [Test] | TestLabel String Test
    """  #113 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    if TYPE_CHECKING:  #110 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TestCase], _coconut.typing.Type[TestList], _coconut.typing.Type[TestLabel]], ...]]'  #110 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Test]]'  #110 (line in Coconut source)
    else:  #110 (line in Coconut source)
        _coconut_union_variants = ('TestCase', 'TestList', 'TestLabel')  #110 (line in Coconut source)
    __test__ = False  #119 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #110 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Test'))(_coconut_union_Test)  #110 (line in Coconut source)
class TestCase(_coconut_union_Test, _coconut.typing.NamedTuple("TestCase", [("assertion", 'Assertion')]), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('assertion',)  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        assertion: Assertion  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (assertion,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('assertion',))  #114 (line in Coconut source)
class TestList(_coconut_union_Test, _coconut.typing.NamedTuple("TestList", [("tests", 'T.List[Test]')]), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('tests',)  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        tests: T.List[Test]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tests,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tests',))  #115 (line in Coconut source)
class TestLabel(_coconut_union_Test, _coconut.typing.NamedTuple("TestLabel", [("name", 'str'), ("test", 'Test')]), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('name', 'test')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        name: str  #116 (line in Coconut source)
        test: Test  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, test,) = _coconut.data_field_getters(2)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'test'))  #116 (line in Coconut source)
if TYPE_CHECKING:  #110 (line in Coconut source)
    Test = TestCase | TestList | TestLabel  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    _coconut_union_Test.__union_variants__ = (TestCase, TestList, TestLabel)  #110 (line in Coconut source)
    _coconut_union_Test.__union__ = _coconut_union_Test  #110 (line in Coconut source)
    Test = _coconut_union_Test  #110 (line in Coconut source)

if TYPE_CHECKING:  #122 (line in Coconut source)
    def test(t: T.Any) -> Test:  #122 (line in Coconut source)
        """
    test :: Testable t => t -> Test
    -- a Test from a Test, an assertion, or a list of them
    """  #122 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'Test'})  #122 (line in Coconut source)
    def test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """
    test :: Testable t => t -> Test
    -- a Test from a Test, an assertion, or a list of them
    """  #122 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #122 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_2:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #128 (line in Coconut source)
                t = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #128 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, Test):  #128 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_7  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_2 = True  #128 (line in Coconut source)
            if _coconut_match_check_2:  #128 (line in Coconut source)
                t = _coconut_match_set_name_t  #128 (line in Coconut source)

                return t  #128 (line in Coconut source)

        if not _coconut_match_check_2:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #129 (line in Coconut source)
                t = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #129 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_8, _abc.Iterable):  #129 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_8  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_2 = True  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)
                t = _coconut_match_set_name_t  #129 (line in Coconut source)
                if not (isinstance)(t, (str, tuple)):  #129 (line in Coconut source)

                    return TestList(list(map(test, t)))  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_2 = False  #129 (line in Coconut source)

        if not _coconut_match_check_2:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #130 (line in Coconut source)
                t = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #130 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_9  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_2 = True  #130 (line in Coconut source)
            if _coconut_match_check_2:  #130 (line in Coconut source)
                t = _coconut_match_set_name_t  #130 (line in Coconut source)

                return TestCase(assert_(t))  #130 (line in Coconut source)



        if _coconut_match_check_2 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def test:', _coconut_match_args)  #122 (line in Coconut source)




def label(name: str, t: T.Any) -> Test:  #133 (line in Coconut source)
    """
    (~:) :: Testable t => String -> t -> Test
    """  #136 (line in Coconut source)
    return TestLabel(name, test(t))  #137 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #133 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _coconut_op_U40_U3d_U3f(expected: T.Any, actual: T.Any) -> Assertion:  #148 (line in Coconut source)
    """
    (@=?) :: (Eq a, Show a) => a -> a -> Assertion
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(assertEqual)("", expected, actual)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3d_U3f)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _coconut_op_U40_U3f_U3d(actual: T.Any, expected: T.Any) -> Assertion:  #155 (line in Coconut source)
    """
    (@?=) :: (Eq a, Show a) => a -> a -> Assertion
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(assertEqual)("", expected, actual)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3f_U3d)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _coconut_op_U40_U3f(cond: T.Any, msg: str) -> Assertion:  #162 (line in Coconut source)
    """
    (@?) :: AssertionPredicable t => t -> String -> Assertion
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of((bind))(assertionPredicate(cond), _coconut_partial(assertBool, msg))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U40_U3f)  #162 (line in Coconut source)


def _coconut_op_U7e_U3d_U3f(expected: T.Any, actual: T.Any) -> Test:  #169 (line in Coconut source)
    """
    (~=?) :: (Eq a, Show a) => a -> a -> Test
    """  #172 (line in Coconut source)
    return TestCase(assertEqual("", expected, actual))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3d_U3f)  #169 (line in Coconut source)


def _coconut_op_U7e_U3f_U3d(actual: T.Any, expected: T.Any) -> Test:  #176 (line in Coconut source)
    """
    (~?=) :: (Eq a, Show a) => a -> a -> Test
    """  #179 (line in Coconut source)
    return TestCase(assertEqual("", expected, actual))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3f_U3d)  #176 (line in Coconut source)


def _coconut_op_U7e_U3f(cond: T.Any, msg: str) -> Test:  #183 (line in Coconut source)
    """
    (~?) :: AssertionPredicable t => t -> String -> Test
    """  #186 (line in Coconut source)
    return TestCase((_coconut_op_U40_U3f)(cond, msg))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3f)  #183 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def testCaseCount(t: Test) -> int:  #190 (line in Coconut source)
        """
    testCaseCount :: Test -> Int
    """  #190 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #190 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(t: Test) -> None:  #190 (line in Coconut source)
        if _coconut.isinstance(t, TestCase) or _coconut.isinstance(t, TestList) or _coconut.isinstance(t, TestLabel):  #190 (line in Coconut source)
            pass  #190 (line in Coconut source)
        else:  #190 (line in Coconut source)
            _coconut.match_must_be_total(t)  #190 (line in Coconut source)

else:  #190 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'Test', "return": 'int'})  #193 (line in Coconut source)
    def testCaseCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)
        """
    testCaseCount :: Test -> Int
    """  #190 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #190 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #190 (line in Coconut source)
        while True:  #190 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #190 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #190 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
            if not _coconut_match_check_3:  #195 (line in Coconut source)
                if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #195 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, TestCase):  #195 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is TestCase and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, TestCase, 'TestCase', 1)  #195 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #195 (line in Coconut source)
                            if not _coconut_match_kwargs:  #195 (line in Coconut source)
                                _coconut_match_check_3 = True  #195 (line in Coconut source)
                if _coconut_match_check_3:  #195 (line in Coconut source)

                    return 1  #195 (line in Coconut source)

            if not _coconut_match_check_3:  #196 (line in Coconut source)
                if TYPE_CHECKING:  #196 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #196 (line in Coconut source)
                    _coconut_match_set_name_ts = _coconut_sentinel  #196 (line in Coconut source)
                    ts = _coconut_sentinel  #196 (line in Coconut source)
                if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #196 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, TestList):  #196 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is TestList and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, TestList, 'TestList', 1)  #196 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #196 (line in Coconut source)
                            _coconut_match_set_name_ts = _coconut_match_temp_13[0]  #196 (line in Coconut source)
                            if not _coconut_match_kwargs:  #196 (line in Coconut source)
                                _coconut_match_check_3 = True  #196 (line in Coconut source)
                if _coconut_match_check_3:  #196 (line in Coconut source)
                    ts = _coconut_match_set_name_ts  #196 (line in Coconut source)

                    return sum(map(testCaseCount, ts))  #196 (line in Coconut source)

            if not _coconut_match_check_3:  #197 (line in Coconut source)
                if TYPE_CHECKING:  #197 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #197 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #197 (line in Coconut source)
                    t = _coconut_sentinel  #197 (line in Coconut source)
                if _coconut_match_args_len == 1:  #197 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #197 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, TestLabel):  #197 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TestLabel and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, TestLabel, 'TestLabel', 2)  #197 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #197 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_15[1]  #197 (line in Coconut source)
                            if not _coconut_match_kwargs:  #197 (line in Coconut source)
                                _coconut_match_check_3 = True  #197 (line in Coconut source)
                if _coconut_match_check_3:  #197 (line in Coconut source)
                    t = _coconut_match_set_name_t  #197 (line in Coconut source)

                    try:  #197 (line in Coconut source)
                        _coconut_tre_check_0 = testCaseCount is _coconut_recursive_func_0  #197 (line in Coconut source)
                    except _coconut.NameError:  #197 (line in Coconut source)
                        _coconut_tre_check_0 = False  #197 (line in Coconut source)
                    if _coconut_tre_check_0:  #197 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(t)  #197 (line in Coconut source)
                        continue  #197 (line in Coconut source)
                    else:  #197 (line in Coconut source)
                        return _coconut_tail_call_of(testCaseCount)(t)  #197 (line in Coconut source)




            if _coconut_match_check_3 is False:  #190 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def testCaseCount:', _coconut_match_args)  #190 (line in Coconut source)
            return None  #190 (line in Coconut source)

    _coconut_recursive_func_0 = testCaseCount  #190 (line in Coconut source)



class _coconut_union_Node(_coconut.union_base):  #200 (line in Coconut source)
    """
    data Node = ListItem Int | Label String
    -- a step of the way to a test case
    """  #204 (line in Coconut source)
    __slots__ = ()  #200 (line in Coconut source)
    if TYPE_CHECKING:  #200 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ListItem], _coconut.typing.Type[Label]], ...]]'  #200 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #200 (line in Coconut source)
    else:  #200 (line in Coconut source)
        _coconut_union_variants = ('ListItem', 'Label')  #200 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Node'))(_coconut_union_Node)  #200 (line in Coconut source)
class ListItem(_coconut_union_Node, _coconut.typing.NamedTuple("ListItem", [("index", 'int')]), _coconut.union_variant):  #205 (line in Coconut source)
    __slots__ = ()  #205 (line in Coconut source)
    _coconut_is_data = True  #205 (line in Coconut source)
    __match_args__ = ('index',)  #205 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #205 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #205 (line in Coconut source)
    def __eq__(self, other):  #205 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #205 (line in Coconut source)
    def __hash__(self):  #205 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        index: int  #205 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #205 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #205 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #205 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #205 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #205 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #205 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #205 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #205 (line in Coconut source)
class Label(_coconut_union_Node, _coconut.typing.NamedTuple("Label", [("name", 'str')]), _coconut.union_variant):  #206 (line in Coconut source)
    __slots__ = ()  #206 (line in Coconut source)
    _coconut_is_data = True  #206 (line in Coconut source)
    __match_args__ = ('name',)  #206 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #206 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #206 (line in Coconut source)
    def __eq__(self, other):  #206 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #206 (line in Coconut source)
    def __hash__(self):  #206 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #206 (line in Coconut source)
    if not TYPE_CHECKING:  #206 (line in Coconut source)
        name: str  #206 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #206 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #206 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #206 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #206 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #206 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #206 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #206 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #206 (line in Coconut source)


# (the innermost step comes first)
if TYPE_CHECKING:  #200 (line in Coconut source)
    Node = ListItem | Label  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (ListItem, Label)  #200 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #200 (line in Coconut source)
    Node = _coconut_union_Node  #200 (line in Coconut source)

if TYPE_CHECKING:  #210 (line in Coconut source)
    Path: _coconut.typing.TypeAlias = 'T.Tuple[Node, ...]'  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.Tuple[Node, ...]', _coconut.globals())  #210 (line in Coconut source)



def testCasePaths(t: Test) -> T.List[Path]:  #213 (line in Coconut source)
    """
    testCasePaths :: Test -> [Path]
    """  #216 (line in Coconut source)
    return [path for path, _ in _cases((), t)]  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testCasePaths)  #213 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _cases(path: Path, t: Test) -> T.List[(_coconut.typing.Tuple[Path, Assertion])]:  #220 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #220 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(path: Path, t: Test) -> None:  #220 (line in Coconut source)
        if _coconut.isinstance(t, TestCase) or _coconut.isinstance(t, TestLabel) or _coconut.isinstance(t, TestList):  #220 (line in Coconut source)
            pass  #220 (line in Coconut source)
        else:  #220 (line in Coconut source)
            _coconut.match_must_be_total(t)  #220 (line in Coconut source)

else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('2 path, t', {"path": 'Path', "t": 'Test', "return": 'T.List[(_coconut.typing.Tuple[Path, Assertion])]'})  # (the test cases in a test, with their paths)  #221 (line in Coconut source)
    def _cases(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #220 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #220 (line in Coconut source)
        while True:  #220 (line in Coconut source)
            _coconut_match_check_4 = False  # type: _coconut.bool  #220 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #220 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
            if not _coconut_match_check_4:  #223 (line in Coconut source)
                if TYPE_CHECKING:  #223 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #223 (line in Coconut source)
                    _coconut_match_set_name_assertion = _coconut_sentinel  #223 (line in Coconut source)
                    path = _coconut_sentinel  #223 (line in Coconut source)
                    assertion = _coconut_sentinel  #223 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #223 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, TestCase):  #223 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is TestCase and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, TestCase, 'TestCase', 1)  #223 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #223 (line in Coconut source)
                            _coconut_match_set_name_assertion = _coconut_match_temp_17[0]  #223 (line in Coconut source)
                            if not _coconut_match_kwargs:  #223 (line in Coconut source)
                                _coconut_match_check_4 = True  #223 (line in Coconut source)
                if _coconut_match_check_4:  #223 (line in Coconut source)
                    path = _coconut_match_set_name_path  #223 (line in Coconut source)
                    assertion = _coconut_match_set_name_assertion  #223 (line in Coconut source)

                    return [(path, assertion),]  #223 (line in Coconut source)

            if not _coconut_match_check_4:  #224 (line in Coconut source)
                if TYPE_CHECKING:  #224 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #224 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #224 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #224 (line in Coconut source)
                    path = _coconut_sentinel  #224 (line in Coconut source)
                    name = _coconut_sentinel  #224 (line in Coconut source)
                    t = _coconut_sentinel  #224 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #224 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #224 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, TestLabel):  #224 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is TestLabel and _coconut.len(_coconut_match_temp_18) == 2 else _coconut_match_data_fields(_coconut_match_temp_18, TestLabel, 'TestLabel', 2)  #224 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #224 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_19[0]  #224 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_19[1]  #224 (line in Coconut source)
                            if not _coconut_match_kwargs:  #224 (line in Coconut source)
                                _coconut_match_check_4 = True  #224 (line in Coconut source)
                if _coconut_match_check_4:  #224 (line in Coconut source)
                    path = _coconut_match_set_name_path  #224 (line in Coconut source)
                    name = _coconut_match_set_name_name  #224 (line in Coconut source)
                    t = _coconut_match_set_name_t  #224 (line in Coconut source)

                    try:  #224 (line in Coconut source)
                        _coconut_tre_check_0 = _cases is _coconut_recursive_func_1  #224 (line in Coconut source)
                    except _coconut.NameError:  #224 (line in Coconut source)
                        _coconut_tre_check_0 = False  #224 (line in Coconut source)
                    if _coconut_tre_check_0:  #224 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1((Label(name), *path), t)  #224 (line in Coconut source)
                        continue  #224 (line in Coconut source)
                    else:  #224 (line in Coconut source)
                        return _coconut_tail_call_of(_cases)((Label(name), *path), t)  #224 (line in Coconut source)


            if not _coconut_match_check_4:  #225 (line in Coconut source)
                if TYPE_CHECKING:  #225 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_sentinel  #225 (line in Coconut source)
                    _coconut_match_set_name_ts = _coconut_sentinel  #225 (line in Coconut source)
                    path = _coconut_sentinel  #225 (line in Coconut source)
                    ts = _coconut_sentinel  #225 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #225 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #225 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #225 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, TestList):  #225 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is TestList and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, TestList, 'TestList', 1)  #225 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #225 (line in Coconut source)
                            _coconut_match_set_name_ts = _coconut_match_temp_21[0]  #225 (line in Coconut source)
                            if not _coconut_match_kwargs:  #225 (line in Coconut source)
                                _coconut_match_check_4 = True  #225 (line in Coconut source)
                if _coconut_match_check_4:  #225 (line in Coconut source)
                    path = _coconut_match_set_name_path  #225 (line in Coconut source)
                    ts = _coconut_match_set_name_ts  #225 (line in Coconut source)

                    return [found for i, t in enumerate(ts) for found in _cases((ListItem(i), *path), t)]  #225 (line in Coconut source)



            if _coconut_match_check_4 is False:  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _cases:', _coconut_match_args)  #220 (line in Coconut source)
            return None  #220 (line in Coconut source)

    _coconut_recursive_func_1 = _cases  #220 (line in Coconut source)



def showPath(path: Path) -> str:  #228 (line in Coconut source)
    """
    showPath :: Path -> String
    -- its steps, starting with the outermost, separated by colons
    """  #232 (line in Coconut source)
    return ":".join(map(_show_node, reversed(path)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPath)  #228 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    def _show_node(node: Node) -> str:  #236 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #236 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(node: Node) -> None:  #236 (line in Coconut source)
        if _coconut.isinstance(node, ListItem) or _coconut.isinstance(node, Label):  #236 (line in Coconut source)
            pass  #236 (line in Coconut source)
        else:  #236 (line in Coconut source)
            _coconut.match_must_be_total(node)  #236 (line in Coconut source)

else:  #236 (line in Coconut source)
    @_coconut_tco  #236 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'str'})  #237 (line in Coconut source)
    def _show_node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        if TYPE_CHECKING:  #236 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #236 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        if not _coconut_match_check_5:  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #238 (line in Coconut source)
                i = _coconut_sentinel  #238 (line in Coconut source)
            if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, ListItem):  #238 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ListItem and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, ListItem, 'ListItem', 1)  #238 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_23[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_5 = True  #238 (line in Coconut source)
            if _coconut_match_check_5:  #238 (line in Coconut source)
                i = _coconut_match_set_name_i  #238 (line in Coconut source)

                return str(i)  #238 (line in Coconut source)

        if not _coconut_match_check_5:  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #239 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #239 (line in Coconut source)
                name = _coconut_sentinel  #239 (line in Coconut source)
            if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Label):  #239 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Label and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Label, 'Label', 1)  #239 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_25[0]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_5 = True  #239 (line in Coconut source)
            if _coconut_match_check_5:  #239 (line in Coconut source)
                name = _coconut_match_set_name_name  #239 (line in Coconut source)

                if ":" in name or show(name) != '"{_coconut_format_0}"'.format(_coconut_format_0=(name)):  #239 (line in Coconut source)
                    return _coconut_tail_call_of(show)(name)  #239 (line in Coconut source)
                return name  #239 (line in Coconut source)


# Running tests:



        if _coconut_match_check_5 is False:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _show_node:', _coconut_match_args)  #236 (line in Coconut source)




class Counts(_coconut.typing.NamedTuple("Counts", [("cases", 'int'), ("tried", 'int'), ("errors", 'int'), ("failures", 'int')])):  #245 (line in Coconut source)
    """
    data Counts = Counts {cases, tried, errors, failures :: Int}
    """  #248 (line in Coconut source)


    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('cases', 'tried', 'errors', 'failures')  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        cases: int  #245 (line in Coconut source)
        tried: int  #245 (line in Coconut source)
        errors: int  #245 (line in Coconut source)
        failures: int  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cases, tried, errors, failures,) = _coconut.data_field_getters(4)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cases', 'tried', 'errors', 'failures'))  #245 (line in Coconut source)

class State(_coconut.typing.NamedTuple("State", [("path", 'Path'), ("counts", 'Counts')])):  #251 (line in Coconut source)
    """
    data State = State {path :: Path, counts :: Counts}
    """  #254 (line in Coconut source)


    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('path', 'counts')  #251 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        path: Path  #251 (line in Coconut source)
        counts: Counts  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path, counts,) = _coconut.data_field_getters(2)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path', 'counts'))  #251 (line in Coconut source)

def showCounts(done: Counts) -> str:  #257 (line in Coconut source)
    """
    showCounts :: Counts -> String
    """  #260 (line in Coconut source)
    return "Cases: {_coconut_format_0}  Tried: {_coconut_format_1}  Errors: {_coconut_format_2}  Failures: {_coconut_format_3}".format(_coconut_format_0=(done.cases), _coconut_format_1=(done.tried), _coconut_format_2=(done.errors), _coconut_format_3=(done.failures))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showCounts)  #257 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #264 (line in Coconut source)
    """
    data Result = Success | Failure (Maybe SrcLoc) String | Error (Maybe SrcLoc) String
    """  #267 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    if TYPE_CHECKING:  #264 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Success], _coconut.typing.Type[Failure], _coconut.typing.Type[Error]], ...]]'  #264 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #264 (line in Coconut source)
    else:  #264 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Failure', 'Error')  #264 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #264 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.collections.namedtuple("Success", ()), _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ()  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)

class Failure(_coconut_union_Result, _coconut.typing.NamedTuple("Failure", [("msg", 'str')]), _coconut.union_variant):  #269 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    _coconut_is_data = True  #269 (line in Coconut source)
    __match_args__ = ('msg',)  #269 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #269 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #269 (line in Coconut source)
    def __eq__(self, other):  #269 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #269 (line in Coconut source)
    def __hash__(self):  #269 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #269 (line in Coconut source)
    if not TYPE_CHECKING:  #269 (line in Coconut source)
        msg: str  #269 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #269 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #269 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #269 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #269 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #269 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #269 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #269 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #269 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #270 (line in Coconut source)
    __slots__ = ()  #270 (line in Coconut source)
    _coconut_is_data = True  #270 (line in Coconut source)
    __match_args__ = ('msg',)  #270 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #270 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #270 (line in Coconut source)
    def __eq__(self, other):  #270 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #270 (line in Coconut source)
    def __hash__(self):  #270 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #270 (line in Coconut source)
    if not TYPE_CHECKING:  #270 (line in Coconut source)
        msg: str  #270 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #270 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #270 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #270 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #270 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #270 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #270 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #270 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #270 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    Result = Success | Failure | Error  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, Failure, Error)  #264 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #264 (line in Coconut source)
    Result = _coconut_union_Result  #264 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def performTestCase(assertion: Assertion) -> IO[Result]:  #273 (line in Coconut source)
    """
    performTestCase :: Assertion -> IO Result
    -- (an asynchronous exception, such as KeyboardInterrupt, isn't caught)
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(assertion), (lambda result: _judged(result.x) if (isinstance)(result, Left) else IO(Success)))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performTestCase)  #273 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def _judged(exc: BaseException) -> IO[Result]:  #281 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_match_params('0 exc', {"exc": 'BaseException', "return": 'IO[Result]'})  #282 (line in Coconut source)
    def _judged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #281 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #281 (line in Coconut source)
        if not _coconut_match_check_6:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #283 (line in Coconut source)
                exc = _coconut_sentinel  #283 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #283 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_26, AssertionError):  #283 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_26  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_6 = True  #283 (line in Coconut source)
            if _coconut_match_check_6:  #283 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #283 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: Failure(str(exc)))  #283 (line in Coconut source)

        if not _coconut_match_check_6:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #284 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #284 (line in Coconut source)
                exc = _coconut_sentinel  #284 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #284 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, (SomeAsyncException, KeyboardInterrupt, SystemExit)):  #284 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_27  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_6 = True  #284 (line in Coconut source)
            if _coconut_match_check_6:  #284 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #284 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(exc)  #284 (line in Coconut source)

        if not _coconut_match_check_6:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #285 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #285 (line in Coconut source)
                exc = _coconut_sentinel  #285 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #285 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_28  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_6 = True  #285 (line in Coconut source)
            if _coconut_match_check_6:  #285 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #285 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: Error("{_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(type(exc).__name__), _coconut_format_1=(exc))))  #285 (line in Coconut source)



        if _coconut_match_check_6 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _judged:', _coconut_match_args)  #281 (line in Coconut source)




@_coconut_tco  #288 (line in Coconut source)
def performTest(reportStart: _coconut.typing.Callable[[State, T.Any], IO[T.Any]], reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]], reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]], init: T.Any, t: Test,) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #288 (line in Coconut source)
    """
    performTest :: ReportStart us -> ReportProblem us -> ReportProblem us -> us -> Test -> IO (Counts, us)
    -- runs every test case, threading a state through the reports
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(foldlM(_coconut_partial(_perform, reportStart, reportError, reportFailure), (Counts(testCaseCount(t), 0, 0, 0), init), _cases((), t)), _none)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performTest)  #288 (line in Coconut source)


def _perform(reportStart: _coconut.typing.Callable[[State, T.Any], IO[T.Any]], reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]], reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]], so_far: (_coconut.typing.Tuple[Counts, T.Any]), case_: (_coconut.typing.Tuple[Path, Assertion]),) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #306 (line in Coconut source)
    _coconut_where_done_0, _coconut_where_us_0 = so_far  #314 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_assertion_0 = case_  #315 (line in Coconut source)
    _coconut_where_tried_0 = _coconut_where_done_0._replace(tried=_coconut_where_done_0.tried + 1)  #316 (line in Coconut source)

    @_coconut_tco  #318 (line in Coconut source)
    def _coconut_where_report_0(_coconut_where_us2_0: T.Any, _coconut_where_result_0: Result) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #318 (line in Coconut source)
        return _coconut_tail_call_of(_reported)(_coconut_where_result_0, _coconut_where_tried_0, _coconut_where_path_0, _coconut_where_us2_0, reportError, reportFailure)  #319 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_report_0, None, {"T": lambda: T, "Result": lambda: Result, "IO": lambda: IO, "_coconut": lambda: _coconut, "Counts": lambda: Counts})  #318 (line in Coconut source)


    return (bind)(reportStart(State(_coconut_where_path_0, _coconut_where_done_0), _coconut_where_us_0), (lambda _coconut_where_us2_0: (bind)(performTestCase(_coconut_where_assertion_0), _coconut_partial(_coconut_where_report_0, _coconut_where_us2_0))))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_perform)  #306 (line in Coconut source)


if TYPE_CHECKING:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    def _reported(result: Result, tried: Counts, path: Path, us: T.Any, reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]], reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #322 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #322 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(result: Result, tried: Counts, path: Path, us: T.Any, reportError: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]], reportFailure: _coconut.typing.Callable[[str, State, T.Any], IO[T.Any]],) -> None:  #322 (line in Coconut source)
        if _coconut.isinstance(result, Success) or _coconut.isinstance(result, Error) or _coconut.isinstance(result, Failure):  #322 (line in Coconut source)
            pass  #322 (line in Coconut source)
        else:  #322 (line in Coconut source)
            _coconut.match_must_be_total(result)  #322 (line in Coconut source)

else:  #322 (line in Coconut source)
    @_coconut_tco  #322 (line in Coconut source)
    @_coconut_match_params('1 result, tried, path, us, reportError, reportFailure', {"result": 'Result', "tried": 'Counts', "path": 'Path', "us": 'T.Any', "reportError": '_coconut.typing.Callable[[str, State, T.Any], IO[T.Any]]', "reportFailure": '_coconut.typing.Callable[[str, State, T.Any], IO[T.Any]]', "return": 'IO[(_coconut.typing.Tuple[Counts, T.Any])]'})  #323 (line in Coconut source)
    def _reported(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #322 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

        if TYPE_CHECKING:  #322 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #322 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
        if not _coconut_match_check_7:  #331 (line in Coconut source)
            if TYPE_CHECKING:  #331 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_sentinel  #331 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_sentinel  #331 (line in Coconut source)
                tried = _coconut_sentinel  #331 (line in Coconut source)
                us = _coconut_sentinel  #331 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("tried" not in _coconut_match_kwargs) and ("us" not in _coconut_match_kwargs):  #331 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #331 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_match_args[1]  #331 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[3]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Success):  #331 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Success and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, Success, 'Success', 0)  #331 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_7 = True  #331 (line in Coconut source)
            if _coconut_match_check_7:  #331 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #331 (line in Coconut source)
                us = _coconut_match_set_name_us  #331 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: (tried, us))  #331 (line in Coconut source)

        if not _coconut_match_check_7:  #332 (line in Coconut source)
            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #332 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #332 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_sentinel  #332 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #332 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_sentinel  #332 (line in Coconut source)
                _coconut_match_set_name_reportError = _coconut_sentinel  #332 (line in Coconut source)
                msg = _coconut_sentinel  #332 (line in Coconut source)
                tried = _coconut_sentinel  #332 (line in Coconut source)
                path = _coconut_sentinel  #332 (line in Coconut source)
                us = _coconut_sentinel  #332 (line in Coconut source)
                reportError = _coconut_sentinel  #332 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("tried" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs) and ("us" not in _coconut_match_kwargs) and ("reportError" not in _coconut_match_kwargs):  #332 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #332 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_match_args[1]  #332 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[2]  #332 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[3]  #332 (line in Coconut source)
                _coconut_match_set_name_reportError = _coconut_match_args[4]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Error):  #332 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Error and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Error, 'Error', 1)  #332 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_32[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_7 = True  #332 (line in Coconut source)
            if _coconut_match_check_7:  #332 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #332 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #332 (line in Coconut source)
                path = _coconut_match_set_name_path  #332 (line in Coconut source)
                us = _coconut_match_set_name_us  #332 (line in Coconut source)
                reportError = _coconut_match_set_name_reportError  #332 (line in Coconut source)

                _coconut_where_new_0 = tried._replace(errors=tried.errors + 1)  #333 (line in Coconut source)
                return (bind)(reportError(msg, State(path, _coconut_where_new_0), us), (lambda x: IO(lambda: (_coconut_where_new_0, x))))  #332 (line in Coconut source)


        if not _coconut_match_check_7:  #334 (line in Coconut source)
            if TYPE_CHECKING:  #334 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #334 (line in Coconut source)
                _coconut_match_set_name_msg = _coconut_sentinel  #334 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_sentinel  #334 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #334 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_sentinel  #334 (line in Coconut source)
                _coconut_match_set_name_reportFailure = _coconut_sentinel  #334 (line in Coconut source)
                msg = _coconut_sentinel  #334 (line in Coconut source)
                tried = _coconut_sentinel  #334 (line in Coconut source)
                path = _coconut_sentinel  #334 (line in Coconut source)
                us = _coconut_sentinel  #334 (line in Coconut source)
                reportFailure = _coconut_sentinel  #334 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("tried" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs) and ("us" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("reportFailure" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #334 (line in Coconut source)
                _coconut_match_set_name_tried = _coconut_match_args[1]  #334 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[2]  #334 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_args[3]  #334 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("reportFailure")  #334 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Failure):  #334 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Failure and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, Failure, 'Failure', 1)  #334 (line in Coconut source)
                    _coconut_match_set_name_reportFailure = _coconut_match_temp_34  #334 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #334 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_35[0]  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_7 = True  #334 (line in Coconut source)
            if _coconut_match_check_7:  #334 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #334 (line in Coconut source)
                tried = _coconut_match_set_name_tried  #334 (line in Coconut source)
                path = _coconut_match_set_name_path  #334 (line in Coconut source)
                us = _coconut_match_set_name_us  #334 (line in Coconut source)
                reportFailure = _coconut_match_set_name_reportFailure  #334 (line in Coconut source)

                _coconut_where_new_1 = tried._replace(failures=tried.failures + 1)  #335 (line in Coconut source)


                return (bind)(reportFailure(msg, State(path, _coconut_where_new_1), us), (lambda x: IO(lambda: (_coconut_where_new_1, x))))  #334 (line in Coconut source)


        if _coconut_match_check_7 is False:  #322 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reported:', _coconut_match_args)  #322 (line in Coconut source)




class PutText(_coconut.typing.NamedTuple("PutText", [("put", '_coconut.typing.Callable[[str, bool, T.Any], IO[T.Any]]'), ("init", 'T.Any')])):  #338 (line in Coconut source)
    """
    data PutText st = PutText (String -> Bool -> st -> IO st) st
    -- what to do with each line of a report, given whether it's a lasting one
    --  (rather than progress), and a state
    """  #343 (line in Coconut source)


    __slots__ = ()  #338 (line in Coconut source)
    _coconut_is_data = True  #338 (line in Coconut source)
    __match_args__ = ('put', 'init')  #338 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #338 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #338 (line in Coconut source)
    def __eq__(self, other):  #338 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #338 (line in Coconut source)
    def __hash__(self):  #338 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #338 (line in Coconut source)
    if not TYPE_CHECKING:  #338 (line in Coconut source)
        put: _coconut.typing.Callable[[str, bool, T.Any], IO[T.Any]]  #338 (line in Coconut source)
        init: T.Any  #338 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #338 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #338 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #338 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #338 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #338 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (put, init,) = _coconut.data_field_getters(2)  #338 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #338 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('put', 'init'))  #338 (line in Coconut source)

def putTextToHandle(handle: T.Any, progress: bool) -> PutText:  #346 (line in Coconut source)
    """
    putTextToHandle :: Handle -> Bool -> PutText Int
    -- writes to handle, with the progress, on one line, only if progress
    """  #350 (line in Coconut source)
    return PutText(_coconut_partial(_put_line, handle, progress), 0)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putTextToHandle)  #346 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _put_line(handle: T.Any, progress: bool, line: str, lasting: bool, width: int) -> IO[int]:  #354 (line in Coconut source)
# (width is that of the progress that's on the line now)
    return _coconut_tail_call_of(IO)(lambda: ((handle.write("\r" + line.ljust(width) + "\n" if width else line + "\n"), 0)[1] if lasting else (handle.write("\r" + line.ljust(width)), handle.flush(), len(line))[2] if progress else width))  #356 (line in Coconut source)


#: putTextToShowS :: PutText ShowS
#: -- gathers the lasting lines
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_line)  #354 (line in Coconut source)


putTextToShowS: PutText = PutText(lambda line, lasting, func: IO(lambda: (lambda s: func(line + "\n" + s)) if lasting else func), ident)  #365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #365 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def runTestText(out: PutText, t: Test) -> IO[(_coconut.typing.Tuple[Counts, T.Any])]:  #370 (line in Coconut source)
    """
    runTestText :: PutText st -> Test -> IO (Counts, st)
    """  #373 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #374 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
        _coconut_match_check_8 = False  #374 (line in Coconut source)
        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_sentinel  #374 (line in Coconut source)
            _coconut_match_set_name_us = _coconut_sentinel  #374 (line in Coconut source)
            done = _coconut_sentinel  #374 (line in Coconut source)
            us = _coconut_sentinel  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        if _coconut_match_args_len == 1:  #374 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_args[0]  #374 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2):  #374 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_36[0]  #374 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_match_temp_36[1]  #374 (line in Coconut source)
                if not _coconut_match_kwargs:  #374 (line in Coconut source)
                    _coconut_match_check_8 = True  #374 (line in Coconut source)
        if _coconut_match_check_8:  #374 (line in Coconut source)
            done = _coconut_match_set_name_done  #374 (line in Coconut source)
            us = _coconut_match_set_name_us  #374 (line in Coconut source)
        if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #374 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \') `bind` (def ((done, us)) => out.put(showCounts(done), True, us) `bind` (us2 => IO(() => (done, us2))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #374 (line in Coconut source)
        if _coconut_match_check_8 is False:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError(') `bind` (def ((done, us)) => out.put(showCounts(done), True, us) `bind` (us2 => IO(() => (done, us2))))', _coconut_match_args)  #374 (line in Coconut source)
        return _coconut_tail_call_of((bind))(out.put(showCounts(done), True, us), (lambda us2: IO(lambda: (done, us2))))  #374 (line in Coconut source)

    return _coconut_tail_call_of((bind))(performTest(lambda state, us: out.put(showCounts(state.counts), False, us), _coconut_partial(_report_problem, out, "Error:", "Error in:   "), _coconut_partial(_report_problem, out, "Failure:", "Failure in: "), out.init, t), (_coconut_lambda_0))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestText)  #370 (line in Coconut source)


@_coconut_tco  #383 (line in Coconut source)
def _report_problem(out: PutText, bare: str, titled: str, msg: str, state: State, us: T.Any) -> IO[T.Any]:  #383 (line in Coconut source)
    return _coconut_tail_call_of(out.put)("### {_coconut_format_0}\n{_coconut_format_1}".format(_coconut_format_0=(titled + showPath(state.path) if state.path else bare), _coconut_format_1=(msg)), True, us)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_report_problem)  #383 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def runTestTT(t: Test) -> IO[Counts]:  #387 (line in Coconut source)
    """
    runTestTT :: Test -> IO Counts
    -- runs t, reporting on stderr
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(IO(lambda: putTextToHandle(_sys.stderr, _sys.stderr.isatty())), (lambda out: runTestText(out, t))), (lambda result: IO(lambda: result[0])))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestTT)  #387 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def runTestTTAndExit(t: Test) -> IO[T.Any]:  #397 (line in Coconut source)
    """
    runTestTTAndExit :: Test -> IO ()
    -- runTestTT, and then exits, successfully if every test passed
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runTestTT(t), (lambda done: exitSuccess if done.errors + done.failures == 0 else exitFailure))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestTTAndExit)  #397 (line in Coconut source)


__all__ = ["Test", "label", "HUnitFailure", "assertFailure", "assertBool", "assertString", "assertEqual", "assertionPredicate", "assert_", "test", "testCaseCount", "Node", "testCasePaths", "showPath", "Counts", "State", "showCounts", "Result", "performTestCase", "performTest", "PutText", "putTextToHandle", "putTextToShowS", "runTestText", "runTestTT", "runTestTTAndExit", "_coconut_op_U40_U3d_U3f", "_coconut_op_U40_U3f_U3d", "_coconut_op_U40_U3f", "_coconut_op_U7e_U3d_U3f", "_coconut_op_U7e_U3f_U3d", "_coconut_op_U7e_U3f"]  #405 (line in Coconut source)
