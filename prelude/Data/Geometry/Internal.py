#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef9bb315

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What prelude.Data.Geometry's lines, half lines, and line segments are made of: each is part
of a line, from one multiple of its direction to another (a Span), so that what any two
of them have in common, and what part of one is inside something convex, is only worked
out once.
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.base.num import sqrt  #11 (line in Coconut source)
from prelude.base.show import ShowS  #12 (line in Coconut source)
from prelude.base.show import showParen  #12 (line in Coconut source)
from prelude.base.show import showsPrec  #12 (line in Coconut source)
from prelude.base.show import showString  #12 (line in Coconut source)
from prelude.base.types import GT  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import LT  #13 (line in Coconut source)
from prelude.base.types import EQ  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import Ordering  #13 (line in Coconut source)
from prelude.base.types import compare  #13 (line in Coconut source)
from prelude.Data.Ext import coreOf  #14 (line in Coconut source)
from prelude.Data.Ext import overCore  #14 (line in Coconut source)
from prelude.Data.Geometry.Point import Point  #15 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #15 (line in Coconut source)
from prelude.Data.Geometry.Point import point  #15 (line in Coconut source)
from prelude.Data.Geometry.Point import squaredEuclideanDist  #15 (line in Coconut source)
from prelude.Data.Geometry.Vector import V2  #21 (line in Coconut source)
from prelude.Data.Geometry.Vector import isScalarMultipleOf  #21 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #21 (line in Coconut source)
from prelude.Data.Geometry.Vector import scalarMultiple  #21 (line in Coconut source)
from prelude.Data.Geometry.Vector import simplified  #21 (line in Coconut source)
from prelude.Data.Geometry.Vector import vectorFromList  #21 (line in Coconut source)
from prelude.Data.Intersection import NoIntersection  #29 (line in Coconut source)
from prelude.Data.Range import Closed  #30 (line in Coconut source)
from prelude.Data.Range import EndPoint  #30 (line in Coconut source)
from prelude.Data.Range import Open  #30 (line in Coconut source)
from prelude.Data.Range import isClosed  #30 (line in Coconut source)
from prelude.Data.Range import isOpen  #30 (line in Coconut source)


_INFINITY = float("inf")  #33 (line in Coconut source)


class Span(_coconut.NamedTuple("Span", [("anchor", 'T.Any'), ("direction", 'T.Any'), ("low", 'T.Any'), ("high", 'T.Any'), ("start", '_coconut.typing.Optional[EndPoint[T.Any]]'), ("end", '_coconut.typing.Optional[EndPoint[T.Any]]')])):  #36 (line in Coconut source)
    """
    The points anchor + t * direction, for low <= t <= high, which are infinite if that end
    is. The start and the end are the points there, if they are known, and whether they
    are part of it.
    """  #48 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('anchor', 'direction', 'low', 'high', 'start', 'end')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        anchor: T.Any  #36 (line in Coconut source)
        direction: T.Any  #36 (line in Coconut source)
        low: T.Any  #36 (line in Coconut source)
        high: T.Any  #36 (line in Coconut source)
        start: _coconut.typing.Optional[EndPoint[T.Any]]  #36 (line in Coconut source)
        end: _coconut.typing.Optional[EndPoint[T.Any]]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anchor, direction, low, high, start, end,) = _coconut.data_field_getters(6)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    def __new__(cls,  #36 (line in Coconut source)
        anchor: T.Any,  #37 (line in Coconut source)
        direction: T.Any,  #38 (line in Coconut source)
        low: T.Any=-_INFINITY,  #39 (line in Coconut source)
        high: T.Any=_INFINITY,  #40 (line in Coconut source)
        start: _coconut.typing.Optional[EndPoint[T.Any]]=None,  #41 (line in Coconut source)
        end: _coconut.typing.Optional[EndPoint[T.Any]]=None):  #42 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (anchor, direction, low, high, start, end))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3]}  #36 (line in Coconut source)
        _field_defaults = {"low": __new__.__defaults__[0], "high": __new__.__defaults__[1], "start": __new__.__defaults__[2], "end": __new__.__defaults__[3]}  #36 (line in Coconut source)

    @_coconut_tco  #50 (line in Coconut source)
    def at(self, t: T.Any) -> T.Any:  #50 (line in Coconut source)
        return _coconut_tail_call_of(_moved)(self.anchor, self.direction, t)  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def has(self, t: T.Any) -> bool:  #52 (line in Coconut source)
        return _coconut_tail_call_of(self.hasQuotient)(t, 1)  #52 (line in Coconut source)


    def hasQuotient(self, num: T.Any, denom: T.Any) -> bool:  #54 (line in Coconut source)
        return (self.low * denom <= num <= self.high * denom  #55 (line in Coconut source)
            and not (_isOpen(self.start) and self.low * denom == num)  #56 (line in Coconut source)
            and not (_isOpen(self.end) and self.high * denom == num))  #57 (line in Coconut source)


    """Whether t can be num / denom, for a positive denom."""  #60 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anchor', 'direction', 'low', 'high', 'start', 'end'))  #60 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def _isOpen(end: _coconut.typing.Optional[EndPoint[T.Any]]) -> bool:  #63 (line in Coconut source)
    if not (end is not None):  #63 (line in Coconut source)
        return False  #63 (line in Coconut source)
    return _coconut_tail_call_of(isOpen)(end)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isOpen)  #63 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _moved(p: T.Any, v: T.Any, t: T.Any) -> T.Any:  #66 (line in Coconut source)
    return _coconut_tail_call_of(point)(  #66 (line in Coconut source)
        *(simplified(a + t * b) for a, b in zip(p._coords(), v._elements())))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_moved)  #66 (line in Coconut source)


def dotted(u: T.Any, v: T.Any) -> T.Any:  #71 (line in Coconut source)
    return sum(  #71 (line in Coconut source)
        (a * b for a, b in zip(u._elements(), v._elements())))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dotted)  #71 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def spanOf(x: T.Any) -> _coconut.typing.Optional[Span]:  #76 (line in Coconut source)
    if (_coconut.isinstance)(x, Straight):  #76 (line in Coconut source)
        return _coconut_tail_call_of(x.__span__)()  #76 (line in Coconut source)
    return None  #76 (line in Coconut source)


# What two of them have in common.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanOf)  #76 (line in Coconut source)


