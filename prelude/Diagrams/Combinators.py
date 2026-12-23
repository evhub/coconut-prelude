#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14d20570

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Diagrams/Combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Combinators (the diagrams-lib package): putting diagrams next to
each other, in any direction, and changing how much room they take up.

    beside(unitX, circle(1), square(2))
    cat(unitX, map(circle, [1, 2, 3]))
    atPoints(trailVertices(regPoly(6, 1)), [circle(0.2)] * 6)

Most of these work on anything that has an envelope and is a Monoid, such as
a path.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.classes import mappend  #15 (line in Coconut source)
from prelude.base.classes import mempty  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #17 (line in Coconut source)
from prelude.Data.Tree.DUAL import leafU  #18 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import Envelope  #19 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import getEnvelope  #19 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import onEnvelope  #19 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginBy  #20 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginTo  #20 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveTo  #20 (line in Coconut source)
from prelude.Diagrams.Core.Juxtapose import juxtapose  #21 (line in Coconut source)
from prelude.Diagrams.Core.Names import _coconut_op_U2e_U3e_U3e  #22 (line in Coconut source)
from prelude.Diagrams.Core.Trace import getTrace  #23 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #24 (line in Coconut source)
from prelude.Diagrams.Core.Transform import scale  #24 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import UpAnnots  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import atop  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import location  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import lookupName  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import setEnvelope  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import setTrace  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.Monoid.Deletable import toDeletable  #34 (line in Coconut source)
from prelude.Diagrams.Direction import Direction  #35 (line in Coconut source)
from prelude.Diagrams.Direction import fromDirection  #35 (line in Coconut source)
from prelude.Diagrams.Names import named  #36 (line in Coconut source)
from prelude.Diagrams.Trail import toPoints  #37 (line in Coconut source)
from prelude.Linear.Affine import P  #38 (line in Coconut source)
from prelude.Linear.Affine import Point  #38 (line in Coconut source)
from prelude.Linear.Metric import signorm  #39 (line in Coconut source)


# envelopes:


@_coconut_tco  #45 (line in Coconut source)
def withEnvelope(x: T.Any, d: QDiagram) -> QDiagram:  #45 (line in Coconut source)
    """
    withEnvelope :: Enveloped a => a -> QDiagram b v n m -> QDiagram b v n m
    -- gives a diagram the envelope of something else
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(setEnvelope)(getEnvelope(x), d)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEnvelope)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def withTrace(x: T.Any, d: QDiagram) -> QDiagram:  #53 (line in Coconut source)
    """
    withTrace :: Traced a => a -> QDiagram b v n m -> QDiagram b v n m
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(setTrace)(getTrace(x), d)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTrace)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def phantom(x: T.Any) -> QDiagram:  #60 (line in Coconut source)
    """
    phantom :: (Enveloped a, Traced a) => a -> QDiagram b v n m
    -- which takes up as much room, but isn't drawn
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(QDiagram)(leafU(UpAnnots(toDeletable(getEnvelope(x)), toDeletable(getTrace(x)))))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(phantom)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def pad(s: float, d: QDiagram) -> QDiagram:  #68 (line in Coconut source)
    """
    pad :: n -> QDiagram b v n m -> QDiagram b v n m
    -- makes a diagram take up s times as much room in each direction from the
    --  origin (which should often be in its center)
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(withEnvelope)(scale(s, getEnvelope(d)), d)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pad)  #68 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def frame(s: float, d: QDiagram) -> QDiagram:  #77 (line in Coconut source)
    """
    frame :: n -> QDiagram b v n m -> QDiagram b v n m
    -- makes a diagram take up s more room on every side
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(setEnvelope)(onEnvelope(lambda func: lambda v: func(v) + s, getEnvelope(d)), d)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frame)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def strut(v: Vector) -> QDiagram:  #85 (line in Coconut source)
    """
    strut :: v n -> QDiagram b v n m
    -- an empty diagram that's as long as v, and in the middle of the origin
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(QDiagram)(leafU(UpAnnots(toDeletable(Envelope((lambda x, y: abs(x * v.x + y * v.y) / 2,))))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strut)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def extrudeEnvelope(v: Vector, d: QDiagram) -> QDiagram:  #93 (line in Coconut source)
    """
    extrudeEnvelope :: v n -> QDiagram b v n m -> QDiagram b v n m
    -- makes an envelope longer by v on its side
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_deformed)(1, v, d)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extrudeEnvelope)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def intrudeEnvelope(v: Vector, d: QDiagram) -> QDiagram:  #101 (line in Coconut source)
    """
    intrudeEnvelope :: v n -> QDiagram b v n m -> QDiagram b v n m
    -- makes an envelope shorter by v on its side
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_deformed)(-1, v, d)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intrudeEnvelope)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _deformed(sign: int, v: Vector, d: QDiagram) -> QDiagram:  #109 (line in Coconut source)
    changed = lambda reach: lambda x, y: reach(x, y) + sign * max(0, x * v.x + y * v.y)  #110 (line in Coconut source)
    return _coconut_tail_call_of(setEnvelope)(getEnvelope(d)._changed(changed), d)  #111 (line in Coconut source)


