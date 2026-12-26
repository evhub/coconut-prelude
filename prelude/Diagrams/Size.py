#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xda89db1b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Diagrams/Size.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Size (the diagrams-lib package): how large something should be, in
some directions or in all of them.

    sized(mkWidth(2), square(1))
    sized(dims2D(3, 2), circle(5))   # as large as fits in there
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #12 (line in Coconut source)
from prelude.Diagrams.BoundingBox import BoundingBox  #13 (line in Coconut source)
from prelude.Diagrams.BoundingBox import boxCenter  #13 (line in Coconut source)
from prelude.Diagrams.BoundingBox import boxExtents  #13 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import size  # NOQA (re-exported)  #14 (line in Coconut source)
from prelude.Diagrams.Core.Points import origin  #15 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #16 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #16 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scaling  #16 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #16 (line in Coconut source)
from prelude.Diagrams.Core.Transform import translation  #16 (line in Coconut source)
from prelude.Linear.V2 import V2  #23 (line in Coconut source)


class SizeSpec(_coconut.NamedTuple("SizeSpec", [("vector", 'Vector')])):  #26 (line in Coconut source)
    """
    newtype SizeSpec v n = SizeSpec (v n)
    -- in which 0 means that any size will do
    """  #30 (line in Coconut source)


    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('vector',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        vector: Vector  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vector,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vector',))  #26 (line in Coconut source)

def dims(v: Vector) -> SizeSpec:  #33 (line in Coconut source)
    """
    dims :: v n -> SizeSpec v n
    """  #36 (line in Coconut source)
    return SizeSpec(v)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dims)  #33 (line in Coconut source)


def mkSizeSpec(v: V2[Maybe[float]]) -> SizeSpec:  #40 (line in Coconut source)
    """
    mkSizeSpec :: v (Maybe n) -> SizeSpec v n
    """  #43 (line in Coconut source)
    return SizeSpec(V2(fromMaybe(0, v.x), fromMaybe(0, v.y)))  #44 (line in Coconut source)


#: absolute :: SizeSpec v n
#: -- the size that something already is
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSizeSpec)  #40 (line in Coconut source)


absolute = SizeSpec(V2(0, 0))  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def getSpec(spec: SizeSpec) -> V2[Maybe[float]]:  #52 (line in Coconut source)
    """
    getSpec :: SizeSpec v n -> v (Maybe n)
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(V2)(*(Just(x) if x > 0 else nothing for x in spec.vector))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSpec)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def specToSize(default: float, spec: SizeSpec) -> Vector:  #59 (line in Coconut source)
    """
    specToSize :: n -> SizeSpec v n -> v n
    -- the least of the sizes that there are where there isn't one, or default
    """  #63 (line in Coconut source)
    smallest = min((x for x in spec.vector if x > 0), default=default)  #64 (line in Coconut source)
    return _coconut_tail_call_of(V2)(*(x if x > 0 else smallest for x in spec.vector))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(specToSize)  #59 (line in Coconut source)


def requiredScale(spec: SizeSpec, v: Vector) -> float:  #68 (line in Coconut source)
    """
    requiredScale :: SizeSpec v n -> v n -> n
    -- how much to scale something of size v by, so that it fits
    """  #72 (line in Coconut source)
    return min((  #73 (line in Coconut source)
            wanted / there  #75 (line in Coconut source)
            for wanted, there in zip(spec.vector, v)  #76 (line in Coconut source)
            if wanted > 0 and there > 0),  #77 (line in Coconut source)
        default=1)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requiredScale)  #68 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def requiredScaling(spec: SizeSpec, v: Vector) -> Transformation:  #83 (line in Coconut source)
    """
    requiredScaling :: SizeSpec v n -> v n -> Transformation v n
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(scaling)(requiredScale(spec, v))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requiredScaling)  #83 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def sized(spec: SizeSpec, x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #90 (line in Coconut source)
    """
    sized :: (Transformable a, Enveloped a) => SizeSpec v n -> a -> a
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(transform)(requiredScaling(spec, size(x)), x)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #90 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def sizedAs(other: T.Any, x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #97 (line in Coconut source)
    """
    sizedAs :: (Transformable a, Enveloped a, Enveloped b) => b -> a -> a
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(sized)(dims(size(other)), x)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizedAs)  #97 (line in Coconut source)


def sizeAdjustment(spec: SizeSpec, box: BoundingBox) -> (_coconut.typing.Tuple[Vector, Transformation]):  #104 (line in Coconut source)
    """
    sizeAdjustment :: SizeSpec v n -> BoundingBox v n -> (v n, Transformation v n)
    -- the size of a page, and what puts something in the middle of it, with
    --  a corner of the page at the origin
    """  #109 (line in Coconut source)
    there = boxExtents(box)  #110 (line in Coconut source)
    s = requiredScale(spec, there)  #111 (line in Coconut source)
    page = (  #112 (line in Coconut source)
        spec.vector if all((x > 0 for x in spec.vector)) else V2(s * there.x, s * there.y))  #113 (line in Coconut source)
    middle = fromMaybe(origin, boxCenter(box)).unP  #115 (line in Coconut source)
    return (page, translation(page * 0.5 - middle * s).__mappend__(scaling(s)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizeAdjustment)  #104 (line in Coconut source)


__all__ = [  #119 (line in Coconut source)
    "SizeSpec",  #120 (line in Coconut source)
    "size",  #121 (line in Coconut source)
    "dims",  #122 (line in Coconut source)
    "mkSizeSpec",  #123 (line in Coconut source)
    "absolute",  #124 (line in Coconut source)
    "getSpec",  #125 (line in Coconut source)
    "specToSize",  #126 (line in Coconut source)
    "requiredScale",  #127 (line in Coconut source)
    "requiredScaling",  #128 (line in Coconut source)
    "sized",  #129 (line in Coconut source)
    "sizedAs",  #130 (line in Coconut source)
    "sizeAdjustment"]  #131 (line in Coconut source)
