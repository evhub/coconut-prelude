#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x511febd9

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/QuadTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.QuadTree: squares that are divided into four, as often as necessary.

    points = [Point2(1, 1), Point2(2, 5), Point2(6, 6)]
    tree = fromPoints(points)
    [p for p in leaves(tree) if p != nothing] |> sorted
    # [Just(Point2(1, 1)), Just(Point2(2, 5)), Just(Point2(6, 6))]
    findLeaf(Point2(2, 4), tree)
    # Just(Ext(Just(Point2(2, 5)), Cell(2, Point2(0, 4))))

It can also find out where a function is zero, by dividing only the squares whose corners
don't all have the same sign:

    circle = fromZeros(Cell(3, Point2(0, 0)), p => p.x ** 2 + p.y ** 2 - 9)
    height(circle.tree)
    # 5

The width of a cell is a power of two, whose exponent is the cell's index. Import this
module qualified.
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)
from fractions import Fraction  #23 (line in Coconut source)
from math import ceil  #24 (line in Coconut source)

from prelude.base.deriving import deriving  #26 (line in Coconut source)
from prelude.base.deriving import Ord  #26 (line in Coconut source)
from prelude.base.deriving import Read  #26 (line in Coconut source)
from prelude.base.types import Either  #27 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Left  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.base.types import Ordering  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import EQ  #28 (line in Coconut source)
from prelude.base.types import GT  #28 (line in Coconut source)
from prelude.base.types import LT  #28 (line in Coconut source)
from prelude.Data.Ext import coreOf  #29 (line in Coconut source)
from prelude.Data.Ext import Ext  #29 (line in Coconut source)
from prelude.Data.Geometry.Box import Box  #30 (line in Coconut source)
from prelude.Data.Geometry.Box import boundingBoxList  #30 (line in Coconut source)
from prelude.Data.Geometry.Box import corners  #30 (line in Coconut source)
from prelude.Data.Geometry.Box import Corners  #30 (line in Coconut source)
from prelude.Data.Geometry.Box import inBox  #30 (line in Coconut source)
from prelude.Data.Geometry.Box import sides  #30 (line in Coconut source)
from prelude.Data.Geometry.Box import Sides  #30 (line in Coconut source)
from prelude.Data.Geometry.Vector import Vector2  #39 (line in Coconut source)
import prelude.Data.Tree as _RoseTree  #40 (line in Coconut source)


# Cells.


class Cell(_coconut.NamedTuple("Cell", [("widthIndex", 'int'), ("lowerLeft", 'T.Any')])):  #46 (line in Coconut source)
    """
    data Cell r = Cell { _cellWidthIndex :: WidthIndex, _lowerLeft :: Point 2 r }
    -- a square whose sides are 2 ** widthIndex long
    """  #50 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('widthIndex', 'lowerLeft')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        widthIndex: int  #46 (line in Coconut source)
        lowerLeft: T.Any  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (widthIndex, lowerLeft,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

    @_coconut_tco  #52 (line in Coconut source)
    def __boundingPoints__(self) -> _coconut.typing.Iterable[T.Any]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(toBox)(self)  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('widthIndex', 'lowerLeft'))  #52 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def pow_(i: int) -> T.Any:  #55 (line in Coconut source)
    """
    pow :: Fractional r => WidthIndex -> r
    """  #58 (line in Coconut source)
    if i >= 0:  #59 (line in Coconut source)
        return 2**i  #59 (line in Coconut source)
    return _coconut_tail_call_of(Fraction)(1, 2**-i)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pow_)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def cellWidth(c: Cell) -> T.Any:  #62 (line in Coconut source)
    """
    cellWidth :: Fractional r => Cell r -> r
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(pow_)(c.widthIndex)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cellWidth)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def toBox(c: Cell) -> Box:  #69 (line in Coconut source)
    """
    toBox :: Fractional r => Cell r -> Box 2 () r
    """  #72 (line in Coconut source)
    _coconut_where_w_0 = cellWidth(c)  #74 (line in Coconut source)


    return _coconut_tail_call_of(Box)(c.lowerLeft, c.lowerLeft + Vector2(_coconut_where_w_0, _coconut_where_w_0))  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toBox)  #69 (line in Coconut source)


def fitsRectangle(box: Box) -> Cell:  #77 (line in Coconut source)
    """
    fitsRectangle :: (RealFrac r, Ord r) => Rectangle p r -> Cell r
    -- a cell that a rectangle is inside of
    """  #81 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_0 = coreOf(box.minPoint), coreOf(box.maxPoint)  #83 (line in Coconut source)


    return Cell(ceil(1 + max(_coconut_where_high_0 - _coconut_where_low_0)).bit_length(), _coconut_where_low_0 - Vector2(1, 1))  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fitsRectangle)  #77 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def inCell(p: T.Any, c: Cell) -> bool:  #86 (line in Coconut source)
    """
    inCell :: (Fractional r, Ord r) => Point 2 r :+ p -> Cell r -> Bool
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((inBox))(coreOf(p), toBox(c))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inCell)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def cellCorners(c: Cell) -> Corners[T.Any]:  #93 (line in Coconut source)
    """
    cellCorners :: Fractional r => Cell r -> Quadrants (Point 2 r)
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(corners)(toBox(c))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cellCorners)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def cellSides(c: Cell) -> Sides[T.Any]:  #100 (line in Coconut source)
    """
    cellSides :: Fractional r => Cell r -> Sides (LineSegment 2 () r)
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(sides)(toBox(c))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cellSides)  #100 (line in Coconut source)


