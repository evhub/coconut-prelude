#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe51f6fa3

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/Histogram.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.Histogram (the Chart package): histograms.

    histToPlot(defaultPlotHist._replace(title="heights", values=heights, bins=30))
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #11 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #12 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import fillPath  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import strokePath  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFillStyle  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FillStyle  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #21 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignFillPath  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignStrokePath  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidFillStyle  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #22 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LineTo  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import MoveTo  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Path  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PointMapFn  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import polyline  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import rectPath  #29 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #37 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import mapXY  #37 (line in Coconut source)
from prelude.Numeric.Histogram import binBounds  #38 (line in Coconut source)
from prelude.Numeric.Histogram import histWithBins  #38 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_PlotHist(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[_coconut_typevar_X_0]', 'int', 'bool', 'Maybe[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_X_0])]', 'bool', 'LineStyle', 'FillStyle', '_coconut.typing.Callable[[float, int], _coconut_typevar_Y_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #41 (line in Coconut source)
        __match_args__ = ('title', 'values', 'bins', 'no_zeros', 'range', 'drop_lines', 'line_style', 'fill_style', 'norm_func')  #41 (line in Coconut source)
        def __new__(cls,  #41 (line in Coconut source)
            title: 'str',  #42 (line in Coconut source)
            values: '_coconut.typing.Sequence[_coconut_typevar_X_0]',  #43 (line in Coconut source)
            bins: 'int',  #44 (line in Coconut source)
            no_zeros: 'bool',  #45 (line in Coconut source)
            range: 'Maybe[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_X_0])]',  #46 (line in Coconut source)
            drop_lines: 'bool',  #47 (line in Coconut source)
            line_style: 'LineStyle',  #48 (line in Coconut source)
            fill_style: 'FillStyle',  #49 (line in Coconut source)
            norm_func: '_coconut.typing.Callable[[float, int], _coconut_typevar_Y_0]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def title(self) -> 'str':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[_coconut_typevar_X_0]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def bins(self) -> 'int':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def no_zeros(self) -> 'bool':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def range(self) -> 'Maybe[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_X_0])]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def drop_lines(self) -> 'bool':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def line_style(self) -> 'LineStyle':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def fill_style(self) -> 'FillStyle':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def norm_func(self) -> '_coconut.typing.Callable[[float, int], _coconut_typevar_Y_0]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_PlotHist(_coconut.NamedTuple("PlotHist", [("title", 'str'), ("values", '_coconut.typing.Sequence[_coconut_typevar_X_0]'), ("bins", 'int'), ("no_zeros", 'bool'), ("range", 'Maybe[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_X_0])]'), ("drop_lines", 'bool'), ("line_style", 'LineStyle'), ("fill_style", 'FillStyle'), ("norm_func", '_coconut.typing.Callable[[float, int], _coconut_typevar_Y_0]')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class PlotHist(_coconut_data_fields_PlotHist[_coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #41 (line in Coconut source)
    """
    data PlotHist x y = PlotHist {_plot_hist_title, _plot_hist_bins, _plot_hist_values, _plot_hist_no_zeros, _plot_hist_range, _plot_hist_drop_lines, _plot_hist_fill_style, _plot_hist_line_style, _plot_hist_norm_func}
    -- where norm_func gives a bar's height, from the total area and how many
    --  values it has
    """  #56 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('title', 'values', 'bins', 'no_zeros', 'range', 'drop_lines', 'line_style', 'fill_style', 'norm_func')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        title: str  #41 (line in Coconut source)
        values: _coconut.typing.Sequence[_coconut_typevar_X_0]  #41 (line in Coconut source)
        bins: int  #41 (line in Coconut source)
        no_zeros: bool  #41 (line in Coconut source)
        range: Maybe[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_X_0])]  #41 (line in Coconut source)
        drop_lines: bool  #41 (line in Coconut source)
        line_style: LineStyle  #41 (line in Coconut source)
        fill_style: FillStyle  #41 (line in Coconut source)
        norm_func: _coconut.typing.Callable[[float, int], _coconut_typevar_Y_0]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, values, bins, no_zeros, range, drop_lines, line_style, fill_style, norm_func,) = _coconut.data_field_getters(9)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    def __new__(cls,  #41 (line in Coconut source)
        title: str="",  #42 (line in Coconut source)
        values: _coconut.typing.Sequence[_coconut_typevar_X_0]=(),  #43 (line in Coconut source)
        bins: int=20,  #44 (line in Coconut source)
        no_zeros: bool=False,  #45 (line in Coconut source)
        range: Maybe[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_X_0])]=nothing,  #46 (line in Coconut source)
        drop_lines: bool=False,  #47 (line in Coconut source)
        line_style: LineStyle=solidLine(1, _coconut_iter_getitem(defaultColorSeq, 0)),  #48 (line in Coconut source)
        fill_style: FillStyle=solidFillStyle(_coconut_iter_getitem(defaultColorSeq, 0)),  #49 (line in Coconut source)
        norm_func: _coconut.typing.Callable[[float, int], _coconut_typevar_Y_0]=lambda _, n: n):  #50 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, values, bins, no_zeros, range, drop_lines, line_style, fill_style, norm_func))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #41 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "values": __new__.__defaults__[1], "bins": __new__.__defaults__[2], "no_zeros": __new__.__defaults__[3], "range": __new__.__defaults__[4], "drop_lines": __new__.__defaults__[5], "line_style": __new__.__defaults__[6], "fill_style": __new__.__defaults__[7], "norm_func": __new__.__defaults__[8]}  #41 (line in Coconut source)

    @_coconut_tco  #57 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(histToPlot)(self)  #57 (line in Coconut source)


    #: plot_hist_title :: Lens' (PlotHist x y) String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'values', 'bins', 'no_zeros', 'range', 'drop_lines', 'line_style', 'fill_style', 'norm_func'))  #57 (line in Coconut source)