def _solved(one: Span, two: Span) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any, T.Any])]:  #82 (line in Coconut source)
    """
    The place where two lines meet, as multiples of their directions, both divided by the
    last number, which is positive. None if they are parallel, or don't meet.
    """  #86 (line in Coconut source)
    between = two.anchor - one.anchor  #87 (line in Coconut source)
    u, v = one.direction, two.direction  #88 (line in Coconut source)
    if len(u._elements()) == 2:  #89 (line in Coconut source)
        denom = u.x * v.y - u.y * v.x  #90 (line in Coconut source)
        sign = 1 if denom > 0 else -1  #91 (line in Coconut source)
        return (  #92 (line in Coconut source)
            None  #93 (line in Coconut source)
            if denom == 0  #94 (line in Coconut source)
            else (  #95 (line in Coconut source)
                sign * (between.x * v.y - between.y * v.x),  #96 (line in Coconut source)
                sign * (between.x * u.y - between.y * u.x),  #97 (line in Coconut source)
                sign * denom))  #98 (line in Coconut source)
    uu, uv, vv = dotted(u, u), dotted(u, v), dotted(v, v)  #101 (line in Coconut source)
    bu, bv = dotted(between, u), dotted(between, v)  #102 (line in Coconut source)
    gram = uu * vv - uv * uv  #103 (line in Coconut source)
    first = bu * vv - bv * uv  #104 (line in Coconut source)
    second = bu * uv - bv * uu  #105 (line in Coconut source)
    meets = gram != 0 and all(  #106 (line in Coconut source)
        (a * gram + b * first == c * gram + d * second  #107 (line in Coconut source)
        for a, b, c, d in zip(  #108 (line in Coconut source)
            one.anchor._coords(), u._elements(), two.anchor._coords(), v._elements())))  #109 (line in Coconut source)
    return (first, second, gram) if meets else None  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solved)  #82 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def common(one: T.Any, two: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    What two parts of lines have in common: nothing, a point, or part of a line.
    """  #118 (line in Coconut source)
    s, t = one.__span__(), two.__span__()  #119 (line in Coconut source)
    if (isScalarMultipleOf)(s.direction, t.direction):  #120 (line in Coconut source)
        return _coconut_tail_call_of(_commonOfParallel)(one, two, s, t)  #121 (line in Coconut source)
    meeting = _solved(s, t)  #122 (line in Coconut source)
    if meeting is not None and s.hasQuotient(meeting[0], meeting[2]) and t.hasQuotient(meeting[1], meeting[2]):  #125 (line in Coconut source)
        return _coconut_tail_call_of(s.at)(quotient(meeting[0], meeting[2]))  #124 (line in Coconut source)
    return _coconut_tail_call_of(NoIntersection)()  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(common)  #115 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def meet(one: T.Any, two: T.Any) -> bool:  #132 (line in Coconut source)
    """
    Whether two parts of lines have anything in common, without dividing.
    """  #135 (line in Coconut source)
    s, t = one.__span__(), two.__span__()  #136 (line in Coconut source)
    if (isScalarMultipleOf)(s.direction, t.direction):  #137 (line in Coconut source)
        return not (isinstance)(_commonOfParallel(one, two, s, t), NoIntersection)  #138 (line in Coconut source)
    meeting = _solved(s, t)  #139 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        return (meeting is not None  #141 (line in Coconut source)
            and s.hasQuotient(meeting[0], meeting[2])  #142 (line in Coconut source)
            and t.hasQuotient(meeting[1], meeting[2]))  #143 (line in Coconut source)
    else:  #141 (line in Coconut source)
        if not (meeting is not None):  #141 (line in Coconut source)
            return False  #141 (line in Coconut source)
        _coconut_tail_operand_0 = s.hasQuotient(meeting[0], meeting[2])  #142 (line in Coconut source)
        if not _coconut_tail_operand_0:  #143 (line in Coconut source)
            return _coconut_tail_operand_0  #143 (line in Coconut source)
        return _coconut_tail_call_of(t.hasQuotient)(meeting[1], meeting[2])  #143 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(meet)  #132 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _commonOfParallel(one: T.Any, two: T.Any, s: Span, t: Span) -> T.Any:  #147 (line in Coconut source)
    between = t.anchor - s.anchor  #148 (line in Coconut source)
    if not (isScalarMultipleOf)(between, s.direction):  #149 (line in Coconut source)
        return _coconut_tail_call_of(NoIntersection)()  #150 (line in Coconut source)
    size = dotted(s.direction, s.direction)  #151 (line in Coconut source)
    if size == 0:  #152 (line in Coconut source)
        return _coconut_tail_call_of(_ifOn)(s.anchor, two)  #153 (line in Coconut source)
    offset = quotient(dotted(between, s.direction), size)  #154 (line in Coconut source)
    factor = quotient(dotted(t.direction, s.direction), size)  #155 (line in Coconut source)
    a = (offset + factor * t.low, t.start)  #156 (line in Coconut source)
    b = (offset + factor * t.high, t.end)  #157 (line in Coconut source)
    low, high = (a, b) if factor > 0 else (b, a)  #158 (line in Coconut source)
    start = _later((s.low, s.start), low)  #159 (line in Coconut source)
    end = _earlier((s.high, s.end), high)  #160 (line in Coconut source)
    if start == (s.low, s.start) and end == (s.high, s.end):  #162 (line in Coconut source)
        return one  #162 (line in Coconut source)
    if start == low and end == high:  #163 (line in Coconut source)
        return two  #163 (line in Coconut source)
    return _coconut_tail_call_of(partOf)(s, start, end)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commonOfParallel)  #147 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    _End = _coconut.TypeAliasType("_End", '(_coconut.typing.Tuple[T.Any, _coconut.typing.Optional[EndPoint[T.Any]]])')  # type: _coconut.typing.TypeAlias  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    _End = _coconut_type_alias('_End', '(_coconut.typing.Tuple[T.Any, _coconut.typing.Optional[EndPoint[T.Any]]])', _coconut.globals())  #168 (line in Coconut source)



def _later(a: _End, b: _End) -> _End:  #171 (line in Coconut source)
    return (b if (b[0], _isOpen(b[1])) > (a[0], _isOpen(a[1])) else a)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_later)  #171 (line in Coconut source)


def _earlier(a: _End, b: _End) -> _End:  #176 (line in Coconut source)
    return (b if (b[0], not _isOpen(b[1])) < (a[0], not _isOpen(a[1])) else a)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_earlier)  #176 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def partOf(s: Span, start: _End, end: _End) -> T.Any:  #181 (line in Coconut source)
    """
    The part of a line between two multiples of its direction, as the type it is.
    """  #184 (line in Coconut source)
    low, high = start[0], end[0]  #185 (line in Coconut source)
    first = (Closed(s.at(low)) if (__coconut_none_coalesce_0__ := start[1]) is None else __coconut_none_coalesce_0__) if low != -_INFINITY else None  #186 (line in Coconut source)
    last = (Closed(s.at(high)) if (__coconut_none_coalesce_1__ := end[1]) is None else __coconut_none_coalesce_1__) if high != _INFINITY else None  #187 (line in Coconut source)
    if low > high or (low == high and (_isOpen(first) or _isOpen(last))):  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
        return _coconut_tail_call_of(NoIntersection)()  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
    if first is None and last is None:  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
        return Line(s.anchor, s.direction)  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
    if first is None and last is not None:  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
        return HalfLine(coreOf(last.x), vectorFromList((-x for x in s.direction._elements())))  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
    if last is None and first is not None:  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
        return HalfLine(coreOf(first.x), s.direction)  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
    if low == high:  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
        return _coconut_tail_call_of(coreOf)(first.x)  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)
    return LineSegment(first, last)  # type: ignore[union-attr, arg-type]  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partOf)  #181 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def clippedTo(one: T.Any, sides: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #203 (line in Coconut source)
    """
    The part of a part of a line that's in something closed and convex, which is described by
    points on its sides, each with a vector from there to the inside.
    """  #207 (line in Coconut source)
    s = one.__span__()  #208 (line in Coconut source)
    limits = [  #209 (line in Coconut source)
        (dotted(normal, s.direction), dotted(normal, s.anchor - p))  #210 (line in Coconut source)
        for p, normal in sides]  #211 (line in Coconut source)
    if any((slope == 0 and inside < 0 for slope, inside in limits)):  #213 (line in Coconut source)
        return _coconut_tail_call_of(NoIntersection)()  #214 (line in Coconut source)
    lows = [quotient(-inside, slope) for slope, inside in limits if slope > 0]  #215 (line in Coconut source)
    highs = [quotient(-inside, slope) for slope, inside in limits if slope < 0]  #216 (line in Coconut source)
    return _coconut_tail_call_of(within)(  #217 (line in Coconut source)
        one, max(lows) if lows else -_INFINITY, min(highs) if highs else _INFINITY)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clippedTo)  #203 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def within(one: T.Any, low: T.Any, high: T.Any) -> T.Any:  #222 (line in Coconut source)
    """
    The part of a part of a line that's between two multiples of its direction.
    """  #225 (line in Coconut source)
    s = one.__span__()  #226 (line in Coconut source)
    start = _later((s.low, s.start), (low, None))  #227 (line in Coconut source)
    end = _earlier((s.high, s.end), (high, None))  #228 (line in Coconut source)
    if start == (s.low, s.start) and end == (s.high, s.end):  #230 (line in Coconut source)
        return one  #230 (line in Coconut source)
    return _coconut_tail_call_of(partOf)(s, start, end)  #231 (line in Coconut source)


# The types.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(within)  #222 (line in Coconut source)


class Straight():  #238 (line in Coconut source)
    """
    The base class of parts of lines.
    """  #241 (line in Coconut source)
    __slots__ = ()  #242 (line in Coconut source)

    def __span__(self) -> Span:  #244 (line in Coconut source)
        raise NotImplementedError  #245 (line in Coconut source)


    def __supportingLine__(self) -> Line[T.Any]:  #247 (line in Coconut source)
        return Line(  #247 (line in Coconut source)
            self.__span__().anchor, self.__span__().direction)  #248 (line in Coconut source)


    @_coconut_tco  #251 (line in Coconut source)
    def __intersect__(self, other: T.Any) -> T.Any:  #251 (line in Coconut source)
        if (_coconut.isinstance)(other, Straight):  #253 (line in Coconut source)
            return _coconut_tail_call_of(common)(self, other)  #252 (line in Coconut source)
        if (isinstance)(other, Point):  #255 (line in Coconut source)
            return _coconut_tail_call_of(_ifOn)(other, self)  #254 (line in Coconut source)
        return None  #251 (line in Coconut source)


    @_coconut_tco  #259 (line in Coconut source)
    def __closestTo__(self, q: T.Any) -> T.Any:  #259 (line in Coconut source)
        s = self.__span__()  #260 (line in Coconut source)
        t = quotient(dotted(q - s.anchor, s.direction), dotted(s.direction, s.direction))  #261 (line in Coconut source)
        return _coconut_tail_call_of(s.at)(max(s.low, min(s.high, t)))  #262 (line in Coconut source)


    @_coconut_tco  # type: ignore[attr-defined]  #264 (line in Coconut source)
    def __transformed__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  # type: ignore[attr-defined]  #264 (line in Coconut source)
        return _coconut_tail_call_of(self.__pmap__)(func)  # type: ignore[attr-defined]  #264 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore[attr-defined]  #264 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def _ifOn(p: T.Any, part: T.Any) -> T.Any:  #267 (line in Coconut source)
    if isOn(p, part):  #267 (line in Coconut source)
        return p  #267 (line in Coconut source)
    return _coconut_tail_call_of(NoIntersection)()  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ifOn)  #267 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def isOn(p: T.Any, part: T.Any) -> bool:  #270 (line in Coconut source)
    """
    Whether a point is on part of a line.
    """  #273 (line in Coconut source)
    s = part.__span__()  #274 (line in Coconut source)
    v, u = s.direction, coreOf(p) - s.anchor  #275 (line in Coconut source)
    if not any(v._elements()):  #276 (line in Coconut source)
        return not any(u._elements())  #276 (line in Coconut source)
    if TYPE_CHECKING:  #276 (line in Coconut source)
        return (u.x * v.y == u.y * v.x  #277 (line in Coconut source)
            if len(v._elements()) == 2  #278 (line in Coconut source)
            else isScalarMultipleOf(u, v)  #279 (line in Coconut source)
            ) and s.hasQuotient(dotted(u, v), dotted(v, v))  #280 (line in Coconut source)
    else:  #278 (line in Coconut source)
        if len(v._elements()) == 2:  #278 (line in Coconut source)
            _coconut_tail_operand_1 = u.x * v.y == u.y * v.x  #277 (line in Coconut source)
            if not _coconut_tail_operand_1:  #277 (line in Coconut source)
                return _coconut_tail_operand_1  #277 (line in Coconut source)
        else:  #279 (line in Coconut source)
            _coconut_tail_operand_1 = isScalarMultipleOf(u, v)  #279 (line in Coconut source)
            if not _coconut_tail_operand_1:  #279 (line in Coconut source)
                return _coconut_tail_operand_1  #279 (line in Coconut source)
        return _coconut_tail_call_of(s.hasQuotient)(dotted(u, v), dotted(v, v))  #280 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isOn)  #270 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #283 (line in Coconut source)
if TYPE_CHECKING:  #283 (line in Coconut source)
    class _coconut_data_fields_Line(_coconut.typing.Tuple['Point[_coconut_typevar_A_0]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #283 (line in Coconut source)
        __match_args__ = ('anchorPoint', 'direction')  #283 (line in Coconut source)
        def __new__(cls, anchorPoint: 'Point[_coconut_typevar_A_0]', direction: 'T.Any'):  #283 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #283 (line in Coconut source)
        @_coconut.property  #283 (line in Coconut source)
        def anchorPoint(self) -> 'Point[_coconut_typevar_A_0]':  #283 (line in Coconut source)
            raise _coconut.NotImplementedError()  #283 (line in Coconut source)
        @_coconut.property  #283 (line in Coconut source)
        def direction(self) -> 'T.Any':  #283 (line in Coconut source)
            raise _coconut.NotImplementedError()  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    class _coconut_data_fields_Line(_coconut.NamedTuple("Line", [("anchorPoint", 'Point[_coconut_typevar_A_0]'), ("direction", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #283 (line in Coconut source)
        __slots__ = ()  #283 (line in Coconut source)
class Line(_coconut_data_fields_Line[_coconut_typevar_A_0], Straight, _coconut.typing.Generic[_coconut_typevar_A_0]):  #283 (line in Coconut source)
    """
    data Line d r = Line { _anchorPoint :: Point d r, _direction :: Vector d r }
    -- a line, through a point and in a direction. Lines are equal if all of their points
    -- are the same.
    """  #288 (line in Coconut source)

    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('anchorPoint', 'direction')  #283 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #283 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #283 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        anchorPoint: Point[_coconut_typevar_A_0]  #283 (line in Coconut source)
        direction: T.Any  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anchorPoint, direction,) = _coconut.data_field_getters(2)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #283 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #283 (line in Coconut source)
        __iter_getitem__ = None  #283 (line in Coconut source)

    def __span__(self) -> Span:  #290 (line in Coconut source)
        return Span(self.anchorPoint, self.direction)  #290 (line in Coconut source)


    def __supportingLine__(self) -> Line[T.Any]:  #292 (line in Coconut source)
        return self  #292 (line in Coconut source)


    @_coconut_tco  #294 (line in Coconut source)
    def __pmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Line[T.Any]:  #294 (line in Coconut source)
        return _coconut_tail_call_of(lineThrough)(  #294 (line in Coconut source)
            func(self.anchorPoint), func(_moved(self.anchorPoint, self.direction, 1)))  #295 (line in Coconut source)


    @_coconut_tco  #298 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #298 (line in Coconut source)
        if TYPE_CHECKING:  #298 (line in Coconut source)
            return ((_coconut.isinstance)(other, Line)  #299 (line in Coconut source)
                and isScalarMultipleOf(self.direction, other.direction)  #300 (line in Coconut source)
                and isOn(self.anchorPoint, other))  #301 (line in Coconut source)
        else:  #299 (line in Coconut source)
            _coconut_tail_operand_2 = (_coconut.isinstance)(other, Line)  #299 (line in Coconut source)
            if not _coconut_tail_operand_2:  #300 (line in Coconut source)
                return _coconut_tail_operand_2  #300 (line in Coconut source)
            _coconut_tail_operand_2 = isScalarMultipleOf(self.direction, other.direction)  #300 (line in Coconut source)
            if not _coconut_tail_operand_2:  #301 (line in Coconut source)
                return _coconut_tail_operand_2  #301 (line in Coconut source)
            return _coconut_tail_call_of(isOn)(self.anchorPoint, other)  #301 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #304 (line in Coconut source)
        return not self == other  #304 (line in Coconut source)


    def __hash__(self) -> int:  #306 (line in Coconut source)
        v = self.direction._elements()  #307 (line in Coconut source)
        i = [j for j, x in enumerate(v) if x != 0][0]  #308 (line in Coconut source)
        start = _moved(  #309 (line in Coconut source)
            self.anchorPoint,  #310 (line in Coconut source)
            self.direction,  #311 (line in Coconut source)
            quotient(-self.anchorPoint._coords()[i], v[i]))  #312 (line in Coconut source)
        return hash((start, *(quotient(x, v[i]) for x in v)))  #314 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anchorPoint', 'direction'))  #314 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #317 (line in Coconut source)
if TYPE_CHECKING:  #317 (line in Coconut source)
    class _coconut_data_fields_HalfLine(_coconut.typing.Tuple['Point[_coconut_typevar_A_1]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #317 (line in Coconut source)
        __match_args__ = ('startPoint', 'halfLineDirection')  #317 (line in Coconut source)
        def __new__(cls, startPoint: 'Point[_coconut_typevar_A_1]', halfLineDirection: 'T.Any'):  #317 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #317 (line in Coconut source)
        @_coconut.property  #317 (line in Coconut source)
        def startPoint(self) -> 'Point[_coconut_typevar_A_1]':  #317 (line in Coconut source)
            raise _coconut.NotImplementedError()  #317 (line in Coconut source)
        @_coconut.property  #317 (line in Coconut source)
        def halfLineDirection(self) -> 'T.Any':  #317 (line in Coconut source)
            raise _coconut.NotImplementedError()  #317 (line in Coconut source)
else:  #317 (line in Coconut source)
    class _coconut_data_fields_HalfLine(_coconut.NamedTuple("HalfLine", [("startPoint", 'Point[_coconut_typevar_A_1]'), ("halfLineDirection", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #317 (line in Coconut source)
        __slots__ = ()  #317 (line in Coconut source)
class HalfLine(_coconut_data_fields_HalfLine[_coconut_typevar_A_1], Straight, _coconut.typing.Generic[_coconut_typevar_A_1]):  #317 (line in Coconut source)
    """
    data HalfLine d r = HalfLine { _startPoint :: Point d r, _halfLineDirection :: Vector d r }
    """  #320 (line in Coconut source)

    __slots__ = ()  #317 (line in Coconut source)
    _coconut_is_data = True  #317 (line in Coconut source)
    __match_args__ = ('startPoint', 'halfLineDirection')  #317 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #317 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #317 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #317 (line in Coconut source)
    if not TYPE_CHECKING:  #317 (line in Coconut source)
        startPoint: Point[_coconut_typevar_A_1]  #317 (line in Coconut source)
        halfLineDirection: T.Any  #317 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #317 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #317 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #317 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #317 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #317 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #317 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (startPoint, halfLineDirection,) = _coconut.data_field_getters(2)  #317 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #317 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #317 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #317 (line in Coconut source)
        __iter_getitem__ = None  #317 (line in Coconut source)

    def __span__(self) -> Span:  #322 (line in Coconut source)
        return Span(  #322 (line in Coconut source)
            self.startPoint, self.halfLineDirection, 0, _INFINITY, None, None)  #323 (line in Coconut source)


    def __pmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> HalfLine[T.Any]:  #326 (line in Coconut source)
        start = func(self.startPoint)  #327 (line in Coconut source)
        return HalfLine(  #328 (line in Coconut source)
            start, func(_moved(self.startPoint, self.halfLineDirection, 1)) - start)  #329 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #332 (line in Coconut source)
        return ((_coconut.isinstance)(other, HalfLine)  #333 (line in Coconut source)
            and self.startPoint == other.startPoint  #334 (line in Coconut source)
            and isScalarMultipleOf(self.halfLineDirection, other.halfLineDirection)  #335 (line in Coconut source)
            and dotted(self.halfLineDirection, other.halfLineDirection) > 0)  #336 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #339 (line in Coconut source)
        return not self == other  #339 (line in Coconut source)


    def __hash__(self) -> int:  #341 (line in Coconut source)
        return hash((HalfLine, self.startPoint))  #341 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('startPoint', 'halfLineDirection'))  #341 (line in Coconut source)

class LineSegment(_coconut.NamedTuple("LineSegment", [("startPoint", 'EndPoint[T.Any]'), ("endPoint", 'EndPoint[T.Any]')]), Straight):  #344 (line in Coconut source)
    """
    data LineSegment d p r = LineSegment (EndPoint (Point d r :+ p)) (EndPoint (Point d r :+ p))
    -- a line segment, each of whose ends is part of it, or isn't
    """  #348 (line in Coconut source)

    __slots__ = ()  #344 (line in Coconut source)
    _coconut_is_data = True  #344 (line in Coconut source)
    __match_args__ = ('startPoint', 'endPoint')  #344 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #344 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #344 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #344 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #344 (line in Coconut source)
    def __eq__(self, other):  #344 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #344 (line in Coconut source)
    def __hash__(self):  #344 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #344 (line in Coconut source)
    if not TYPE_CHECKING:  #344 (line in Coconut source)
        startPoint: EndPoint[T.Any]  #344 (line in Coconut source)
        endPoint: EndPoint[T.Any]  #344 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #344 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #344 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #344 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #344 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (startPoint, endPoint,) = _coconut.data_field_getters(2)  #344 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #344 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #344 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #344 (line in Coconut source)
        __iter_getitem__ = None  #344 (line in Coconut source)

    @property  #350 (line in Coconut source)
    def start(self) -> T.Any:  #351 (line in Coconut source)
        return self.startPoint.x  #351 (line in Coconut source)


    @property  #353 (line in Coconut source)
    def end(self) -> T.Any:  #354 (line in Coconut source)
        return self.endPoint.x  #354 (line in Coconut source)


    def __span__(self) -> Span:  #356 (line in Coconut source)
        start = coreOf(self.startPoint.x)  #357 (line in Coconut source)
        return Span(  #358 (line in Coconut source)
            start, coreOf(self.endPoint.x) - start, 0, 1, self.startPoint, self.endPoint)  #359 (line in Coconut source)


    def __pmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> LineSegment:  #362 (line in Coconut source)
        return LineSegment(  #362 (line in Coconut source)
            self.startPoint.__fmap__(_coconut_partial(overCore, func)),  #363 (line in Coconut source)
            self.endPoint.__fmap__(_coconut_partial(overCore, func)))  #364 (line in Coconut source)


    def __boundingPoints__(self) -> _coconut.typing.Iterable[T.Any]:  #367 (line in Coconut source)
        return [self.start, self.end]  #367 (line in Coconut source)


    @_coconut_tco  #369 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #369 (line in Coconut source)
        _coconut_where_kinds_0 = (isOpen(self.startPoint), isOpen(self.endPoint))  #376 (line in Coconut source)
        _coconut_where_name_0, _coconut_where_start_0, _coconut_where_end_0 = (  #377 (line in Coconut source)
            ("ClosedLineSegment ", self.start, self.end)  #378 (line in Coconut source)
            if _coconut_where_kinds_0 == (False, False)  #379 (line in Coconut source)
            else ("OpenLineSegment ", self.start, self.end)  #380 (line in Coconut source)
            if _coconut_where_kinds_0 == (True, True)  #381 (line in Coconut source)
            else ("LineSegment ", self.startPoint, self.endPoint))  #382 (line in Coconut source)

        return _coconut_tail_call_of(showParen)(  #369 (line in Coconut source)
            d > 10,  #370 (line in Coconut source)
            _coconut_base_compose(showsPrec(11, _coconut_where_end_0),  #372 (line in Coconut source)
            (showString(" "), 0, False),  #373 (line in Coconut source)
            (showsPrec(11, _coconut_where_start_0), 0, False),  #374 (line in Coconut source)
            (showString(_coconut_where_name_0), 0, False)))  #371 (line in Coconut source)


    def __repr__(self) -> str:  #385 (line in Coconut source)
        return (f"ClosedLineSegment({self.start!r}, {self.end!r})"  #386 (line in Coconut source)
            if isClosed(self.startPoint) and isClosed(self.endPoint)  #387 (line in Coconut source)
            else f"OpenLineSegment({self.start!r}, {self.end!r})"  #388 (line in Coconut source)
            if isOpen(self.startPoint) and isOpen(self.endPoint)  #389 (line in Coconut source)
            else f"LineSegment({self.startPoint!r}, {self.endPoint!r})")  #390 (line in Coconut source)


    # Lines.



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('startPoint', 'endPoint'))  #385 (line in Coconut source)

def lineThrough(p: T.Any, q: T.Any) -> Line[T.Any]:  #397 (line in Coconut source)
    """
    lineThrough :: (Num r, Arity d) => Point d r -> Point d r -> Line d r
    """  #400 (line in Coconut source)
    return Line(coreOf(p), coreOf(q) - coreOf(p))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineThrough)  #397 (line in Coconut source)


def verticalLine(x: T.Any) -> Line[T.Any]:  #404 (line in Coconut source)
    """
    verticalLine :: Num r => r -> Line 2 r
    -- the line of all points with an x
    """  #408 (line in Coconut source)
    return Line(Point2(x, 0), V2(0, 1))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(verticalLine)  #404 (line in Coconut source)


def horizontalLine(y: T.Any) -> Line[T.Any]:  #412 (line in Coconut source)
    """
    horizontalLine :: Num r => r -> Line 2 r
    """  #415 (line in Coconut source)
    return Line(Point2(0, y), V2(1, 0))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(horizontalLine)  #412 (line in Coconut source)


def perpendicularTo(l: Line[T.Any]) -> Line[T.Any]:  #419 (line in Coconut source)
    """
    perpendicularTo :: Num r => Line 2 r -> Line 2 r
    -- the line turned counterclockwise around its anchor
    """  #423 (line in Coconut source)
    return Line(l.anchorPoint, V2(-l.direction.y, l.direction.x))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perpendicularTo)  #419 (line in Coconut source)


def isPerpendicularTo(v: T.Any, l: Line[T.Any]) -> bool:  #427 (line in Coconut source)
    """
    isPerpendicularTo :: (Num r, Eq r) => Vector 2 r -> Line 2 r -> Bool
    """  #430 (line in Coconut source)
    return dotted(v, l.direction) == 0  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPerpendicularTo)  #427 (line in Coconut source)


def isIdenticalTo(l: Line[T.Any], m: Line[T.Any]) -> bool:  #434 (line in Coconut source)
    """
    isIdenticalTo :: (Eq r, Arity d) => Line d r -> Line d r -> Bool
    -- whether lines have the same anchors and directions, too
    """  #438 (line in Coconut source)
    return (l.anchorPoint, l.direction) == (m.anchorPoint, m.direction)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIdenticalTo)  #434 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def isParallelTo(l: Line[T.Any], m: Line[T.Any]) -> bool:  #442 (line in Coconut source)
    """
    isParallelTo :: (Eq r, Fractional r, Arity d) => Line d r -> Line d r -> Bool
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(isScalarMultipleOf)(l.direction, m.direction)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isParallelTo)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def onLine(p: T.Any, l: Line[T.Any]) -> bool:  #449 (line in Coconut source)
    """
    onLine :: (Eq r, Fractional r, Arity d) => Point d r -> Line d r -> Bool
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(isOn)(p, l)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onLine)  #449 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def pointAt(t: T.Any, l: Line[T.Any]) -> T.Any:  #456 (line in Coconut source)
    """
    pointAt :: (Num r, Arity d) => r -> Line d r -> Point d r
    -- the anchor plus that many times the direction
    """  #460 (line in Coconut source)
    return _coconut_tail_call_of(_moved)(l.anchorPoint, l.direction, t)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointAt)  #456 (line in Coconut source)


@_coconut_tco  #464 (line in Coconut source)
def toOffset(p: T.Any, l: Line[T.Any]) -> Maybe[T.Any]:  #464 (line in Coconut source)
    """
    toOffset :: (Eq r, Fractional r, Arity d) => Point d r -> Line d r -> Maybe r
    -- the opposite of pointAt, for a point on the line
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(scalarMultiple)(coreOf(p) - l.anchorPoint, l.direction)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOffset)  #464 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def toOffset_(p: T.Any, l: Line[T.Any]) -> T.Any:  #472 (line in Coconut source)
    """
    toOffset' :: (Eq r, Fractional r, Arity d) => Point d r -> Line d r -> r
    -- for any point, the offset of the closest one on the line
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(quotient)(  #477 (line in Coconut source)
        dotted(coreOf(p) - l.anchorPoint, l.direction), dotted(l.direction, l.direction))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toOffset_)  #472 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def supportingLine(x: T.Any) -> Line[T.Any]:  #482 (line in Coconut source)
    """
    supportingLine :: HasSupportingLine t => t -> Line (Dimension t) (NumType t)
    -- the line that a half line, a line segment, or a two-dimensional HyperPlane is on
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(x.__supportingLine__)()  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(supportingLine)  #482 (line in Coconut source)


