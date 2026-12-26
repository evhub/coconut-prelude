#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa339bdc7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/Lines.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.Lines (the Chart package): lines through points.

    PlotLines("sine", values=[[(x, sin(x)) for x in xs]], style=solidLine(2, blue))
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

from prelude.base.foldable import mapM_  #9 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #11 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #12 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineCapRound  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineJoinRound  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignStrokePoints  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import strokePointPath  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Limit  #24 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LMax  #24 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LMin  #24 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LValue  #24 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #24 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #24 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #32 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import toPlot  #32 (line in Coconut source)


#: defaultPlotLineStyle :: LineStyle
#: -- lines of a width of 2 (1 in Haskell)
defaultPlotLineStyle: LineStyle = LineStyle(  #37 (line in Coconut source)
    2, _coconut_iter_getitem(defaultColorSeq, 0), (), LineCapRound(), LineJoinRound())  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(),  #37 (line in Coconut source)
    _coconut.globals())  #38 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_PlotLines(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]]', 'LineStyle', '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[Limit[_coconut_typevar_X_0], Limit[_coconut_typevar_Y_0]])]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #42 (line in Coconut source)
        __match_args__ = ('title', 'values', 'style', 'limit_values')  #42 (line in Coconut source)
        def __new__(cls,  #42 (line in Coconut source)
            title: 'str',  #43 (line in Coconut source)
            values: '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]]',  #44 (line in Coconut source)
            style: 'LineStyle',  #45 (line in Coconut source)
            limit_values: '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[Limit[_coconut_typevar_X_0], Limit[_coconut_typevar_Y_0]])]]'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def title(self) -> 'str':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def style(self) -> 'LineStyle':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def limit_values(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[Limit[_coconut_typevar_X_0], Limit[_coconut_typevar_Y_0]])]]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_PlotLines(_coconut.NamedTuple("PlotLines", [("title", 'str'), ("values", '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]]'), ("style", 'LineStyle'), ("limit_values", '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[Limit[_coconut_typevar_X_0], Limit[_coconut_typevar_Y_0]])]]')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class PlotLines(_coconut_data_fields_PlotLines[_coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #42 (line in Coconut source)
    """
    data PlotLines x y = PlotLines {_plot_lines_title, _plot_lines_style, _plot_lines_values, _plot_lines_limit_values}
    -- several lines that look the same, some of which can go to an axis's ends
    """  #51 (line in Coconut source)

    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('title', 'values', 'style', 'limit_values')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        title: str  #42 (line in Coconut source)
        values: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]]  #42 (line in Coconut source)
        style: LineStyle  #42 (line in Coconut source)
        limit_values: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[Limit[_coconut_typevar_X_0], Limit[_coconut_typevar_Y_0]])]]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, values, style, limit_values,) = _coconut.data_field_getters(4)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    def __new__(cls,  #42 (line in Coconut source)
        title: str="",  #43 (line in Coconut source)
        values: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0])]]=(),  #44 (line in Coconut source)
        style: LineStyle=defaultPlotLineStyle,  #45 (line in Coconut source)
        limit_values: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[Limit[_coconut_typevar_X_0], Limit[_coconut_typevar_Y_0]])]]=()):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, values, style, limit_values))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #42 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "values": __new__.__defaults__[1], "style": __new__.__defaults__[2], "limit_values": __new__.__defaults__[3]}  #42 (line in Coconut source)

    @_coconut_tco  #53 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #53 (line in Coconut source)
        limits = [p for line in self.limit_values for p in line]  #54 (line in Coconut source)
        return _coconut_tail_call_of(Plot)(  #55 (line in Coconut source)
            lambda place: withLineStyle(self.style, _drawn([*(  #56 (line in Coconut source)
                    [place(LValue(x), LValue(y)) for x, y in line]  #58 (line in Coconut source)
                    for line in self.values),  #59 (line in Coconut source)
                *([place(x, y) for x, y in line] for line in self.limit_values)])),  #61 (line in Coconut source)
            [(self.title, _coconut_partial(_in_legend, self.style)),], (  #63 (line in Coconut source)
                [x for line in self.values for x, _ in line] + [  #65 (line in Coconut source)
                    x.value for x, _ in limits if (isinstance)(x, LValue)],  #66 (line in Coconut source)
                [y for line in self.values for _, y in line] + [  #68 (line in Coconut source)
                    y.value for _, y in limits if (isinstance)(y, LValue)]))  #69 (line in Coconut source)


    #: plot_lines_title :: Lens' (PlotLines x y) String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'values', 'style', 'limit_values'))  #55 (line in Coconut source)

