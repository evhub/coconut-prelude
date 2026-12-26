#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x354328d7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/Vectors.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.Vectors (the Chart package): vector fields, drawn
as arrows.

    plotVectorField(PlotVectors("wind", mapf=(x, y) => (-y, x), grid=grid))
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



import math  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #14 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #15 (line in Coconut source)
from prelude.Data.Colour import transparent  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import fromValue  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import toValue  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineCapSquare  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import PointShapeArrowHead  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import PointStyle  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import drawPoint  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import strokePointPath  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PointMapFn  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import psub  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import pvadd  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import vangle  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import vlen  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import vscale  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import mapXY  #38 (line in Coconut source)


class VectorStyle(_coconut.NamedTuple("VectorStyle", [("line_style", 'LineStyle'), ("head_style", 'PointStyle')])):  #41 (line in Coconut source)
    """
    data VectorStyle = VectorStyle {_vector_line_style :: LineStyle, _vector_head_style :: PointStyle}
    """  #51 (line in Coconut source)


    #: vector_line_style :: Lens' VectorStyle LineStyle
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('line_style', 'head_style')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        line_style: LineStyle  #41 (line in Coconut source)
        head_style: PointStyle  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line_style, head_style,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    def __new__(cls,  #41 (line in Coconut source)
        line_style: LineStyle=solidLine(2, _coconut_iter_getitem(defaultColorSeq, 0))._replace(  #42 (line in Coconut source)
            cap=LineCapSquare()),  #43 (line in Coconut source)
        head_style: PointStyle=PointStyle(  #45 (line in Coconut source)
            _coconut_iter_getitem(defaultColorSeq, 0), transparent, 2, 4, PointShapeArrowHead(0))):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (line_style, head_style))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #41 (line in Coconut source)
        _field_defaults = {"line_style": __new__.__defaults__[0], "head_style": __new__.__defaults__[1]}  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line_style', 'head_style'))  #41 (line in Coconut source)

vector_line_style: Lens = field("line_style")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
#: vector_head_style :: Lens' VectorStyle PointStyle
vector_head_style: Lens = field("head_style")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_fields_PlotVectors(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0]), (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])])]', 'VectorStyle', 'float', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]', '_coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_Y_0], (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #60 (line in Coconut source)
        __match_args__ = ('title', 'values', 'style', 'scale', 'grid', 'mapf')  #60 (line in Coconut source)
        def __new__(cls,  #60 (line in Coconut source)
            title: 'str',  #61 (line in Coconut source)
            values: '_coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0]), (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])])]',  #62 (line in Coconut source)
            style: 'VectorStyle',  #63 (line in Coconut source)
            scale: 'float',  #64 (line in Coconut source)
            grid: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]',  #65 (line in Coconut source)
            mapf: '_coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_Y_0], (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]'):  #66 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def title(self) -> 'str':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0]), (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])])]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def style(self) -> 'VectorStyle':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def scale(self) -> 'float':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def grid(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def mapf(self) -> '_coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_Y_0], (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    class _coconut_data_fields_PlotVectors(_coconut.NamedTuple("PlotVectors", [("title", 'str'), ("values", '_coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0]), (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])])]'), ("style", 'VectorStyle'), ("scale", 'float'), ("grid", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]'), ("mapf", '_coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_Y_0], (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #60 (line in Coconut source)
        __slots__ = ()  #60 (line in Coconut source)