def fromLinearFunction(a: T.Any, b: T.Any) -> Line[T.Any]:  #490 (line in Coconut source)
    """
    fromLinearFunction :: Num r => r -> r -> Line 2 r
    -- the line where y = a * x + b
    """  #494 (line in Coconut source)
    return Line(Point2(0, b), V2(1, a))  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLinearFunction)  #490 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def toLinearFunction(l: Line[T.Any]) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #498 (line in Coconut source)
    """
    toLinearFunction :: (Fractional r, Ord r) => Line 2 r -> Maybe (r, r)
    -- the a and b of y = a * x + b, if the line isn't vertical
    """  #502 (line in Coconut source)
    _coconut_where_a_0 = quotient(l.direction.y, l.direction.x) if l.direction.x != 0 else 0  #504 (line in Coconut source)


    if l.direction.x != 0:  # type: ignore[attr-defined]  #503 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_a_0, simplified(l.anchorPoint.y - _coconut_where_a_0 * l.anchorPoint.x)))  # type: ignore[attr-defined]  #503 (line in Coconut source)
    return nothing  # type: ignore[attr-defined]  #503 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLinearFunction)  #498 (line in Coconut source)


@deriving(Ord, Read)  #507 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SideTest'))  #508 (line in Coconut source)
class _coconut_union_SideTest(_coconut.union_base):  #508 (line in Coconut source)
    """
    data SideTest = LeftSide | OnLine | RightSide
    """  #511 (line in Coconut source)
    __slots__ = ()  #508 (line in Coconut source)
    if TYPE_CHECKING:  #508 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LeftSide], _coconut.typing.Type[OnLine], _coconut.typing.Type[RightSide]], ...]]'  #508 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SideTest]]'  #508 (line in Coconut source)
    else:  #508 (line in Coconut source)
        _coconut_union_variants = ('LeftSide', 'OnLine', 'RightSide')  #508 (line in Coconut source)
