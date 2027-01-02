#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4aee35b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/LineSegmentIntersection/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.LineSegmentIntersection: every point where line segments meet.

    found = intersections(
        [
            ClosedLineSegment(Point2(0, 0), Point2(4, 4)),
            ClosedLineSegment(Point2(0, 4), Point2(4, 0)),
            ClosedLineSegment(Point2(2, 2), Point2(2, 9)),
        ]
    )
    list(found)
    # [Point2(2, 2)]
    len(found[Point2(2, 2)].interiorTo), len(found[Point2(2, 2)].startPointOf)
    # (2, 1)

It's Bentley and Ottmann's algorithm, where a line goes over all of the segments from left
to right, and only ever compares those that are next to each other along it. Any of them can
be vertical, overlap, or meet in the same point, as long as their coordinates are exact.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)
from bisect import bisect_left  #22 (line in Coconut source)
from functools import cmp_to_key  #23 (line in Coconut source)


from prelude.Data.Ext import coreOf  #26 (line in Coconut source)
from prelude.Data.Ext import Ext  #26 (line in Coconut source)
from prelude.Data.Geometry.Internal import ClosedLineSegment  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import LineSegment  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import common  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import firstWhere  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import isOn  #27 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #34 (line in Coconut source)
from prelude.Data.Geometry.Point import turn  #34 (line in Coconut source)
from prelude.Data.Range import Closed  #35 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_fields_Associated(_coconut.typing.Tuple['T.Tuple[_coconut_typevar_S_0, ...]', 'T.Tuple[_coconut_typevar_S_0, ...]', 'T.Tuple[_coconut_typevar_S_0, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #38 (line in Coconut source)
        __match_args__ = ('startPointOf', 'endPointOf', 'interiorTo')  #38 (line in Coconut source)
        def __new__(cls,  #38 (line in Coconut source)
            startPointOf: 'T.Tuple[_coconut_typevar_S_0, ...]',  #39 (line in Coconut source)
            endPointOf: 'T.Tuple[_coconut_typevar_S_0, ...]',  #40 (line in Coconut source)
            interiorTo: 'T.Tuple[_coconut_typevar_S_0, ...]'):  #41 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def startPointOf(self) -> 'T.Tuple[_coconut_typevar_S_0, ...]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def endPointOf(self) -> 'T.Tuple[_coconut_typevar_S_0, ...]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def interiorTo(self) -> 'T.Tuple[_coconut_typevar_S_0, ...]':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_Associated(_coconut.NamedTuple("Associated", [("startPointOf", 'T.Tuple[_coconut_typevar_S_0, ...]'), ("endPointOf", 'T.Tuple[_coconut_typevar_S_0, ...]'), ("interiorTo", 'T.Tuple[_coconut_typevar_S_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class Associated(_coconut_data_fields_Associated[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #38 (line in Coconut source)
    """
    data Associated p r e = Associated { _startPointOf :: Set (AroundEnd (LineSegment 2 p r :+ e)), _endPointOf :: Set (AroundStart (LineSegment 2 p r :+ e)), _interiorTo :: Set (AroundIntersection (LineSegment 2 p r :+ e)) }
    -- the line segments that start at a point, that end there, and that go through it
    """  #46 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('startPointOf', 'endPointOf', 'interiorTo')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        startPointOf: T.Tuple[_coconut_typevar_S_0, ...]  #38 (line in Coconut source)
        endPointOf: T.Tuple[_coconut_typevar_S_0, ...]  #38 (line in Coconut source)
        interiorTo: T.Tuple[_coconut_typevar_S_0, ...]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (startPointOf, endPointOf, interiorTo,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

    def __mappend__(self, other: Associated[T.Any]) -> Associated[T.Any]:  #48 (line in Coconut source)
        return Associated(*(  #48 (line in Coconut source)
                (*xs, *(y for y in ys if y not in xs))  #50 (line in Coconut source)
                for xs, ys in zip(tuple(self), tuple(other))))  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('startPointOf', 'endPointOf', 'interiorTo'))  #48 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    Intersections = _coconut.TypeAliasType("Intersections", 'T.Mapping[Point[T.Any], Associated[T.Any]]')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Intersections = _coconut_type_alias('Intersections', 'T.Mapping[Point[T.Any], Associated[T.Any]]', _coconut.globals())  #56 (line in Coconut source)



