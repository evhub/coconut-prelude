#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x397357a2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/Candle.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.Candle (the Chart package): candlesticks, such as
for how prices change.

    PlotCandle("prices", values=[Candle(day, low, open, mid, close, high) for … in …], fill=True)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #11 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #12 (line in Coconut source)
from prelude.Data.Colour.Names import white  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import fillPath  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import strokePath  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFillStyle  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidFillStyle  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LineTo  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import MoveTo  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Path  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PointMapFn  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rectPath  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #36 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import mapXY  #36 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Candle(_coconut.typing.Tuple['_coconut_typevar_X_0', '_coconut_typevar_Y_0', '_coconut_typevar_Y_0', '_coconut_typevar_Y_0', '_coconut_typevar_Y_0', '_coconut_typevar_Y_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #39 (line in Coconut source)
        __match_args__ = ('x', 'low', 'open_', 'mid', 'close', 'high')  #39 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_X_0', low: '_coconut_typevar_Y_0', open_: '_coconut_typevar_Y_0', mid: '_coconut_typevar_Y_0', close: '_coconut_typevar_Y_0', high: '_coconut_typevar_Y_0'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def x(self) -> '_coconut_typevar_X_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def low(self) -> '_coconut_typevar_Y_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def open_(self) -> '_coconut_typevar_Y_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def mid(self) -> '_coconut_typevar_Y_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def close(self) -> '_coconut_typevar_Y_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def high(self) -> '_coconut_typevar_Y_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Candle(_coconut.NamedTuple("Candle", [("x", '_coconut_typevar_X_0'), ("low", '_coconut_typevar_Y_0'), ("open_", '_coconut_typevar_Y_0'), ("mid", '_coconut_typevar_Y_0'), ("close", '_coconut_typevar_Y_0'), ("high", '_coconut_typevar_Y_0')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Candle(_coconut_data_fields_Candle[_coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #39 (line in Coconut source)
    """
    data Candle x y = Candle {candle_x :: x, candle_low, candle_open, candle_mid, candle_close, candle_high :: y}
    """  #42 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('x', 'low', 'open_', 'mid', 'close', 'high')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        x: _coconut_typevar_X_0  #39 (line in Coconut source)
        low: _coconut_typevar_Y_0  #39 (line in Coconut source)
        open_: _coconut_typevar_Y_0  #39 (line in Coconut source)
        mid: _coconut_typevar_Y_0  #39 (line in Coconut source)
        close: _coconut_typevar_Y_0  #39 (line in Coconut source)
        high: _coconut_typevar_Y_0  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, low, open_, mid, close, high,) = _coconut.data_field_getters(6)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'low', 'open_', 'mid', 'close', 'high'))  #39 (line in Coconut source)