class PlotVectors(_coconut_data_fields_PlotVectors[_coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #60 (line in Coconut source)
    """
    data PlotVectors x y = PlotVectors {_plot_vectors_title, _plot_vectors_style, _plot_vectors_scale, _plot_vectors_grid, _plot_vectors_mapf, _plot_vectors_values}
    -- starts and their vectors, and also mapf's vector for each of the grid's
    --  points. A scale of 1 makes the longest fit between the first two
    --  starts, and with 0 they're as long as they are
    """  #73 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('title', 'values', 'style', 'scale', 'grid', 'mapf')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        title: str  #60 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0]), (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])])]  #60 (line in Coconut source)
        style: VectorStyle  #60 (line in Coconut source)
        scale: float  #60 (line in Coconut source)
        grid: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]  #60 (line in Coconut source)
        mapf: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_Y_0], (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, values, style, scale, grid, mapf,) = _coconut.data_field_getters(6)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    def __new__(cls,  #60 (line in Coconut source)
        title: str="",  #61 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0]), (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])])]=(),  #62 (line in Coconut source)
        style: VectorStyle=VectorStyle(),  #63 (line in Coconut source)
        scale: float=1.0,  #64 (line in Coconut source)
        grid: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]=(),  #65 (line in Coconut source)
        mapf: _coconut.typing.Callable[[_coconut_typevar_X_0, _coconut_typevar_Y_0], (_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]=lambda x, y: (x, y)):  #66 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, values, style, scale, grid, mapf))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #60 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "values": __new__.__defaults__[1], "style": __new__.__defaults__[2], "scale": __new__.__defaults__[3], "grid": __new__.__defaults__[4], "mapf": __new__.__defaults__[5]}  #60 (line in Coconut source)

    @_coconut_tco  #74 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #74 (line in Coconut source)
        return _coconut_tail_call_of(plotVectorField)(self)  #74 (line in Coconut source)


    #: plot_vectors_title :: Lens' (PlotVectors x y) String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'values', 'style', 'scale', 'grid', 'mapf'))  #74 (line in Coconut source)

plot_vectors_title: Lens = field("title")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
#: plot_vectors_style :: Lens' (PlotVectors x y) VectorStyle
plot_vectors_style: Lens = field("style")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
#: plot_vectors_scale :: Lens' (PlotVectors x y) Double
plot_vectors_scale: Lens = field("scale")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
#: plot_vectors_grid :: Lens' (PlotVectors x y) [(x, y)]
plot_vectors_grid: Lens = field("grid")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
#: plot_vectors_mapf :: Lens' (PlotVectors x y) ((x, y) -> (x, y))
plot_vectors_mapf: Lens = field("mapf")  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
#: plot_vectors_values :: Lens' (PlotVectors x y) [((x, y), (x, y))]
plot_vectors_values: Lens = field("values")  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


def _all_values(p: PlotVectors) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), (_coconut.typing.Tuple[T.Any, T.Any])])]:  #91 (line in Coconut source)
    return [*p.values, *(((x, y), p.mapf(x, y)) for x, y in p.grid)]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_values)  #91 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def plotVectorField(p: PlotVectors[_coconut_typevar_X_1, _coconut_typevar_Y_1]) -> Plot[_coconut_typevar_X_1, _coconut_typevar_Y_1]:  #95 (line in Coconut source)
    """
    plotVectorField :: (PlotValue x, PlotValue y) => PlotVectors x y -> Plot x y
    """  #98 (line in Coconut source)
    # (Haskell's has the vectors themselves on the axes, rather than their starts)
    starts = [start for start, _ in _all_values(p)]  #100 (line in Coconut source)
    return _coconut_tail_call_of(Plot)(_coconut_partial(  #101 (line in Coconut source)
        _render, p),  #102 (line in Coconut source)
        [(p.title, lambda r: _arrow(p.style, *_legend_ends(r))),],  #103 (line in Coconut source)
        ([x for x, _ in starts], [y for _, y in starts]))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plotVectorField)  #95 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _plus(a: T.Any, b: T.Any) -> T.Any:  #108 (line in Coconut source)
    return _coconut_tail_call_of(fromValue)(a, toValue(a) + toValue(b))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #108 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _render(p: PlotVectors, place: PointMapFn[T.Any, T.Any]) -> BackendProgram[Unit]:  #111 (line in Coconut source)
    ends = [  #112 (line in Coconut source)
        (mapXY(place, x, y), mapXY(place, _plus(x, dx), _plus(y, dy)))  #113 (line in Coconut source)
        for (x, y), (dx, dy) in _all_values(p)]  #114 (line in Coconut source)
    arrows = [(start, psub(end, start)) for start, end in ends if start != end]  #116 (line in Coconut source)
    longest = max((vlen(v) for _, v in arrows), default=1.0)  #117 (line in Coconut source)
    spacing = vlen(psub(arrows[1][0], arrows[0][0])) if len(arrows) > 1 else longest  #118 (line in Coconut source)
    factor = 1 + p.scale * (spacing / longest - 1)  #119 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_arrow(p.style, start, pvadd(start, vscale(factor, v)))) for [start, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #121 (line in Coconut source)
    else:  #120 (line in Coconut source)
        @_coconut_tco  #120 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #120 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #120 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #120 (line in Coconut source)
                start = _coconut_sentinel  #120 (line in Coconut source)
                v = _coconut_sentinel  #120 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #120 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((start, v))', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #120 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #120 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((start, v))', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_match_temp_0[0]  #120 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_0[1]  #120 (line in Coconut source)
            if _coconut_match_kwargs:  #120 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((start, v))', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)
            start = _coconut_match_set_name_start  #120 (line in Coconut source)
            v = _coconut_match_set_name_v  #120 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #120 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((start, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)
            return _coconut_tail_call_of(_arrow)(p.style, start, pvadd(start, vscale(factor, v)))  #121 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)(  #120 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(_arrow(p.style, start, pvadd(start, vscale(factor, v)))) for [start, v] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #121 (line in Coconut source)
        arrows)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #111 (line in Coconut source)