def isInteriorIntersection(found: Associated[T.Any]) -> bool:  #59 (line in Coconut source)
    """
    isInteriorIntersection :: Associated p r e -> Bool
    """  #62 (line in Coconut source)
    return len(found.interiorTo) > 0  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInteriorIntersection)  #59 (line in Coconut source)


def mkAssociated(p: T.Any, segments: _coconut.typing.Iterable[T.Any]) -> Associated[T.Any]:  #66 (line in Coconut source)
    """
    mkAssociated :: (Ord r, Fractional r) => Point 2 r -> LineSegment 2 p r :+ e -> Associated p r e
    """  #69 (line in Coconut source)
    given = [  #70 (line in Coconut source)
        (s, coreOf(coreOf(s).start) == p, coreOf(coreOf(s).end) == p) for s in segments]  #71 (line in Coconut source)
    return Associated(  #73 (line in Coconut source)
        tuple((s for s, starts, _ in given if starts)),  #74 (line in Coconut source)
        tuple((s for s, starts, ends in given if ends and not starts)),  #75 (line in Coconut source)
        tuple((s for s, starts, ends in given if not ends and not starts)))  #76 (line in Coconut source)


# A segment, as the sweep needs it: its left end, its right end, and what was given.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkAssociated)  #66 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    _Seg = _coconut.TypeAliasType("_Seg", '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])')  # type: _coconut.typing.TypeAlias  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _Seg = _coconut_type_alias('_Seg', '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])', _coconut.globals())  #81 (line in Coconut source)



class _Sweep(_coconut.NamedTuple("_Sweep", [("status", 'T.Tuple[_Seg, ...]'), ("events", 'T.Tuple[T.Any, ...]')])):  #84 (line in Coconut source)
    """
    Where a sweep is: the segments that its line goes through, from the lowest up, and the
    points where something has yet to happen, in order.
    """  #88 (line in Coconut source)


    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('status', 'events')  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        status: T.Tuple[_Seg, ...]  #84 (line in Coconut source)
        events: T.Tuple[T.Any, ...]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, events,) = _coconut.data_field_getters(2)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'events'))  #84 (line in Coconut source)

def _slopes(s: _Seg, t: _Seg) -> T.Any:  #91 (line in Coconut source)
    """Negative if s goes up less steeply than t, where vertical ones are the steepest."""  #92 (line in Coconut source)
    return (t[1].x - t[0].x) * (s[1].y - s[0].y) - (s[1].x - s[0].x) * (t[1].y - t[0].y)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slopes)  #91 (line in Coconut source)


def _bySlope(segments: _coconut.typing.Iterable[T.Any]) -> T.List[_Seg]:  #96 (line in Coconut source)
    return sorted(  #96 (line in Coconut source)
        segments, key=cmp_to_key(lambda s, t: _slopes(s, t)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bySlope)  #96 (line in Coconut source)


def _isBelow(p: T.Any, s: _Seg) -> bool:  #101 (line in Coconut source)
    return turn(s[0], s[1], p) > 0  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isBelow)  #101 (line in Coconut source)


def _contains(p: T.Any, s: _Seg) -> bool:  #104 (line in Coconut source)
    return turn(s[0], s[1], p) == 0  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contains)  #104 (line in Coconut source)


def _next(p: T.Any, neighbors: (_coconut.typing.Tuple[_coconut.typing.Optional[_Seg], _coconut.typing.Optional[_Seg]])) -> T.List[T.Any]:  #107 (line in Coconut source)
    """Where two neighbors meet, if that's after p."""  #108 (line in Coconut source)
    s, t = neighbors  #109 (line in Coconut source)
    if s is None or t is None:  #110 (line in Coconut source)
        return []  #111 (line in Coconut source)
    found = common(  #112 (line in Coconut source)
        LineSegment(Closed(s[0]), Closed(s[1])), LineSegment(Closed(t[0]), Closed(t[1])))  #113 (line in Coconut source)
    return [found,] if (isinstance)(found, Point) and found > p else []  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #107 (line in Coconut source)


