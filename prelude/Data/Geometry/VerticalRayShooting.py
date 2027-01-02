#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xee1fd9b8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/VerticalRayShooting.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.VerticalRayShooting: which line segment is directly above a point.

    found = verticalRayShootingStructure(
        [
            ClosedLineSegment(Point2(0, 0), Point2(4, 4)),
            ClosedLineSegment(Point2(0, 8), Point2(6, 8)),
        ]
    )
    segmentAbove(Point2(3, 1), found)
    # Just(ClosedLineSegment(Point2(0, 0), Point2(4, 4)))
    segmentAbove(Point2(5, 1), found)
    # Just(ClosedLineSegment(Point2(0, 8), Point2(6, 8)))
    segmentAbove(Point2(5, 9), found)
    # Nothing()

The segments can meet, but only at their ends. Haskell's keeps the order of the segments
in each slab between two of their ends in a persistent search tree. This is a segment tree
of the slabs instead, in which each segment is in a few lists that are in order from the
bottom up, so that it takes time in O(log² n).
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



if TYPE_CHECKING:  #23 (line in Coconut source)
    import typing as T  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    try:  #23 (line in Coconut source)
        T = _coconut.typing  #23 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #23 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #23 (line in Coconut source)
from bisect import bisect_left  #24 (line in Coconut source)

from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.Data.Ext import coreOf  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import firstWhere  #28 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #29 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #30 (line in Coconut source)

# A segment's left end, its right end (for a vertical one, the lower and the upper one),
# and what was given.
if TYPE_CHECKING:  #34 (line in Coconut source)
    _Seg = _coconut.TypeAliasType("_Seg", '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _Seg = _coconut_type_alias('_Seg', '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])', _coconut.globals())  #34 (line in Coconut source)



class _Slabs(_coconut.NamedTuple("_Slabs", [("low", 'int'), ("high", 'int'), ("column", 'T.Tuple[_Seg, ...]'), ("left", 'T.Any'), ("right", 'T.Any')])):  # _Slabs?  #37 (line in Coconut source)
    """
    The slabs from the low one to the high one, with the segments that go through all of
    them, but not through all of what this is half of, from the bottom up. Even slabs are
    those of a single x, and odd ones are what's between two of them.
    """  #48 (line in Coconut source)


    __slots__ = ()  # _Slabs?  #37 (line in Coconut source)
    _coconut_is_data = True  # _Slabs?  #37 (line in Coconut source)
    __match_args__ = ('low', 'high', 'column', 'left', 'right')  # _Slabs?  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # _Slabs?  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # _Slabs?  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # _Slabs?  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # _Slabs?  #37 (line in Coconut source)
    def __eq__(self, other):  # _Slabs?  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # _Slabs?  #37 (line in Coconut source)
    def __hash__(self):  # _Slabs?  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # _Slabs?  #37 (line in Coconut source)
    if not TYPE_CHECKING:  # _Slabs?  #37 (line in Coconut source)
        low: int  # _Slabs?  #37 (line in Coconut source)
        high: int  # _Slabs?  #37 (line in Coconut source)
        column: T.Tuple[_Seg, ...]  # _Slabs?  #37 (line in Coconut source)
        left: T.Any  # _Slabs?  #37 (line in Coconut source)
        right: T.Any  # _Slabs?  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # _Slabs?  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # _Slabs?  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # _Slabs?  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # _Slabs?  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # _Slabs?  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high, column, left, right,) = _coconut.data_field_getters(5)  # _Slabs?  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # _Slabs?  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high', 'column', 'left', 'right'))  # _Slabs?  #37 (line in Coconut source)

class VerticalRayShootingStructure(_coconut.NamedTuple("VerticalRayShootingStructure", [("xs", 'T.Tuple[T.Any, ...]'), ("slabs", '_coconut.typing.Optional[_Slabs]')])):  #51 (line in Coconut source)
    """
    data VerticalRayShootingStructure p e r
    """  #54 (line in Coconut source)


    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('xs', 'slabs')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        xs: T.Tuple[T.Any, ...]  #51 (line in Coconut source)
        slabs: _coconut.typing.Optional[_Slabs]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (xs, slabs,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('xs', 'slabs'))  #51 (line in Coconut source)