_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_PlotCandle(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[Candle[_coconut_typevar_X_1, _coconut_typevar_Y_1]]', 'LineStyle', 'bool', 'FillStyle', 'FillStyle', 'float', 'float', 'float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_1]):  #45 (line in Coconut source)
        __match_args__ = ('title', 'values', 'line_style', 'fill', 'rise_fill_style', 'fall_fill_style', 'tick_length', 'width', 'centre')  #45 (line in Coconut source)
        def __new__(cls,  #45 (line in Coconut source)
            title: 'str',  #46 (line in Coconut source)
            values: '_coconut.typing.Sequence[Candle[_coconut_typevar_X_1, _coconut_typevar_Y_1]]',  #47 (line in Coconut source)
            line_style: 'LineStyle',  #48 (line in Coconut source)
            fill: 'bool',  #49 (line in Coconut source)
            rise_fill_style: 'FillStyle',  #50 (line in Coconut source)
            fall_fill_style: 'FillStyle',  #51 (line in Coconut source)
            tick_length: 'float',  #52 (line in Coconut source)
            width: 'float',  #53 (line in Coconut source)
            centre: 'float'):  #54 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def title(self) -> 'str':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[Candle[_coconut_typevar_X_1, _coconut_typevar_Y_1]]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def line_style(self) -> 'LineStyle':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def fill(self) -> 'bool':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def rise_fill_style(self) -> 'FillStyle':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def fall_fill_style(self) -> 'FillStyle':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def tick_length(self) -> 'float':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def width(self) -> 'float':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def centre(self) -> 'float':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_PlotCandle(_coconut.NamedTuple("PlotCandle", [("title", 'str'), ("values", '_coconut.typing.Sequence[Candle[_coconut_typevar_X_1, _coconut_typevar_Y_1]]'), ("line_style", 'LineStyle'), ("fill", 'bool'), ("rise_fill_style", 'FillStyle'), ("fall_fill_style", 'FillStyle'), ("tick_length", 'float'), ("width", 'float'), ("centre", 'float')]), _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_1]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class PlotCandle(_coconut_data_fields_PlotCandle[_coconut_typevar_X_1, _coconut_typevar_Y_1], _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_1]):  #45 (line in Coconut source)
    """
    data PlotCandle x y = PlotCandle {_plot_candle_title, _plot_candle_line_style, _plot_candle_fill, _plot_candle_rise_fill_style, _plot_candle_fall_fill_style, _plot_candle_tick_length, _plot_candle_width, _plot_candle_centre, _plot_candle_values}
    -- where width is half of a candle's, and centre is how long the line for
    --  mid is
    """  #60 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('title', 'values', 'line_style', 'fill', 'rise_fill_style', 'fall_fill_style', 'tick_length', 'width', 'centre')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        title: str  #45 (line in Coconut source)
        values: _coconut.typing.Sequence[Candle[_coconut_typevar_X_1, _coconut_typevar_Y_1]]  #45 (line in Coconut source)
        line_style: LineStyle  #45 (line in Coconut source)
        fill: bool  #45 (line in Coconut source)
        rise_fill_style: FillStyle  #45 (line in Coconut source)
        fall_fill_style: FillStyle  #45 (line in Coconut source)
        tick_length: float  #45 (line in Coconut source)
        width: float  #45 (line in Coconut source)
        centre: float  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, values, line_style, fill, rise_fill_style, fall_fill_style, tick_length, width, centre,) = _coconut.data_field_getters(9)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    def __new__(cls,  #45 (line in Coconut source)
        title: str="",  #46 (line in Coconut source)
        values: _coconut.typing.Sequence[Candle[_coconut_typevar_X_1, _coconut_typevar_Y_1]]=(),  #47 (line in Coconut source)
        line_style: LineStyle=solidLine(1, _coconut_iter_getitem(defaultColorSeq, 0)),  #48 (line in Coconut source)
        fill: bool=False,  #49 (line in Coconut source)
        rise_fill_style: FillStyle=solidFillStyle(white),  #50 (line in Coconut source)
        fall_fill_style: FillStyle=solidFillStyle(_coconut_iter_getitem(defaultColorSeq, 0)),  #51 (line in Coconut source)
        tick_length: float=2.0,  #52 (line in Coconut source)
        width: float=5.0,  #53 (line in Coconut source)
        centre: float=0.0):  #54 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, values, line_style, fill, rise_fill_style, fall_fill_style, tick_length, width, centre))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #45 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "values": __new__.__defaults__[1], "line_style": __new__.__defaults__[2], "fill": __new__.__defaults__[3], "rise_fill_style": __new__.__defaults__[4], "fall_fill_style": __new__.__defaults__[5], "tick_length": __new__.__defaults__[6], "width": __new__.__defaults__[7], "centre": __new__.__defaults__[8]}  #45 (line in Coconut source)

    @_coconut_tco  #62 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_1, _coconut_typevar_Y_1]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(Plot)(  #63 (line in Coconut source)
            lambda place: mapM_(_coconut_base_compose(_coconut_partial(_mapped, place), (_coconut_partial(_draw, self), 0, False)), self.values),  #64 (line in Coconut source)
            [(self.title, _coconut_partial(_in_legend, self)),], (  #65 (line in Coconut source)
                [c.x for c in self.values],  #67 (line in Coconut source)
                [y for c in self.values for y in (c.low, c.high)]))  #68 (line in Coconut source)


    #: plot_candle_title :: Lens' (PlotCandle x y) String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'values', 'line_style', 'fill', 'rise_fill_style', 'fall_fill_style', 'tick_length', 'width', 'centre'))  #63 (line in Coconut source)