def _overlapping(segments: T.List[_Seg]) -> T.List[_Seg]:  #118 (line in Coconut source)
    """Those that are on the same line as one that's next to them."""  #119 (line in Coconut source)
    same = [_slopes(s, t) == 0 for s, t in zip(segments, segments[1:])]  #120 (line in Coconut source)
    return [  #121 (line in Coconut source)
        s for s, before, after in zip(segments, [False, *same], [*same, False])  #122 (line in Coconut source)
        if before or after]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overlapping)  #118 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    def _step(starts: T.Mapping[T.Any, T.List[_Seg]], sweep: _Sweep) -> _coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.List[T.Any]]), _Sweep])]:  #127 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #127 (line in Coconut source)
            if _coconut.isinstance(sweep, _Sweep):  #127 (line in Coconut source)
                pass  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                _coconut.match_must_be_total(sweep)  #127 (line in Coconut source)
        if _coconut.isinstance(sweep, _Sweep) and _coconut.isinstance(sweep.events, _coconut.abc.Sequence) and not _coconut.isinstance(sweep.events, (_coconut.str, _coconut.bytes)) and _coconut.len(sweep.events) == 0 and _coconut.bool():  #132 (line in Coconut source)
            return None  #132 (line in Coconut source)
        if _coconut.isinstance(sweep, _Sweep):  #133 (line in Coconut source)
            status = sweep.status  #133 (line in Coconut source)
            events = sweep.events  #133 (line in Coconut source)
            p = T.cast(T.Any, events)[0]  #134 (line in Coconut source)
            i = firstWhere(lambda s: not _isBelow(p, s), status)  #135 (line in Coconut source)
            here = [*takewhile(_coconut_partial(_contains, p), status[i:]),]  #136 (line in Coconut source)
            before, after = status[:i], status[i + len(here):]  #137 (line in Coconut source)
            starting = starts.get(p, [])  #138 (line in Coconut source)
            goingOn = _bySlope((s for s in [*here, *starting] if s[1] != p))  #139 (line in Coconut source)
            pairs = (  #140 (line in Coconut source)
                [(_last(before), goingOn[0]), (goingOn[-1], _first(after))]  #141 (line in Coconut source)
                if goingOn  #142 (line in Coconut source)
                else [(_last(before), _first(after)),])  #143 (line in Coconut source)
            overlapping = {id(s) for s in _overlapping(goingOn)}  #145 (line in Coconut source)
            found = [  #146 (line in Coconut source)
                s[2]  #147 (line in Coconut source)
                for s in [*starting, *here]  #148 (line in Coconut source)
                if id(s) in overlapping or isOn(p, coreOf(s[2]))]  #149 (line in Coconut source)
            return (  #151 (line in Coconut source)
                (p, found),  #152 (line in Coconut source)
                _Sweep(  #153 (line in Coconut source)
                    (*before, *goingOn, *after),  #154 (line in Coconut source)
                    _inserted([q for pair in pairs for q in _next(p, pair)], events[1:])))  #155 (line in Coconut source)


        raise _coconut.NotImplementedError  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_match_params('2 starts, sweep', {"starts": 'T.Mapping[T.Any, T.List[_Seg]]', "sweep": '_Sweep', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.List[T.Any]]), _Sweep])]'})  #127 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if not TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], _Sweep)) if _coconut_match_args_len == 2 else False  #132 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #132 (line in Coconut source)
                if _coconut_match_args_len == 2:  #132 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #132 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, _Sweep)):  #132 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Sweep and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, _Sweep, '_Sweep', 2)  #132 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #132 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[1]  #132 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #132 (line in Coconut source)
                                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                                    _coconut_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #132 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _Sweep(_, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #132 (line in Coconut source)

                    return None  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #133 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("starts" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                    _coconut_match_set_name_starts = _coconut_match_args[0]  #133 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #133 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, _Sweep)):  #133 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Sweep and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, _Sweep, '_Sweep', 2)  #133 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #133 (line in Coconut source)
                            _coconut_match_set_name_status = _coconut_match_temp_4[0]  #133 (line in Coconut source)
                            _coconut_match_set_name_events = _coconut_match_temp_4[1]  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_0 = True  #133 (line in Coconut source)
                if _coconut_match_check_0:  #133 (line in Coconut source)
                    starts = _coconut_match_set_name_starts  #133 (line in Coconut source)
                    status = _coconut_match_set_name_status  #133 (line in Coconut source)
                    events = _coconut_match_set_name_events  #133 (line in Coconut source)

                    p = T.cast(T.Any, events)[0]  #134 (line in Coconut source)
                    i = firstWhere(lambda s: not _isBelow(p, s), status)  #135 (line in Coconut source)
                    here = [*takewhile(_coconut_partial(_contains, p), status[i:]),]  #136 (line in Coconut source)
                    before, after = status[:i], status[i + len(here):]  #137 (line in Coconut source)
                    starting = starts.get(p, [])  #138 (line in Coconut source)
                    goingOn = _bySlope((s for s in [*here, *starting] if s[1] != p))  #139 (line in Coconut source)
                    pairs = (  #140 (line in Coconut source)
                        [(_last(before), goingOn[0]), (goingOn[-1], _first(after))]  #141 (line in Coconut source)
                        if goingOn  #142 (line in Coconut source)
                        else [(_last(before), _first(after)),])  #143 (line in Coconut source)
                    overlapping = {id(s) for s in _overlapping(goingOn)}  #145 (line in Coconut source)
                    found = [  #146 (line in Coconut source)
                        s[2]  #147 (line in Coconut source)
                        for s in [*starting, *here]  #148 (line in Coconut source)
                        if id(s) in overlapping or isOn(p, coreOf(s[2]))]  #149 (line in Coconut source)
                    return ((p, found),  #152 (line in Coconut source)
                        _Sweep(  #153 (line in Coconut source)
                            (*before, *goingOn, *after),  #154 (line in Coconut source)
                            _inserted([q for pair in pairs for q in _next(p, pair)], events[1:])))  #155 (line in Coconut source)



        if _coconut_match_check_0 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




