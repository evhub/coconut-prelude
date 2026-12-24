#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65784675

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/ErrBars.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.ErrBars (the Chart package): error bars.

    PlotErrBars("measured", values=[symErrPoint(x, y, 0, 0.5) for x, y in points])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #11 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #12 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import strokePath  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LineTo  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import MoveTo  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Path  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PointMapFn  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import mapXY  #17 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #20 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_ErrValue(_coconut.typing.Tuple['_coconut_typevar_X_0', '_coconut_typevar_X_0', '_coconut_typevar_X_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0]):  #20 (line in Coconut source)
        __match_args__ = ('low', 'best', 'high')  #20 (line in Coconut source)
        def __new__(cls, low: '_coconut_typevar_X_0', best: '_coconut_typevar_X_0', high: '_coconut_typevar_X_0'):  #20 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def low(self) -> '_coconut_typevar_X_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def best(self) -> '_coconut_typevar_X_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def high(self) -> '_coconut_typevar_X_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_ErrValue(_coconut.typing.NamedTuple("ErrValue", [("low", '_coconut_typevar_X_0'), ("best", '_coconut_typevar_X_0'), ("high", '_coconut_typevar_X_0')]), _coconut.typing.Generic[_coconut_typevar_X_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class ErrValue(_coconut_data_fields_ErrValue[_coconut_typevar_X_0], _coconut.typing.Generic[_coconut_typevar_X_0]):  #20 (line in Coconut source)
    """
    data ErrValue x = ErrValue {ev_low, ev_best, ev_high :: x}
    """  #23 (line in Coconut source)


    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('low', 'best', 'high')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        low: _coconut_typevar_X_0  #20 (line in Coconut source)
        best: _coconut_typevar_X_0  #20 (line in Coconut source)
        high: _coconut_typevar_X_0  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, best, high,) = _coconut.data_field_getters(3)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'best', 'high'))  #20 (line in Coconut source)

_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #26 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_ErrPoint(_coconut.typing.Tuple['ErrValue[_coconut_typevar_X_1]', 'ErrValue[_coconut_typevar_Y_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_0]):  #26 (line in Coconut source)
        __match_args__ = ('x', 'y')  #26 (line in Coconut source)
        def __new__(cls, x: 'ErrValue[_coconut_typevar_X_1]', y: 'ErrValue[_coconut_typevar_Y_0]'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def x(self) -> 'ErrValue[_coconut_typevar_X_1]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def y(self) -> 'ErrValue[_coconut_typevar_Y_0]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_ErrPoint(_coconut.typing.NamedTuple("ErrPoint", [("x", 'ErrValue[_coconut_typevar_X_1]'), ("y", 'ErrValue[_coconut_typevar_Y_0]')]), _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class ErrPoint(_coconut_data_fields_ErrPoint[_coconut_typevar_X_1, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_0]):  #26 (line in Coconut source)
    """
    data ErrPoint x y = ErrPoint {ep_x :: ErrValue x, ep_y :: ErrValue y}
    """  #29 (line in Coconut source)


    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('x', 'y')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        x: ErrValue[_coconut_typevar_X_1]  #26 (line in Coconut source)
        y: ErrValue[_coconut_typevar_Y_0]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #26 (line in Coconut source)

def symErrPoint(x: T.Any, y: T.Any, dx: T.Any, dy: T.Any) -> ErrPoint[T.Any, T.Any]:  #32 (line in Coconut source)
    """
    symErrPoint :: (Num a, Num b) => a -> b -> a -> b -> ErrPoint a b
    -- a point, and how much more or less it could be
    """  #36 (line in Coconut source)
    return ErrPoint(ErrValue(x - dx, x, x + dx), ErrValue(y - dy, y, y + dy))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symErrPoint)  #32 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_PlotErrBars(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]', 'LineStyle', 'float', 'float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_Y_1]):  #40 (line in Coconut source)
        __match_args__ = ('title', 'values', 'line_style', 'tick_length', 'overhang')  #40 (line in Coconut source)
        def __new__(cls,  #40 (line in Coconut source)
            title: 'str',  #41 (line in Coconut source)
            values: '_coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]',  #42 (line in Coconut source)
            line_style: 'LineStyle',  #43 (line in Coconut source)
            tick_length: 'float',  #44 (line in Coconut source)
            overhang: 'float'):  #45 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def title(self) -> 'str':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def line_style(self) -> 'LineStyle':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def tick_length(self) -> 'float':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def overhang(self) -> 'float':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_PlotErrBars(_coconut.typing.NamedTuple("PlotErrBars", [("title", 'str'), ("values", '_coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]'), ("line_style", 'LineStyle'), ("tick_length", 'float'), ("overhang", 'float')]), _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_Y_1]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class PlotErrBars(_coconut_data_fields_PlotErrBars[_coconut_typevar_X_2, _coconut_typevar_Y_1], _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_Y_1]):  #40 (line in Coconut source)
    """
    data PlotErrBars x y = PlotErrBars {_plot_errbars_title, _plot_errbars_line_style, _plot_errbars_tick_length, _plot_errbars_overhang, _plot_errbars_values}
    """  #49 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('title', 'values', 'line_style', 'tick_length', 'overhang')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        title: str  #40 (line in Coconut source)
        values: _coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]  #40 (line in Coconut source)
        line_style: LineStyle  #40 (line in Coconut source)
        tick_length: float  #40 (line in Coconut source)
        overhang: float  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, values, line_style, tick_length, overhang,) = _coconut.data_field_getters(5)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls,  #40 (line in Coconut source)
        title: str="",  #41 (line in Coconut source)
        values: _coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]=(),  #42 (line in Coconut source)
        line_style: LineStyle=solidLine(1, _coconut_iter_getitem(defaultColorSeq, 0)),  #43 (line in Coconut source)
        tick_length: float=3.0,  #44 (line in Coconut source)
        overhang: float=0.0):  #45 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, values, line_style, tick_length, overhang))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #40 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "values": __new__.__defaults__[1], "line_style": __new__.__defaults__[2], "tick_length": __new__.__defaults__[3], "overhang": __new__.__defaults__[4]}  #40 (line in Coconut source)

    @_coconut_tco  #51 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_2, _coconut_typevar_Y_1]:  #51 (line in Coconut source)
        return _coconut_tail_call_of(Plot)(  #52 (line in Coconut source)
            lambda place: mapM_(_coconut_base_compose(_coconut_partial(_mapped, place), (_coconut_partial(_draw, self), 0, False)), self.values),  #53 (line in Coconut source)
            [(self.title, _coconut_partial(_in_legend, self)),], (  #54 (line in Coconut source)
                [x for p in self.values for x in (p.x.low, p.x.high)],  #56 (line in Coconut source)
                [y for p in self.values for y in (p.y.low, p.y.high)]))  #57 (line in Coconut source)