@do  #126 (line in Coconut source)
async def _arrow(style: VectorStyle, start: Point, end: Point) -> BackendProgram[Unit]:  #127 (line in Coconut source)
    way = psub(end, start)  #128 (line in Coconut source)
    angle, length, radius = vangle(way), vlen(way), style.head_style.radius  #129 (line in Coconut source)
    _coconut_case_match_to_0 = style.head_style.shape  #130 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
    if TYPE_CHECKING:  #131 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #131 (line in Coconut source)
        _coconut_match_set_name_more = _coconut_sentinel  #131 (line in Coconut source)
        more = _coconut_sentinel  #131 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, PointShapeArrowHead):  #131 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, PointShapeArrowHead, 'PointShapeArrowHead', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #131 (line in Coconut source)
            _coconut_match_set_name_more = _coconut_match_temp_1[0]  #131 (line in Coconut source)
            _coconut_case_match_check_0 = True  #131 (line in Coconut source)
    if _coconut_case_match_check_0:  #131 (line in Coconut source)
        more = _coconut_match_set_name_more  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
        turned = PointShapeArrowHead(more + angle)  #131 (line in Coconut source)
    else:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            shape = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
            try: assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(PointShapeArrowHead, 1)[0] or PointShapeArrowHead)  #132 (line in Coconut source)
            finally: pass  #132 (line in Coconut source)
        shape = _coconut_case_match_to_0  #132 (line in Coconut source)
        turned = shape  #132 (line in Coconut source)
    tail = (  #133 (line in Coconut source)
        pvadd(start, vscale(max(0.0, 1 - 1.5 * radius / length), way))  #134 (line in Coconut source)
        if length  #135 (line in Coconut source)
        else start)  #136 (line in Coconut source)
    await withLineStyle(style.line_style, strokePointPath([start, tail]))  #138 (line in Coconut source)
    return drawPoint(  #139 (line in Coconut source)
        style.head_style._replace(shape=turned),  #140 (line in Coconut source)
        Point(end.x - radius * math.cos(angle), end.y - radius * math.sin(angle)))  #141 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arrow)  #126 (line in Coconut source)


def _legend_ends(r: Rect) -> (_coconut.typing.Tuple[Point, Point]):  #145 (line in Coconut source)
    return (  #146 (line in Coconut source)
        Point(r.start.x, (r.start.y + r.end.y) / 2),  #147 (line in Coconut source)
        Point(r.end.x, (r.start.y + r.end.y) / 2))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_legend_ends)  #145 (line in Coconut source)


__all__ = [  #152 (line in Coconut source)
    "VectorStyle",  #153 (line in Coconut source)
    "vector_line_style",  #154 (line in Coconut source)
    "vector_head_style",  #155 (line in Coconut source)
    "PlotVectors",  #156 (line in Coconut source)
    "plot_vectors_title",  #157 (line in Coconut source)
    "plot_vectors_style",  #158 (line in Coconut source)
    "plot_vectors_scale",  #159 (line in Coconut source)
    "plot_vectors_grid",  #160 (line in Coconut source)
    "plot_vectors_mapf",  #161 (line in Coconut source)
    "plot_vectors_values",  #162 (line in Coconut source)
    "plotVectorField"]  #163 (line in Coconut source)