class LeftSide(_coconut_union_SideTest, _coconut.collections.namedtuple("LeftSide", ()), _coconut.union_variant):  #512 (line in Coconut source)
    __slots__ = ()  #512 (line in Coconut source)
    _coconut_is_data = True  #512 (line in Coconut source)
    __match_args__ = ()  #512 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #512 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #512 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #512 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #512 (line in Coconut source)
    def __eq__(self, other):  #512 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #512 (line in Coconut source)
    def __hash__(self):  #512 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #512 (line in Coconut source)
    if not TYPE_CHECKING:  #512 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #512 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #512 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #512 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #512 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #512 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #512 (line in Coconut source)

class OnLine(_coconut_union_SideTest, _coconut.collections.namedtuple("OnLine", ()), _coconut.union_variant):  #513 (line in Coconut source)
    __slots__ = ()  #513 (line in Coconut source)
    _coconut_is_data = True  #513 (line in Coconut source)
    __match_args__ = ()  #513 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #513 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #513 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #513 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #513 (line in Coconut source)
    def __eq__(self, other):  #513 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #513 (line in Coconut source)
    def __hash__(self):  #513 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #513 (line in Coconut source)
    if not TYPE_CHECKING:  #513 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #513 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #513 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #513 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #513 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #513 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #513 (line in Coconut source)