plot_candle_title: Lens = field("title")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
#: plot_candle_line_style :: Lens' (PlotCandle x y) LineStyle
plot_candle_line_style: Lens = field("line_style")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
#: plot_candle_fill :: Lens' (PlotCandle x y) Bool
plot_candle_fill: Lens = field("fill")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
#: plot_candle_rise_fill_style :: Lens' (PlotCandle x y) FillStyle
plot_candle_rise_fill_style: Lens = field("rise_fill_style")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
#: plot_candle_fall_fill_style :: Lens' (PlotCandle x y) FillStyle
plot_candle_fall_fill_style: Lens = field("fall_fill_style")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
#: plot_candle_tick_length :: Lens' (PlotCandle x y) Double
plot_candle_tick_length: Lens = field("tick_length")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
#: plot_candle_width :: Lens' (PlotCandle x y) Double
plot_candle_width: Lens = field("width")  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
#: plot_candle_centre :: Lens' (PlotCandle x y) Double
plot_candle_centre: Lens = field("centre")  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
#: plot_candle_values :: Lens' (PlotCandle x y) [Candle x y]
plot_candle_values: Lens = field("values")  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_Y_2 = _coconut.typing.TypeVar("_coconut_typevar_Y_2", infer_variance=True)  #93 (line in Coconut source)

def _mapped(place: PointMapFn[_coconut_typevar_X_2, _coconut_typevar_Y_2], c: Candle[_coconut_typevar_X_2, _coconut_typevar_Y_2]) -> Candle[float, float]:  #93 (line in Coconut source)
    points = [mapXY(place, c.x, y) for y in (c.low, c.open_, c.mid, c.close, c.high)]  #94 (line in Coconut source)
    return Candle(points[0].x, *(p.y for p in points))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #93 (line in Coconut source)


@do  #98 (line in Coconut source)
async def _draw(p: PlotCandle, c: Candle[float, float]) -> BackendProgram[Unit]:  #99 (line in Coconut source)
    top, bottom = sorted((c.open_, c.close))  #100 (line in Coconut source)
    box = rectPath(Rect(Point(c.x - p.width, top), Point(c.x + p.width, bottom)))  #101 (line in Coconut source)
    # (y goes down, so prices that rise have a smaller y at the end)
    fill_style = p.rise_fill_style if c.open_ >= c.close else p.fall_fill_style  #103 (line in Coconut source)
    if p.fill:  #104 (line in Coconut source)
        await withFillStyle(fill_style, fillPath(box))  #105 (line in Coconut source)
    lines = [  #106 (line in Coconut source)
        ((c.x, min(c.low, c.high)), (c.x, top)),  #107 (line in Coconut source)
        ((c.x, bottom), (c.x, max(c.low, c.high))), *(  #108 (line in Coconut source)
            ((c.x - p.tick_length, y), (c.x + p.tick_length, y))  #110 (line in Coconut source)
            for y in (c.low, c.high)  #111 (line in Coconut source)
            if p.tick_length > 0),  #112 (line in Coconut source)
        *(((c.x - p.centre, y), (c.x + p.centre, y)) for y in (c.mid,) if p.centre > 0)]  #114 (line in Coconut source)
    whiskers = Path(tuple(  #116 (line in Coconut source)
        (step  #117 (line in Coconut source)
        for start, end in lines  #118 (line in Coconut source)
        for step in (MoveTo(Point(*start)), LineTo(Point(*end))))))  #119 (line in Coconut source)
    return withLineStyle(p.line_style, strokePath(box.__mappend__(whiskers)))  #121 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw)  #98 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _in_legend(p: PlotCandle, r: Rect) -> BackendProgram[Unit]:  #124 (line in Coconut source)
    low, high = r.end.y, r.start.y  #125 (line in Coconut source)
    mid = (low + high) / 2  #126 (line in Coconut source)
    first, second = (low + mid) / 2, (mid + high) / 2  #127 (line in Coconut source)
    size = r.end.x - r.start.x  #128 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_coconut_partial(_draw, p._replace(width=2)), [  #129 (line in Coconut source)
        Candle(r.start.x + size / 4, low, first, mid, second, high),  #130 (line in Coconut source)
        Candle(r.start.x + size * 2 / 3, low, second, mid, first, high)])  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_legend)  #124 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "Candle",  #136 (line in Coconut source)
    "PlotCandle",  #137 (line in Coconut source)
    "plot_candle_title",  #138 (line in Coconut source)
    "plot_candle_line_style",  #139 (line in Coconut source)
    "plot_candle_fill",  #140 (line in Coconut source)
    "plot_candle_rise_fill_style",  #141 (line in Coconut source)
    "plot_candle_fall_fill_style",  #142 (line in Coconut source)
    "plot_candle_tick_length",  #143 (line in Coconut source)
    "plot_candle_width",  #144 (line in Coconut source)
    "plot_candle_centre",  #145 (line in Coconut source)
    "plot_candle_values"]  #146 (line in Coconut source)
