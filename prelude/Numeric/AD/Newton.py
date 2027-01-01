#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87837e22

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Numeric/AD/Newton.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.AD.Newton (the ad package): solving equations and finding the minimum of a
function with its derivatives. Each function gives better and better answers, for as
long as they change:

    list(findZero(x => x ** 2 - 4, 1.0))[-1] == 2.0

    # the lowest point of a function of two variables:
    rosenbrock = (def ([x, y]) => (1 - x) ** 2 + 100 * (y - x ** 2) ** 2)
    conjugateGradientDescent(rosenbrock, [0.0, 0.0])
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import liftA2  #15 (line in Coconut source)
from prelude.base.foldable import toList  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #16 (line in Coconut source)
from prelude.base.num import isNaN  #17 (line in Coconut source)
from prelude.base.num import log  #17 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import _filled  #18 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diff  #18 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diff_  #18 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import grad  #18 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import grad_  #18 (line in Coconut source)


# One variable:


def _until_same(xs: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #24 (line in Coconut source)
    """xs, until one is the same as the one before it, or isn't a number."""  #25 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(x != y and y == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #28 (line in Coconut source)
    else:  #26 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #26 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)
            if TYPE_CHECKING:  #26 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #26 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #26 (line in Coconut source)
                x = _coconut.unmatched  #28 (line in Coconut source)
                y = _coconut.unmatched  #28 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #28 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #26 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_0[1]  #26 (line in Coconut source)
            if _coconut_match_kwargs:  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)
            x = _coconut_match_set_name_x  #26 (line in Coconut source)
            y = _coconut_match_set_name_y  #26 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #26 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #26 (line in Coconut source)
            return x != y and y == y  #28 (line in Coconut source)

    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (_coconut_iter_getitem(xs, _coconut.slice(None, 1))),  #26 (line in Coconut source)
        lambda _coconut_lambda_0=_coconut_lambda_0: ((map)(_coconut.operator.itemgetter((1)),  #29 (line in Coconut source)
        (takewhile)((((lambda _coconut_lambda_arg_0: ([(x != y and y == y) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #28 (line in Coconut source)
        zip(xs, _coconut_iter_getitem(xs, _coconut.slice(1, None)))))))))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_until_same)  #24 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def findZero(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #33 (line in Coconut source)
    """
    findZero :: (Fractional a, Eq a) => (forall s. AD s (Forward a) -> AD s (Forward a)) -> a -> [a]
    -- where func is 0, by Newton's method, starting at x
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(_until_same)(findZeroNoEq(func, x))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findZero)  #33 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def findZeroNoEq(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #41 (line in Coconut source)
    """
    findZeroNoEq :: Fractional a => (forall s. AD s (Forward a) -> AD s (Forward a)) -> a -> [a]
    -- findZero, which doesn't stop when the answer does
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(iterate)(_coconut_partial(_newton, func), x)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findZeroNoEq)  #41 (line in Coconut source)