plot_hist_title: Lens = field("title")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
#: plot_hist_bins :: Lens' (PlotHist x y) Int
plot_hist_bins: Lens = field("bins")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
#: plot_hist_values :: Lens' (PlotHist x y) [x]
plot_hist_values: Lens = field("values")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
#: plot_hist_no_zeros :: Lens' (PlotHist x y) Bool
plot_hist_no_zeros: Lens = field("no_zeros")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
#: plot_hist_range :: Lens' (PlotHist x y) (Maybe (x, x))
plot_hist_range: Lens = field("range")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
#: plot_hist_drop_lines :: Lens' (PlotHist x y) Bool
plot_hist_drop_lines: Lens = field("drop_lines")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
#: plot_hist_line_style :: Lens' (PlotHist x y) LineStyle
plot_hist_line_style: Lens = field("line_style")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
#: plot_hist_fill_style :: Lens' (PlotHist x y) FillStyle
plot_hist_fill_style: Lens = field("fill_style")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
#: plot_hist_norm_func :: Lens' (PlotHist x y) (Double -> Int -> y)
plot_hist_norm_func: Lens = field("norm_func")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


#: defaultPlotHist :: PlotHist x Int
#: -- how many values each bin has
defaultPlotHist: PlotHist[float, int] = PlotHist()  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)

#: defaultFloatPlotHist :: PlotHist x Double
defaultFloatPlotHist: PlotHist[float, float] = PlotHist(norm_func=lambda _, n: float(n))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

#: defaultNormedPlotHist :: PlotHist x Double
#: -- with a total area of one
defaultNormedPlotHist: PlotHist[float, float] = PlotHist(  #89 (line in Coconut source)
    norm_func=lambda total, n: n / total)  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    _Bin = _coconut.TypeAliasType("_Bin", '(_coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), T.Any])')  # type: _coconut.typing.TypeAlias  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    _Bin = _coconut_type_alias('_Bin', '(_coconut.typing.Tuple[(_coconut.typing.Tuple[float, float]), T.Any])', _coconut.globals())  #94 (line in Coconut source)