def _first(xs: T.Tuple[_Seg, ...]) -> _coconut.typing.Optional[_Seg]:  #160 (line in Coconut source)
    return xs[0] if xs else None  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first)  #160 (line in Coconut source)


def _last(xs: T.Tuple[_Seg, ...]) -> _coconut.typing.Optional[_Seg]:  #163 (line in Coconut source)
    return xs[-1] if xs else None  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #163 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _inserted(new: T.List[T.Any], events: T.Tuple[T.Any, ...]) -> T.Tuple[T.Any, ...]:  #166 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((new,)))  #168 (line in Coconut source)
        if _coconut.isinstance(new, _coconut.abc.Sequence) and _coconut.len(new) == 0:  #168 (line in Coconut source)
            return events  #168 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((new,)))  #169 (line in Coconut source)
        if _coconut.isinstance(new, _coconut.abc.Sequence) and _coconut.len(new) >= 1:  #169 (line in Coconut source)
            p = new[0]  # pyright: ignore[reportGeneralTypeIssues]  #169 (line in Coconut source)
            rest = _coconut.list(new)[1:]  #169 (line in Coconut source)
            i = bisect_left(events, p)  #170 (line in Coconut source)
            return _inserted(  #171 (line in Coconut source)
                rest,  #172 (line in Coconut source)
                events if i < len(events) and events[i] == p else (  #173 (line in Coconut source)
                    *events[:i],  #174 (line in Coconut source)
                    p,  #175 (line in Coconut source)
                    *events[i:]))  #176 (line in Coconut source)


        raise _coconut.NotImplementedError  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('1 new, events', {"new": 'T.List[T.Any]', "events": 'T.Tuple[T.Any, ...]', "return": 'T.Tuple[T.Any, ...]'})  #166 (line in Coconut source)
    def _inserted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)

        while True:  #166 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #166 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
            if not _coconut_match_check_1:  #168 (line in Coconut source)
                if not TYPE_CHECKING:  #168 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #168 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #168 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("events" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #168 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("events")  #168 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  #168 (line in Coconut source)
                            _coconut_match_set_name_events = _coconut_match_temp_6  #168 (line in Coconut source)
                            if not _coconut_match_kwargs:  #168 (line in Coconut source)
                                _coconut_match_check_1 = True  #168 (line in Coconut source)
                    if _coconut_match_check_1:  #168 (line in Coconut source)
                        events = _coconut_match_set_name_events  #168 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #168 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], events)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #168 (line in Coconut source)

                        return events  #168 (line in Coconut source)

            if not _coconut_match_check_1:  #169 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #169 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("events" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[0]  #169 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("events")  #169 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) >= 1):  #169 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_7[0]  #169 (line in Coconut source)
                            _coconut_match_set_name_events = _coconut_match_temp_8  #169 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.list(_coconut_match_temp_7)[1:]  #169 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_9  #169 (line in Coconut source)
                            if not _coconut_match_kwargs:  #169 (line in Coconut source)
                                _coconut_match_check_1 = True  #169 (line in Coconut source)
                    if _coconut_match_check_1:  #169 (line in Coconut source)
                        p = _coconut_match_set_name_p  #169 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #169 (line in Coconut source)
                        events = _coconut_match_set_name_events  #169 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #169 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([p] + rest, events)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)

                        i = bisect_left(events, p)  #170 (line in Coconut source)
                        try:  #171 (line in Coconut source)
                            _coconut_tre_check_0 = _inserted is _coconut_recursive_func_0  #171 (line in Coconut source)
                        except _coconut.NameError:  #171 (line in Coconut source)
                            _coconut_tre_check_0 = False  #171 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #171 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (rest,  #171 (line in Coconut source)
                                events if i < len(events) and events[i] == p else (  #173 (line in Coconut source)
                                    *events[:i], p,  #174 (line in Coconut source)
                                    *events[i:]),), {}  #176 (line in Coconut source)
                            continue  #171 (line in Coconut source)
                        else:  #171 (line in Coconut source)
                            return _coconut_tail_call_of(_inserted)(  #171 (line in Coconut source)
                                rest,  #172 (line in Coconut source)
                                events if i < len(events) and events[i] == p else (  #173 (line in Coconut source)
                                    *events[:i],  #174 (line in Coconut source)
                                    p,  #175 (line in Coconut source)
                                    *events[i:]))  #176 (line in Coconut source)




            if _coconut_match_check_1 is False:  #166 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _inserted', _coconut_match_args, _coconut_match_kwargs)  #166 (line in Coconut source)
            return None  #166 (line in Coconut source)

    _coconut_recursive_func_0 = _inserted  #166 (line in Coconut source)



