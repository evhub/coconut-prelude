#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa0fdfbbd

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from prelude.Graphics.Rendering.Chart.Backend.Impl import strokePath  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import LineTo  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import MoveTo  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Path  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import PointMapFn  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #28 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import mapXY  #28 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_ErrValue(_coconut.typing.Tuple['_coconut_typevar_X_0', '_coconut_typevar_X_0', '_coconut_typevar_X_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0]):  #31 (line in Coconut source)
        __match_args__ = ('low', 'best', 'high')  #31 (line in Coconut source)
        def __new__(cls, low: '_coconut_typevar_X_0', best: '_coconut_typevar_X_0', high: '_coconut_typevar_X_0'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def low(self) -> '_coconut_typevar_X_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def best(self) -> '_coconut_typevar_X_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def high(self) -> '_coconut_typevar_X_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_ErrValue(_coconut.NamedTuple("ErrValue", [("low", '_coconut_typevar_X_0'), ("best", '_coconut_typevar_X_0'), ("high", '_coconut_typevar_X_0')]), _coconut.typing.Generic[_coconut_typevar_X_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class ErrValue(_coconut_data_fields_ErrValue[_coconut_typevar_X_0], _coconut.typing.Generic[_coconut_typevar_X_0]):  #31 (line in Coconut source)
    """
    data ErrValue x = ErrValue {ev_low, ev_best, ev_high :: x}
    """  #34 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('low', 'best', 'high')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        low: _coconut_typevar_X_0  #31 (line in Coconut source)
        best: _coconut_typevar_X_0  #31 (line in Coconut source)
        high: _coconut_typevar_X_0  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, best, high,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'best', 'high'))  #31 (line in Coconut source)

_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_ErrPoint(_coconut.typing.Tuple['ErrValue[_coconut_typevar_X_1]', 'ErrValue[_coconut_typevar_Y_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_0]):  #37 (line in Coconut source)
        __match_args__ = ('x', 'y')  #37 (line in Coconut source)
        def __new__(cls, x: 'ErrValue[_coconut_typevar_X_1]', y: 'ErrValue[_coconut_typevar_Y_0]'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def x(self) -> 'ErrValue[_coconut_typevar_X_1]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def y(self) -> 'ErrValue[_coconut_typevar_Y_0]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_ErrPoint(_coconut.NamedTuple("ErrPoint", [("x", 'ErrValue[_coconut_typevar_X_1]'), ("y", 'ErrValue[_coconut_typevar_Y_0]')]), _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class ErrPoint(_coconut_data_fields_ErrPoint[_coconut_typevar_X_1, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_1, _coconut_typevar_Y_0]):  #37 (line in Coconut source)
    """
    data ErrPoint x y = ErrPoint {ep_x :: ErrValue x, ep_y :: ErrValue y}
    """  #40 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('x', 'y')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        x: ErrValue[_coconut_typevar_X_1]  #37 (line in Coconut source)
        y: ErrValue[_coconut_typevar_Y_0]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #37 (line in Coconut source)

def symErrPoint(x: T.Any, y: T.Any, dx: T.Any, dy: T.Any) -> ErrPoint[T.Any, T.Any]:  #43 (line in Coconut source)
    """
    symErrPoint :: (Num a, Num b) => a -> b -> a -> b -> ErrPoint a b
    -- a point, and how much more or less it could be
    """  #47 (line in Coconut source)
    return ErrPoint(ErrValue(x - dx, x, x + dx), ErrValue(y - dy, y, y + dy))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symErrPoint)  #43 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #51 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields_PlotErrBars(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]', 'LineStyle', 'float', 'float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_Y_1]):  #51 (line in Coconut source)
        __match_args__ = ('title', 'values', 'line_style', 'tick_length', 'overhang')  #51 (line in Coconut source)
        def __new__(cls,  #51 (line in Coconut source)
            title: 'str',  #52 (line in Coconut source)
            values: '_coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]',  #53 (line in Coconut source)
            line_style: 'LineStyle',  #54 (line in Coconut source)
            tick_length: 'float',  #55 (line in Coconut source)
            overhang: 'float'):  #56 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def title(self) -> 'str':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def line_style(self) -> 'LineStyle':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def tick_length(self) -> 'float':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def overhang(self) -> 'float':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields_PlotErrBars(_coconut.NamedTuple("PlotErrBars", [("title", 'str'), ("values", '_coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]'), ("line_style", 'LineStyle'), ("tick_length", 'float'), ("overhang", 'float')]), _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_Y_1]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class PlotErrBars(_coconut_data_fields_PlotErrBars[_coconut_typevar_X_2, _coconut_typevar_Y_1], _coconut.typing.Generic[_coconut_typevar_X_2, _coconut_typevar_Y_1]):  #51 (line in Coconut source)
    """
    data PlotErrBars x y = PlotErrBars {_plot_errbars_title, _plot_errbars_line_style, _plot_errbars_tick_length, _plot_errbars_overhang, _plot_errbars_values}
    """  #60 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('title', 'values', 'line_style', 'tick_length', 'overhang')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        title: str  #51 (line in Coconut source)
        values: _coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]  #51 (line in Coconut source)
        line_style: LineStyle  #51 (line in Coconut source)
        tick_length: float  #51 (line in Coconut source)
        overhang: float  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, values, line_style, tick_length, overhang,) = _coconut.data_field_getters(5)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    def __new__(cls,  #51 (line in Coconut source)
        title: str="",  #52 (line in Coconut source)
        values: _coconut.typing.Sequence[ErrPoint[_coconut_typevar_X_2, _coconut_typevar_Y_1]]=(),  #53 (line in Coconut source)
        line_style: LineStyle=solidLine(1, _coconut_iter_getitem(defaultColorSeq, 0)),  #54 (line in Coconut source)
        tick_length: float=3.0,  #55 (line in Coconut source)
        overhang: float=0.0):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, values, line_style, tick_length, overhang))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #51 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "values": __new__.__defaults__[1], "line_style": __new__.__defaults__[2], "tick_length": __new__.__defaults__[3], "overhang": __new__.__defaults__[4]}  #51 (line in Coconut source)

    @_coconut_tco  #62 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_2, _coconut_typevar_Y_1]:  #62 (line in Coconut source)
        return _coconut_tail_call_of(Plot)(  #63 (line in Coconut source)
            lambda place: mapM_(_coconut_base_compose(_coconut_partial(_mapped, place), (_coconut_partial(_draw, self), 0, False)), self.values),  #64 (line in Coconut source)
            [(self.title, _coconut_partial(_in_legend, self)),], (  #65 (line in Coconut source)
                [x for p in self.values for x in (p.x.low, p.x.high)],  #67 (line in Coconut source)
                [y for p in self.values for y in (p.y.low, p.y.high)]))  #68 (line in Coconut source)


    #: plot_errbars_title :: Lens' (PlotErrBars x y) String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'values', 'line_style', 'tick_length', 'overhang'))  #63 (line in Coconut source)

