#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x472dbe18

# Compiled with Coconut version 3.4.0-post_dev142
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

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
from prelude.Diagrams.Core.Types import QDiagram  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import UpAnnots  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import atop  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import location  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import lookupName  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import setEnvelope  #25 (line in Coconut source)
from prelude.Diagrams.Core.Types import setTrace  #25 (line in Coconut source)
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
    return _coconut_tail_call_of(QDiagram)(  #90 (line in Coconut source)
        leafU(UpAnnots(toDeletable(Envelope((lambda x, y: abs(x * v.x + y * v.y) / 2,))))))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strut)  #85 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def extrudeEnvelope(v: Vector, d: QDiagram) -> QDiagram:  #95 (line in Coconut source)
    """
    extrudeEnvelope :: v n -> QDiagram b v n m -> QDiagram b v n m
    -- makes an envelope longer by v on its side
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_deformed)(1, v, d)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extrudeEnvelope)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def intrudeEnvelope(v: Vector, d: QDiagram) -> QDiagram:  #103 (line in Coconut source)
    """
    intrudeEnvelope :: v n -> QDiagram b v n m -> QDiagram b v n m
    -- makes an envelope shorter by v on its side
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(_deformed)(-1, v, d)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intrudeEnvelope)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _deformed(sign: int, v: Vector, d: QDiagram) -> QDiagram:  #111 (line in Coconut source)
    changed = lambda reach: lambda x, y: reach(x, y) + sign * max(0, x * v.x + y * v.y)  #112 (line in Coconut source)
    return _coconut_tail_call_of(setEnvelope)(getEnvelope(d)._changed(changed), d)  #113 (line in Coconut source)


# putting things together:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deformed)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def beneath(x: QDiagram, y: QDiagram) -> QDiagram:  #119 (line in Coconut source)
    """
    beneath :: QDiagram b v n m -> QDiagram b v n m -> QDiagram b v n m
    -- x under y
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(atop)(y, x)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beneath)  #119 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def beside(v: Vector, x: _coconut_typevar_A_0, y: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #127 (line in Coconut source)
    """
    beside :: (Juxtaposable a, Semigroup a) => Vn a -> a -> a -> a
    -- y next to x, in the direction of v, with the origin of x
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(x, juxtapose(v, x, y))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beside)  #127 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def atDirection(d: Direction, x: _coconut_typevar_A_1, y: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #135 (line in Coconut source)
    """
    atDirection :: (Juxtaposable a, Semigroup a) => Direction v n -> a -> a -> a
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(beside)(fromDirection(d), x, y)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atDirection)  #135 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def appends(x: _coconut_typevar_A_2, others: _coconut.typing.Iterable[(_coconut.typing.Tuple[Vector, _coconut_typevar_A_2])]) -> _coconut_typevar_A_2:  #142 (line in Coconut source)
    """
    appends :: (Juxtaposable a, Monoid a) => a -> [(Vn a, a)] -> a
    -- several things around x, which don't know about each other
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(x, _balanced(mappend, [juxtapose(v, x, y) for v, y in others]))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appends)  #142 (line in Coconut source)


def _balanced(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #150 (line in Coconut source)
    """A reduce of an associative function, in which nothing is part of more results than it has to."""  #151 (line in Coconut source)
    def _coconut_lambda_0(ys: T.List[T.Any]):  #152 (line in Coconut source)
        return [func(*pair) if len(pair) == 2 else pair[0] for pair in groupsof(2, ys)]  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T})  #152 (line in Coconut source)



    halves = _coconut_lambda_0  #152 (line in Coconut source)
    items = list(xs)  #155 (line in Coconut source)
    return (  #156 (line in Coconut source)
        ((next)((dropwhile)(lambda ys: len(ys) > 1, (iterate)(halves, items))))[0]  #157 (line in Coconut source)
        if items  #158 (line in Coconut source)
        else mempty)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_balanced)  #150 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def position(placed: _coconut.typing.Iterable[(_coconut.typing.Tuple[Point, _coconut_typevar_A_3])]) -> _coconut_typevar_A_3:  #163 (line in Coconut source)
    """
    position :: (HasOrigin a, Monoid a) => [(Point v n, a)] -> a
    -- things with their origins at points
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_balanced)(mappend, (moveTo(p, x) for p, x in placed))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(position)  #163 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def atPoints(ps: T.Any, xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #171 (line in Coconut source)
    """
    atPoints :: (HasOrigin a, Monoid a) => [Point v n] -> [a] -> a
    -- the points may also be a trail, whose vertices they are
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(position)(zip(toPoints(ps), xs))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atPoints)  #171 (line in Coconut source)