def _meetings(segments: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.List[T.Any]])]:  #181 (line in Coconut source)
    """
    Every point where at least two segments meet, or start to overlap, with them, from left
    to right.
    """  #185 (line in Coconut source)
    given: T.List[_Seg] = [  #186 (line in Coconut source)
        (min(a, b), max(a, b), s)  #187 (line in Coconut source)
        for s in segments  #188 (line in Coconut source)
        for a, b in [(coreOf(coreOf(s).start), coreOf(coreOf(s).end)),]]  #189 (line in Coconut source)
    starts = collectby(_coconut.operator.itemgetter((0)), given)  #191 (line in Coconut source)
    events = tuple(sorted({p for s in given for p in s[:2]}))  #192 (line in Coconut source)
    return (filter)(  #193 (line in Coconut source)
        lambda found: len(found[1]) > 1,  #194 (line in Coconut source)
        unfold(_coconut_partial(_step, starts), _Sweep((), events)))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_meetings)  #181 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def intersections(segments: _coconut.typing.Iterable[T.Any]) -> Intersections:  #198 (line in Coconut source)
    """
    intersections :: (Ord r, Fractional r) => [LineSegment 2 p r :+ e] -> Intersections p r e
    -- every point where at least two of the line segments meet, with those that do. Those
    -- that overlap meet wherever one of them starts or ends
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({p: mkAssociated(p, found) for p, found in _meetings(segments)})  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersections)  #198 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def interiorIntersections(segments: _coconut.typing.Iterable[T.Any]) -> Intersections:  #207 (line in Coconut source)
    """
    interiorIntersections :: (Ord r, Fractional r) => [LineSegment 2 p r :+ e] -> Intersections p r e
    -- only the points that are inside at least one of the line segments
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(  #212 (line in Coconut source)
        {p: found for p, found in intersections(segments).items() if found.interiorTo})  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interiorIntersections)  #207 (line in Coconut source)