class RightSide(_coconut_union_SideTest, _coconut.collections.namedtuple("RightSide", ()), _coconut.union_variant):  #514 (line in Coconut source)
    __slots__ = ()  #514 (line in Coconut source)
    _coconut_is_data = True  #514 (line in Coconut source)
    __match_args__ = ()  #514 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #514 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #514 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #514 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #514 (line in Coconut source)
    def __eq__(self, other):  #514 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #514 (line in Coconut source)
    def __hash__(self):  #514 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #514 (line in Coconut source)
    if not TYPE_CHECKING:  #514 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #514 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #514 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #514 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #514 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #514 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #514 (line in Coconut source)



if TYPE_CHECKING:  #508 (line in Coconut source)
    SideTest: _coconut.typing.TypeAlias = LeftSide | OnLine | RightSide  #508 (line in Coconut source)
else:  #508 (line in Coconut source)
    _coconut_union_SideTest.__union_variants__ = (LeftSide, OnLine, RightSide)  #508 (line in Coconut source)
    _coconut_union_SideTest.__union__ = _coconut_union_SideTest  #508 (line in Coconut source)
    SideTest = _coconut_union_SideTest  #508 (line in Coconut source)

@deriving(Ord, Read)  #517 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SideTestUpDown'))  #518 (line in Coconut source)
class _coconut_union_SideTestUpDown(_coconut.union_base):  #518 (line in Coconut source)
    """
    data SideTestUpDown = Below | On | Above
    """  #521 (line in Coconut source)
    __slots__ = ()  #518 (line in Coconut source)
    if TYPE_CHECKING:  #518 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Below], _coconut.typing.Type[On], _coconut.typing.Type[Above]], ...]]'  #518 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SideTestUpDown]]'  #518 (line in Coconut source)
    else:  #518 (line in Coconut source)
        _coconut_union_variants = ('Below', 'On', 'Above')  #518 (line in Coconut source)
class Below(_coconut_union_SideTestUpDown, _coconut.collections.namedtuple("Below", ()), _coconut.union_variant):  #522 (line in Coconut source)
    __slots__ = ()  #522 (line in Coconut source)
    _coconut_is_data = True  #522 (line in Coconut source)
    __match_args__ = ()  #522 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #522 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #522 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #522 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #522 (line in Coconut source)
    def __eq__(self, other):  #522 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #522 (line in Coconut source)
    def __hash__(self):  #522 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #522 (line in Coconut source)
    if not TYPE_CHECKING:  #522 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #522 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #522 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #522 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #522 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #522 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #522 (line in Coconut source)

