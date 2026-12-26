#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f11c536

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Brick/BorderMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.BorderMap: what's on the edges of a rectangle, which is how borders that
touch find each other to join.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.Brick.Types.Common import Edges  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Brick.Types.Common import Location  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Brick.Types.Common import eBottomL  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Brick.Types.Common import eLeftL  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Brick.Types.Common import eRightL  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Brick.Types.Common import eTopL  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Brick.Types.Common import origin  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Brick.Types.Common import zipEdges  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.IMap import IMap  #12 (line in Coconut source)
from prelude.Data.IMap import Run  #12 (line in Coconut source)
from prelude.Data.IMap import addToKeys  #12 (line in Coconut source)
from prelude.Data.IMap import fromList  #12 (line in Coconut source)
from prelude.Data.IMap import insert as _insert_run  #12 (line in Coconut source)
from prelude.Data.IMap import lookup as _lookup_key  #12 (line in Coconut source)
from prelude.Data.IMap import restrict  #12 (line in Coconut source)
from prelude.Data.IMap import empty as _no_runs  #21 (line in Coconut source)
from prelude.Data.IMap import unsafeUnion as _union_runs  #21 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_BorderMap(_coconut.typing.Tuple['Edges[int]', 'Edges[IMap[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('coordinates', 'values')  #24 (line in Coconut source)
        def __new__(cls, coordinates: 'Edges[int]', values: 'Edges[IMap[_coconut_typevar_A_0]]'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def coordinates(self) -> 'Edges[int]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def values(self) -> 'Edges[IMap[_coconut_typevar_A_0]]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_BorderMap(_coconut.NamedTuple("BorderMap", [("coordinates", 'Edges[int]'), ("values", 'Edges[IMap[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class BorderMap(_coconut_data_fields_BorderMap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    data BorderMap a -- instance Eq, Functor BorderMap
    -- where the edges are, and what's on each of them; the corners are in two
    """  #28 (line in Coconut source)

    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('coordinates', 'values')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        coordinates: Edges[int]  #24 (line in Coconut source)
        values: Edges[IMap[_coconut_typevar_A_0]]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (coordinates, values,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> BorderMap[_coconut_typevar_B_0]:  #30 (line in Coconut source)
        return BorderMap(  #30 (line in Coconut source)
            self.coordinates, self.values.__fmap__(lambda runs: runs.__fmap__(func)))  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('coordinates', 'values'))  #30 (line in Coconut source)

def emptyCoordinates(edges: Edges[int]) -> BorderMap[T.Any]:  #35 (line in Coconut source)
    """emptyCoordinates :: Edges Int -> BorderMap a -- with nothing on them"""  #36 (line in Coconut source)
    return BorderMap(edges, Edges.__pure__(_no_runs))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyCoordinates)  #35 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def clear(m: BorderMap[T.Any]) -> BorderMap[T.Any]:  #40 (line in Coconut source)
    """clear :: BorderMap a -> BorderMap b"""  #41 (line in Coconut source)
    return _coconut_tail_call_of(emptyCoordinates)(m.coordinates)  #42 (line in Coconut source)


#: empty :: BorderMap a -- of a rectangle with no inside
if not TYPE_CHECKING: _coconut_lazy_annotate_def(clear)  #40 (line in Coconut source)


empty: BorderMap[T.Any] = emptyCoordinates(Edges(0, -1, 0, -1))  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def singleton(at: Location, x: _coconut_typevar_A_1) -> BorderMap[_coconut_typevar_A_1]:  #49 (line in Coconut source)
    """singleton :: Location -> a -> BorderMap a"""  #50 (line in Coconut source)
    return _coconut_tail_call_of(translate)(at, insert(origin, x, emptyCoordinates(Edges(0, 0, 0, 0))))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #49 (line in Coconut source)


def coordinates(m: BorderMap[T.Any]) -> Edges[int]:  #54 (line in Coconut source)
    """coordinates :: BorderMap a -> Edges Int"""  #55 (line in Coconut source)
    return m.coordinates  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coordinates)  #54 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def bounds(m: BorderMap[T.Any]) -> Edges[(_coconut.typing.Tuple[int, int])]:  #59 (line in Coconut source)
    """bounds :: BorderMap a -> Edges (Int, Int) -- the keys that each edge can have"""  #60 (line in Coconut source)
    return _coconut_tail_call_of(_neighbors)(m.coordinates)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounds)  #59 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #64 (line in Coconut source)

def values(m: BorderMap[_coconut_typevar_A_2]) -> Edges[IMap[_coconut_typevar_A_2]]:  #64 (line in Coconut source)
    """values :: BorderMap a -> Edges (IMap a)"""  #65 (line in Coconut source)
    return m.values  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(values)  #64 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _neighbors(edges: Edges[int]) -> Edges[(_coconut.typing.Tuple[int, int])]:  #69 (line in Coconut source)
    _coconut_where_across_0 = (edges.eLeft, edges.eRight)  #71 (line in Coconut source)
    _coconut_where_down_0 = (edges.eTop, edges.eBottom)  #72 (line in Coconut source)


    return _coconut_tail_call_of(Edges)(_coconut_where_across_0, _coconut_where_across_0, _coconut_where_down_0, _coconut_where_down_0)  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_neighbors)  #69 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _along(  #75 (line in Coconut source)
    here: int,  #76 (line in Coconut source)
    bound: (_coconut.typing.Tuple[int, int]),  #77 (line in Coconut source)
    row: int,  #78 (line in Coconut source)
    start: int,  #79 (line in Coconut source)
    run: Run[T.Any],  #80 (line in Coconut source)
    runs: IMap[T.Any]  #81 (line in Coconut source)
    ) -> IMap[T.Any]:  #82 (line in Coconut source)
    """Onto an edge that goes the same way."""  #83 (line in Coconut source)
    _coconut_where_first_0 = max(start, bound[0])  #89 (line in Coconut source)
    _coconut_where_last_0 = min(start + run.len - 1, bound[1])  #90 (line in Coconut source)


    if row != here or _coconut_where_last_0 < _coconut_where_first_0:  #86 (line in Coconut source)
        return runs  #86 (line in Coconut source)
    return _coconut_tail_call_of(_insert_run)(_coconut_where_first_0, Run(_coconut_where_last_0 - _coconut_where_first_0 + 1, run.val), runs)  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #75 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _across(  #93 (line in Coconut source)
    here: int,  #94 (line in Coconut source)
    bound: (_coconut.typing.Tuple[int, int]),  #95 (line in Coconut source)
    row: int,  #96 (line in Coconut source)
    start: int,  #97 (line in Coconut source)
    run: Run[T.Any],  #98 (line in Coconut source)
    runs: IMap[T.Any]  #99 (line in Coconut source)
    ) -> IMap[T.Any]:  #100 (line in Coconut source)
    """Onto an edge that it crosses."""  #101 (line in Coconut source)
    if (bound[0] <= row <= bound[1] and start <= here <= start + run.len - 1):  #103 (line in Coconut source)
        return _coconut_tail_call_of(_insert_run)(row, Run(1, run.val), runs)  #102 (line in Coconut source)
    return runs  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_across)  #93 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #107 (line in Coconut source)

def insertH(at: Location, run: Run[_coconut_typevar_A_3], m: BorderMap[_coconut_typevar_A_3]) -> BorderMap[_coconut_typevar_A_3]:  #107 (line in Coconut source)
    """insertH :: Location -> Run a -> BorderMap a -> BorderMap a -- going right; only where it meets an edge"""  #108 (line in Coconut source)
    return BorderMap(m.coordinates, zipEdges(  #109 (line in Coconut source)
        lambda add, here, bound, runs: add(here, bound, at.row, at.column, run, runs),  #110 (line in Coconut source)
        Edges(_along, _along, _across, _across),  #111 (line in Coconut source)
        m.coordinates,  #112 (line in Coconut source)
        bounds(m),  #113 (line in Coconut source)
        m.values))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertH)  #107 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #118 (line in Coconut source)

def insertV(at: Location, run: Run[_coconut_typevar_A_4], m: BorderMap[_coconut_typevar_A_4]) -> BorderMap[_coconut_typevar_A_4]:  #118 (line in Coconut source)
    """insertV :: Location -> Run a -> BorderMap a -> BorderMap a -- going down"""  #119 (line in Coconut source)
    return BorderMap(m.coordinates, zipEdges(  #120 (line in Coconut source)
        lambda add, here, bound, runs: add(here, bound, at.column, at.row, run, runs),  #121 (line in Coconut source)
        Edges(_across, _across, _along, _along),  #122 (line in Coconut source)
        m.coordinates,  #123 (line in Coconut source)
        bounds(m),  #124 (line in Coconut source)
        m.values))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertV)  #118 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def insert(at: Location, x: _coconut_typevar_A_5, m: BorderMap[_coconut_typevar_A_5]) -> BorderMap[_coconut_typevar_A_5]:  #129 (line in Coconut source)
    """insert :: Location -> a -> BorderMap a -> BorderMap a"""  #130 (line in Coconut source)
    return _coconut_tail_call_of(insertV)(at, Run(1, x), m)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #129 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def lookupRow(row: int, m: BorderMap[_coconut_typevar_A_6]) -> IMap[_coconut_typevar_A_6]:  #134 (line in Coconut source)
    """lookupRow :: Int -> BorderMap a -> IMap a"""  #135 (line in Coconut source)
    return _coconut_tail_call_of(_look_up)(row, m.coordinates.eTop, m.coordinates.eBottom, m.values.eTop, m.values.eBottom, [  #136 (line in Coconut source)
        (m.coordinates.eLeft, m.values.eLeft), (m.coordinates.eRight, m.values.eRight)])  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupRow)  #134 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def lookupCol(column: int, m: BorderMap[_coconut_typevar_A_7]) -> IMap[_coconut_typevar_A_7]:  #141 (line in Coconut source)
    """lookupCol :: Int -> BorderMap a -> IMap a"""  #142 (line in Coconut source)
    return _coconut_tail_call_of(_look_up)(column, m.coordinates.eLeft, m.coordinates.eRight, m.values.eLeft, m.values.eRight, [  #143 (line in Coconut source)
        (m.coordinates.eTop, m.values.eTop), (m.coordinates.eBottom, m.values.eBottom)])  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupCol)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _look_up(  #148 (line in Coconut source)
    here: int,  #149 (line in Coconut source)
    first: int,  #150 (line in Coconut source)
    second: int,  #151 (line in Coconut source)
    on_first: IMap[T.Any],  #152 (line in Coconut source)
    on_second: IMap[T.Any],  #153 (line in Coconut source)
    crossing: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, IMap[T.Any]])]  #154 (line in Coconut source)
    ) -> IMap[T.Any]:  #155 (line in Coconut source)
    if here == first:  #156 (line in Coconut source)
        return on_first  #156 (line in Coconut source)
    if here == second:  #156 (line in Coconut source)
        return on_second  #156 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(  #156 (line in Coconut source)
        ((key, Run(1, found.x))  #157 (line in Coconut source)
        for key, runs in crossing  #158 (line in Coconut source)
        for found in [_lookup_key(here, runs),] if  #159 (line in Coconut source)
        (isinstance)(found, Just)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_look_up)  #148 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def lookupH(at: Location, run: Run[T.Any], m: BorderMap[_coconut_typevar_A_8]) -> IMap[_coconut_typevar_A_8]:  #164 (line in Coconut source)
    """lookupH :: Location -> Run ignored -> BorderMap a -> IMap a"""  #165 (line in Coconut source)
    return _coconut_tail_call_of(restrict)(at.column, run, lookupRow(at.row, m))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupH)  #164 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def lookupV(at: Location, run: Run[T.Any], m: BorderMap[_coconut_typevar_A_9]) -> IMap[_coconut_typevar_A_9]:  #169 (line in Coconut source)
    """lookupV :: Location -> Run ignored -> BorderMap a -> IMap a"""  #170 (line in Coconut source)
    return _coconut_tail_call_of(restrict)(at.row, run, lookupCol(at.column, m))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupV)  #169 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def lookup(at: Location, m: BorderMap[_coconut_typevar_A_10]) -> Maybe[_coconut_typevar_A_10]:  #174 (line in Coconut source)
    """lookup :: Location -> BorderMap a -> Maybe a"""  #175 (line in Coconut source)
    return _coconut_tail_call_of(_lookup_key)(at.row, lookupCol(at.column, m))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #174 (line in Coconut source)


def isEmpty(m: BorderMap[T.Any]) -> bool:  #179 (line in Coconut source)
    """Is there nothing on any of the edges?"""  #180 (line in Coconut source)
    return not any((runs.runs for runs in m.values))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #179 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def setCoordinates(edges: Edges[int], m: BorderMap[_coconut_typevar_A_11]) -> BorderMap[_coconut_typevar_A_11]:  #184 (line in Coconut source)
    """setCoordinates :: Edges Int -> BorderMap a -> BorderMap a -- what's known of the edges of another rectangle"""  #185 (line in Coconut source)
    if edges == m.coordinates:  #186 (line in Coconut source)
        return m  #187 (line in Coconut source)
    if isEmpty(m):  #188 (line in Coconut source)
        return _coconut_tail_call_of(emptyCoordinates)(edges)  #189 (line in Coconut source)
    return BorderMap(edges, zipEdges(  #190 (line in Coconut source)
        lambda old, new, bound, runs, look: restrict(  #191 (line in Coconut source)
            bound[0], Run(bound[1] - bound[0] + 1, ()), runs  #192 (line in Coconut source)
        ) if old == new else look(new, m),  #193 (line in Coconut source)
        m.coordinates,  #194 (line in Coconut source)
        edges,  #195 (line in Coconut source)
        _neighbors(edges),  #196 (line in Coconut source)
        m.values,  #197 (line in Coconut source)
        Edges(lookupRow, lookupRow, lookupCol, lookupCol)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCoordinates)  #184 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def crop(edges: Edges[int], m: BorderMap[_coconut_typevar_A_12]) -> BorderMap[_coconut_typevar_A_12]:  #202 (line in Coconut source)
    """crop :: Edges Int -> BorderMap a -> BorderMap a -- to no more than this"""  #203 (line in Coconut source)
    return _coconut_tail_call_of(setCoordinates)(zipEdges(call, Edges(max, min, max, min), edges, m.coordinates), m)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crop)  #202 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def expand(edges: Edges[int], m: BorderMap[_coconut_typevar_A_13]) -> BorderMap[_coconut_typevar_A_13]:  #207 (line in Coconut source)
    """expand :: Edges Int -> BorderMap a -> BorderMap a -- to no less than this"""  #208 (line in Coconut source)
    return _coconut_tail_call_of(setCoordinates)(zipEdges(call, Edges(min, max, min, max), edges, m.coordinates), m)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expand)  #207 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #212 (line in Coconut source)

def translate(by: Location, m: BorderMap[_coconut_typevar_A_14]) -> BorderMap[_coconut_typevar_A_14]:  #212 (line in Coconut source)
    """translate :: Location -> BorderMap a -> BorderMap a"""  #213 (line in Coconut source)
    return m if by == origin else BorderMap(  #214 (line in Coconut source)
        zipEdges((_coconut.operator.add), Edges(by.row, by.row, by.column, by.column), m.coordinates),  #215 (line in Coconut source)
        zipEdges(addToKeys, Edges(by.column, by.column, by.row, by.row), m.values))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translate)  #212 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #220 (line in Coconut source)

def unsafeUnion(xs: BorderMap[_coconut_typevar_A_15], ys: BorderMap[_coconut_typevar_A_15]) -> BorderMap[_coconut_typevar_A_15]:  #220 (line in Coconut source)
    """unsafeUnion :: BorderMap a -> BorderMap a -> BorderMap a -- of the same rectangle"""  #221 (line in Coconut source)
    return BorderMap(xs.coordinates, zipEdges(_union_runs, xs.values, ys.values))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeUnion)  #220 (line in Coconut source)


__all__ = [  #225 (line in Coconut source)
    "BorderMap",  #226 (line in Coconut source)
    "emptyCoordinates",  #227 (line in Coconut source)
    "clear",  #228 (line in Coconut source)
    "empty",  #229 (line in Coconut source)
    "singleton",  #230 (line in Coconut source)
    "coordinates",  #231 (line in Coconut source)
    "bounds",  #232 (line in Coconut source)
    "values",  #233 (line in Coconut source)
    "insertH",  #234 (line in Coconut source)
    "insertV",  #235 (line in Coconut source)
    "insert",  #236 (line in Coconut source)
    "lookupRow",  #237 (line in Coconut source)
    "lookupCol",  #238 (line in Coconut source)
    "lookupH",  #239 (line in Coconut source)
    "lookupV",  #240 (line in Coconut source)
    "lookup",  #241 (line in Coconut source)
    "isEmpty",  #242 (line in Coconut source)
    "setCoordinates",  #243 (line in Coconut source)
    "crop",  #244 (line in Coconut source)
    "expand",  #245 (line in Coconut source)
    "translate",  #246 (line in Coconut source)
    "unsafeUnion"]  #247 (line in Coconut source)
