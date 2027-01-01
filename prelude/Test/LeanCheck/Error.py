#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6cde10f7

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Test/LeanCheck/Error.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.LeanCheck.Error: properties that might raise errors, which count as
False here: holds, fails, exists, counterExample, and so on are as
Test.LeanCheck's, but don't raise them. (check never does.)

An expression is worked out before it's an argument, so functions of one that
might raise an error take a function without parameters:

    errorToNothing(() => xs[0])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tests  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)

@_coconut_tco  #22 (line in Coconut source)
def errorToLeft(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> Either[str, _coconut_typevar_A_0]:  #18 (line in Coconut source)
    """
    errorToLeft :: a -> Either String a
    -- an expression's value, or the first line of its error
    """  #22 (line in Coconut source)
    _coconut_where_got_0 = safe_call(thunk)  #28 (line in Coconut source)


    if _coconut_where_got_0.error is not None:  #25 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_first_line(_coconut_where_got_0.error))  #24 (line in Coconut source)
    return _coconut_tail_call_of(Right)(T.cast(_coconut_typevar_A_0, _coconut_where_got_0.result))  #26 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorToLeft)  #18 (line in Coconut source)


def _first_line(err: BaseException) -> str:  #31 (line in Coconut source)
    return str(err).split("\n")[0]  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_line)  #31 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #34 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def errorToNothing(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_1]) -> Maybe[_coconut_typevar_A_1]:  #34 (line in Coconut source)
    """
    errorToNothing :: a -> Maybe a
    """  #37 (line in Coconut source)
    _coconut_where_got_1 = safe_call(thunk)  #39 (line in Coconut source)


    #: anyErrorToLeft :: a -> Either String a
    if _coconut_where_got_1.error is not None:  #38 (line in Coconut source)
        return nothing  #38 (line in Coconut source)
    return _coconut_tail_call_of(Just)(T.cast(_coconut_typevar_A_1, _coconut_where_got_1.result))  #38 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorToNothing)  #34 (line in Coconut source)


anyErrorToLeft = errorToLeft  #43 (line in Coconut source)
#: anyErrorToNothing :: a -> Maybe a
anyErrorToNothing = errorToNothing  #45 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #48 (line in Coconut source)

def fromError(default: _coconut_typevar_A_2, thunk: _coconut.typing.Callable[[], _coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #48 (line in Coconut source)
    """
    fromError :: a -> a -> a
    -- an expression's value, or the default if it raises an error
    """  #52 (line in Coconut source)
    _coconut_where_got_2 = safe_call(thunk)  #54 (line in Coconut source)


    return (default if _coconut_where_got_2.error is not None else T.cast(_coconut_typevar_A_2, _coconut_where_got_2.result))  #53 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromError)  #48 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def errorToFalse(thunk: _coconut.typing.Callable[[], bool]) -> bool:  #57 (line in Coconut source)
    """
    errorToFalse :: Bool -> Bool
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(fromError)(False, thunk)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorToFalse)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def errorToTrue(thunk: _coconut.typing.Callable[[], bool]) -> bool:  #64 (line in Coconut source)
    """
    errorToTrue :: Bool -> Bool
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(fromError)(True, thunk)  #68 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorToTrue)  #64 (line in Coconut source)


def _coconut_op_U3f_U3d_U3d_U3f(f: _coconut.typing.Callable[[], T.Any], g: _coconut.typing.Callable[[], T.Any]) -> bool:  #75 (line in Coconut source)
    """
    (?==?) :: Eq a => a -> a -> Bool
    -- whether two expressions are equal, or both errors
    """  #79 (line in Coconut source)
    return errorToNothing(f) == errorToNothing(g)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3f_U3d_U3d_U3f)  #75 (line in Coconut source)


def _coconut_op_U21_U3d_U3d_U21(f: _coconut.typing.Callable[[], T.Any], g: _coconut.typing.Callable[[], T.Any]) -> bool:  #83 (line in Coconut source)
    """
    (!==!) :: Eq a => a -> a -> Bool
    -- whether two expressions are equal, or errors with the same message
    """  #87 (line in Coconut source)
    return errorToLeft(f) == errorToLeft(g)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3d_U3d_U21)  #83 (line in Coconut source)