plot_errbars_title: Lens = field("title")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
#: plot_errbars_line_style :: Lens' (PlotErrBars x y) LineStyle
plot_errbars_line_style: Lens = field("line_style")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
#: plot_errbars_tick_length :: Lens' (PlotErrBars x y) Double
plot_errbars_tick_length: Lens = field("tick_length")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
#: plot_errbars_overhang :: Lens' (PlotErrBars x y) Double
plot_errbars_overhang: Lens = field("overhang")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
#: plot_errbars_values :: Lens' (PlotErrBars x y) [ErrPoint x y]
plot_errbars_values: Lens = field("values")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


def _mapped(  #85 (line in Coconut source)
    place: PointMapFn[T.Any, T.Any],  #86 (line in Coconut source)
    p: ErrPoint[T.Any, T.Any]  #87 (line in Coconut source)
    ) -> ErrPoint[float, float]:  #88 (line in Coconut source)
    low, best, high = (mapXY(place, *xy) for xy in zip(p.x, p.y))  #89 (line in Coconut source)
    return ErrPoint(ErrValue(low.x, best.x, high.x), ErrValue(low.y, best.y, high.y))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #85 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _draw(p: PlotErrBars, at: ErrPoint[float, float]) -> BackendProgram[Unit]:  #93 (line in Coconut source)
    # (y goes down, so the low end is further down)
    tick, over = p.tick_length, p.overhang  #95 (line in Coconut source)
    (xl, x, xh), (yl, y, yh) = at  #96 (line in Coconut source)
    lines = [  #97 (line in Coconut source)
        ((xl - over, y), (xh + over, y)),  #98 (line in Coconut source)
        ((x, yl + over), (x, yh - over)),  #99 (line in Coconut source)
        *(((end, y - tick), (end, y + tick)) for end in (xl, xh) if xl != xh),  #100 (line in Coconut source)
        *(((x - tick, end), (x + tick, end)) for end in (yl, yh) if yl != yh)]  #101 (line in Coconut source)
    return _coconut_tail_call_of(withLineStyle)(p.line_style, strokePath(Path(tuple(  #103 (line in Coconut source)
        (step  #104 (line in Coconut source)
        for start, end in lines  #105 (line in Coconut source)
        for step in (MoveTo(Point(*start)), LineTo(Point(*end))))))))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw)  #93 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _in_legend(p: PlotErrBars, r: Rect) -> BackendProgram[Unit]:  #110 (line in Coconut source)
    size = min((r.end.x - r.start.x) / 6, (r.end.y - r.start.y) / 2)  #111 (line in Coconut source)
    middle = (r.start.y + r.end.y) / 2  #112 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(  #113 (line in Coconut source)
        lambda x: _draw(p, symErrPoint(x, middle, size, size)),  #114 (line in Coconut source)
        [r.start.x, (r.start.x + r.end.x) / 2, r.end.x])  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_legend)  #110 (line in Coconut source)


__all__ = [  #119 (line in Coconut source)
    "ErrValue",  #120 (line in Coconut source)
    "ErrPoint",  #121 (line in Coconut source)
    "symErrPoint",  #122 (line in Coconut source)
    "PlotErrBars",  #123 (line in Coconut source)
    "plot_errbars_title",  #124 (line in Coconut source)
    "plot_errbars_line_style",  #125 (line in Coconut source)
    "plot_errbars_tick_length",  #126 (line in Coconut source)
    "plot_errbars_overhang",  #127 (line in Coconut source)
    "plot_errbars_values"]  #128 (line in Coconut source)