def hasIntersections(segments: _coconut.typing.Iterable[T.Any]) -> bool:  #217 (line in Coconut source)
    """
    hasIntersections :: (Ord r, Num r) => [LineSegment 2 p r :+ e] -> Bool
    -- whether any two of them meet, which stops at the first ones found
    """  #221 (line in Coconut source)
    return any((True for _ in _meetings(segments)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasIntersections)  #217 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def hasSelfIntersections(polygon: T.Any) -> bool:  #225 (line in Coconut source)
    """
    hasSelfIntersections :: (Ord r, Fractional r) => Polygon t p r -> Bool
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(hasIntersections)(polygon.edges())  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasSelfIntersections)  #225 (line in Coconut source)


def cutSegments(segments: _coconut.typing.Iterable[T.Any]) -> T.List[Ext[T.Any, T.Any]]:  #232 (line in Coconut source)
    """
    The pieces that line segments are cut into where they meet, each of them once, from left
    to right, with all of the segments that it's a part of. So the pieces only meet at their
    ends, as prelude.Data.Geometry.PlanarSubdivision.fromSegments needs them.

        cutSegments([ClosedLineSegment(Point2(0, 0), Point2(2, 0)),
            ClosedLineSegment(Point2(1, 0), Point2(3, 0))]) |> map$(.core) |> list
        # [ClosedLineSegment(Point2(0, 0), Point2(1, 0)),
        #  ClosedLineSegment(Point2(1, 0), Point2(2, 0)),
        #  ClosedLineSegment(Point2(2, 0), Point2(3, 0))]
    """  #243 (line in Coconut source)
    given = list(segments)  #244 (line in Coconut source)
    places: T.Any = [(coreOf(coreOf(s).start), coreOf(coreOf(s).end)) for s in given]  #245 (line in Coconut source)
    ends = [(min(p, q), max(p, q)) for p, q in places]  #246 (line in Coconut source)
    numbered = [Ext(ClosedLineSegment(*pair), i) for i, pair in enumerate(ends)]  #247 (line in Coconut source)
    cuts = collectby(  #248 (line in Coconut source)
        _coconut.operator.itemgetter((0)), [  #249 (line in Coconut source)
            (s.extra, p)  #251 (line in Coconut source)
            for p, found in interiorIntersections(numbered).items()  #252 (line in Coconut source)
            for s in found.interiorTo]  #253 (line in Coconut source)
        , _coconut.operator.itemgetter((1)))  #254 (line in Coconut source)
    pieces = collectby(  #257 (line in Coconut source)
        _coconut.operator.itemgetter((0)), [  #258 (line in Coconut source)
            (piece, given[i])  #260 (line in Coconut source)
            for i, (a, b) in enumerate(ends)  #261 (line in Coconut source)
            for at in [[a, *sorted(T.cast(T.Any, cuts.get(i, []))), b],]  #262 (line in Coconut source)
            for piece in zip(at, at[1:])]  #263 (line in Coconut source)
        , _coconut.operator.itemgetter((1)))  #264 (line in Coconut source)
    return [Ext(ClosedLineSegment(*piece), pieces[piece]) for piece in sorted(pieces)]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutSegments)  #232 (line in Coconut source)


__all__ = [  #270 (line in Coconut source)
    "Associated",  #271 (line in Coconut source)
    "cutSegments",  #272 (line in Coconut source)
    "hasIntersections",  #273 (line in Coconut source)
    "hasSelfIntersections",  #274 (line in Coconut source)
    "interiorIntersections",  #275 (line in Coconut source)
    "Intersections",  #276 (line in Coconut source)
    "intersections",  #277 (line in Coconut source)
    "isInteriorIntersection",  #278 (line in Coconut source)
    "mkAssociated"]  #279 (line in Coconut source)