def heightAt(x: T.Any, a: T.Any, b: T.Any) -> T.Any:  #57 (line in Coconut source)
    """
    How high the line from a to b is at x, or the lower one of them if it's vertical.
    """  #60 (line in Coconut source)
    return a.y if a.x == b.x else a.y + quotient((b.y - a.y) * (x - a.x), b.x - a.x)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heightAt)  #57 (line in Coconut source)


def verticalRayShootingStructure(segments: _coconut.typing.Iterable[T.Any]) -> VerticalRayShootingStructure:  #64 (line in Coconut source)
    """
    verticalRayShootingStructure :: (Ord r, Fractional r) => NonEmpty (LineSegment 2 p r :+ e) -> VerticalRayShootingStructure p e r
    """  #67 (line in Coconut source)
    given: T.List[_Seg] = [  #68 (line in Coconut source)
        (min(a, b), max(a, b), s)  #69 (line in Coconut source)
        for s in segments  #70 (line in Coconut source)
        for a, b in [(coreOf(coreOf(s).start), coreOf(coreOf(s).end)),]]  #71 (line in Coconut source)
    xs = tuple(sorted({p.x for s in given for p in s[:2]}))  #73 (line in Coconut source)
    places = {x: 2 * i for i, x in enumerate(xs)}  #74 (line in Coconut source)
    return VerticalRayShootingStructure(  #75 (line in Coconut source)
        xs,  #76 (line in Coconut source)
        _built(  #77 (line in Coconut source)
            xs, 0, 2 * len(xs) - 2, [(places[s[0].x], places[s[1].x], s) for s in given])  #78 (line in Coconut source)
        if xs  #80 (line in Coconut source)
        else None)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verticalRayShootingStructure)  #64 (line in Coconut source)


def _built(  #85 (line in Coconut source)
    xs: T.Tuple[T.Any, ...],  #86 (line in Coconut source)
    low: int,  #87 (line in Coconut source)
    high: int,  #88 (line in Coconut source)
    segments: T.List[(_coconut.typing.Tuple[int, int, _Seg])]  #89 (line in Coconut source)
    ) -> _Slabs:  #90 (line in Coconut source)
    middle = (low + high) // 2  #91 (line in Coconut source)
    # A place inside these slabs where all of the segments are apart, if there is one.
    gap = (low | 1) // 2  #93 (line in Coconut source)
    x = (  #94 (line in Coconut source)
        xs[low // 2]  #95 (line in Coconut source)
        if low == high and low % 2 == 0  #96 (line in Coconut source)
        else quotient(xs[gap] + xs[gap + 1], 2))  #97 (line in Coconut source)
    parts = [s for s in segments if not (s[0] <= low and high <= s[1])]  #99 (line in Coconut source)
    half = lambda a, b: (  #100 (line in Coconut source)
        _built(xs, a, b, inside) if (  #101 (line in Coconut source)
            inside := [s for s in parts if s[0] <= b and a <= s[1]]  #102 (line in Coconut source)
        ) else None)  #103 (line in Coconut source)
    return _Slabs(  #105 (line in Coconut source)
        low,  #106 (line in Coconut source)
        high,  #107 (line in Coconut source)
        tuple(  #108 (line in Coconut source)
            sorted(  #109 (line in Coconut source)
                [s for a, b, s in segments if a <= low and high <= b],  #110 (line in Coconut source)
                key=(lambda s: (heightAt(x, s[0], s[1]), s[1].y if s[0].x == s[1].x else 0)))),  #111 (line in Coconut source)
        half(low, middle),  #114 (line in Coconut source)
        half(middle + 1, high))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #85 (line in Coconut source)


def _isAbove(p: T.Any, s: _Seg) -> bool:  #119 (line in Coconut source)
    return (s[0].y > p.y if s[0].x == s[1].x else turn(s[0], s[1], p) < 0)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isAbove)  #119 (line in Coconut source)