plot_lines_title: Lens = field("title")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
#: plot_lines_style :: Lens' (PlotLines x y) LineStyle
plot_lines_style: Lens = field("style")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
#: plot_lines_values :: Lens' (PlotLines x y) [[(x, y)]]
plot_lines_values: Lens = field("values")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
#: plot_lines_limit_values :: Lens' (PlotLines x y) [[(Limit x, Limit y)]]
plot_lines_limit_values: Lens = field("limit_values")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _drawn(lines: _coconut.typing.Sequence[_coconut.typing.Sequence[Point]]) -> BackendProgram[Unit]:  #85 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(_line, lines)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #85 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _line(points: _coconut.typing.Sequence[Point]) -> BackendProgram[Unit]:  #88 (line in Coconut source)
    """
    Only lines along an axis are put on whole pixels, since others would look
    uneven (Haskell does that to every line, in pictures made of pixels).
    """  #92 (line in Coconut source)
    if points and (  #93 (line in Coconut source)
        all((p.x == points[0].x for p in points))  #94 (line in Coconut source)
        or all((p.y == points[0].y for p in points))):  #95 (line in Coconut source)
        return _coconut_tail_call_of(alignStrokePoints(points).__bind__)(strokePointPath)  #93 (line in Coconut source)
    return _coconut_tail_call_of(strokePointPath)(points)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #88 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _in_legend(style: LineStyle, r: Rect) -> BackendProgram[Unit]:  #99 (line in Coconut source)
    middle = (r.start.y + r.end.y) / 2  #100 (line in Coconut source)
    return _coconut_tail_call_of(withLineStyle)(  #101 (line in Coconut source)
        style, _line([Point(r.start.x, middle), Point(r.end.x, middle)]))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_legend)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def hlinePlot(title: str, style: LineStyle, y: T.Any) -> Plot[T.Any, T.Any]:  #106 (line in Coconut source)
    """
    hlinePlot :: String -> LineStyle -> b -> Plot a b
    -- a horizontal line all the way across
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(toPlot)(  #111 (line in Coconut source)
        PlotLines(  #112 (line in Coconut source)
            title, style=style, limit_values=[[(LMin(), LValue(y)), (LMax(), LValue(y))],]))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hlinePlot)  #106 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def vlinePlot(title: str, style: LineStyle, x: T.Any) -> Plot[T.Any, T.Any]:  #118 (line in Coconut source)
    """
    vlinePlot :: String -> LineStyle -> a -> Plot a b
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(toPlot)(  #122 (line in Coconut source)
        PlotLines(  #123 (line in Coconut source)
            title, style=style, limit_values=[[(LValue(x), LMin()), (LValue(x), LMax())],]))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vlinePlot)  #118 (line in Coconut source)


__all__ = [  #129 (line in Coconut source)
    "defaultPlotLineStyle",  #130 (line in Coconut source)
    "PlotLines",  #131 (line in Coconut source)
    "plot_lines_title",  #132 (line in Coconut source)
    "plot_lines_style",  #133 (line in Coconut source)
    "plot_lines_values",  #134 (line in Coconut source)
    "plot_lines_limit_values",  #135 (line in Coconut source)
    "hlinePlot",  #136 (line in Coconut source)
    "vlinePlot"]  #137 (line in Coconut source)
