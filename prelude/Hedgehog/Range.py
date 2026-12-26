#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2f4aa7b5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Hedgehog/Range.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hedgehog.Range: how big generated numbers and collections get.

A Range has an origin, which values shrink towards, and bounds that depend on
the size, which goes from 0 to 99 as a property's tests go on:

    from prelude.Hedgehog import Gen, Range

    Gen.list(Range.linear(0, 100), Gen.int(Range.constant(-5, 5)))

This module is the Range that Hedgehog exports, so the type is Range.Range.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
import math as _math  #15 (line in Coconut source)

from prelude.base.enum import maxBound  #17 (line in Coconut source)
from prelude.base.enum import minBound  #17 (line in Coconut source)
from prelude.base.num import quot  #18 (line in Coconut source)
from prelude.base.num import signum  #18 (line in Coconut source)

if TYPE_CHECKING:  #20 (line in Coconut source)
    Size = _coconut.TypeAliasType("Size", 'int')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    Size = _coconut_type_alias('Size', 'int', _coconut.globals())  #20 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_fields_Range(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Callable[[Size], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('origin', 'boundsAt')  #23 (line in Coconut source)
        def __new__(cls, origin: '_coconut_typevar_A_0', boundsAt: '_coconut.typing.Callable[[Size], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def origin(self) -> '_coconut_typevar_A_0':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def boundsAt(self) -> '_coconut.typing.Callable[[Size], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_Range(_coconut.NamedTuple("Range", [("origin", '_coconut_typevar_A_0'), ("boundsAt", '_coconut.typing.Callable[[Size], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class Range(_coconut_data_fields_Range[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    """
    data Range a = Range a (Size -> (a, a))
    """  #26 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('origin', 'boundsAt')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        origin: _coconut_typevar_A_0  #23 (line in Coconut source)
        boundsAt: _coconut.typing.Callable[[Size], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (origin, boundsAt,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Range[_coconut_typevar_B_0]:  #28 (line in Coconut source)
        return Range(  #29 (line in Coconut source)
            func(self.origin),  #30 (line in Coconut source)
            lambda size: (func(self.boundsAt(size)[0]), func(self.boundsAt(size)[1])))  #31 (line in Coconut source)


    def __repr__(self) -> str:  #34 (line in Coconut source)
        return f"<Range {self.origin!r} {self.boundsAt(99)!r}>"  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('origin', 'boundsAt'))  #34 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #37 (line in Coconut source)

def origin(r: Range[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #37 (line in Coconut source)
    """
    origin :: Range a -> a
    """  #40 (line in Coconut source)
    return r.origin  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(origin)  #37 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def bounds(size: Size, r: Range[_coconut_typevar_A_2]) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_A_2]):  #44 (line in Coconut source)
    """
    bounds :: Size -> Range a -> (a, a)
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(r.boundsAt)(size)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounds)  #44 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #51 (line in Coconut source)

def lowerBound(size: Size, r: Range[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #51 (line in Coconut source)
    """
    lowerBound :: Ord a => Size -> Range a -> a
    """  #54 (line in Coconut source)
    return min(*T.cast(T.Any, r.boundsAt(size)))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerBound)  #51 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #58 (line in Coconut source)

def upperBound(size: Size, r: Range[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #58 (line in Coconut source)
    """
    upperBound :: Ord a => Size -> Range a -> a
    """  #61 (line in Coconut source)
    return max(*T.cast(T.Any, r.boundsAt(size)))  #62 (line in Coconut source)


# Ranges that don't depend on the size:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upperBound)  #58 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def singleton(x: _coconut_typevar_A_5) -> Range[_coconut_typevar_A_5]:  #68 (line in Coconut source)
    """
    singleton :: a -> Range a
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(constant)(x, x)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #68 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def constant(x: _coconut_typevar_A_6, y: _coconut_typevar_A_6) -> Range[_coconut_typevar_A_6]:  #75 (line in Coconut source)
    """
    constant :: a -> a -> Range a
    -- from x to y, shrinking towards x
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(constantFrom)(x, x, y)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #75 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #83 (line in Coconut source)

def constantFrom(z: _coconut_typevar_A_7, x: _coconut_typevar_A_7, y: _coconut_typevar_A_7) -> Range[_coconut_typevar_A_7]:  #83 (line in Coconut source)
    """
    constantFrom :: a -> a -> a -> Range a
    -- from x to y, shrinking towards z
    """  #87 (line in Coconut source)
    return Range(z, const((x, y)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constantFrom)  #83 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", bound='int', infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def constantBounded(tp: type[_coconut_typevar_A_8]) -> Range[_coconut_typevar_A_8]:  #91 (line in Coconut source)
    """
    constantBounded :: (Bounded a, Num a) => Range a
    -- all of the type tp, e.g. constantBounded(Int8)
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(constantFrom)(tp(0), minBound(tp), maxBound(tp))  #96 (line in Coconut source)


# Ranges that grow with the size:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constantBounded)  #91 (line in Coconut source)


def _scaled(  #102 (line in Coconut source)
    scale: _coconut.typing.Callable[[Size, T.Any, T.Any], T.Any],  #103 (line in Coconut source)
    z: T.Any,  #104 (line in Coconut source)
    x: T.Any,  #105 (line in Coconut source)
    y: T.Any  #106 (line in Coconut source)
    ) -> Range[T.Any]:  #107 (line in Coconut source)
    return Range(z, lambda size: (clamp(x, y, scale(size, z, x)), clamp(x, y, scale(size, z, y))))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scaled)  #102 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def linear(x: int, y: int) -> Range[int]:  #111 (line in Coconut source)
    """
    linear :: Integral a => a -> a -> Range a
    -- from x to y, where the bound at y grows with the size
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(linearFrom)(x, x, y)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linear)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def linearFrom(z: int, x: int, y: int) -> Range[int]:  #119 (line in Coconut source)
    """
    linearFrom :: Integral a => a -> a -> a -> Range a
    -- from x to y, where both bounds start at z:
    --  bounds(50, linearFrom(0, -10, 20)) == (-5, 10)
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_scaled)(scaleLinear, z, x, y)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearFrom)  #119 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def linearFrac(x: float, y: float) -> Range[float]:  #128 (line in Coconut source)
    """
    linearFrac :: (Fractional a, Ord a) => a -> a -> Range a
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(linearFracFrom)(x, x, y)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearFrac)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def linearFracFrom(z: float, x: float, y: float) -> Range[float]:  #135 (line in Coconut source)
    """
    linearFracFrom :: (Fractional a, Ord a) => a -> a -> a -> Range a
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_scaled)(scaleLinearFrac, z, x, y)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearFracFrom)  #135 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", bound='int', infer_variance=True)  #142 (line in Coconut source)

def linearBounded(tp: type[_coconut_typevar_A_9]) -> Range[_coconut_typevar_A_9]:  #142 (line in Coconut source)
    """
    linearBounded :: (Bounded a, Integral a) => Range a
    -- e.g. linearBounded(Word8)
    """  #146 (line in Coconut source)
    return T.cast(T.Any, linearFrom(tp(0), minBound(tp), maxBound(tp)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearBounded)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def exponential(x: int, y: int) -> Range[int]:  #150 (line in Coconut source)
    """
    exponential :: Integral a => a -> a -> Range a
    -- linear, with a bound that grows exponentially
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(exponentialFrom)(x, x, y)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponential)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def exponentialFrom(z: int, x: int, y: int) -> Range[int]:  #158 (line in Coconut source)
    """
    exponentialFrom :: Integral a => a -> a -> a -> Range a
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_scaled)(scaleExponential, z, x, y)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialFrom)  #158 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", bound='int', infer_variance=True)  #165 (line in Coconut source)

def exponentialBounded(tp: type[_coconut_typevar_A_10]) -> Range[_coconut_typevar_A_10]:  #165 (line in Coconut source)
    """
    exponentialBounded :: (Bounded a, Integral a) => Range a
    """  #168 (line in Coconut source)
    return T.cast(T.Any, exponentialFrom(tp(0), minBound(tp), maxBound(tp)))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialBounded)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def exponentialFloat(x: float, y: float) -> Range[float]:  #172 (line in Coconut source)
    """
    exponentialFloat :: (Floating a, Ord a) => a -> a -> Range a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(exponentialFloatFrom)(x, x, y)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialFloat)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def exponentialFloatFrom(z: float, x: float, y: float) -> Range[float]:  #179 (line in Coconut source)
    """
    exponentialFloatFrom :: (Floating a, Ord a) => a -> a -> a -> Range a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_scaled)(scaleExponentialFloat, z, x, y)  #183 (line in Coconut source)


# How they grow:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialFloatFrom)  #179 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def clamp(x: T.Any, y: T.Any, n: T.Any) -> T.Any:  #189 (line in Coconut source)
    """
    clamp :: Ord a => a -> a -> a -> a
    -- n, or whichever of x and y (in either order) it's past
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(type(x))(max(min(x, y), min(max(x, y), n)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clamp)  #189 (line in Coconut source)


def scaleLinear(size: Size, z: int, n: int) -> int:  #197 (line in Coconut source)
    """
    scaleLinear :: Integral a => Size -> a -> a -> a
    """  #200 (line in Coconut source)
    _coconut_where_d_0 = int(n) - int(z)  #202 (line in Coconut source)


    return int(z) + quot((_coconut_where_d_0 + signum(_coconut_where_d_0)) * clamp(0, 99, size), 100)  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleLinear)  #197 (line in Coconut source)


def scaleLinearFrac(size: Size, z: T.Any, n: T.Any) -> T.Any:  #205 (line in Coconut source)
    """
    scaleLinearFrac :: Fractional a => Size -> a -> a -> a
    """  #208 (line in Coconut source)
    return z + (n - z) * (type(n)(clamp(0, 99, size)) / 99)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleLinearFrac)  #205 (line in Coconut source)


def scaleExponential(size: Size, z: int, n: int) -> int:  #212 (line in Coconut source)
    """
    scaleExponential :: Integral a => Size -> a -> a -> a
    """  #215 (line in Coconut source)
    if clamp(0, 99, size) == 99:  #216 (line in Coconut source)
        # (exactly, though a float might not hold it)
        return n  #218 (line in Coconut source)
    return round(scaleExponentialFloat(size, int(z), int(n)))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleExponential)  #212 (line in Coconut source)


def scaleExponentialFloat(size: Size, z: float, n: float) -> float:  #222 (line in Coconut source)
    """
    scaleExponentialFloat :: Floating a => Size -> a -> a -> a
    """  #225 (line in Coconut source)
    return z + _math.copysign((abs(n - z) + 1)**(clamp(0, 99, size) / 99) - 1, n - z)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleExponentialFloat)  #222 (line in Coconut source)


__all__ = [  #229 (line in Coconut source)
    "Size",  #230 (line in Coconut source)
    "Range",  #231 (line in Coconut source)
    "origin",  #232 (line in Coconut source)
    "bounds",  #233 (line in Coconut source)
    "lowerBound",  #234 (line in Coconut source)
    "upperBound",  #235 (line in Coconut source)
    "singleton",  #236 (line in Coconut source)
    "constant",  #237 (line in Coconut source)
    "constantFrom",  #238 (line in Coconut source)
    "constantBounded",  #239 (line in Coconut source)
    "linear",  #240 (line in Coconut source)
    "linearFrom",  #241 (line in Coconut source)
    "linearFrac",  #242 (line in Coconut source)
    "linearFracFrom",  #243 (line in Coconut source)
    "linearBounded",  #244 (line in Coconut source)
    "exponential",  #245 (line in Coconut source)
    "exponentialFrom",  #246 (line in Coconut source)
    "exponentialBounded",  #247 (line in Coconut source)
    "exponentialFloat",  #248 (line in Coconut source)
    "exponentialFloatFrom",  #249 (line in Coconut source)
    "clamp",  #250 (line in Coconut source)
    "scaleLinear",  #251 (line in Coconut source)
    "scaleLinearFrac",  #252 (line in Coconut source)
    "scaleExponential",  #253 (line in Coconut source)
    "scaleExponentialFloat"]  #254 (line in Coconut source)