def _newton(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #49 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_dy_0 = diff_(func, x)  #51 (line in Coconut source)


    return (x if _coconut_where_y_0 == 0 else x - _coconut_where_y_0 / _coconut_where_dy_0)  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_newton)  #49 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def inverse(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any, y: T.Any) -> _coconut.typing.Iterable[T.Any]:  #54 (line in Coconut source)
    """
    inverse :: (Fractional a, Eq a) => (forall s. AD s (Forward a) -> AD s (Forward a)) -> a -> a -> [a]
    -- where func is y, starting at x
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(findZero)((lambda z: func(z) - y), x)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverse)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def inverseNoEq(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any, y: T.Any) -> _coconut.typing.Iterable[T.Any]:  #62 (line in Coconut source)
    """
    inverseNoEq :: Fractional a => (forall s. AD s (Forward a) -> AD s (Forward a)) -> a -> a -> [a]
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(findZeroNoEq)((lambda z: func(z) - y), x)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseNoEq)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def fixedPoint(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #69 (line in Coconut source)
    """
    fixedPoint :: (Fractional a, Eq a) => (forall s. AD s (Forward a) -> AD s (Forward a)) -> a -> [a]
    -- where func gives what it's given, starting at x: fixedPoint(cos, 1.0)
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(findZero)((lambda z: func(z) - z), x)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixedPoint)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def fixedPointNoEq(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #77 (line in Coconut source)
    """
    fixedPointNoEq :: Fractional a => (forall s. AD s (Forward a) -> AD s (Forward a)) -> a -> [a]
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(findZeroNoEq)((lambda z: func(z) - z), x)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixedPointNoEq)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def extremum(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #84 (line in Coconut source)
    """
    extremum :: (Fractional a, Eq a) => (forall s. AD s (On (Forward (Forward a))) -> AD s (On (Forward (Forward a)))) -> a -> [a]
    -- where func's derivative is 0, starting at x
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(findZero)(_coconut_partial(diff, func), x)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extremum)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def extremumNoEq(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #92 (line in Coconut source)
    """
    extremumNoEq :: Fractional a => (forall s. AD s (On (Forward (Forward a))) -> AD s (On (Forward (Forward a)))) -> a -> [a]
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(findZeroNoEq)(_coconut_partial(diff, func), x)  #96 (line in Coconut source)


# Several variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extremumNoEq)  #92 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _zipped(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #102 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(xs, list(map(func, toList(xs), toList(ys))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zipped)  #102 (line in Coconut source)


class _Descent(_coconut.NamedTuple("_Descent", [("xs", '_coconut.typing.Any'), ("y", '_coconut.typing.Any'), ("slope", '_coconut.typing.Any'), ("rate", 'float'), ("steps", 'int')])):  #106 (line in Coconut source)
    """Where a descent is, what the function and its gradient are there, and how far it's going."""  #107 (line in Coconut source)


    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('xs', 'y', 'slope', 'rate', 'steps')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        xs: _coconut.typing.Any  #106 (line in Coconut source)
        y: _coconut.typing.Any  #106 (line in Coconut source)
        slope: _coconut.typing.Any  #106 (line in Coconut source)
        rate: float  #106 (line in Coconut source)
        steps: int  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xs, y, slope, rate, steps,) = _coconut.data_field_getters(5)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xs', 'y', 'slope', 'rate', 'steps'))  #106 (line in Coconut source)