#: plot_errbars_title :: Lens' (PlotErrBars x y) String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'values', 'line_style', 'tick_length', 'overhang'))  #52 (line in Coconut source)

plot_errbars_title: Lens = field("title")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
#: plot_errbars_line_style :: Lens' (PlotErrBars x y) LineStyle
plot_errbars_line_style: Lens = field("line_style")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
#: plot_errbars_tick_length :: Lens' (PlotErrBars x y) Double
plot_errbars_tick_length: Lens = field("tick_length")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
#: plot_errbars_overhang :: Lens' (PlotErrBars x y) Double
plot_errbars_overhang: Lens = field("overhang")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
#: plot_errbars_values :: Lens' (PlotErrBars x y) [ErrPoint x y]
plot_errbars_values: Lens = field("values")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


def _mapped(place: PointMapFn[T.Any, T.Any], p: ErrPoint[T.Any, T.Any]) -> ErrPoint[float, float]:  #74 (line in Coconut source)
    low, best, high = (mapXY(place, *xy) for xy in zip(p.x, p.y))  #75 (line in Coconut source)
    return ErrPoint(ErrValue(low.x, best.x, high.x), ErrValue(low.y, best.y, high.y))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #74 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _draw(p: PlotErrBars, at: ErrPoint[float, float]) -> BackendProgram[Unit]:  #79 (line in Coconut source)
# (y goes down, so the low end is further down)
    tick, over = p.tick_length, p.overhang  #81 (line in Coconut source)
    (xl, x, xh), (yl, y, yh) = at  #82 (line in Coconut source)
    lines = [  #83 (line in Coconut source)
        ((xl - over, y), (xh + over, y)),  #84 (line in Coconut source)
        ((x, yl + over), (x, yh - over)),  #85 (line in Coconut source)
        *(((end, y - tick), (end, y + tick)) for end in (xl, xh) if xl != xh),  #86 (line in Coconut source)
        *(((x - tick, end), (x + tick, end)) for end in (yl, yh) if yl != yh)]  #87 (line in Coconut source)
    return _coconut_tail_call_of(withLineStyle)(p.line_style, strokePath(Path(tuple(  #89 (line in Coconut source)
        (step for start, end in lines for step in (MoveTo(Point(*start)), LineTo(Point(*end))))))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw)  #79 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _in_legend(p: PlotErrBars, r: Rect) -> BackendProgram[Unit]:  #94 (line in Coconut source)
    size = min((r.end.x - r.start.x) / 6, (r.end.y - r.start.y) / 2)  #95 (line in Coconut source)
    middle = (r.start.y + r.end.y) / 2  #96 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(  #97 (line in Coconut source)
        lambda x: _draw(p, symErrPoint(x, middle, size, size)), [r.start.x, (r.start.x + r.end.x) / 2, r.end.x])  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_legend)  #94 (line in Coconut source)


__all__ = [  #102 (line in Coconut source)
    "ErrValue",  #103 (line in Coconut source)
    "ErrPoint",  #104 (line in Coconut source)
    "symErrPoint",  #105 (line in Coconut source)
    "PlotErrBars",  #106 (line in Coconut source)
    "plot_errbars_title",  #107 (line in Coconut source)
    "plot_errbars_line_style",  #108 (line in Coconut source)
    "plot_errbars_tick_length",  #109 (line in Coconut source)
    "plot_errbars_overhang",  #110 (line in Coconut source)
    "plot_errbars_values"]  #111 (line in Coconut source)