def midPoint(c: Cell) -> T.Any:  #107 (line in Coconut source)
    """
    midPoint :: Fractional r => Cell r -> Point 2 r
    """  #110 (line in Coconut source)
    _coconut_where_half_0 = pow_(c.widthIndex - 1)  #112 (line in Coconut source)


    return c.lowerLeft + Vector2(_coconut_where_half_0, _coconut_where_half_0)  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(midPoint)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def splitCell(c: Cell) -> Corners[Cell]:  #115 (line in Coconut source)
    """
    splitCell :: (Num r, Fractional r) => Cell r -> Quadrants (Cell r)
    """  #118 (line in Coconut source)
    _coconut_where_half_1 = pow_(c.widthIndex - 1)  #120 (line in Coconut source)
    _coconut_where_at_0 = lambda x, y: Cell(c.widthIndex - 1, c.lowerLeft + Vector2(x, y))  #121 (line in Coconut source)


    return _coconut_tail_call_of(Corners)(_coconut_where_at_0(0, _coconut_where_half_1), _coconut_where_at_0(_coconut_where_half_1, _coconut_where_half_1), _coconut_where_at_0(_coconut_where_half_1, 0), _coconut_where_at_0(0, 0))  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitCell)  #115 (line in Coconut source)


def quadrantOf(q: T.Any, c: Cell) -> int:  #124 (line in Coconut source)
    """
    quadrantOf :: (Fractional r, Ord r) => Point 2 r -> Cell r -> InterCardinalDirection
    -- which one of a cell's corners, from the top left one clockwise, a point is next to
    """  #128 (line in Coconut source)
    _coconut_where_p_0, _coconut_where_m_0 = coreOf(q), midPoint(c)  #130 (line in Coconut source)


    return (0 if _coconut_where_p_0.x < _coconut_where_m_0.x else 1) if _coconut_where_p_0.y >= _coconut_where_m_0.y else (3 if _coconut_where_p_0.x < _coconut_where_m_0.x else 2)  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(quadrantOf)  #124 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def partitionPoints(c: Cell, points: _coconut.typing.Iterable[_coconut_typevar_P_0]) -> Corners[T.List[_coconut_typevar_P_0]]:  #133 (line in Coconut source)
    """
    partitionPoints :: (Fractional r, Ord r) => Cell r -> [Point 2 r :+ p] -> Quadrants [Point 2 r :+ p]
    """  #136 (line in Coconut source)
    _coconut_where_parts_0 = collectby(lambda p: quadrantOf(p, c), points)  #138 (line in Coconut source)


    # Trees.


    return _coconut_tail_call_of(Corners)(*(_coconut_where_parts_0.get(i, []) for i in range(4)))  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionPoints)  #133 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #144 (line in Coconut source)
class _coconut_union_Tree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_P_1]):  #144 (line in Coconut source)
    """
    data Tree v p = Leaf p | Node v (Quadrants (Tree v p))
    """  #147 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #144 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any, _coconut.typing.Any]]]'  #144 (line in Coconut source)
    else:  #144 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Node')  #144 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Tree = _coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #144 (line in Coconut source)
