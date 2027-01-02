#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3726711d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Numeric/Interval/NonEmpty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Interval.NonEmpty: intervals that always have a number in them.

It has what's in Numeric.Interval, except for empty: through puts its
numbers in order, intersection returns a Maybe, division by exactly 0 raises
DivideByZero, and functions that aren't defined for any number in an
interval give the closest number that they can.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

import prelude.Numeric.Interval.Internal as _Internal  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.show import showParen  #14 (line in Coconut source)
from prelude.base.show import showsPrec  #14 (line in Coconut source)
from prelude.base.show import showString  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Numeric.Interval.Internal")  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Numeric.Interval.Internal import *  # NOQA (re-exported)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Numeric.Interval.Internal import Enclosure  #17 (line in Coconut source)
from prelude.Numeric.Interval.Internal import inf  #17 (line in Coconut source)
from prelude.Numeric.Interval.Internal import inf_  #17 (line in Coconut source)
from prelude.Numeric.Interval.Internal import midpoint  #17 (line in Coconut source)
from prelude.Numeric.Interval.Internal import sup  #17 (line in Coconut source)
from prelude.Numeric.Interval.Internal import _coconut_op_U2f_U3d_U21  #17 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ('low', 'high')  #31 (line in Coconut source)
        def __new__(cls, low: '_coconut_typevar_A_0', high: '_coconut_typevar_A_0'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def low(self) -> '_coconut_typevar_A_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def high(self) -> '_coconut_typevar_A_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Interval(_coconut.NamedTuple("Interval", [("low", '_coconut_typevar_A_0'), ("high", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
@deriving(Ord)  #30 (line in Coconut source)
class Interval(_coconut_data_fields_Interval[_coconut_typevar_A_0], Enclosure, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data Interval a = I a a
    -- the numbers between two others, which are also in it. <> is hull
    """  #35 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('low', 'high')  #31 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        low: _coconut_typevar_A_0  #31 (line in Coconut source)
        high: _coconut_typevar_A_0  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #31 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #31 (line in Coconut source)
        __iter_getitem__ = None  #31 (line in Coconut source)

    def _ends(self) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #37 (line in Coconut source)
        return (self.low, self.high)  #37 (line in Coconut source)

    @_coconut_tco  #38 (line in Coconut source)
    def _between(self, low: T.Any, high: T.Any) -> Interval[T.Any]:  #38 (line in Coconut source)
        return _coconut_tail_call_of((through))(low, high)  #38 (line in Coconut source)

    @_coconut_tco  #39 (line in Coconut source)
    def _nearest(self, x: T.Any) -> Interval[T.Any]:  #39 (line in Coconut source)
        return _coconut_tail_call_of(singleton)(x)  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __mappend__(  #41 (line in Coconut source)
        self, other: Interval[_coconut_typevar_B_0]) -> Interval[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(_Internal.hull)(  #41 (line in Coconut source)
            self, other)  #42 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #45 (line in Coconut source)
            d > 3, _coconut_base_compose(showsPrec(3, self.high), (showString(" ... "), 0, False), (showsPrec(3, self.low), 0, False)))  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #45 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def through(x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> Interval[_coconut_typevar_A_1]:  #50 (line in Coconut source)
    """
    (...) :: Ord a => a -> a -> Interval a
    """  #53 (line in Coconut source)
    if T.cast(T.Any, x) <= y:  #54 (line in Coconut source)
        return _coconut_tail_call_of(Interval)(x, y)  #54 (line in Coconut source)
    return _coconut_tail_call_of(Interval)(y, x)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #50 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #57 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def interval(low: _coconut_typevar_A_2, high: _coconut_typevar_A_2) -> Maybe[Interval[_coconut_typevar_A_2]]:  #57 (line in Coconut source)
    """
    interval :: Ord a => a -> a -> Maybe (Interval a)
    """  #60 (line in Coconut source)
    if T.cast(T.Any, low) <= high:  #61 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Interval(low, high))  #61 (line in Coconut source)
    return nothing  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interval)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def plusMinus(x: T.Any, y: T.Any) -> Interval[T.Any]:  #64 (line in Coconut source)
    """
    (+/-) :: (Num a, Ord a) => a -> a -> Interval a
    -- the numbers at most y away from x
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((through))((x - y), (x + y))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plusMinus)  #64 (line in Coconut source)


_coconut_op_U2b_U2f_U2d = plusMinus  #72 (line in Coconut source)

# whole :: Fractional a => Interval a
whole: Interval[float] = Interval(-inf_, inf_)  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def singleton(x: _coconut_typevar_A_3) -> Interval[_coconut_typevar_A_3]:  #78 (line in Coconut source)
    """
    singleton :: a -> Interval a
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(Interval)(x, x)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def symmetric(x: T.Any) -> Interval[T.Any]:  #85 (line in Coconut source)
    """
    symmetric :: (Num a, Ord a) => a -> Interval a
    -- from -x to x, or from x to -x
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((through))(-x, x)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetric)  #85 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def intersection(x: Interval[_coconut_typevar_A_4], y: Interval[_coconut_typevar_A_4]) -> Maybe[Interval[_coconut_typevar_A_4]]:  #93 (line in Coconut source)
    """
    intersection :: Ord a => Interval a -> Interval a -> Maybe (Interval a)
    """  #96 (line in Coconut source)
    if (_coconut_op_U2f_U3d_U21)(x, y):  #97 (line in Coconut source)
        return nothing  #97 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Interval(max(inf(x), inf(y)), min(sup(x), sup(y))))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #93 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def clamp(x: Interval[_coconut_typevar_A_5], n: _coconut_typevar_A_5) -> _coconut_typevar_A_5:  #102 (line in Coconut source)
    """
    clamp :: Ord a => Interval a -> a -> a
    -- the number in an interval that's nearest to n
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(max)(inf(x), min(sup(x), n))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clamp)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def deflate(n: T.Any, x: Interval[T.Any]) -> Interval[T.Any]:  #110 (line in Coconut source)
    """
    deflate :: (Fractional a, Ord a) => a -> Interval a -> Interval a
    -- with n taken away at both ends, or only the midpoint if that's more than there is
    """  #114 (line in Coconut source)
    if inf(x) + n <= sup(x) - n:  #117 (line in Coconut source)
        return _coconut_tail_call_of(Interval)(inf(x) + n, sup(x) - n)  #116 (line in Coconut source)
    return _coconut_tail_call_of(singleton)(midpoint(x))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deflate)  #110 (line in Coconut source)


__all__ = [  #122 (line in Coconut source)
    *(name for name in _Internal.__all__ if name != "null"), "_coconut_op_U2b_U2f_U2d",  #123 (line in Coconut source)
    "Interval",  #125 (line in Coconut source)
    "through",  #126 (line in Coconut source)
    "interval",  #127 (line in Coconut source)
    "plusMinus",  #128 (line in Coconut source)
    "whole",  #129 (line in Coconut source)
    "singleton",  #130 (line in Coconut source)
    "symmetric",  #131 (line in Coconut source)
    "intersection",  #132 (line in Coconut source)
    "clamp",  #133 (line in Coconut source)
    "deflate"]  #134 (line in Coconut source)