class On(_coconut_union_SideTestUpDown, _coconut.collections.namedtuple("On", ()), _coconut.union_variant):  #523 (line in Coconut source)
    __slots__ = ()  #523 (line in Coconut source)
    _coconut_is_data = True  #523 (line in Coconut source)
    __match_args__ = ()  #523 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #523 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #523 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #523 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #523 (line in Coconut source)
    def __eq__(self, other):  #523 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #523 (line in Coconut source)
    def __hash__(self):  #523 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #523 (line in Coconut source)
    if not TYPE_CHECKING:  #523 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #523 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #523 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #523 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #523 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #523 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #523 (line in Coconut source)

class Above(_coconut_union_SideTestUpDown, _coconut.collections.namedtuple("Above", ()), _coconut.union_variant):  #524 (line in Coconut source)
    __slots__ = ()  #524 (line in Coconut source)
    _coconut_is_data = True  #524 (line in Coconut source)
    __match_args__ = ()  #524 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #524 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #524 (line in Coconut source)
    def __eq__(self, other):  #524 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #524 (line in Coconut source)
    def __hash__(self):  #524 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #524 (line in Coconut source)
    if not TYPE_CHECKING:  #524 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #524 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #524 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #524 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #524 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #524 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #524 (line in Coconut source)



if TYPE_CHECKING:  #518 (line in Coconut source)
    SideTestUpDown: _coconut.typing.TypeAlias = Below | On | Above  #518 (line in Coconut source)
else:  #518 (line in Coconut source)
    _coconut_union_SideTestUpDown.__union_variants__ = (Below, On, Above)  #518 (line in Coconut source)
    _coconut_union_SideTestUpDown.__union__ = _coconut_union_SideTestUpDown  #518 (line in Coconut source)
    SideTestUpDown = _coconut_union_SideTestUpDown  #518 (line in Coconut source)

def _sideOf(p: T.Any, l: Line[T.Any]) -> T.Any:  #527 (line in Coconut source)
    u = coreOf(p) - l.anchorPoint  #528 (line in Coconut source)
    return l.direction.x * u.y - l.direction.y * u.x  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sideOf)  #527 (line in Coconut source)


def onSide(p: T.Any, l: Line[T.Any]) -> SideTest:  #532 (line in Coconut source)
    """
    onSide :: (Ord r, Num r) => Point 2 r -> Line 2 r -> SideTest
    -- which side a point is on, for someone looking in the line's direction
    """  #536 (line in Coconut source)
    _coconut_where_side_0 = _sideOf(p, l)  #538 (line in Coconut source)


    return (LeftSide() if _coconut_where_side_0 > 0 else RightSide() if _coconut_where_side_0 < 0 else OnLine())  #537 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(onSide)  #532 (line in Coconut source)


def onSideUpDown(p: T.Any, x: T.Any) -> SideTestUpDown:  #541 (line in Coconut source)
    """
    onSideUpDown :: (OnSideUpDownTest t, d ~ Dimension t, r ~ NumType t, Ord r, Num r) => Point d r -> t -> SideTestUpDown
    -- whether a point is above a line, whatever its direction, or a plane (on the side that
    -- its normal points to). What's to the right of a vertical line counts as above it
    """  #546 (line in Coconut source)
    _coconut_where_side_1 = (  #548 (line in Coconut source)
        x.__upDown__(coreOf(p)) if not (_coconut.isinstance)(x, Line) else _upDown(coreOf(p), x))  #549 (line in Coconut source)


    return (Above() if _coconut_where_side_1 > 0 else Below() if _coconut_where_side_1 < 0 else On())  #547 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(onSideUpDown)  #541 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def _upDown(p: T.Any, l: Line[T.Any]) -> T.Any:  #553 (line in Coconut source)
    if l.direction.x > 0 or (l.direction.x == 0 and l.direction.y < 0):  #555 (line in Coconut source)
        return _coconut_tail_call_of(_sideOf)(p, l)  #555 (line in Coconut source)
    return -_sideOf(p, l)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_upDown)  #553 (line in Coconut source)


def liesAbove(p: T.Any, l: Line[T.Any]) -> bool:  #560 (line in Coconut source)
    """
    liesAbove :: (Ord r, Num r) => Point 2 r -> Line 2 r -> Bool
    """  #563 (line in Coconut source)
    return _upDown(coreOf(p), l) > 0  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liesAbove)  #560 (line in Coconut source)


def liesBelow(p: T.Any, l: Line[T.Any]) -> bool:  #567 (line in Coconut source)
    """
    liesBelow :: (Ord r, Num r) => Point 2 r -> Line 2 r -> Bool
    """  #570 (line in Coconut source)
    return _upDown(coreOf(p), l) < 0  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liesBelow)  #567 (line in Coconut source)


def bisector(p: T.Any, q: T.Any) -> Line[T.Any]:  #574 (line in Coconut source)
    """
    bisector :: Fractional r => Point 2 r -> Point 2 r -> Line 2 r
    -- the line of the points that are as far from p as they are from q. Its left side is
    -- p's side
    """  #579 (line in Coconut source)
    _coconut_where_a_1 = coreOf(p)  #583 (line in Coconut source)
    _coconut_where_b_0 = coreOf(q)  #584 (line in Coconut source)


    return Line(  #580 (line in Coconut source)
        Point2(quotient(_coconut_where_a_1.x + _coconut_where_b_0.x, 2), quotient(_coconut_where_a_1.y + _coconut_where_b_0.y, 2)), V2(_coconut_where_a_1.y - _coconut_where_b_0.y, _coconut_where_b_0.x - _coconut_where_a_1.x))  #581 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bisector)  #574 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def cmpSlope(l: Line[T.Any], m: Line[T.Any]) -> Ordering:  #587 (line in Coconut source)
    """
    cmpSlope :: (Num r, Ord r) => Line 2 r -> Line 2 r -> Ordering
    -- which line is steeper, where vertical ones are the steepest
    """  #591 (line in Coconut source)
    _coconut_where_u_0 = _rightward(l.direction)  #593 (line in Coconut source)
    _coconut_where_v_0 = _rightward(m.direction)  #594 (line in Coconut source)
    _coconut_where_side_2 = _coconut_where_u_0.x * _coconut_where_v_0.y - _coconut_where_u_0.y * _coconut_where_v_0.x  #595 (line in Coconut source)


    if _coconut_where_side_2 > 0:  #592 (line in Coconut source)
        return _coconut_tail_call_of(LT)()  #592 (line in Coconut source)
    if _coconut_where_side_2 < 0:  #592 (line in Coconut source)
        return _coconut_tail_call_of(GT)()  #592 (line in Coconut source)
    return _coconut_tail_call_of(EQ)()  #592 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmpSlope)  #587 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def _rightward(v: T.Any) -> T.Any:  #598 (line in Coconut source)
    if v.x > 0 or (v.x == 0 and v.y >= 0):  #599 (line in Coconut source)
        return v  #599 (line in Coconut source)
    return _coconut_tail_call_of(V2)(-v.x, -v.y)  #599 (line in Coconut source)


# Distances.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rightward)  #598 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def pointClosestTo(q: T.Any, x: T.Any) -> T.Any:  #606 (line in Coconut source)
    """
    pointClosestTo :: HasSquaredEuclideanDistance g => Point (Dimension g) (NumType g) -> g -> Point (Dimension g) (NumType g)
    -- the point of something that's closest to another point
    """  #610 (line in Coconut source)
    if (isinstance)(coreOf(x), Point):  #611 (line in Coconut source)
        return x  #611 (line in Coconut source)
    return _coconut_tail_call_of(x.__closestTo__)(coreOf(q))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointClosestTo)  #606 (line in Coconut source)