# putting things together:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deformed)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def beneath(x: QDiagram, y: QDiagram) -> QDiagram:  #117 (line in Coconut source)
    """
    beneath :: QDiagram b v n m -> QDiagram b v n m -> QDiagram b v n m
    -- x under y
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(atop)(y, x)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beneath)  #117 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def beside(v: Vector, x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #125 (line in Coconut source)
    """
    beside :: (Juxtaposable a, Semigroup a) => Vn a -> a -> a -> a
    -- y next to x, in the direction of v, with the origin of x
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(x, juxtapose(v, x, y))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beside)  #125 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def atDirection(d: Direction, x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #133 (line in Coconut source)
    """
    atDirection :: (Juxtaposable a, Semigroup a) => Direction v n -> a -> a -> a
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(beside)(fromDirection(d), x, y)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atDirection)  #133 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def appends(x: _coconut_typevar_A_2, others: _coconut.typing.Iterable[(_coconut.typing.Tuple[Vector, _coconut_typevar_A_2])]) -> _coconut_typevar_A_2:  #140 (line in Coconut source)
    """
    appends :: (Juxtaposable a, Monoid a) => a -> [(Vn a, a)] -> a
    -- several things around x, which don't know about each other
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(x, _balanced(mappend, [juxtapose(v, x, y) for v, y in others]))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appends)  #140 (line in Coconut source)


def _balanced(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #148 (line in Coconut source)
    """A reduce of an associative function, in which nothing is part of more results than it has to."""  #149 (line in Coconut source)
    def _coconut_lambda_0(ys: T.List[T.Any]):  #150 (line in Coconut source)
        return [func(*pair) if len(pair) == 2 else pair[0] for pair in groupsof(2, ys)]  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #150 (line in Coconut source)



    halves = _coconut_lambda_0  #150 (line in Coconut source)
    items = list(xs)  #153 (line in Coconut source)
    return ((next)((dropwhile)(lambda ys: len(ys) > 1, (iterate)(halves, items))))[0] if items else mempty  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_balanced)  #148 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def position(placed: _coconut.typing.Iterable[(_coconut.typing.Tuple[Point, _coconut_typevar_A_3])]) -> _coconut_typevar_A_3:  #157 (line in Coconut source)
    """
    position :: (HasOrigin a, Monoid a) => [(Point v n, a)] -> a
    -- things with their origins at points
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_balanced)(mappend, (moveTo(p, x) for p, x in placed))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(position)  #157 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def atPoints(ps: T.Any, xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #165 (line in Coconut source)
    """
    atPoints :: (HasOrigin a, Monoid a) => [Point v n] -> [a] -> a
    -- the points may also be a trail, whose vertices they are
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(position)(zip(toPoints(ps), xs))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atPoints)  #165 (line in Coconut source)


class _coconut_union_CatMethod(_coconut.union_base):  #173 (line in Coconut source)
    """
    data CatMethod
    -- whether what's between things in a row is measured from their edges, or
    --  from their origins
    """  #178 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    if TYPE_CHECKING:  #173 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cat], _coconut.typing.Type[Distrib]], ...]]'  #173 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CatMethod]]'  #173 (line in Coconut source)
    else:  #173 (line in Coconut source)
        _coconut_union_variants = ('Cat', 'Distrib')  #173 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CatMethod'))(_coconut_union_CatMethod)  #173 (line in Coconut source)
class Cat(_coconut_union_CatMethod, _coconut.collections.namedtuple("Cat", ()), _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ()  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)

