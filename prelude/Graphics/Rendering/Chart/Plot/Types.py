#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf150edab

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.Types (the Chart package): what every kind of
plot can be turned into.

For another kind of plot, define __toPlot__(self) -> Plot[…].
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #12 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LValue  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PointMapFn  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #15 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    LegendItem = _coconut.TypeAliasType("LegendItem", '(_coconut.typing.Tuple[str, _coconut.typing.Callable[[Rect], BackendProgram[Unit]]])')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    LegendItem = _coconut_type_alias('LegendItem', '(_coconut.typing.Tuple[str, _coconut.typing.Callable[[Rect], BackendProgram[Unit]]])', _coconut.globals())  #18 (line in Coconut source)



_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_Plot(_coconut.typing.Tuple['_coconut.typing.Callable[[PointMapFn[_coconut_typevar_X_0, _coconut_typevar_Y_0]], BackendProgram[Unit]]', '_coconut.typing.Sequence[LegendItem]', '(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_0], _coconut.typing.Sequence[_coconut_typevar_Y_0]])'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #21 (line in Coconut source)
        __match_args__ = ('render', 'legend', 'all_points')  #21 (line in Coconut source)
        def __new__(cls,  #21 (line in Coconut source)
            render: '_coconut.typing.Callable[[PointMapFn[_coconut_typevar_X_0, _coconut_typevar_Y_0]], BackendProgram[Unit]]',  #22 (line in Coconut source)
            legend: '_coconut.typing.Sequence[LegendItem]',  #23 (line in Coconut source)
            all_points: '(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_0], _coconut.typing.Sequence[_coconut_typevar_Y_0]])'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def render(self) -> '_coconut.typing.Callable[[PointMapFn[_coconut_typevar_X_0, _coconut_typevar_Y_0]], BackendProgram[Unit]]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def legend(self) -> '_coconut.typing.Sequence[LegendItem]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def all_points(self) -> '(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_0], _coconut.typing.Sequence[_coconut_typevar_Y_0]])':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Plot(_coconut.NamedTuple("Plot", [("render", '_coconut.typing.Callable[[PointMapFn[_coconut_typevar_X_0, _coconut_typevar_Y_0]], BackendProgram[Unit]]'), ("legend", '_coconut.typing.Sequence[LegendItem]'), ("all_points", '(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_0], _coconut.typing.Sequence[_coconut_typevar_Y_0]])')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Plot(_coconut_data_fields_Plot[_coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #21 (line in Coconut source)
    """
    data Plot x y = Plot {_plot_render, _plot_legend, _plot_all_points}
    -- how to draw it, given where values go; how to draw it in the legend, for
    --  each of its titles; and the values that have to be on the axes
    """  #30 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('render', 'legend', 'all_points')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        render: _coconut.typing.Callable[[PointMapFn[_coconut_typevar_X_0, _coconut_typevar_Y_0]], BackendProgram[Unit]]  #21 (line in Coconut source)
        legend: _coconut.typing.Sequence[LegendItem]  #21 (line in Coconut source)
        all_points: (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_0], _coconut.typing.Sequence[_coconut_typevar_Y_0]])  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (render, legend, all_points,) = _coconut.data_field_getters(3)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    def __new__(cls,  #21 (line in Coconut source)
        render: _coconut.typing.Callable[[PointMapFn[_coconut_typevar_X_0, _coconut_typevar_Y_0]], BackendProgram[Unit]],  #22 (line in Coconut source)
        legend: _coconut.typing.Sequence[LegendItem]=(),  #23 (line in Coconut source)
        all_points: (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_0], _coconut.typing.Sequence[_coconut_typevar_Y_0]])=((), ())):  #24 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (render, legend, all_points))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #21 (line in Coconut source)
        _field_defaults = {"legend": __new__.__defaults__[0], "all_points": __new__.__defaults__[1]}  #21 (line in Coconut source)

    def __toPlot__(self) -> Plot[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #31 (line in Coconut source)
        return self  #31 (line in Coconut source)


    #: plot_render :: Lens' (Plot x y) (PointMapFn x y -> BackendProgram ())

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('render', 'legend', 'all_points'))  #31 (line in Coconut source)

plot_render: Lens = field("render")  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
#: plot_legend :: Lens' (Plot x y) [(String, Rect -> BackendProgram ())]
plot_legend: Lens = field("legend")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
#: plot_all_points :: Lens' (Plot x y) ([x], [y])
plot_all_points: Lens = field("all_points")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #42 (line in Coconut source)
class SupportsToPlot(T.Protocol, _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_1]):  #42 (line in Coconut source)
    """
    class ToPlot a where toPlot :: a x y -> Plot x y
    """  #45 (line in Coconut source)

    def __toPlot__(self) -> Plot[_coconut_typevar_X_1, _coconut_typevar_Y_1]:  #47 (line in Coconut source)
        raise NotImplementedError  #48 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #48 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #48 (line in Coconut source)

_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_Y_2 = _coconut.typing.TypeVar("_coconut_typevar_Y_2", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def toPlot(x: SupportsToPlot[_coconut_typevar_X_2, _coconut_typevar_Y_2]) -> Plot[_coconut_typevar_X_2, _coconut_typevar_Y_2]:  #51 (line in Coconut source)
    """
    toPlot :: ToPlot a => a x y -> Plot x y
    """  #54 (line in Coconut source)
    if not (defines)(x, "__toPlot__"):  #55 (line in Coconut source)
        raise TypeError(f"can't be plotted: {x!r}")  #56 (line in Coconut source)
    return _coconut_tail_call_of(method(x, "__toPlot__"))()  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPlot)  #51 (line in Coconut source)


_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_Y_3 = _coconut.typing.TypeVar("_coconut_typevar_Y_3", infer_variance=True)  #60 (line in Coconut source)

def joinPlot(a: Plot[_coconut_typevar_X_3, _coconut_typevar_Y_3], b: Plot[_coconut_typevar_X_3, _coconut_typevar_Y_3]) -> Plot[_coconut_typevar_X_3, _coconut_typevar_Y_3]:  #60 (line in Coconut source)
    """
    joinPlot :: Plot x y -> Plot x y -> Plot x y
    """  #63 (line in Coconut source)
    return Plot(  #64 (line in Coconut source)
        lambda place: a.render(place).__bind__(lambda _: b.render(place)),  #65 (line in Coconut source)
        [*a.legend, *b.legend],  #66 (line in Coconut source)
        ([*a.all_points[0], *b.all_points[0]], [*a.all_points[1], *b.all_points[1]]))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinPlot)  #60 (line in Coconut source)


_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_Y_4 = _coconut.typing.TypeVar("_coconut_typevar_Y_4", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def mapXY(place: PointMapFn[_coconut_typevar_X_4, _coconut_typevar_Y_4], x: _coconut_typevar_X_4, y: _coconut_typevar_Y_4) -> Point:  #71 (line in Coconut source)
    """
    mapXY :: PointMapFn x y -> (x, y) -> Point
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(place)(LValue(x), LValue(y))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapXY)  #71 (line in Coconut source)


__all__ = [  #78 (line in Coconut source)
    "LegendItem",  #79 (line in Coconut source)
    "Plot",  #80 (line in Coconut source)
    "plot_render",  #81 (line in Coconut source)
    "plot_legend",  #82 (line in Coconut source)
    "plot_all_points",  #83 (line in Coconut source)
    "SupportsToPlot",  #84 (line in Coconut source)
    "toPlot",  #85 (line in Coconut source)
    "joinPlot",  #86 (line in Coconut source)
    "mapXY"]  #87 (line in Coconut source)