def results(prop: T.Any) -> T.Iterator[(_coconut.typing.Tuple[T.List[str], bool])]:  #91 (line in Coconut source)
    """
    results :: Testable a => a -> [([String],Bool)]
    """  #94 (line in Coconut source)
    return ((args, errorToFalse(run)) for args, run in tests(prop))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(results)  #91 (line in Coconut source)


def holds(n: int, prop: T.Any) -> bool:  #98 (line in Coconut source)
    """
    holds :: Testable a => Int -> a -> Bool
    """  #101 (line in Coconut source)
    return all((ok for _, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n))))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds)  #98 (line in Coconut source)


def fails(n: int, prop: T.Any) -> bool:  #105 (line in Coconut source)
    """
    fails :: Testable a => Int -> a -> Bool
    """  #108 (line in Coconut source)
    return not holds(n, prop)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fails)  #105 (line in Coconut source)


def exists(n: int, prop: T.Any) -> bool:  #112 (line in Coconut source)
    """
    exists :: Testable a => Int -> a -> Bool
    """  #115 (line in Coconut source)
    return any((ok for _, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n))))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #112 (line in Coconut source)


def counterExamples(n: int, prop: T.Any) -> T.List[T.List[str]]:  #119 (line in Coconut source)
    """
    counterExamples :: Testable a => Int -> a -> [[String]]
    """  #122 (line in Coconut source)
    return [args for args, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n)) if not ok]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterExamples)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def counterExample(n: int, prop: T.Any) -> Maybe[T.List[str]]:  #126 (line in Coconut source)
    """
    counterExample :: Testable a => Int -> a -> Maybe [String]
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_first)((args for args, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n)) if not ok))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(counterExample)  #126 (line in Coconut source)


def witnesses(n: int, prop: T.Any) -> T.List[T.List[str]]:  #133 (line in Coconut source)
    """
    witnesses :: Testable a => Int -> a -> [[String]]
    """  #136 (line in Coconut source)
    return [args for args, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n)) if ok]  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(witnesses)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def witness(n: int, prop: T.Any) -> Maybe[T.List[str]]:  #140 (line in Coconut source)
    """
    witness :: Testable a => Int -> a -> Maybe [String]
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(_first)((args for args, ok in _coconut_iter_getitem(results(prop), _coconut.slice(None, n)) if ok))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(witness)  #140 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #147 (line in Coconut source)

def _first(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> Maybe[_coconut_typevar_A_3]:  #147 (line in Coconut source)
    return next(map(Just, xs), nothing)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #147 (line in Coconut source)


__all__ = [  #150 (line in Coconut source)
    "anyErrorToLeft",  #151 (line in Coconut source)
    "anyErrorToNothing",  #152 (line in Coconut source)
    "counterExample",  #153 (line in Coconut source)
    "counterExamples",  #154 (line in Coconut source)
    "errorToFalse",  #155 (line in Coconut source)
    "errorToLeft",  #156 (line in Coconut source)
    "errorToNothing",  #157 (line in Coconut source)
    "errorToTrue",  #158 (line in Coconut source)
    "exists",  #159 (line in Coconut source)
    "fails",  #160 (line in Coconut source)
    "fromError",  #161 (line in Coconut source)
    "holds",  #162 (line in Coconut source)
    "results",  #163 (line in Coconut source)
    "witness",  #164 (line in Coconut source)
    "witnesses", "_coconut_op_U3f_U3d_U3d_U3f", "_coconut_op_U21_U3d_U3d_U21"]  #165 (line in Coconut source)