def _isAboveOrOn(p: T.Any, s: _Seg) -> bool:  #124 (line in Coconut source)
    return (s[1].y >= p.y if s[0].x == s[1].x else turn(s[0], s[1], p) <= 0)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isAboveOrOn)  #124 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    def _path(slab: int, slabs: _coconut.typing.Optional[_Slabs]) -> T.List[_Slabs]:  #129 (line in Coconut source)
        """The nodes that are about a slab."""  #129 (line in Coconut source)

        if slabs is None:  #132 (line in Coconut source)
            return []  #132 (line in Coconut source)
        return [  #133 (line in Coconut source)
            slabs,  #134 (line in Coconut source)
            *_path(  #135 (line in Coconut source)
                slab, slabs.left if slab <= (slabs.low + slabs.high) // 2 else slabs.right)  #136 (line in Coconut source)
            ] if slabs.low < slabs.high else [slabs,]  #138 (line in Coconut source)


else:  #129 (line in Coconut source)
    @_coconut_match_params('0 slab, slabs', {"slab": 'int', "slabs": '_coconut.typing.Optional[_Slabs]', "return": 'T.List[_Slabs]'})  #129 (line in Coconut source)
    def _path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """The nodes that are about a slab."""  #129 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if _coconut_match_args_len == 2:  #132 (line in Coconut source)
                if _coconut_match_args[1] is None:  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)

                return []  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("slab" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("slabs" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("slab")  #133 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("slabs")  #133 (line in Coconut source)
                _coconut_match_set_name_slab = _coconut_match_temp_0  #133 (line in Coconut source)
                _coconut_match_set_name_slabs = _coconut_match_temp_1  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                slab = _coconut_match_set_name_slab  #133 (line in Coconut source)
                slabs = _coconut_match_set_name_slabs  #133 (line in Coconut source)

                return [slabs,  #134 (line in Coconut source)
                    *_path(  #135 (line in Coconut source)
                        slab, slabs.left if slab <= (slabs.low + slabs.high) // 2 else slabs.right)  #136 (line in Coconut source)
                    ] if slabs.low < slabs.high else [slabs,]  #138 (line in Coconut source)



        if _coconut_match_check_0 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _path', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




@_coconut_tco  #141 (line in Coconut source)
def _lowest(  #141 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any, _Seg], bool],  #142 (line in Coconut source)
    q: T.Any,  #143 (line in Coconut source)
    structure: VerticalRayShootingStructure  #144 (line in Coconut source)
    ) -> Maybe[T.Any]:  #145 (line in Coconut source)
    p = coreOf(q)  #146 (line in Coconut source)
    xs = structure.xs  #147 (line in Coconut source)
    if not xs or not xs[0] <= p.x <= xs[-1]:  #148 (line in Coconut source)
        return nothing  #149 (line in Coconut source)
    i = bisect_left(xs, p.x)  #150 (line in Coconut source)
    found = [  #151 (line in Coconut source)
        node.column[k]  #152 (line in Coconut source)
        for node in _path(2 * i if xs[i] == p.x else 2 * i - 1, structure.slabs)  #153 (line in Coconut source)
        for k in [firstWhere(lambda s: pred(p, s), node.column),]  #154 (line in Coconut source)
        if k < len(node.column)]  #155 (line in Coconut source)
    if found:  #158 (line in Coconut source)
        return _coconut_tail_call_of(Just)(min(found, key=(lambda s: heightAt(p.x, s[0], s[1])))[2])  #158 (line in Coconut source)
    return nothing  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lowest)  #141 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def segmentAbove(p: T.Any, structure: VerticalRayShootingStructure) -> Maybe[T.Any]:  #162 (line in Coconut source)
    """
    segmentAbove :: (Ord r, Num r) => Point 2 r -> VerticalRayShootingStructure p e r -> Maybe (LineSegment 2 p r :+ e)
    -- the first line segment that's strictly above a point
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_lowest)(_isAbove, p, structure)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(segmentAbove)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def segmentAboveOrOn(p: T.Any, structure: VerticalRayShootingStructure) -> Maybe[T.Any]:  #170 (line in Coconut source)
    """
    segmentAboveOrOn :: (Ord r, Num r) => Point 2 r -> VerticalRayShootingStructure p e r -> Maybe (LineSegment 2 p r :+ e)
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(_lowest)(_isAboveOrOn, p, structure)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(segmentAboveOrOn)  #170 (line in Coconut source)


__all__ = [  #177 (line in Coconut source)
    "heightAt",  #178 (line in Coconut source)
    "segmentAbove",  #179 (line in Coconut source)
    "segmentAboveOrOn",  #180 (line in Coconut source)
    "VerticalRayShootingStructure",  #181 (line in Coconut source)
    "verticalRayShootingStructure"]  #182 (line in Coconut source)