class _coconut_union_CatMethod(_coconut.union_base):  #179 (line in Coconut source)
    """
    data CatMethod
    -- whether what's between things in a row is measured from their edges, or
    --  from their origins
    """  #184 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    if TYPE_CHECKING:  #179 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Cat], _coconut.typing.Type[Distrib]], ...]]'  #179 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CatMethod]]'  #179 (line in Coconut source)
    else:  #179 (line in Coconut source)
        _coconut_union_variants = ('Cat', 'Distrib')  #179 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CatMethod = _coconut.class_named(_coconut_py_str('CatMethod'))(_coconut_union_CatMethod)  #179 (line in Coconut source)
class Cat(_coconut_union_CatMethod, _coconut.collections.namedtuple("Cat", ()), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ()  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)

class Distrib(_coconut_union_CatMethod, _coconut.collections.namedtuple("Distrib", ()), _coconut.union_variant):  #186 (line in Coconut source)
    __slots__ = ()  #186 (line in Coconut source)
    _coconut_is_data = True  #186 (line in Coconut source)
    __match_args__ = ()  #186 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #186 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #186 (line in Coconut source)
    def __eq__(self, other):  #186 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #186 (line in Coconut source)
    def __hash__(self):  #186 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #186 (line in Coconut source)
    if not TYPE_CHECKING:  #186 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #186 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #186 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #186 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #186 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #186 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #186 (line in Coconut source)



if TYPE_CHECKING:  #179 (line in Coconut source)
    CatMethod: _coconut.typing.TypeAlias = Cat | Distrib  #179 (line in Coconut source)
else:  #179 (line in Coconut source)
    _coconut_union_CatMethod.__union_variants__ = (Cat, Distrib)  #179 (line in Coconut source)
    _coconut_union_CatMethod.__union__ = _coconut_union_CatMethod  #179 (line in Coconut source)
    CatMethod = _coconut_union_CatMethod  #179 (line in Coconut source)

class CatOpts(_coconut.NamedTuple("CatOpts", [("catMethod", 'CatMethod'), ("sep", 'float')])):  #189 (line in Coconut source)
    """
    data CatOpts n = CatOpts {_catMethod :: CatMethod, _sep :: n}
    """  #192 (line in Coconut source)


    #: catMethod :: Lens' (CatOpts n) CatMethod
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('catMethod', 'sep')  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        catMethod: CatMethod  #189 (line in Coconut source)
        sep: float  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (catMethod, sep,) = _coconut.data_field_getters(2)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
    def __new__(cls, catMethod: CatMethod=Cat(), sep: float=0):  #189 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (catMethod, sep))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #189 (line in Coconut source)
        _field_defaults = {"catMethod": __new__.__defaults__[0], "sep": __new__.__defaults__[1]}  #189 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('catMethod', 'sep'))  #189 (line in Coconut source)

catMethod = lens(((lambda _coconut_obj: _coconut_obj.catMethod) if TYPE_CHECKING else _coconut.operator.attrgetter("catMethod")), lambda opts, x: opts._replace(catMethod=x))  #196 (line in Coconut source)