if TYPE_CHECKING:  #148 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.typing.Tuple['_coconut_typevar_P_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_P_1]):  #148 (line in Coconut source)
        __match_args__ = ('value',)  #148 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_P_1') -> 'Leaf[_coconut.typing.Any, _coconut_typevar_P_1]':  #148 (line in Coconut source)
            raise _coconut.NotImplementedError()  #148 (line in Coconut source)
        @_coconut.property  #148 (line in Coconut source)
        def value(self) -> '_coconut_typevar_P_1':  #148 (line in Coconut source)
            raise _coconut.NotImplementedError()  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    class _coconut_data_fields_Leaf(_coconut.NamedTuple("Leaf", [("value", '_coconut_typevar_P_1')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_P_1]):  #148 (line in Coconut source)
        __slots__ = ()  #148 (line in Coconut source)
class Leaf(_coconut_union_Tree[_coconut_typevar_V_0, _coconut_typevar_P_1], _coconut_data_fields_Leaf[_coconut_typevar_V_0, _coconut_typevar_P_1], _coconut.union_variant):  #148 (line in Coconut source)
    __slots__ = ()  #148 (line in Coconut source)
    _coconut_is_data = True  #148 (line in Coconut source)
    __match_args__ = ('value',)  #148 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #148 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #148 (line in Coconut source)
    def __eq__(self, other):  #148 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #148 (line in Coconut source)
    def __hash__(self):  #148 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #148 (line in Coconut source)
    if not TYPE_CHECKING:  #148 (line in Coconut source)
        value: _coconut_typevar_P_1  #148 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #148 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #148 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #148 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #148 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #148 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #148 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #148 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #148 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #148 (line in Coconut source)
if TYPE_CHECKING:  #149 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.Tuple['_coconut_typevar_V_0', 'Corners[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_P_1]):  #149 (line in Coconut source)
        __match_args__ = ('value', 'quadrants')  #149 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_V_0', quadrants: 'Corners[T.Any]') -> 'Node[_coconut_typevar_V_0, _coconut.typing.Any]':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def value(self) -> '_coconut_typevar_V_0':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
        @_coconut.property  #149 (line in Coconut source)
        def quadrants(self) -> 'Corners[T.Any]':  #149 (line in Coconut source)
            raise _coconut.NotImplementedError()  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.NamedTuple("Node", [("value", '_coconut_typevar_V_0'), ("quadrants", 'Corners[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_P_1]):  #149 (line in Coconut source)
        __slots__ = ()  #149 (line in Coconut source)
class Node(_coconut_union_Tree[_coconut_typevar_V_0, _coconut_typevar_P_1], _coconut_data_fields_Node[_coconut_typevar_V_0, _coconut_typevar_P_1], _coconut.union_variant):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('value', 'quadrants')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        value: _coconut_typevar_V_0  #149 (line in Coconut source)
        quadrants: Corners[T.Any]  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, quadrants,) = _coconut.data_field_getters(2)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'quadrants'))  #149 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    Tree: _coconut.typing.TypeAlias = _coconut.typing.Union[Leaf[_coconut_typevar_V_0, _coconut_typevar_P_1], Node[_coconut_typevar_V_0, _coconut_typevar_P_1]]  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Leaf, Node)  #144 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #144 (line in Coconut source)
    Tree = _coconut_union_Tree  #144 (line in Coconut source)

_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #152 (line in Coconut source)
_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #152 (line in Coconut source)
if TYPE_CHECKING:  #152 (line in Coconut source)
    class _coconut_data_fields_QuadTree(_coconut.typing.Tuple['Cell', 'Tree[_coconut_typevar_V_1, _coconut_typevar_P_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_1, _coconut_typevar_P_2]):  #152 (line in Coconut source)
        __match_args__ = ('startingCell', 'tree')  #152 (line in Coconut source)
        def __new__(cls, startingCell: 'Cell', tree: 'Tree[_coconut_typevar_V_1, _coconut_typevar_P_2]'):  #152 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #152 (line in Coconut source)
        @_coconut.property  #152 (line in Coconut source)
        def startingCell(self) -> 'Cell':  #152 (line in Coconut source)
            raise _coconut.NotImplementedError()  #152 (line in Coconut source)
        @_coconut.property  #152 (line in Coconut source)
        def tree(self) -> 'Tree[_coconut_typevar_V_1, _coconut_typevar_P_2]':  #152 (line in Coconut source)
            raise _coconut.NotImplementedError()  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    class _coconut_data_fields_QuadTree(_coconut.NamedTuple("QuadTree", [("startingCell", 'Cell'), ("tree", 'Tree[_coconut_typevar_V_1, _coconut_typevar_P_2]')]), _coconut.typing.Generic[_coconut_typevar_V_1, _coconut_typevar_P_2]):  #152 (line in Coconut source)
        __slots__ = ()  #152 (line in Coconut source)
class QuadTree(_coconut_data_fields_QuadTree[_coconut_typevar_V_1, _coconut_typevar_P_2], _coconut.typing.Generic[_coconut_typevar_V_1, _coconut_typevar_P_2]):  #152 (line in Coconut source)
    """
    data QuadTree v p r = QuadTree { _startingCell :: Cell r, _tree :: Tree v p }
    """  #155 (line in Coconut source)


    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('startingCell', 'tree')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        startingCell: Cell  #152 (line in Coconut source)
        tree: Tree[_coconut_typevar_V_1, _coconut_typevar_P_2]  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (startingCell, tree,) = _coconut.data_field_getters(2)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('startingCell', 'tree'))  #152 (line in Coconut source)

_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #159 (line in Coconut source)
_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", infer_variance=True)  #159 (line in Coconut source)
@deriving(Ord, Read)  #158 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Split'))  #159 (line in Coconut source)
class _coconut_union_Split(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3]):  #159 (line in Coconut source)
    """
    data Split i v p = No p | Yes v (Quadrants i)
    -- whether to divide a cell
    """  #163 (line in Coconut source)
    __slots__ = ()  #159 (line in Coconut source)
    if TYPE_CHECKING:  #159 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Split[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #159 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Split[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #159 (line in Coconut source)
    else:  #159 (line in Coconut source)
        _coconut_union_variants = ('No', 'Yes')  #159 (line in Coconut source)
if TYPE_CHECKING:  #164 (line in Coconut source)
    class _coconut_data_fields_No(_coconut.typing.Tuple['_coconut_typevar_P_3'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3]):  #164 (line in Coconut source)
        __match_args__ = ('value',)  #164 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_P_3') -> 'No[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_P_3]':  #164 (line in Coconut source)
            raise _coconut.NotImplementedError()  #164 (line in Coconut source)
        @_coconut.property  #164 (line in Coconut source)
        def value(self) -> '_coconut_typevar_P_3':  #164 (line in Coconut source)
            raise _coconut.NotImplementedError()  #164 (line in Coconut source)
else:  #164 (line in Coconut source)
    class _coconut_data_fields_No(_coconut.NamedTuple("No", [("value", '_coconut_typevar_P_3')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3]):  #164 (line in Coconut source)
        __slots__ = ()  #164 (line in Coconut source)
class No(_coconut_union_Split[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3], _coconut_data_fields_No[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3], _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ('value',)  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        value: _coconut_typevar_P_3  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #164 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #164 (line in Coconut source)
if TYPE_CHECKING:  #165 (line in Coconut source)
    class _coconut_data_fields_Yes(_coconut.typing.Tuple['_coconut_typevar_V_2', 'Corners[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3]):  #165 (line in Coconut source)
        __match_args__ = ('value', 'parts')  #165 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_V_2', parts: 'Corners[T.Any]') -> 'Yes[_coconut.typing.Any, _coconut_typevar_V_2, _coconut.typing.Any]':  #165 (line in Coconut source)
            raise _coconut.NotImplementedError()  #165 (line in Coconut source)
        @_coconut.property  #165 (line in Coconut source)
        def value(self) -> '_coconut_typevar_V_2':  #165 (line in Coconut source)
            raise _coconut.NotImplementedError()  #165 (line in Coconut source)
        @_coconut.property  #165 (line in Coconut source)
        def parts(self) -> 'Corners[T.Any]':  #165 (line in Coconut source)
            raise _coconut.NotImplementedError()  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    class _coconut_data_fields_Yes(_coconut.NamedTuple("Yes", [("value", '_coconut_typevar_V_2'), ("parts", 'Corners[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3]):  #165 (line in Coconut source)
        __slots__ = ()  #165 (line in Coconut source)
class Yes(_coconut_union_Split[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3], _coconut_data_fields_Yes[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3], _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('value', 'parts')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        value: _coconut_typevar_V_2  #165 (line in Coconut source)
        parts: Corners[T.Any]  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, parts,) = _coconut.data_field_getters(2)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'parts'))  #165 (line in Coconut source)


if TYPE_CHECKING:  #159 (line in Coconut source)
    Split: _coconut.typing.TypeAlias = _coconut.typing.Union[No[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3], Yes[_coconut_typevar_I_0, _coconut_typevar_V_2, _coconut_typevar_P_3]]  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    _coconut_union_Split.__union_variants__ = (No, Yes)  #159 (line in Coconut source)
    _coconut_union_Split.__union__ = _coconut_union_Split  #159 (line in Coconut source)
    Split = _coconut_union_Split  #159 (line in Coconut source)

_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #168 (line in Coconut source)
if TYPE_CHECKING:  #168 (line in Coconut source)
    Splitter = _coconut.TypeAliasType("Splitter", '_coconut.typing.Callable[[Cell, _coconut_typevar_I_1], Split[_coconut_typevar_I_1, _coconut_typevar_V_3, _coconut_typevar_P_4]]', type_params=(_coconut_typevar_I_1, _coconut_typevar_V_3, _coconut_typevar_P_4,))  # type: _coconut.typing.TypeAlias  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    Splitter = _coconut_type_alias('Splitter', '_coconut.typing.Callable[[Cell, _coconut_typevar_I_1], Split[_coconut_typevar_I_1, _coconut_typevar_V_3, _coconut_typevar_P_4]]', _coconut.globals(), None, None, (_coconut_typevar_I_1, _coconut_typevar_V_3, _coconut_typevar_P_4,))  #168 (line in Coconut source)



if TYPE_CHECKING:  #171 (line in Coconut source)
    _coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #171 (line in Coconut source)
    _coconut_typevar_P_5 = _coconut.typing.TypeVar("_coconut_typevar_P_5", infer_variance=True)  #171 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def foldTree(onLeaf: _coconut.typing.Callable[[_coconut_typevar_P_5], _coconut_typevar_B_0], onNode: _coconut.typing.Callable[[_coconut_typevar_V_4, Corners[_coconut_typevar_B_0]], _coconut_typevar_B_0], tree: Tree[_coconut_typevar_V_4, _coconut_typevar_P_5]) -> _coconut_typevar_B_0:  #171 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #171 (line in Coconut source)
            if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Node):  #171 (line in Coconut source)
                pass  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #171 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #177 (line in Coconut source)
            p = tree.value  #177 (line in Coconut source)
            """
        foldTree :: (p -> b) -> (v -> Quadrants b -> b) -> Tree v p -> b
        """  #180 (line in Coconut source)
            return onLeaf(p)  #181 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #182 (line in Coconut source)
            v = tree.value  #182 (line in Coconut source)
            qs = tree.quadrants  #182 (line in Coconut source)
            return onNode(  #182 (line in Coconut source)
                v, Corners(*(foldTree(onLeaf, onNode, q) for q in qs)))  #183 (line in Coconut source)


        raise _coconut.NotImplementedError  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('3 onLeaf, onNode, tree')  #171 (line in Coconut source)
    def foldTree(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("onLeaf" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                _coconut_match_set_name_onLeaf = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leaf):  #177 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Leaf and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Leaf, 'Leaf', 1)  #177 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_1[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_match_check_0:  #177 (line in Coconut source)
                onLeaf = _coconut_match_set_name_onLeaf  #177 (line in Coconut source)
                p = _coconut_match_set_name_p  #177 (line in Coconut source)

                """
        foldTree :: (p -> b) -> (v -> Quadrants b -> b) -> Tree v p -> b
        """  #180 (line in Coconut source)
                return _coconut_tail_call_of(onLeaf)(p)  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("onLeaf" not in _coconut_match_kwargs) and ("onNode" not in _coconut_match_kwargs):  #182 (line in Coconut source)
                _coconut_match_set_name_onLeaf = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_set_name_onNode = _coconut_match_args[1]  #182 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Node):  #182 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Node and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Node, 'Node', 2)  #182 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #182 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_3[0]  #182 (line in Coconut source)
                        _coconut_match_set_name_qs = _coconut_match_temp_3[1]  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                onLeaf = _coconut_match_set_name_onLeaf  #182 (line in Coconut source)
                onNode = _coconut_match_set_name_onNode  #182 (line in Coconut source)
                v = _coconut_match_set_name_v  #182 (line in Coconut source)
                qs = _coconut_match_set_name_qs  #182 (line in Coconut source)

                return _coconut_tail_call_of(onNode)(  #182 (line in Coconut source)
                    v, Corners(*(foldTree(onLeaf, onNode, q) for q in qs)))  #183 (line in Coconut source)



        if _coconut_match_check_0 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldTree[V, P, B]', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




_coconut_typevar_P_6 = _coconut.typing.TypeVar("_coconut_typevar_P_6", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #190 (line in Coconut source)
def leaves(tree: QuadTree[T.Any, _coconut_typevar_P_6]) -> T.List[_coconut_typevar_P_6]:  #187 (line in Coconut source)
    """
    leaves :: QuadTree v p r -> NonEmpty p
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(foldTree)(  #191 (line in Coconut source)
        T.cast(T.Any, lambda p: [p,]), lambda _v, qs: [p for q in qs for p in q], tree.tree)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaves)  #187 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def height(tree: Tree[T.Any, T.Any]) -> int:  #196 (line in Coconut source)
    """
    height :: Tree v p -> Integer
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(foldTree)(const(1), lambda _v, qs: 1 + max(qs), tree)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(height)  #196 (line in Coconut source)


_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_P_7 = _coconut.typing.TypeVar("_coconut_typevar_P_7", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def toRoseTree(tree: Tree[_coconut_typevar_V_5, _coconut_typevar_P_7]) -> _RoseTree.Tree[Either[_coconut_typevar_V_5, _coconut_typevar_P_7]]:  #203 (line in Coconut source)
    """
    toRoseTree :: Tree v p -> Tree (TreeNode v p)
    -- where a leaf is a Right, and another node is a Left
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(foldTree)(  #208 (line in Coconut source)
        T.cast(T.Any, lambda p: _RoseTree.Tree(Right(p), [])),  #209 (line in Coconut source)
        lambda v, qs: _RoseTree.Tree(Left(v), list(qs)),  #210 (line in Coconut source)
        tree)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRoseTree)  #203 (line in Coconut source)


_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #215 (line in Coconut source)
_coconut_typevar_P_8 = _coconut.typing.TypeVar("_coconut_typevar_P_8", infer_variance=True)  #215 (line in Coconut source)

def perLevel(tree: QuadTree[_coconut_typevar_V_6, _coconut_typevar_P_8]) -> T.List[T.List[Either[_coconut_typevar_V_6, _coconut_typevar_P_8]]]:  #215 (line in Coconut source)
    """
    perLevel :: QuadTree v p r -> NonEmpty (NonEmpty (TreeNode v p))
    """  #218 (line in Coconut source)
    return T.cast(T.Any, _RoseTree.levels(toRoseTree(tree.tree)))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(perLevel)  #215 (line in Coconut source)


def _built(  #222 (line in Coconut source)
    split: Splitter[T.Any, T.Any, T.Any],  #223 (line in Coconut source)
    c: Cell,  #224 (line in Coconut source)
    x: T.Any  #225 (line in Coconut source)
    ) -> Tree[T.Any, T.Any]:  #226 (line in Coconut source)
    _coconut_case_match_to_0 = split(c, x)  #227 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #228 (line in Coconut source)
    if TYPE_CHECKING:  #228 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #228 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #228 (line in Coconut source)
        p = _coconut.unmatched  #228 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, No):  #228 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, No, 'No', 1)  #228 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #228 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_4[0]  #228 (line in Coconut source)
            _coconut_case_match_check_0 = True  #228 (line in Coconut source)
    if _coconut_case_match_check_0:  #228 (line in Coconut source)
        p = _coconut_match_set_name_p  #228 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #228 (line in Coconut source)
        return Leaf(p)  #229 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #230 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #230 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut.unmatched  #230 (line in Coconut source)
            v = _coconut.unmatched  #230 (line in Coconut source)
            parts = _coconut.unmatched  #230 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Yes):  #230 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, Yes, 'Yes', 2)  #230 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #230 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_5[0]  #230 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut_match_temp_5[1]  #230 (line in Coconut source)
                _coconut_case_match_check_0 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_0:  #230 (line in Coconut source)
            v = _coconut_match_set_name_v  #230 (line in Coconut source)
            parts = _coconut_match_set_name_parts  #230 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #230 (line in Coconut source)
            return Node(  #231 (line in Coconut source)
                v, Corners(*(_built(split, d, y) for d, y in zip(splitCell(c), parts))))  #232 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #227 (line in Coconut source)
        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #227 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, No) or _coconut.isinstance(_coconut_case_match_to_0, Yes):  #227 (line in Coconut source)
                _coconut.match_already_handled()  #227 (line in Coconut source)
            else:  #227 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #227 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #222 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_P_9 = _coconut.typing.TypeVar("_coconut_typevar_P_9", infer_variance=True)  #236 (line in Coconut source)

def build(split: Splitter[_coconut_typevar_I_2, _coconut_typevar_V_7, _coconut_typevar_P_9], c: Cell, x: _coconut_typevar_I_2) -> QuadTree[_coconut_typevar_V_7, _coconut_typevar_P_9]:  #236 (line in Coconut source)
    """
    build :: (Fractional r, Ord r) => (Cell r -> i -> Split i v p) -> Cell r -> i -> QuadTree v p r
    """  #239 (line in Coconut source)
    return QuadTree(c, _built(split, c, x))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(build)  #236 (line in Coconut source)


def _withCells(c: Cell, tree: Tree[T.Any, T.Any]) -> Tree[T.Any, T.Any]:  #243 (line in Coconut source)
    return (Leaf(Ext(tree.value, c))  #244 (line in Coconut source)
        if (_coconut.isinstance)(tree, Leaf)  #245 (line in Coconut source)
        else Node(  #246 (line in Coconut source)
            Ext(tree.value, c),  #247 (line in Coconut source)
            Corners(*(_withCells(d, q) for d, q in zip(splitCell(c), tree.quadrants)))))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_withCells)  #243 (line in Coconut source)


def withCells(tree: QuadTree[T.Any, T.Any]) -> QuadTree[T.Any, T.Any]:  #253 (line in Coconut source)
    """
    withCells :: (Fractional r, Ord r) => QuadTree v p r -> QuadTree (v :+ Cell r) (p :+ Cell r) r
    """  #256 (line in Coconut source)
    return QuadTree(tree.startingCell, _withCells(tree.startingCell, tree.tree))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCells)  #253 (line in Coconut source)


def _splitPoints(c: Cell, points: T.List[T.Any]) -> Split[T.Any, T.Any, T.Any]:  #260 (line in Coconut source)
    return (Yes((), partitionPoints(c, points))  #261 (line in Coconut source)
        if len(points) > 1  #262 (line in Coconut source)
        else No(Just(points[0]) if points else nothing))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_splitPoints)  #260 (line in Coconut source)


_coconut_typevar_P_10 = _coconut.typing.TypeVar("_coconut_typevar_P_10", infer_variance=True)  #267 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def fromPointsBox(c: Cell, points: _coconut.typing.Iterable[_coconut_typevar_P_10]) -> QuadTree[(_coconut.typing.Tuple[()]), Maybe[_coconut_typevar_P_10]]:  #267 (line in Coconut source)
    """
    fromPointsBox :: (Fractional r, Ord r) => Cell r -> [Point 2 r :+ p] -> QuadTree () (Maybe (Point 2 r :+ p)) r
    -- divides a cell until there's at most one of the points, which have to be different, in
    -- each part
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(build)(_splitPoints, c, list(points))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPointsBox)  #267 (line in Coconut source)


_coconut_typevar_P_11 = _coconut.typing.TypeVar("_coconut_typevar_P_11", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def fromPoints(points: _coconut.typing.Iterable[_coconut_typevar_P_11]) -> QuadTree[(_coconut.typing.Tuple[()]), Maybe[_coconut_typevar_P_11]]:  #276 (line in Coconut source)
    """
    fromPoints :: (RealFrac r, Ord r) => NonEmpty (Point 2 r :+ p) -> QuadTree () (Maybe (Point 2 r :+ p)) r
    """  #279 (line in Coconut source)
    _coconut_where_given_0 = list(points)  #281 (line in Coconut source)


    return _coconut_tail_call_of(fromPointsBox)(fitsRectangle(boundingBoxList(_coconut_where_given_0)), _coconut_where_given_0)  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPoints)  #276 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    def _leafAt(q: T.Any, c: Cell, tree: Tree[T.Any, T.Any]) -> T.Any:  #284 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #284 (line in Coconut source)
            if _coconut.isinstance(tree, Leaf) or _coconut.isinstance(tree, Node):  #284 (line in Coconut source)
                pass  #284 (line in Coconut source)
            else:  #284 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #284 (line in Coconut source)
        if _coconut.isinstance(tree, Leaf):  #286 (line in Coconut source)
            p = tree.value  #286 (line in Coconut source)
            return Ext(p, c)  #286 (line in Coconut source)
        if _coconut.isinstance(tree, Node):  #287 (line in Coconut source)
            qs = tree.quadrants  #287 (line in Coconut source)
            _coconut_where_i_0 = quadrantOf(q, c)  #288 (line in Coconut source)


            return _leafAt(q, splitCell(c)[_coconut_where_i_0], qs[_coconut_where_i_0])  #287 (line in Coconut source)

        raise _coconut.NotImplementedError  #284 (line in Coconut source)
else:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    @_coconut_match_params('3 q, c, tree', {"q": 'T.Any', "c": 'Cell', "tree": 'Tree[T.Any, T.Any]', "return": 'T.Any'})  #284 (line in Coconut source)
    def _leafAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)

        while True:  #284 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #284 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
            if not _coconut_match_check_1:  #286 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("c" not in _coconut_match_kwargs):  #286 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_args[1]  #286 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #286 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Leaf):  #286 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Leaf and _coconut.len(_coconut_match_temp_6) == 1 else _coconut_match_data_fields(_coconut_match_temp_6, Leaf, 'Leaf', 1)  #286 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #286 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_7[0]  #286 (line in Coconut source)
                            if not _coconut_match_kwargs:  #286 (line in Coconut source)
                                _coconut_match_check_1 = True  #286 (line in Coconut source)
                if _coconut_match_check_1:  #286 (line in Coconut source)
                    c = _coconut_match_set_name_c  #286 (line in Coconut source)
                    p = _coconut_match_set_name_p  #286 (line in Coconut source)

                    return _coconut_tail_call_of(Ext)(p, c)  #286 (line in Coconut source)

            if not _coconut_match_check_1:  #287 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("q" not in _coconut_match_kwargs) and ("c" not in _coconut_match_kwargs):  #287 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_args[0]  #287 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_args[1]  #287 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #287 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Node):  #287 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Node and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Node, 'Node', 2)  #287 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #287 (line in Coconut source)
                            _coconut_match_set_name_qs = _coconut_match_temp_9[1]  #287 (line in Coconut source)
                            if not _coconut_match_kwargs:  #287 (line in Coconut source)
                                _coconut_match_check_1 = True  #287 (line in Coconut source)
                if _coconut_match_check_1:  #287 (line in Coconut source)
                    q = _coconut_match_set_name_q  #287 (line in Coconut source)
                    c = _coconut_match_set_name_c  #287 (line in Coconut source)
                    qs = _coconut_match_set_name_qs  #287 (line in Coconut source)

                    _coconut_where_i_0 = quadrantOf(q, c)  #288 (line in Coconut source)


                    try:  #287 (line in Coconut source)
                        _coconut_tre_check_0 = _leafAt is _coconut_recursive_func_0  #287 (line in Coconut source)
                    except _coconut.NameError:  #287 (line in Coconut source)
                        _coconut_tre_check_0 = False  #287 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #287 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (q, splitCell(c)[_coconut_where_i_0], qs[_coconut_where_i_0],), {}  #287 (line in Coconut source)
                        continue  #287 (line in Coconut source)
                    else:  #287 (line in Coconut source)
                        return _coconut_tail_call_of(_leafAt)(q, splitCell(c)[_coconut_where_i_0], qs[_coconut_where_i_0])  #287 (line in Coconut source)



            if _coconut_match_check_1 is False:  #284 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _leafAt', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)
            return None  #284 (line in Coconut source)

    _coconut_recursive_func_0 = _leafAt  #284 (line in Coconut source)



@_coconut_tco  #291 (line in Coconut source)
def findLeaf(q: T.Any, tree: QuadTree[T.Any, T.Any]) -> Maybe[T.Any]:  #291 (line in Coconut source)
    """
    findLeaf :: (Fractional r, Ord r) => Point 2 r -> QuadTree v p r -> Maybe (p :+ Cell r)
    -- the leaf that a point is in, and its cell
    """  #295 (line in Coconut source)
    if (inCell)(q, tree.startingCell):  #298 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_leafAt(q, tree.startingCell, tree.tree))  #297 (line in Coconut source)
    return nothing  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findLeaf)  #291 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def completeTree(c: Cell) -> QuadTree[(_coconut.typing.Tuple[()]), (_coconut.typing.Tuple[()])]:  #303 (line in Coconut source)
    """
    completeTree :: (Fractional r, Ord r) => Cell r -> QuadTree () () r
    -- down to cells whose width is 1
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(build)(  #308 (line in Coconut source)
        lambda _c, w: No(()) if w == 0 else Yes((), Corners(w - 1, w - 1, w - 1, w - 1)),  #309 (line in Coconut source)
        c,  #310 (line in Coconut source)
        c.widthIndex)  #311 (line in Coconut source)


# Zeros.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completeTree)  #303 (line in Coconut source)


@deriving(Ord, Read)  #318 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Sign'))  #319 (line in Coconut source)
class _coconut_union_Sign(_coconut.union_base):  #319 (line in Coconut source)
    """
    data Sign = Negative | Zero | Positive
    """  #322 (line in Coconut source)
    __slots__ = ()  #319 (line in Coconut source)
    if TYPE_CHECKING:  #319 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Negative], _coconut.typing.Type[Zero], _coconut.typing.Type[Positive]], ...]]'  #319 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Sign]]'  #319 (line in Coconut source)
    else:  #319 (line in Coconut source)
        _coconut_union_variants = ('Negative', 'Zero', 'Positive')  #319 (line in Coconut source)
class Negative(_coconut_union_Sign, _coconut.collections.namedtuple("Negative", ()), _coconut.union_variant):  #323 (line in Coconut source)
    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ()  #323 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)

class Zero(_coconut_union_Sign, _coconut.collections.namedtuple("Zero", ()), _coconut.union_variant):  #324 (line in Coconut source)
    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ()  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)

class Positive(_coconut_union_Sign, _coconut.collections.namedtuple("Positive", ()), _coconut.union_variant):  #325 (line in Coconut source)
    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ()  #325 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)



if TYPE_CHECKING:  #319 (line in Coconut source)
    Sign: _coconut.typing.TypeAlias = Negative | Zero | Positive  #319 (line in Coconut source)
else:  #319 (line in Coconut source)
    _coconut_union_Sign.__union_variants__ = (Negative, Zero, Positive)  #319 (line in Coconut source)
    _coconut_union_Sign.__union__ = _coconut_union_Sign  #319 (line in Coconut source)
    Sign = _coconut_union_Sign  #319 (line in Coconut source)

if TYPE_CHECKING:  #328 (line in Coconut source)
    def fromOrdering(o: Ordering) -> Sign:  #328 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #328 (line in Coconut source)
            if _coconut.isinstance(o, _coconut.unhandled_data_type(LT, 0)[0] or LT) or _coconut.isinstance(o, _coconut.unhandled_data_type(EQ, 0)[0] or EQ) or _coconut.isinstance(o, _coconut.unhandled_data_type(GT, 0)[0] or GT):  #328 (line in Coconut source)
                pass  #328 (line in Coconut source)
            else:  #328 (line in Coconut source)
                _coconut.match_must_be_total(o)  #328 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, LT, 'LT', 0)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EQ, 'EQ', 0)  # type: _coconut_matched_fields  #335 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, GT, 'GT', 0)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(LT, _coconut.typing.cast(LT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #330 (line in Coconut source)
        if _coconut.is_instance(o, _coconut_case_instance_0):  #330 (line in Coconut source)
            """
        fromOrdering :: Ordering -> Sign
        """  #333 (line in Coconut source)
            return Negative()  #334 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EQ, _coconut.typing.cast(EQ, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #335 (line in Coconut source)
        if _coconut.is_instance(o, _coconut_case_instance_1):  #335 (line in Coconut source)
            return Zero()  #335 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GT, _coconut.typing.cast(GT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #336 (line in Coconut source)
        if _coconut.is_instance(o, _coconut_case_instance_2):  #336 (line in Coconut source)
            return Positive()  #336 (line in Coconut source)


        raise _coconut.NotImplementedError  #328 (line in Coconut source)
else:  #328 (line in Coconut source)
    @_coconut_match_params('1 o', {"o": 'Ordering', "return": 'Sign'})  #328 (line in Coconut source)
    def fromOrdering(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        if not _coconut_match_check_2:  #330 (line in Coconut source)
            if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, LT if TYPE_CHECKING or _coconut_type(LT) is _coconut_type else _coconut_checkable(LT)):  #330 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, LT, 'LT', 0)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_2 = True  #330 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #330 (line in Coconut source)
                        _coconut_match_check_2 = None  #330 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, LT, 'LT', 0, ())  #330 (line in Coconut source)
            if _coconut_match_check_2:  #330 (line in Coconut source)

                """
        fromOrdering :: Ordering -> Sign
        """  #333 (line in Coconut source)
                return Negative()  #334 (line in Coconut source)

        if not _coconut_match_check_2:  #335 (line in Coconut source)
            if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, EQ if TYPE_CHECKING or _coconut_type(EQ) is _coconut_type else _coconut_checkable(EQ)):  #335 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, EQ, 'EQ', 0)  # type: _coconut_matched_fields  #335 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_2 = True  #335 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #335 (line in Coconut source)
                        _coconut_match_check_2 = None  #335 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, EQ, 'EQ', 0, ())  #335 (line in Coconut source)
            if _coconut_match_check_2:  #335 (line in Coconut source)

                return Zero()  #335 (line in Coconut source)

        if not _coconut_match_check_2:  #336 (line in Coconut source)
            if _coconut_match_args_len == 1:  #336 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, GT if TYPE_CHECKING or _coconut_type(GT) is _coconut_type else _coconut_checkable(GT)):  #336 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, GT, 'GT', 0)  # type: _coconut_matched_fields  #336 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #336 (line in Coconut source)
                        if not _coconut_match_kwargs:  #336 (line in Coconut source)
                            _coconut_match_check_2 = True  #336 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #336 (line in Coconut source)
                        _coconut_match_check_2 = None  #336 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, GT, 'GT', 0, ())  #336 (line in Coconut source)
            if _coconut_match_check_2:  #336 (line in Coconut source)

                return Positive()  #336 (line in Coconut source)



        if not _coconut_match_check_2:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromOrdering', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #328 (line in Coconut source)




_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #339 (line in Coconut source)

def fromSignum(func: _coconut.typing.Callable[[_coconut_typevar_B_1], T.Any], x: _coconut_typevar_B_1) -> Sign:  #339 (line in Coconut source)
    """
    fromSignum :: (Num a, Eq a) => (b -> a) -> b -> Sign
    """  #342 (line in Coconut source)
    _coconut_where_y_0 = func(x)  #344 (line in Coconut source)


    return Negative() if _coconut_where_y_0 < 0 else Zero() if _coconut_where_y_0 == 0 else Positive()  #343 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSignum)  #339 (line in Coconut source)


def limitWidthTo(  #347 (line in Coconut source)
    smallest: int,  #348 (line in Coconut source)
    split: Splitter[T.Any, T.Any, T.Any]  #349 (line in Coconut source)
    ) -> Splitter[T.Any, T.Any, T.Any]:  #350 (line in Coconut source)
    """
    limitWidthTo :: WidthIndex -> Limiter r i v p
    -- doesn't divide cells that have this index, whose leaves are then a Left of what they'd
    -- be divided by
    """  #355 (line in Coconut source)
    return _coconut_partial(_limited, smallest, split)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitWidthTo)  #347 (line in Coconut source)


def _limited(  #359 (line in Coconut source)
    smallest: int,  #360 (line in Coconut source)
    split: Splitter[T.Any, T.Any, T.Any],  #361 (line in Coconut source)
    c: Cell,  #362 (line in Coconut source)
    x: T.Any  #363 (line in Coconut source)
    ) -> Split[T.Any, T.Any, T.Any]:  #364 (line in Coconut source)
    _coconut_where_found_0 = split(c, x)  #371 (line in Coconut source)


    return (No(Right(_coconut_where_found_0.value))  #365 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_where_found_0, No) else  #366 (line in Coconut source)
        _coconut_where_found_0 if smallest < c.widthIndex  #368 (line in Coconut source)
        else No(Left(x)))  #369 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limited)  #359 (line in Coconut source)


def shouldSplitZeros(  #374 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #375 (line in Coconut source)
    c: Cell,  #376 (line in Coconut source)
    signs: Corners[T.Any]  #377 (line in Coconut source)
    ) -> Split[T.Any, T.Any, T.Any]:  #378 (line in Coconut source)
    """
    shouldSplitZeros :: (Fractional r, Eq sign) => (Point 2 r -> sign) -> Splitter r (Quadrants sign) (Quadrants sign) sign
    -- divides a cell whose corners don't all have the same sign
    """  #382 (line in Coconut source)
    nw, ne, se, sw = signs  #383 (line in Coconut source)
    if nw == ne == se == sw:  #384 (line in Coconut source)
        return No(ne)  #385 (line in Coconut source)
    whole, half = cellWidth(c), pow_(c.widthIndex - 1)  #386 (line in Coconut source)
    at = lambda x, y: func(c.lowerLeft + Vector2(x, y))  #387 (line in Coconut source)
    m, n, e, s, w = (  #388 (line in Coconut source)
        at(half, half), at(half, whole), at(whole, half), at(half, 0), at(0, half))  #389 (line in Coconut source)
    return Yes(  #391 (line in Coconut source)
        signs,  #392 (line in Coconut source)
        Corners(  #393 (line in Coconut source)
            Corners(nw, n, m, w),  #394 (line in Coconut source)
            Corners(n, ne, e, m),  #395 (line in Coconut source)
            Corners(m, e, se, s),  #396 (line in Coconut source)
            Corners(w, m, s, sw)))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldSplitZeros)  #374 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def fromZerosWith(  #402 (line in Coconut source)
    limit: _coconut.typing.Callable[[Splitter[T.Any, T.Any, T.Any]], Splitter[T.Any, T.Any, T.Any]],  #403 (line in Coconut source)
    c: Cell,  #404 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #405 (line in Coconut source)
    ) -> QuadTree[Corners[Sign], Either[Corners[Sign], Sign]]:  #406 (line in Coconut source)
    """
    fromZerosWith :: (Fractional r, Ord r, Eq a, Num a) => Limiter r (Corners Sign) (Corners Sign) Sign -> Cell r -> (Point 2 r -> a) -> QuadTree (Quadrants Sign) (Signs Sign) r
    """  #409 (line in Coconut source)
    _coconut_where_signOf_0 = _coconut_partial(fromSignum, func)  #413 (line in Coconut source)


    return _coconut_tail_call_of(build)(  #410 (line in Coconut source)
        limit(_coconut_partial(shouldSplitZeros, _coconut_where_signOf_0)), c, Corners(*map(_coconut_where_signOf_0, cellCorners(c))))  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromZerosWith)  #402 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def fromZeros(  #416 (line in Coconut source)
    c: Cell,  #417 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #418 (line in Coconut source)
    ) -> QuadTree[Corners[Sign], Either[Corners[Sign], Sign]]:  #419 (line in Coconut source)
    """
    fromZeros :: (Fractional r, Ord r, Num a, Eq a, v ~ Quadrants Sign) => Cell r -> (Point 2 r -> a) -> QuadTree v (Either v Sign) r
    -- where a function is zero, in cells down to half a unit wide, as long as not all of the
    -- first cell's corners have the same sign
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(fromZerosWith)(_coconut_partial(limitWidthTo, -1), c, func)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromZeros)  #416 (line in Coconut source)


def isZeroCell(zero: T.Any, leaf: Either[T.Any, T.Any]) -> bool:  #428 (line in Coconut source)
    """
    isZeroCell :: Eq sign => sign -> Either v sign -> Bool
    -- whether the function is zero somewhere in a leaf
    """  #432 (line in Coconut source)
    return (isinstance)(leaf, Left) or leaf == Right(zero)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isZeroCell)  #428 (line in Coconut source)


__all__ = [  #436 (line in Coconut source)
    "build",  #437 (line in Coconut source)
    "Cell",  #438 (line in Coconut source)
    "cellCorners",  #439 (line in Coconut source)
    "cellSides",  #440 (line in Coconut source)
    "cellWidth",  #441 (line in Coconut source)
    "completeTree",  #442 (line in Coconut source)
    "findLeaf",  #443 (line in Coconut source)
    "fitsRectangle",  #444 (line in Coconut source)
    "foldTree",  #445 (line in Coconut source)
    "fromOrdering",  #446 (line in Coconut source)
    "fromPoints",  #447 (line in Coconut source)
    "fromPointsBox",  #448 (line in Coconut source)
    "fromSignum",  #449 (line in Coconut source)
    "fromZeros",  #450 (line in Coconut source)
    "fromZerosWith",  #451 (line in Coconut source)
    "height",  #452 (line in Coconut source)
    "inCell",  #453 (line in Coconut source)
    "isZeroCell",  #454 (line in Coconut source)
    "Leaf",  #455 (line in Coconut source)
    "leaves",  #456 (line in Coconut source)
    "limitWidthTo",  #457 (line in Coconut source)
    "midPoint",  #458 (line in Coconut source)
    "Negative",  #459 (line in Coconut source)
    "No",  #460 (line in Coconut source)
    "Node",  #461 (line in Coconut source)
    "partitionPoints",  #462 (line in Coconut source)
    "perLevel",  #463 (line in Coconut source)
    "Positive",  #464 (line in Coconut source)
    "pow_",  #465 (line in Coconut source)
    "quadrantOf",  #466 (line in Coconut source)
    "QuadTree",  #467 (line in Coconut source)
    "shouldSplitZeros",  #468 (line in Coconut source)
    "Sign",  #469 (line in Coconut source)
    "Split",  #470 (line in Coconut source)
    "splitCell",  #471 (line in Coconut source)
    "Splitter",  #472 (line in Coconut source)
    "toBox",  #473 (line in Coconut source)
    "toRoseTree",  #474 (line in Coconut source)
    "Tree",  #475 (line in Coconut source)
    "withCells",  #476 (line in Coconut source)
    "Yes",  #477 (line in Coconut source)
    "Zero"]  #478 (line in Coconut source)