def pointClosestToWithDistance(q: T.Any, x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #614 (line in Coconut source)
    """
    pointClosestToWithDistance :: HasSquaredEuclideanDistance g => Point (Dimension g) (NumType g) -> g -> (Point (Dimension g) (NumType g), NumType g)
    -- the closest point, and the square of the distance to it
    """  #618 (line in Coconut source)
    _coconut_where_closest_0 = pointClosestTo(q, x)  #620 (line in Coconut source)


    return (_coconut_where_closest_0, squaredEuclideanDist(_coconut_where_closest_0, q))  #619 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pointClosestToWithDistance)  #614 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def squaredEuclideanDistTo(q: T.Any, x: T.Any) -> T.Any:  #623 (line in Coconut source)
    """
    squaredEuclideanDistTo :: HasSquaredEuclideanDistance g => Point (Dimension g) (NumType g) -> g -> NumType g
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(squaredEuclideanDist)(pointClosestTo(q, x), q)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(squaredEuclideanDistTo)  #623 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def sqDistanceTo(p: T.Any, l: Line[T.Any]) -> T.Any:  #630 (line in Coconut source)
    """
    sqDistanceTo :: (Fractional r, Arity d) => Point d r -> Line d r -> r
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(squaredEuclideanDistTo)(p, l)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqDistanceTo)  #630 (line in Coconut source)


def sqDistanceToArg(p: T.Any, l: Line[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #637 (line in Coconut source)
    """
    sqDistanceToArg :: (Fractional r, Arity d) => Point d r -> Line d r -> (r, Point d r)
    """  #640 (line in Coconut source)
    _coconut_where_found_0 = pointClosestToWithDistance(p, l)  #642 (line in Coconut source)


    # Half lines.


    return (_coconut_where_found_0[1], _coconut_where_found_0[0])  #641 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqDistanceToArg)  #637 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def onHalfLine(p: T.Any, h: HalfLine[T.Any]) -> bool:  #648 (line in Coconut source)
    """
    onHalfLine :: (Ord r, Fractional r, Arity d) => Point d r -> HalfLine d r -> Bool
    """  #651 (line in Coconut source)
    return _coconut_tail_call_of(isOn)(p, h)  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onHalfLine)  #648 (line in Coconut source)


def toHalfLine(s: LineSegment) -> HalfLine[T.Any]:  #655 (line in Coconut source)
    """
    toHalfLine :: (Num r, Arity d) => LineSegment d p r -> HalfLine d r
    -- the half line that goes on past the end of a line segment
    """  #659 (line in Coconut source)
    return HalfLine(coreOf(s.start), coreOf(s.end) - coreOf(s.start))  #660 (line in Coconut source)


# Line segments.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toHalfLine)  #655 (line in Coconut source)


def ClosedLineSegment(p: T.Any, q: T.Any) -> LineSegment:  #666 (line in Coconut source)
    """
    pattern ClosedLineSegment :: Point d r :+ p -> Point d r :+ p -> LineSegment d p r
    """  #669 (line in Coconut source)
    return LineSegment(Closed(p), Closed(q))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ClosedLineSegment)  #666 (line in Coconut source)


def OpenLineSegment(p: T.Any, q: T.Any) -> LineSegment:  #673 (line in Coconut source)
    """
    pattern OpenLineSegment :: Point d r :+ p -> Point d r :+ p -> LineSegment d p r
    """  #676 (line in Coconut source)
    return LineSegment(Open(p), Open(q))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(OpenLineSegment)  #673 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def validSegment(u: EndPoint[T.Any], v: EndPoint[T.Any]) -> Maybe[LineSegment]:  #680 (line in Coconut source)
    """
    validSegment :: (Eq r, Arity d) => EndPoint (Point d r :+ p) -> EndPoint (Point d r :+ p) -> Maybe (LineSegment d p r)
    -- a line segment, if its ends aren't the same
    """  #684 (line in Coconut source)
    if coreOf(u.x) != coreOf(v.x):  #685 (line in Coconut source)
        return _coconut_tail_call_of(Just)(LineSegment(u, v))  #685 (line in Coconut source)
    return nothing  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validSegment)  #680 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def toClosedSegment(s: LineSegment) -> LineSegment:  #688 (line in Coconut source)
    """
    toClosedSegment :: LineSegment d p r -> LineSegment d p r
    """  #691 (line in Coconut source)
    return _coconut_tail_call_of(ClosedLineSegment)(s.start, s.end)  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toClosedSegment)  #688 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def toLineSegment(l: Line[T.Any]) -> LineSegment:  #695 (line in Coconut source)
    """
    toLineSegment :: (Monoid p, Num r, Arity d) => Line d r -> LineSegment d p r
    -- from a line's anchor, as long as its direction
    """  #699 (line in Coconut source)
    return _coconut_tail_call_of(ClosedLineSegment)(l.anchorPoint, pointAt(1, l))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLineSegment)  #695 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def onSegment(p: T.Any, s: LineSegment) -> bool:  #703 (line in Coconut source)
    """
    onSegment :: (Ord r, Fractional r, Arity d) => Point d r -> LineSegment d p r -> Bool
    """  #706 (line in Coconut source)
    return _coconut_tail_call_of(isOn)(p, s)  #707 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onSegment)  #703 (line in Coconut source)


def orderedEndPoints(s: LineSegment) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #710 (line in Coconut source)
    """
    orderedEndPoints :: Ord r => LineSegment 2 p r -> (Point 2 r :+ p, Point 2 r :+ p)
    -- the end that's more to the left first, or the lower one
    """  #714 (line in Coconut source)
    return (s.start, s.end) if coreOf(s.start) <= coreOf(s.end) else (s.end, s.start)  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderedEndPoints)  #710 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def segmentLength(s: LineSegment) -> T.Any:  #718 (line in Coconut source)
    """
    segmentLength :: (Arity d, Floating r) => LineSegment d p r -> r
    """  #721 (line in Coconut source)
    return _coconut_tail_call_of(sqrt)(sqSegmentLength(s))  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(segmentLength)  #718 (line in Coconut source)