#: sep :: Lens' (CatOpts n) n
sep = lens(((lambda _coconut_obj: _coconut_obj.sep) if TYPE_CHECKING else _coconut.operator.attrgetter("sep")), lambda opts, x: opts._replace(sep=x))  #199 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def cat(v: Vector, xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #202 (line in Coconut source)
    """
    cat :: (HasOrigin a, Juxtaposable a, Monoid a) => v n -> [a] -> a
    -- things in a row in the direction of v, with the origin of the first one
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(cat_)(v, CatOpts(), xs)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #202 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def cat_(v: Vector, opts: CatOpts, xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #210 (line in Coconut source)
        """
    cat' :: (HasOrigin a, Juxtaposable a, Monoid a) => v n -> CatOpts n -> [a] -> a
    """  #210 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #210 (line in Coconut source)
            if _coconut.isinstance(opts, CatOpts):  #210 (line in Coconut source)
                pass  #210 (line in Coconut source)
            else:  #210 (line in Coconut source)
                _coconut.match_must_be_total(opts)  #210 (line in Coconut source)
        if _coconut.isinstance(opts, CatOpts) and _coconut.isinstance(opts.catMethod, Distrib) and _coconut.bool():  #215 (line in Coconut source)
            _coconut_case_s_0 = opts.sep  #215 (line in Coconut source)
            step = signorm(v) * _coconut_case_s_0  #216 (line in Coconut source)
            return position(((P(step * i), x) for i, x in enumerate(xs)))  #217 (line in Coconut source)
        if _coconut.isinstance(opts, CatOpts):  #218 (line in Coconut source)
            _coconut_case_s_1 = opts.sep  #218 (line in Coconut source)
            back = signorm(v) * -_coconut_case_s_1  #219 (line in Coconut source)
            return _balanced(  #220 (line in Coconut source)
                lambda x, y: mappend(x, moveOriginBy(back, juxtapose(v, x, y))), xs)  #221 (line in Coconut source)


        raise _coconut.NotImplementedError  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('2 v, opts, xs', {"v": 'Vector', "opts": 'CatOpts'})  #210 (line in Coconut source)
    def cat_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    cat' :: (HasOrigin a, Juxtaposable a, Monoid a) => v n -> CatOpts n -> [a] -> a
    """  #210 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #210 (line in Coconut source)
        if not _coconut_match_check_0:  #215 (line in Coconut source)
            if not TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], CatOpts)) if 2 <= _coconut_match_args_len <= 3 else False  #215 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #215 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("v" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #215 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #215 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #215 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, CatOpts)):  #215 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is CatOpts and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, CatOpts, 'CatOpts', 2)  #215 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_1  #215 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #215 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #215 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_2[1]  #215 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, Distrib):  #215 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Distrib and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Distrib, 'Distrib', 0)  #215 (line in Coconut source)
                                if _coconut_match_temp_4 is not None:  #215 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #215 (line in Coconut source)
                                        _coconut_match_check_0 = True  #215 (line in Coconut source)
                if _coconut_match_check_0:  #215 (line in Coconut source)
                    v = _coconut_match_set_name_v  #215 (line in Coconut source)
                    s = _coconut_match_set_name_s  #215 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #215 (line in Coconut source)

                    step = signorm(v) * s  #216 (line in Coconut source)
                    return _coconut_tail_call_of(position)(((P(step * i), x) for i, x in enumerate(xs)))  #217 (line in Coconut source)

        if not _coconut_match_check_0:  #218 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #218 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("v" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #218 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #218 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #218 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, CatOpts)):  #218 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is CatOpts and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, CatOpts, 'CatOpts', 2)  #218 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_6  #218 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #218 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_7[1]  #218 (line in Coconut source)
                            if not _coconut_match_kwargs:  #218 (line in Coconut source)
                                _coconut_match_check_0 = True  #218 (line in Coconut source)
                if _coconut_match_check_0:  #218 (line in Coconut source)
                    v = _coconut_match_set_name_v  #218 (line in Coconut source)
                    s = _coconut_match_set_name_s  #218 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #218 (line in Coconut source)

                    back = signorm(v) * -s  #219 (line in Coconut source)
                    return _coconut_tail_call_of(_balanced)(  #220 (line in Coconut source)
                        lambda x, y: mappend(x, moveOriginBy(back, juxtapose(v, x, y))), xs)  #221 (line in Coconut source)



        if _coconut_match_check_0 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cat_[A]', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