class Distrib(_coconut_union_CatMethod, _coconut.collections.namedtuple("Distrib", ()), _coconut.union_variant):  #180 (line in Coconut source)
    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ()  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)



if TYPE_CHECKING:  #173 (line in Coconut source)
    CatMethod = Cat | Distrib  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    _coconut_union_CatMethod.__union_variants__ = (Cat, Distrib)  #173 (line in Coconut source)
    _coconut_union_CatMethod.__union__ = _coconut_union_CatMethod  #173 (line in Coconut source)
    CatMethod = _coconut_union_CatMethod  #173 (line in Coconut source)

class CatOpts(_coconut.typing.NamedTuple("CatOpts", [("catMethod", 'CatMethod'), ("sep", 'float')])):  #183 (line in Coconut source)
    """
    data CatOpts n = CatOpts {_catMethod :: CatMethod, _sep :: n}
    """  #186 (line in Coconut source)


#: catMethod :: Lens' (CatOpts n) CatMethod
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('catMethod', 'sep')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        catMethod: CatMethod  #183 (line in Coconut source)
        sep: float  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (catMethod, sep,) = _coconut.data_field_getters(2)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    def __new__(cls, catMethod: CatMethod=Cat(), sep: float=0):  #183 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (catMethod, sep))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #183 (line in Coconut source)
        _field_defaults = {"catMethod": __new__.__defaults__[0], "sep": __new__.__defaults__[1]}  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('catMethod', 'sep'))  #183 (line in Coconut source)

catMethod = lens(((lambda _coconut_obj: _coconut_obj.catMethod) if TYPE_CHECKING else _coconut.operator.attrgetter("catMethod")), lambda opts, x: opts._replace(catMethod=x))  #190 (line in Coconut source)