if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _downhill(func: _coconut.typing.Callable[[T.Any], T.Any], at: _Descent) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Descent])]:  #110 (line in Coconut source)
        """The next step of a descent, if there's any further to go."""  #110 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #110 (line in Coconut source)
            if _coconut.isinstance(at, _Descent):  #110 (line in Coconut source)
                pass  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(at)  #110 (line in Coconut source)
        if _coconut.isinstance(at, _Descent):  #115 (line in Coconut source)
            _coconut_case_slope_0 = at.slope  #116 (line in Coconut source)
            _coconut_case_rate_0 = at.rate  #116 (line in Coconut source)
            if _coconut_case_rate_0 == 0 or all((dx == 0 for dx in toList(_coconut_case_slope_0))):  #116 (line in Coconut source)
                return None  #113 (line in Coconut source)
        if _coconut.isinstance(at, _Descent):  #118 (line in Coconut source)
            _coconut_case_slope_1 = _coconut_sentinel  #118 (line in Coconut source)
            xs = at.xs  #118 (line in Coconut source)
            y = at.y  #118 (line in Coconut source)
            _coconut_case_rate_1 = at.rate  #118 (line in Coconut source)
            steps = at.steps  #118 (line in Coconut source)
            _coconut_case_at_0 = at  #118 (line in Coconut source)
            lower = _zipped((lambda x, dx: x - _coconut_case_rate_1 * dx), xs, _coconut_case_slope_1)  #119 (line in Coconut source)
            lower_y, lower_slope = grad_(func, lower)  #120 (line in Coconut source)
            if not lower_y <= y:  # the step was too far  #121 (line in Coconut source)
                return _downhill(func, _coconut_case_at_0._replace(rate=_coconut_case_rate_1 / 2, steps=0))  #122 (line in Coconut source)
            faster = steps == 10  #123 (line in Coconut source)
            return (  #124 (line in Coconut source)
                lower,  #125 (line in Coconut source)
                _Descent(  #126 (line in Coconut source)
                    lower,  #127 (line in Coconut source)
                    lower_y,  #128 (line in Coconut source)
                    lower_slope,  #129 (line in Coconut source)
                    _coconut_case_rate_1 * 2 if faster else _coconut_case_rate_1,  #130 (line in Coconut source)
                    0 if faster else steps + 1))  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('0 func, at', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "at": '_Descent', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Descent])]'})  #110 (line in Coconut source)
    def _downhill(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """The next step of a descent, if there's any further to go."""  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 2:  #113 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Descent):  #113 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Descent and _coconut.len(_coconut_match_temp_1) == 5 else _coconut_match_data_fields(_coconut_match_temp_1, _Descent, '_Descent', 5)  #113 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_slope = _coconut_match_temp_2[2]  #113 (line in Coconut source)
                        _coconut_match_set_name_rate = _coconut_match_temp_2[3]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                slope = _coconut_match_set_name_slope  #113 (line in Coconut source)
                rate = _coconut_match_set_name_rate  #113 (line in Coconut source)
                if rate == 0 or all((dx == 0 for dx in toList(slope))):  #116 (line in Coconut source)

                    return None  #113 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_0 = False  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("at" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #118 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("at")  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Descent):  #118 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_3  #118 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_4  #118 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Descent and _coconut.len(_coconut_match_temp_4) == 5 else _coconut_match_data_fields(_coconut_match_temp_4, _Descent, '_Descent', 5)  #118 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #118 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_5[0]  #118 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_5[1]  #118 (line in Coconut source)
                        _coconut_match_set_name_slope = _coconut_match_temp_5[2]  #118 (line in Coconut source)
                        _coconut_match_set_name_rate = _coconut_match_temp_5[3]  #118 (line in Coconut source)
                        _coconut_match_set_name_steps = _coconut_match_temp_5[4]  #118 (line in Coconut source)
                        if not _coconut_match_kwargs:  #118 (line in Coconut source)
                            _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                func = _coconut_match_set_name_func  #118 (line in Coconut source)
                at = _coconut_match_set_name_at  #118 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #118 (line in Coconut source)
                y = _coconut_match_set_name_y  #118 (line in Coconut source)
                slope = _coconut_match_set_name_slope  #118 (line in Coconut source)
                rate = _coconut_match_set_name_rate  #118 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #118 (line in Coconut source)

                lower = _zipped((lambda x, dx: x - rate * dx), xs, slope)  #119 (line in Coconut source)
                lower_y, lower_slope = grad_(func, lower)  #120 (line in Coconut source)
                if not lower_y <= y:  # the step was too far  #121 (line in Coconut source)
                    return _coconut_tail_call_of(_downhill)(func, at._replace(rate=rate / 2, steps=0))  #122 (line in Coconut source)
                faster = steps == 10  #123 (line in Coconut source)
                return (lower,  #125 (line in Coconut source)
                    _Descent(  #126 (line in Coconut source)
                        lower,  #127 (line in Coconut source)
                        lower_y,  #128 (line in Coconut source)
                        lower_slope,  #129 (line in Coconut source)
                        rate * 2 if faster else rate,  #130 (line in Coconut source)
                        0 if faster else steps + 1))  #131 (line in Coconut source)



        if _coconut_match_check_0 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _downhill', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




@_coconut_tco  #136 (line in Coconut source)
def gradientDescent(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #136 (line in Coconut source)
    """
    gradientDescent :: (Traversable f, Fractional a, Ord a) => (forall s. Reifies s Tape => f (Reverse s a) -> Reverse s a) -> f a -> [f a]
    -- steps downhill from xs, whose length depends on how the last ones went
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_coconut_partial(_downhill, func), _Descent(xs, *grad_(func, xs), 0.1, 0))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradientDescent)  #136 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def gradientAscent(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #144 (line in Coconut source)
    """
    gradientAscent :: (Traversable f, Fractional a, Ord a) => (forall s. Reifies s Tape => f (Reverse s a) -> Reverse s a) -> f a -> [f a]
    -- steps uphill
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(gradientDescent)((lambda ys: -func(ys)), xs)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradientAscent)  #144 (line in Coconut source)


def stochasticGradientDescent(  #152 (line in Coconut source)
    error: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #153 (line in Coconut source)
    examples: _coconut.typing.Iterable[T.Any],  #154 (line in Coconut source)
    xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #155 (line in Coconut source)
    """
    stochasticGradientDescent :: (Traversable f, Fractional a, Ord a) => (forall s. Reifies s Tape => e -> f (Reverse s a) -> Reverse s a) -> [e] -> f a -> [f a]
    -- steps downhill for the error on one example at a time, going around them
    --  forever: error(example, xs) is how wrong xs is about it
    """  #161 (line in Coconut source)
    return _coconut_iter_getitem(scan(  #162 (line in Coconut source)
        lambda ys, example: _zipped(  #163 (line in Coconut source)
            (lambda y, dy: y - 0.001 * dy), ys, grad(_coconut_partial(error, example), ys)),  #164 (line in Coconut source)
        cycle(examples),  #166 (line in Coconut source)
        xs), _coconut.slice(1, None))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stochasticGradientDescent)  #152 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def conjugateGradientDescent(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #171 (line in Coconut source)
    """
    conjugateGradientDescent :: (Traversable f, Ord a, Fractional a) => (forall s. Chosen s => f (Or s (On (Forward (Forward a))) (Kahn a)) -> Or s (On (Forward (Forward a))) (Kahn a)) -> f a -> [f a]
    -- goes down to the lowest point in one direction at a time, where each
    --  direction doesn't undo what the ones before it did
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(conjugateGradientAscent)((lambda ys: -func(ys)), xs)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjugateGradientDescent)  #171 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def conjugateGradientAscent(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #180 (line in Coconut source)
    """
    conjugateGradientAscent :: (Traversable f, Ord a, Fractional a) => (forall s. Chosen s => f (Or s (On (Forward (Forward a))) (Kahn a)) -> Or s (On (Forward (Forward a))) (Kahn a)) -> f a -> [f a]
    """  #183 (line in Coconut source)
    _coconut_where_slope_0 = grad(func, xs)  #185 (line in Coconut source)


    return _coconut_tail_call_of(unfold)(_coconut_partial(_conjugate_step, func), (xs, _coconut_where_slope_0, _coconut_where_slope_0))  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(conjugateGradientAscent)  #180 (line in Coconut source)


def _conjugate_step(  #188 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #189 (line in Coconut source)
    state: (_coconut.typing.Tuple[T.Any, T.Any, T.Any])) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, (_coconut.typing.Tuple[T.Any, T.Any, T.Any])])]:  #190 (line in Coconut source)
    xs, slope, direction = state  #192 (line in Coconut source)
    if any((isNaN(x) for x in toList(xs))):  #193 (line in Coconut source)
        return None  #194 (line in Coconut source)
    size = _dot(slope, slope)  #195 (line in Coconut source)
    if size == 0:  #196 (line in Coconut source)
        return (xs, (_filled(xs, [float("nan") for _ in toList(xs)]), slope, direction))  #197 (line in Coconut source)
    along = lambda a: func(_zipped((lambda x, d: x + a * d), xs, direction))  #198 (line in Coconut source)
    distance = list(_coconut_iter_getitem(extremum(along, 0.0), _coconut.slice(None, 20)))[-1]  #199 (line in Coconut source)
    new = _zipped((lambda x, d: x + distance * d), xs, direction)  #200 (line in Coconut source)
    new_slope = grad(func, new)  #201 (line in Coconut source)
    turn = _dot(new_slope, new_slope) / size  #202 (line in Coconut source)
    return (  #203 (line in Coconut source)
        xs, (new, new_slope, _zipped((lambda r, d: r + turn * d), new_slope, direction)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conjugate_step)  #188 (line in Coconut source)


def _dot(xs: T.Any, ys: T.Any) -> T.Any:  #208 (line in Coconut source)
    return sum(map((_coconut.operator.mul), toList(xs), toList(ys)))  #208 (line in Coconut source)


# With constraints:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dot)  #208 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    CC = _coconut.TypeAliasType("CC", '_coconut.typing.Callable[[T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #214 (line in Coconut source)
else:  #214 (line in Coconut source)
    CC = _coconut_type_alias('CC', '_coconut.typing.Callable[[T.Any], T.Any]', _coconut.globals())  #214 (line in Coconut source)



@_coconut_tco  #217 (line in Coconut source)
def eval(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #217 (line in Coconut source)
    """
    eval :: (Traversable f, Fractional a, Ord a) => (forall s. Reifies s Tape => f (Reverse s a) -> Reverse s a) -> f a -> a
    -- func(xs)
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(func)(xs)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #217 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def constrainedDescent(  #225 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #226 (line in Coconut source)
    constraints: T.List[CC],  #227 (line in Coconut source)
    xs: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]:  #228 (line in Coconut source)
    """
    constrainedDescent :: (Traversable f, RealFloat a, Floating a, Ord a) => (forall s. Reifies s Tape => f (Reverse s a) -> Reverse s a) -> [CC f a] -> f a -> [(a, f a)]
    -- steps downhill (as pairs of what func is, and where) among the places
    --  where each of the constraints is less than 0, for a convex func and
    --  constraints. There aren't any if it can't find such a place.
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(_descend_within)(func, constraints, xs)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrainedDescent)  #225 (line in Coconut source)


if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def _descend_within(func: _coconut.typing.Callable[[T.Any], T.Any], constraints: T.List[CC], xs: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]:  #239 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((constraints,)))  #241 (line in Coconut source)
        if _coconut.isinstance(constraints, _coconut.abc.Sequence) and _coconut.len(constraints) == 0:  #241 (line in Coconut source)
            return map((lambda ys: (func(ys), ys)), gradientDescent(func, xs))  #241 (line in Coconut source)
        # first look for a place that's allowed, by making how far the worst constraint is from it a variable
        worst = 1 + max((constraint(xs) for constraint in constraints))  #244 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                constraint = _coconut.typing.cast(_coconut.typing.Any, None)  #245 (line in Coconut source)
            else:  #245 (line in Coconut source)
                try: constraint = _coconut_lambda_locals_0['constraint'] if 'constraint' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #245 (line in Coconut source)
                except _coconut.NameError: pass  #245 (line in Coconut source)
            if not TYPE_CHECKING:  #245 (line in Coconut source)
                def _coconut_match_default_0():  #245 (line in Coconut source)
                    return constraint  #245 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0, constraint=...')  #245 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
                if TYPE_CHECKING:  #245 (line in Coconut source)
                    _coconut_match_set_name_slack = _coconut.unmatched  #245 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut.unmatched  #245 (line in Coconut source)
                    _coconut_match_set_name_constraint = _coconut.unmatched  #245 (line in Coconut source)
                    slack = _coconut.unmatched  #246 (line in Coconut source)
                    ys = _coconut.unmatched  #246 (line in Coconut source)
                    constraint = _coconut.unmatched  #246 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "constraint" in _coconut_match_kwargs))):  #245 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((slack, ys), constraint=constraint)', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #245 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("constraint") if "constraint" in _coconut_match_kwargs else _coconut_sentinel  #245 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #245 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((slack, ys), constraint=constraint)', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)
                _coconut_match_set_name_slack = _coconut_match_temp_6[0]  #245 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_6[1]  #245 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_sentinel:  #245 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_default_0()  #245 (line in Coconut source)
                _coconut_match_set_name_constraint = _coconut_match_temp_7  #245 (line in Coconut source)
                if _coconut_match_kwargs:  #245 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((slack, ys), constraint=constraint)', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)
                slack = _coconut_match_set_name_slack  #245 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #245 (line in Coconut source)
                constraint = _coconut_match_set_name_constraint  #245 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #245 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((slack, ys), constraint=constraint)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)
                return constraint(ys) - slack  #246 (line in Coconut source)

            return _coconut_lambda_1  #245 (line in Coconut source)
        relaxed: T.List[CC] = [  #245 (line in Coconut source)
            (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: constraint, ))))  #246 (line in Coconut source)
            for constraint in constraints]  #247 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(slack <= 0) for [slack, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #250 (line in Coconut source)
        else:  #249 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #249 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
                if TYPE_CHECKING:  #249 (line in Coconut source)
                    _coconut_match_set_name_slack = _coconut.unmatched  #249 (line in Coconut source)
                    slack = _coconut.unmatched  #250 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #249 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((slack, _))', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #249 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #249 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((slack, _))', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
                _coconut_match_set_name_slack = _coconut_match_temp_8[0]  #249 (line in Coconut source)
                if _coconut_match_kwargs:  #249 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((slack, _))', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
                slack = _coconut_match_set_name_slack  #249 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #249 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((slack, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #249 (line in Coconut source)
                return slack <= 0  #250 (line in Coconut source)

        allowed = (filter)(  #249 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(slack <= 0) for [slack, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #250 (line in Coconut source)
            _barriers(_coconut.operator.itemgetter((0)), relaxed, _Slack(worst, xs)))  #249 (line in Coconut source)
        start = next(iter(allowed), None)  #252 (line in Coconut source)
        return () if start is None else _barriers(func, constraints, start[1].rest)  #253 (line in Coconut source)


else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('0 func, constraints, xs', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "constraints": 'T.List[CC]', "xs": 'T.Any', "return": '_coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]'})  #239 (line in Coconut source)
    def _descend_within(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #239 (line in Coconut source)
        if not _coconut_match_check_1:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #241 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #241 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 0):  #241 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_10  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_1 = True  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)
                func = _coconut_match_set_name_func  #241 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #241 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #241 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, [], xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #241 (line in Coconut source)

                return map((lambda ys: (func(ys), ys)), gradientDescent(func, xs))  #241 (line in Coconut source)

        if not _coconut_match_check_1:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("constraints" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #242 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("constraints")  #242 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #242 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #242 (line in Coconut source)
                _coconut_match_set_name_constraints = _coconut_match_temp_12  #242 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_13  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_1 = True  #242 (line in Coconut source)
            if _coconut_match_check_1:  #242 (line in Coconut source)
                func = _coconut_match_set_name_func  #242 (line in Coconut source)
                constraints = _coconut_match_set_name_constraints  #242 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #242 (line in Coconut source)

                worst = 1 + max((constraint(xs) for constraint in constraints))  #244 (line in Coconut source)
                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #245 (line in Coconut source)
                    if TYPE_CHECKING:  #245 (line in Coconut source)
                        constraint = _coconut.typing.cast(_coconut.typing.Any, None)  #245 (line in Coconut source)
                    else:  #245 (line in Coconut source)
                        try: constraint = _coconut_lambda_locals_0['constraint'] if 'constraint' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #245 (line in Coconut source)
                        except _coconut.NameError: pass  #245 (line in Coconut source)
                    if not TYPE_CHECKING:  #245 (line in Coconut source)
                        def _coconut_match_default_0():  #245 (line in Coconut source)
                            return constraint  #245 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0, constraint=...')  #245 (line in Coconut source)
                    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
                        if TYPE_CHECKING:  #245 (line in Coconut source)
                            _coconut_match_set_name_slack = _coconut.unmatched  #245 (line in Coconut source)
                            _coconut_match_set_name_ys = _coconut.unmatched  #245 (line in Coconut source)
                            _coconut_match_set_name_constraint = _coconut.unmatched  #245 (line in Coconut source)
                            slack = _coconut.unmatched  #246 (line in Coconut source)
                            ys = _coconut.unmatched  #246 (line in Coconut source)
                            constraint = _coconut.unmatched  #246 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
                        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "constraint" in _coconut_match_kwargs))):  #245 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((slack, ys), constraint=constraint)', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #245 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("constraint") if "constraint" in _coconut_match_kwargs else _coconut_sentinel  #245 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #245 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((slack, ys), constraint=constraint)', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)
                        _coconut_match_set_name_slack = _coconut_match_temp_6[0]  #245 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_6[1]  #245 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_sentinel:  #245 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_default_0()  #245 (line in Coconut source)
                        _coconut_match_set_name_constraint = _coconut_match_temp_7  #245 (line in Coconut source)
                        if _coconut_match_kwargs:  #245 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((slack, ys), constraint=constraint)', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)
                        slack = _coconut_match_set_name_slack  #245 (line in Coconut source)
                        ys = _coconut_match_set_name_ys  #245 (line in Coconut source)
                        constraint = _coconut_match_set_name_constraint  #245 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #245 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((slack, ys), constraint=constraint)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)
                        return constraint(ys) - slack  #246 (line in Coconut source)

                    return _coconut_lambda_1  #245 (line in Coconut source)
                relaxed: T.List[CC] = [  #245 (line in Coconut source)
                    (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: constraint, ))))  #246 (line in Coconut source)
                    for constraint in constraints]  #247 (line in Coconut source)
                if TYPE_CHECKING:  #249 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(slack <= 0) for [slack, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #250 (line in Coconut source)
                else:  #249 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #249 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
                        if TYPE_CHECKING:  #249 (line in Coconut source)
                            _coconut_match_set_name_slack = _coconut.unmatched  #249 (line in Coconut source)
                            slack = _coconut.unmatched  #250 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #249 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((slack, _))', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #249 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #249 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((slack, _))', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
                        _coconut_match_set_name_slack = _coconut_match_temp_8[0]  #249 (line in Coconut source)
                        if _coconut_match_kwargs:  #249 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((slack, _))', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)
                        slack = _coconut_match_set_name_slack  #249 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #249 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((slack, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #249 (line in Coconut source)
                        return slack <= 0  #250 (line in Coconut source)

                allowed = (filter)(  #249 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0: ([(slack <= 0) for [slack, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #250 (line in Coconut source)
                    _barriers(_coconut.operator.itemgetter((0)), relaxed, _Slack(worst, xs)))  #249 (line in Coconut source)
                start = next(iter(allowed), None)  #252 (line in Coconut source)
                if start is None:  #253 (line in Coconut source)
                    return ()  #253 (line in Coconut source)
                return _coconut_tail_call_of(_barriers)(func, constraints, start[1].rest)  #253 (line in Coconut source)



        if _coconut_match_check_1 is False:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _descend_within', _coconut_match_args, _coconut_match_kwargs)  #239 (line in Coconut source)




class _Slack(_coconut.collections.namedtuple("_Slack", ('slack', 'rest'))):  #256 (line in Coconut source)
    """Variables, and one more that says how much the constraints on them can be broken."""  #257 (line in Coconut source)

    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('slack', 'rest')  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (slack, rest,) = _coconut.data_field_getters(2)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)

    def __fmap__(self, func: T.Any) -> _Slack:  #259 (line in Coconut source)
        return _Slack(  #259 (line in Coconut source)
            func(self.slack), fmap(func, self.rest))  #260 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Iterable[T.Any]:  #263 (line in Coconut source)
        return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (self.slack,), lambda: toList(self.rest))))  #263 (line in Coconut source)


    @_coconut_tco  #265 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #265 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(_Slack, func(self.slack), traverse(func, self.rest))  #266 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('slack', 'rest'))  #266 (line in Coconut source)

def _barriers(  #269 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #270 (line in Coconut source)
    constraints: T.List[CC],  #271 (line in Coconut source)
    xs: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]:  #272 (line in Coconut source)
    """
    Descends with a wall at the edge of each constraint, and then again from
    there with a steeper wall, and so on: what's found gets closer to the edge.
    """  #277 (line in Coconut source)

    def walled(steepness: float) -> _coconut.typing.Callable[[T.Any], T.Any]:  #279 (line in Coconut source)
        return lambda ys: reduce(  #280 (line in Coconut source)
            (_coconut.operator.add),  #281 (line in Coconut source)
            [_wall(steepness, constraint(ys)) for constraint in constraints],  #282 (line in Coconut source)
            func(ys))  #283 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(walled, None, lambda: {"float": lambda: float, "_coconut": lambda: _coconut, "T": lambda: T})  #279 (line in Coconut source)


    def stage(at: (_coconut.typing.Tuple[T.List[T.Any], T.Any]), steepness: float) -> (_coconut.typing.Tuple[T.List[T.Any], T.Any]):  #286 (line in Coconut source)
        _coconut_where_steps_0 = list(_coconut_iter_getitem(gradientDescent(walled(steepness), at[1]), _coconut.slice(None, 20)))  #288 (line in Coconut source)

        return (_coconut_where_steps_0, _coconut_where_steps_0[-1] if _coconut_where_steps_0 else at[1])  #287 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(stage, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "float": lambda: float})  #286 (line in Coconut source)


    stages = scan(stage, [2.0**n for n in range(1, 65)], ([xs,], xs))  #290 (line in Coconut source)
    return (  #291 (line in Coconut source)
        (map)(lambda ys: (func(ys), ys),  #295 (line in Coconut source)
        (flatten)(  #294 (line in Coconut source)
        (map)(_coconut.operator.itemgetter((0)), stages))))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_barriers)  #269 (line in Coconut source)


if TYPE_CHECKING:  #299 (line in Coconut source)
    def _wall(steepness: float, x: T.Any) -> T.Any:  #299 (line in Coconut source)
        """How much is added for a constraint, which is more the closer to 0 it is."""  #299 (line in Coconut source)

        _coconut_case_x_0 = x  #302 (line in Coconut source)
        if _coconut_case_x_0 >= 0 or isNaN(_coconut_case_x_0):  #302 (line in Coconut source)
            return float("inf")  #302 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #303 (line in Coconut source)
        return -1 / steepness * log(-_coconut_case_x_1)  #303 (line in Coconut source)


else:  #299 (line in Coconut source)
    @_coconut_match_params('0 steepness, x', {"steepness": 'float', "x": 'T.Any', "return": 'T.Any'})  #299 (line in Coconut source)
    def _wall(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)
        """How much is added for a constraint, which is more the closer to 0 it is."""  #299 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #299 (line in Coconut source)
        if not _coconut_match_check_2:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #302 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_2 = True  #302 (line in Coconut source)
            if _coconut_match_check_2:  #302 (line in Coconut source)
                x = _coconut_match_set_name_x  #302 (line in Coconut source)
                if x >= 0 or isNaN(x):  #302 (line in Coconut source)

                    return float("inf")  #302 (line in Coconut source)
                else:  #302 (line in Coconut source)
                    _coconut_match_check_2 = False  #302 (line in Coconut source)

        if not _coconut_match_check_2:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("steepness" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("steepness")  #303 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #303 (line in Coconut source)
                _coconut_match_set_name_steepness = _coconut_match_temp_15  #303 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_2 = True  #303 (line in Coconut source)
            if _coconut_match_check_2:  #303 (line in Coconut source)
                steepness = _coconut_match_set_name_steepness  #303 (line in Coconut source)
                x = _coconut_match_set_name_x  #303 (line in Coconut source)

                return -1 / steepness * log(-x)  #303 (line in Coconut source)



        if _coconut_match_check_2 is False:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _wall', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)




__all__ = [  #306 (line in Coconut source)
    "findZero",  #307 (line in Coconut source)
    "findZeroNoEq",  #308 (line in Coconut source)
    "inverse",  #309 (line in Coconut source)
    "inverseNoEq",  #310 (line in Coconut source)
    "fixedPoint",  #311 (line in Coconut source)
    "fixedPointNoEq",  #312 (line in Coconut source)
    "extremum",  #313 (line in Coconut source)
    "extremumNoEq",  #314 (line in Coconut source)
    "gradientDescent",  #315 (line in Coconut source)
    "gradientAscent",  #316 (line in Coconut source)
    "stochasticGradientDescent",  #317 (line in Coconut source)
    "conjugateGradientDescent",  #318 (line in Coconut source)
    "conjugateGradientAscent",  #319 (line in Coconut source)
    "eval",  #320 (line in Coconut source)
    "constrainedDescent",  #321 (line in Coconut source)
    "CC"]  #322 (line in Coconut source)