@_coconut_tco  #725 (line in Coconut source)
def sqSegmentLength(s: LineSegment) -> T.Any:  #725 (line in Coconut source)
    """
    sqSegmentLength :: (Arity d, Num r) => LineSegment d p r -> r
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of(squaredEuclideanDist)(s.start, s.end)  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqSegmentLength)  #725 (line in Coconut source)


@_coconut_tco  #732 (line in Coconut source)
def sqDistanceToSeg(p: T.Any, s: LineSegment) -> T.Any:  #732 (line in Coconut source)
    """
    sqDistanceToSeg :: (Arity d, Fractional r, Ord r) => Point d r -> LineSegment d p r -> r
    """  #735 (line in Coconut source)
    return _coconut_tail_call_of(squaredEuclideanDistTo)(p, s)  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqDistanceToSeg)  #732 (line in Coconut source)


def sqDistanceToSegArg(p: T.Any, s: LineSegment) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #739 (line in Coconut source)
    """
    sqDistanceToSegArg :: (Arity d, Fractional r, Ord r) => Point d r -> LineSegment d p r -> (r, Point d r)
    -- the square of the distance to a line segment, and where it's closest, as if it were
    -- closed
    """  #744 (line in Coconut source)
    _coconut_where_found_1 = pointClosestToWithDistance(p, s)  #746 (line in Coconut source)


    return (_coconut_where_found_1[1], _coconut_where_found_1[0])  #745 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sqDistanceToSegArg)  #739 (line in Coconut source)


def flipSegment(s: LineSegment) -> LineSegment:  #749 (line in Coconut source)
    """
    flipSegment :: LineSegment d p r -> LineSegment d p r
    -- the same one, in the other direction
    """  #753 (line in Coconut source)
    return LineSegment(s.endPoint, s.startPoint)  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flipSegment)  #749 (line in Coconut source)


@_coconut_tco  #757 (line in Coconut source)
def interpolate(t: T.Any, s: LineSegment) -> T.Any:  #757 (line in Coconut source)
    """
    interpolate :: (Fractional r, Arity d) => r -> LineSegment d p r -> Point d r
    -- the point that's a part of the way from the start to the end
    """  #761 (line in Coconut source)
    return _coconut_tail_call_of(s.__span__().at)(t)  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpolate)  #757 (line in Coconut source)


@_coconut_tco  #765 (line in Coconut source)
def xCoordAt(y: T.Any, s: LineSegment) -> T.Any:  #765 (line in Coconut source)
    """
    xCoordAt :: (Fractional r, Ord r) => r -> LineSegment 2 p r -> r
    -- where a line segment is at some height; the right end of a horizontal one
    """  #769 (line in Coconut source)
    _coconut_where_p_0 = coreOf(s.start)  #774 (line in Coconut source)
    _coconut_where_q_0 = coreOf(s.end)  #775 (line in Coconut source)


    if _coconut_where_p_0.y == _coconut_where_q_0.y:  #771 (line in Coconut source)
        return max(_coconut_where_p_0.x, _coconut_where_q_0.x)  #771 (line in Coconut source)
    return _coconut_tail_call_of(simplified)(_coconut_where_p_0.x + quotient((y - _coconut_where_p_0.y) * (_coconut_where_q_0.x - _coconut_where_p_0.x), _coconut_where_q_0.y - _coconut_where_p_0.y))  #772 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(xCoordAt)  #765 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def yCoordAt(x: T.Any, s: LineSegment) -> T.Any:  #778 (line in Coconut source)
    """
    yCoordAt :: (Fractional r, Ord r) => r -> LineSegment 2 p r -> r
    -- how high a line segment is at an x; the upper end of a vertical one
    """  #782 (line in Coconut source)
    _coconut_where_p_1 = coreOf(s.start)  #787 (line in Coconut source)
    _coconut_where_q_1 = coreOf(s.end)  #788 (line in Coconut source)


    if _coconut_where_p_1.x == _coconut_where_q_1.x:  #784 (line in Coconut source)
        return max(_coconut_where_p_1.y, _coconut_where_q_1.y)  #784 (line in Coconut source)
    return _coconut_tail_call_of(simplified)(_coconut_where_p_1.y + quotient((x - _coconut_where_p_1.x) * (_coconut_where_q_1.y - _coconut_where_p_1.y), _coconut_where_q_1.x - _coconut_where_p_1.x))  #785 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(yCoordAt)  #778 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def ordAtY(y: T.Any, s: LineSegment, t: LineSegment) -> Ordering:  #791 (line in Coconut source)
    """
    ordAtY :: (Fractional r, Ord r) => r -> LineSegment 2 p r -> LineSegment 2 p r -> Ordering
    -- which of two line segments is further left at some height
    """  #795 (line in Coconut source)
    return _coconut_tail_call_of(compare)(xCoordAt(y, s), xCoordAt(y, t))  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordAtY)  #791 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def ordAtX(x: T.Any, s: LineSegment, t: LineSegment) -> Ordering:  #799 (line in Coconut source)
    """
    ordAtX :: (Fractional r, Ord r) => r -> LineSegment 2 p r -> LineSegment 2 p r -> Ordering
    """  #802 (line in Coconut source)
    return _coconut_tail_call_of(compare)(yCoordAt(x, s), yCoordAt(x, t))  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordAtX)  #799 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #806 (line in Coconut source)

@_coconut_tco  #815 (line in Coconut source)
def firstWhere(  #806 (line in Coconut source)
    isRight: _coconut.typing.Callable[[_coconut_typevar_A_2], bool],  #807 (line in Coconut source)
    xs: _coconut.typing.Sequence[_coconut_typevar_A_2],  #808 (line in Coconut source)
    low: int=0,  #809 (line in Coconut source)
    high: _coconut.typing.Optional[int]=None  #810 (line in Coconut source)
    ) -> int:  #811 (line in Coconut source)
    """
    The position of the first element that something is true of, as it's then true of all the
    ones after it too, or the length if there's none.
    """  #815 (line in Coconut source)
    while True:  #806 (line in Coconut source)
        end = (len(xs) if high is None else high)  #816 (line in Coconut source)
        middle = (low + end) // 2  #817 (line in Coconut source)
        if low >= end:  #820 (line in Coconut source)
            return low  #820 (line in Coconut source)
        if isRight(xs[middle]):  #822 (line in Coconut source)
            try:  #821 (line in Coconut source)
                _coconut_tre_check_0 = firstWhere is _coconut_recursive_func_0  #821 (line in Coconut source)
            except _coconut.NameError:  #821 (line in Coconut source)
                _coconut_tre_check_0 = False  #821 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #821 (line in Coconut source)
                (isRight, xs, low, high,) = (isRight, xs, low, middle,)  #821 (line in Coconut source)
                continue  #821 (line in Coconut source)
            else:  #821 (line in Coconut source)
                return _coconut_tail_call_of(firstWhere)(isRight, xs, low, middle)  #821 (line in Coconut source)
        try:  #823 (line in Coconut source)
            _coconut_tre_check_0 = firstWhere is _coconut_recursive_func_0  #823 (line in Coconut source)
        except _coconut.NameError:  #823 (line in Coconut source)
            _coconut_tre_check_0 = False  #823 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #823 (line in Coconut source)
            (isRight, xs, low, high,) = (isRight, xs, middle + 1, end,)  #823 (line in Coconut source)
            continue  #823 (line in Coconut source)
        else:  #823 (line in Coconut source)
            return _coconut_tail_call_of(firstWhere)(isRight, xs, middle + 1, end)  #823 (line in Coconut source)
        return None  #806 (line in Coconut source)


_coconut_recursive_func_0 = firstWhere  #806 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstWhere)  #806 (line in Coconut source)


__all__ = [  #827 (line in Coconut source)
    "Above",  #828 (line in Coconut source)
    "Below",  #829 (line in Coconut source)
    "bisector",  #830 (line in Coconut source)
    "clippedTo",  #831 (line in Coconut source)
    "ClosedLineSegment",  #832 (line in Coconut source)
    "cmpSlope",  #833 (line in Coconut source)
    "common",  #834 (line in Coconut source)
    "dotted",  #835 (line in Coconut source)
    "firstWhere",  #836 (line in Coconut source)
    "flipSegment",  #837 (line in Coconut source)
    "fromLinearFunction",  #838 (line in Coconut source)
    "HalfLine",  #839 (line in Coconut source)
    "horizontalLine",  #840 (line in Coconut source)
    "interpolate",  #841 (line in Coconut source)
    "isIdenticalTo",  #842 (line in Coconut source)
    "isOn",  #843 (line in Coconut source)
    "isParallelTo",  #844 (line in Coconut source)
    "isPerpendicularTo",  #845 (line in Coconut source)
    "LeftSide",  #846 (line in Coconut source)
    "liesAbove",  #847 (line in Coconut source)
    "liesBelow",  #848 (line in Coconut source)
    "Line",  #849 (line in Coconut source)
    "LineSegment",  #850 (line in Coconut source)
    "lineThrough",  #851 (line in Coconut source)
    "meet",  #852 (line in Coconut source)
    "On",  #853 (line in Coconut source)
    "onHalfLine",  #854 (line in Coconut source)
    "onLine",  #855 (line in Coconut source)
    "OnLine",  #856 (line in Coconut source)
    "onSegment",  #857 (line in Coconut source)
    "onSide",  #858 (line in Coconut source)
    "onSideUpDown",  #859 (line in Coconut source)
    "OpenLineSegment",  #860 (line in Coconut source)
    "ordAtX",  #861 (line in Coconut source)
    "ordAtY",  #862 (line in Coconut source)
    "orderedEndPoints",  #863 (line in Coconut source)
    "partOf",  #864 (line in Coconut source)
    "perpendicularTo",  #865 (line in Coconut source)
    "pointAt",  #866 (line in Coconut source)
    "pointClosestTo",  #867 (line in Coconut source)
    "pointClosestToWithDistance",  #868 (line in Coconut source)
    "RightSide",  #869 (line in Coconut source)
    "segmentLength",  #870 (line in Coconut source)
    "SideTest",  #871 (line in Coconut source)
    "SideTestUpDown",  #872 (line in Coconut source)
    "Span",  #873 (line in Coconut source)
    "spanOf",  #874 (line in Coconut source)
    "sqDistanceTo",  #875 (line in Coconut source)
    "sqDistanceToArg",  #876 (line in Coconut source)
    "sqDistanceToSeg",  #877 (line in Coconut source)
    "sqDistanceToSegArg",  #878 (line in Coconut source)
    "sqSegmentLength",  #879 (line in Coconut source)
    "squaredEuclideanDistTo",  #880 (line in Coconut source)
    "Straight",  #881 (line in Coconut source)
    "supportingLine",  #882 (line in Coconut source)
    "toClosedSegment",  #883 (line in Coconut source)
    "toHalfLine",  #884 (line in Coconut source)
    "toLinearFunction",  #885 (line in Coconut source)
    "toLineSegment",  #886 (line in Coconut source)
    "toOffset",  #887 (line in Coconut source)
    "toOffset_",  #888 (line in Coconut source)
    "validSegment",  #889 (line in Coconut source)
    "verticalLine",  #890 (line in Coconut source)
    "within",  #891 (line in Coconut source)
    "xCoordAt",  #892 (line in Coconut source)
    "yCoordAt"]  #893 (line in Coconut source)