#: sep :: Lens' (CatOpts n) n
sep = lens(((lambda _coconut_obj: _coconut_obj.sep) if TYPE_CHECKING else _coconut.operator.attrgetter("sep")), lambda opts, x: opts._replace(sep=x))  #193 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def cat(v: Vector, xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #196 (line in Coconut source)
    """
    cat :: (HasOrigin a, Juxtaposable a, Monoid a) => v n -> [a] -> a
    -- things in a row in the direction of v, with the origin of the first one
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(cat_)(v, CatOpts(), xs)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #196 (line in Coconut source)


if TYPE_CHECKING:  #204 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def cat_(v: Vector, opts: CatOpts, xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #204 (line in Coconut source)
        """
    cat' :: (HasOrigin a, Juxtaposable a, Monoid a) => v n -> CatOpts n -> [a] -> a
    """  #204 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #204 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(v: Vector, opts: CatOpts, xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> None:  #204 (line in Coconut source)
        if _coconut.isinstance(opts, CatOpts):  #204 (line in Coconut source)
            pass  #204 (line in Coconut source)
        else:  #204 (line in Coconut source)
            _coconut.match_must_be_total(opts)  #204 (line in Coconut source)

else:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    @_coconut_match_params('2 v, opts, xs', {"v": 'Vector', "opts": 'CatOpts'})  #207 (line in Coconut source)
    def cat_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
        """
    cat' :: (HasOrigin a, Juxtaposable a, Monoid a) => v n -> CatOpts n -> [a] -> a
    """  #204 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        if TYPE_CHECKING:  #204 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #204 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #204 (line in Coconut source)
        if not _coconut_match_check_0:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #209 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #209 (line in Coconut source)
                v = _coconut_sentinel  #209 (line in Coconut source)
                s = _coconut_sentinel  #209 (line in Coconut source)
                xs = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("v" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #209 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CatOpts):  #209 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is CatOpts and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, CatOpts, 'CatOpts', 2)  #209 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #209 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #209 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #209 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_2[1]  #209 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, Distrib):  #209 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Distrib and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Distrib, 'Distrib', 0)  #209 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #209 (line in Coconut source)
                                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                                    _coconut_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)
                v = _coconut_match_set_name_v  #209 (line in Coconut source)
                s = _coconut_match_set_name_s  #209 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #209 (line in Coconut source)

                step = signorm(v) * s  #210 (line in Coconut source)
                return _coconut_tail_call_of(position)(((P(step * i), x) for i, x in enumerate(xs)))  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #212 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #212 (line in Coconut source)
                v = _coconut_sentinel  #212 (line in Coconut source)
                s = _coconut_sentinel  #212 (line in Coconut source)
                xs = _coconut_sentinel  #212 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("v" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #212 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, CatOpts):  #212 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is CatOpts and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, CatOpts, 'CatOpts', 2)  #212 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_6  #212 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7[1]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                v = _coconut_match_set_name_v  #212 (line in Coconut source)
                s = _coconut_match_set_name_s  #212 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #212 (line in Coconut source)

                back = signorm(v) * -s  #213 (line in Coconut source)
                return _coconut_tail_call_of(_balanced)(lambda x, y: mappend(x, moveOriginBy(back, juxtapose(v, x, y))), xs)  #214 (line in Coconut source)



        if _coconut_match_check_0 is False:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cat_[A]:', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)




@_coconut_tco  #217 (line in Coconut source)
def composeAligned(  #217 (line in Coconut source)
    aligned: _coconut.typing.Callable[[QDiagram], QDiagram], compose: _coconut.typing.Callable[[T.List[QDiagram]], QDiagram], ds: _coconut.typing.Iterable[QDiagram]  #218 (line in Coconut source)
    ) -> QDiagram:  #219 (line in Coconut source)
    """
    composeAligned
        :: (QDiagram b v n m -> QDiagram b v n m)
        -> ([QDiagram b v n m] -> QDiagram b v n m)
        -> [QDiagram b v n m] -> QDiagram b v n m
    -- puts diagrams together once they are aligned, and then moves the origin
    --  back to where the first one had it
    """  #227 (line in Coconut source)
    items = list(ds)  #228 (line in Coconut source)
    if not items:  #229 (line in Coconut source)
        return _coconut_tail_call_of(compose)([])  #230 (line in Coconut source)
    composed = compose(list(map(aligned, items)))  #231 (line in Coconut source)
# an empty name is put on the first origin, which others inside can't be mistaken for
    _coconut_case_match_to_0 = lookupName((), aligned(named((), (_coconut_op_U2e_U3e_U3e)((), items[0]))))  #233 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #234 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #234 (line in Coconut source)
        _coconut_match_set_name_sub = _coconut_sentinel  #234 (line in Coconut source)
        sub = _coconut_sentinel  #234 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #234 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #234 (line in Coconut source)
            _coconut_match_set_name_sub = _coconut_match_temp_8[0]  #234 (line in Coconut source)
            _coconut_case_match_check_0 = True  #234 (line in Coconut source)
    if _coconut_case_match_check_0:  #234 (line in Coconut source)
        sub = _coconut_match_set_name_sub  #234 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #234 (line in Coconut source)
        return _coconut_tail_call_of(moveOriginTo)(location(sub), composed)  #235 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #236 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #236 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #236 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #236 (line in Coconut source)
                _coconut_case_match_check_0 = True  #236 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #236 (line in Coconut source)
            return composed  #237 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #233 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #233 (line in Coconut source)
                _coconut.match_already_handled()  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #233 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeAligned)  #217 (line in Coconut source)


__all__ = [  #240 (line in Coconut source)
    "withEnvelope",  #241 (line in Coconut source)
    "withTrace",  #242 (line in Coconut source)
    "phantom",  #243 (line in Coconut source)
    "pad",  #244 (line in Coconut source)
    "frame",  #245 (line in Coconut source)
    "strut",  #246 (line in Coconut source)
    "extrudeEnvelope",  #247 (line in Coconut source)
    "intrudeEnvelope",  #248 (line in Coconut source)
    "atop",  #249 (line in Coconut source)
    "beneath",  #250 (line in Coconut source)
    "beside",  #251 (line in Coconut source)
    "atDirection",  #252 (line in Coconut source)
    "appends",  #253 (line in Coconut source)
    "position",  #254 (line in Coconut source)
    "atPoints",  #255 (line in Coconut source)
    "CatMethod",  #256 (line in Coconut source)
    "Cat",  #257 (line in Coconut source)
    "Distrib",  #258 (line in Coconut source)
    "CatOpts",  #259 (line in Coconut source)
    "catMethod",  #260 (line in Coconut source)
    "sep",  #261 (line in Coconut source)
    "cat",  #262 (line in Coconut source)
    "cat_",  #263 (line in Coconut source)
    "composeAligned"]  #264 (line in Coconut source)