def histToBins(h: PlotHist) -> _coconut.typing.Sequence[_Bin]:  #97 (line in Coconut source)
    """
    histToBins :: (RealFrac x, Num y, Ord y) => PlotHist x y -> [((x, x), y)]
    """  #100 (line in Coconut source)
    lo, hi = fromMaybe((min(h.values, default=0), max(h.values, default=0)), h.range)  #101 (line in Coconut source)
    area = (hi - lo) / h.bins * len(h.values)  #102 (line in Coconut source)
    counted = (  #103 (line in Coconut source)
        histWithBins(binBounds(lo, hi, h.bins), ((1, x) for x in h.values))  #104 (line in Coconut source)
        if h.values  #105 (line in Coconut source)
        else ())  #106 (line in Coconut source)
    bins = [(ends, h.norm_func(area, n)) for ends, n in counted]  #108 (line in Coconut source)
    return [(ends, y) for ends, y in bins if y > 0 or not h.no_zeros]  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histToBins)  #97 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def histToPlot(h: PlotHist) -> Plot[T.Any, T.Any]:  #112 (line in Coconut source)
    """
    histToPlot :: (RealFrac x, Num y, Ord y) => PlotHist x y -> Plot x y
    """  #115 (line in Coconut source)
    bins = histToBins(h)  #116 (line in Coconut source)
    return _coconut_tail_call_of(Plot)(_coconut_partial(  #117 (line in Coconut source)
        _render, h, bins),  #118 (line in Coconut source)
        [(h.title, lambda r: withFillStyle(h.fill_style, fillPath(rectPath(r)))),], (  #119 (line in Coconut source)
            [x for ends, _ in bins for x in ends],  #121 (line in Coconut source)
            [0, *(y for _, y in bins)] if bins else []))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histToPlot)  #112 (line in Coconut source)


@do  #127 (line in Coconut source)
async def _render(  #128 (line in Coconut source)
    h: PlotHist,  #129 (line in Coconut source)
    bins: _coconut.typing.Sequence[_Bin],  #130 (line in Coconut source)
    place: PointMapFn[T.Any, T.Any]  #131 (line in Coconut source)
    ) -> BackendProgram[Unit]:  #132 (line in Coconut source)
    outline = polyline([mapXY(place, x, y) for x, y in [  #133 (line in Coconut source)
        *((x, 0) for (x, _), _ in bins[:1]),  #134 (line in Coconut source)
        *((x, y) for ends, y in bins for x in ends),  #135 (line in Coconut source)
        *((x, 0) for (_, x), _ in bins[-1:])]])  #136 (line in Coconut source)
    inside = Path(tuple(  #138 (line in Coconut source)
        (step for (x, _), y in bins[1:]  #139 (line in Coconut source)
        for step in (  #140 (line in Coconut source)
            MoveTo(mapXY(place, x, 0)), LineTo(mapXY(place, x, y))  #141 (line in Coconut source)
        ) if h.drop_lines)))  #142 (line in Coconut source)
    await withFillStyle(h.fill_style, alignFillPath(outline).__bind__(fillPath))  #144 (line in Coconut source)
    return withLineStyle(  #145 (line in Coconut source)
        h.line_style, alignStrokePath(outline.__mappend__(inside)).__bind__(strokePath))  #146 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #127 (line in Coconut source)


__all__ = [  #150 (line in Coconut source)
    "PlotHist",  #151 (line in Coconut source)
    "plot_hist_title",  #152 (line in Coconut source)
    "plot_hist_bins",  #153 (line in Coconut source)
    "plot_hist_values",  #154 (line in Coconut source)
    "plot_hist_no_zeros",  #155 (line in Coconut source)
    "plot_hist_range",  #156 (line in Coconut source)
    "plot_hist_drop_lines",  #157 (line in Coconut source)
    "plot_hist_line_style",  #158 (line in Coconut source)
    "plot_hist_fill_style",  #159 (line in Coconut source)
    "plot_hist_norm_func",  #160 (line in Coconut source)
    "defaultPlotHist",  #161 (line in Coconut source)
    "defaultFloatPlotHist",  #162 (line in Coconut source)
    "defaultNormedPlotHist",  #163 (line in Coconut source)
    "histToBins",  #164 (line in Coconut source)
    "histToPlot"]  #165 (line in Coconut source)