@_coconut_tco  #225 (line in Coconut source)
def composeAligned(  #225 (line in Coconut source)
    aligned: _coconut.typing.Callable[[QDiagram], QDiagram],  #226 (line in Coconut source)
    compose: _coconut.typing.Callable[[T.List[QDiagram]], QDiagram],  #227 (line in Coconut source)
    ds: _coconut.typing.Iterable[QDiagram]  #228 (line in Coconut source)
    ) -> QDiagram:  #229 (line in Coconut source)
    """
    composeAligned
        :: (QDiagram b v n m -> QDiagram b v n m)
        -> ([QDiagram b v n m] -> QDiagram b v n m)
        -> [QDiagram b v n m] -> QDiagram b v n m
    -- puts diagrams together once they are aligned, and then moves the origin
    --  back to where the first one had it
    """  #237 (line in Coconut source)
    items = list(ds)  #238 (line in Coconut source)
    if not items:  #239 (line in Coconut source)
        return _coconut_tail_call_of(compose)([])  #240 (line in Coconut source)
    composed = (  #241 (line in Coconut source)
        (compose)(  #245 (line in Coconut source)
        (list)(  #244 (line in Coconut source)
        (map)(aligned, items))))  #243 (line in Coconut source)
    # an empty name is put on the first origin, which others inside can't be mistaken for
    _coconut_case_match_to_0 = lookupName((), aligned(named((), (_coconut_op_U2e_U3e_U3e)((), items[0]))))  #248 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #249 (line in Coconut source)
    if TYPE_CHECKING:  #249 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #249 (line in Coconut source)
        _coconut_match_set_name_sub = _coconut.unmatched  #249 (line in Coconut source)
        sub = _coconut.unmatched  #249 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #249 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        if _coconut_match_temp_8 is not None:  #249 (line in Coconut source)
            _coconut_match_set_name_sub = _coconut_match_temp_8[0]  #249 (line in Coconut source)
            _coconut_case_match_check_0 = True  #249 (line in Coconut source)
    if _coconut_case_match_check_0:  #249 (line in Coconut source)
        sub = _coconut_match_set_name_sub  #249 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #249 (line in Coconut source)
        return _coconut_tail_call_of(moveOriginTo)(location(sub), composed)  #250 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #251 (line in Coconut source)
        if TYPE_CHECKING:  #251 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #251 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #251 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #251 (line in Coconut source)
                _coconut_case_match_check_0 = True  #251 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #251 (line in Coconut source)
            return composed  #252 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #248 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #248 (line in Coconut source)
                _coconut.match_already_handled()  #248 (line in Coconut source)
            else:  #248 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #248 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(composeAligned)  #225 (line in Coconut source)


__all__ = [  #255 (line in Coconut source)
    "withEnvelope",  #256 (line in Coconut source)
    "withTrace",  #257 (line in Coconut source)
    "phantom",  #258 (line in Coconut source)
    "pad",  #259 (line in Coconut source)
    "frame",  #260 (line in Coconut source)
    "strut",  #261 (line in Coconut source)
    "extrudeEnvelope",  #262 (line in Coconut source)
    "intrudeEnvelope",  #263 (line in Coconut source)
    "atop",  #264 (line in Coconut source)
    "beneath",  #265 (line in Coconut source)
    "beside",  #266 (line in Coconut source)
    "atDirection",  #267 (line in Coconut source)
    "appends",  #268 (line in Coconut source)
    "position",  #269 (line in Coconut source)
    "atPoints",  #270 (line in Coconut source)
    "CatMethod",  #271 (line in Coconut source)
    "Cat",  #272 (line in Coconut source)
    "Distrib",  #273 (line in Coconut source)
    "CatOpts",  #274 (line in Coconut source)
    "catMethod",  #275 (line in Coconut source)
    "sep",  #276 (line in Coconut source)
    "cat",  #277 (line in Coconut source)
    "cat_",  #278 (line in Coconut source)
    "composeAligned"]  #279 (line in Coconut source)
