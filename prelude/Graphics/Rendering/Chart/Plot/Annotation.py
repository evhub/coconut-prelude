#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb664554d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/Annotation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.Annotation (the Chart package): text at points of
a plot.

    PlotAnnotation(values=[(3, 10.5, "highest")], vanchor=VTA_Bottom(), offset=Vector(0, -5))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #14 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFontStyle  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Centre  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTextAnchor  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Centre  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTextAnchor  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import drawTextsR  #24 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import textDrawRect  #24 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #25 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Vector  #25 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import pvadd  #25 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import mapXY  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import PickFn  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Rectangle  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import drawRectangle  #27 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_PlotAnnotation(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, str])]', 'HTextAnchor', 'VTextAnchor', 'float', 'FontStyle', 'Rectangle', 'Vector'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #30 (line in Coconut source)
        __match_args__ = ('values', 'hanchor', 'vanchor', 'angle', 'style', 'background', 'offset')  #30 (line in Coconut source)
        def __new__(cls,  #30 (line in Coconut source)
            values: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, str])]',  #31 (line in Coconut source)
            hanchor: 'HTextAnchor',  #32 (line in Coconut source)
            vanchor: 'VTextAnchor',  #33 (line in Coconut source)
            angle: 'float',  #34 (line in Coconut source)
            style: 'FontStyle',  #35 (line in Coconut source)
            background: 'Rectangle',  #36 (line in Coconut source)
            offset: 'Vector'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, str])]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def hanchor(self) -> 'HTextAnchor':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def vanchor(self) -> 'VTextAnchor':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def angle(self) -> 'float':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def style(self) -> 'FontStyle':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def background(self) -> 'Rectangle':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def offset(self) -> 'Vector':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_PlotAnnotation(_coconut.NamedTuple("PlotAnnotation", [("values", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, str])]'), ("hanchor", 'HTextAnchor'), ("vanchor", 'VTextAnchor'), ("angle", 'float'), ("style", 'FontStyle'), ("background", 'Rectangle'), ("offset", 'Vector')]), _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class PlotAnnotation(_coconut_data_fields_PlotAnnotation[_coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_X_0, _coconut_typevar_Y_0]):  #30 (line in Coconut source)
    """
    data PlotAnnotation x y = PlotAnnotation {_plot_annotation_hanchor, _plot_annotation_vanchor, _plot_annotation_angle, _plot_annotation_style, _plot_annotation_background, _plot_annotation_offset, _plot_annotation_values}
    -- where the background's size is how much larger than the text it is
    """  #42 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('values', 'hanchor', 'vanchor', 'angle', 'style', 'background', 'offset')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, str])]  #30 (line in Coconut source)
        hanchor: HTextAnchor  #30 (line in Coconut source)
        vanchor: VTextAnchor  #30 (line in Coconut source)
        angle: float  #30 (line in Coconut source)
        style: FontStyle  #30 (line in Coconut source)
        background: Rectangle  #30 (line in Coconut source)
        offset: Vector  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values, hanchor, vanchor, angle, style, background, offset,) = _coconut.data_field_getters(7)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    def __new__(cls,  #30 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, str])]=(),  #31 (line in Coconut source)
        hanchor: HTextAnchor=HTA_Centre(),  #32 (line in Coconut source)
        vanchor: VTextAnchor=VTA_Centre(),  #33 (line in Coconut source)
        angle: float=0.0,  #34 (line in Coconut source)
        style: FontStyle=FontStyle(),  #35 (line in Coconut source)
        background: Rectangle=Rectangle(),  #36 (line in Coconut source)
        offset: Vector=Vector(0, 0)):  #37 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (values, hanchor, vanchor, angle, style, background, offset))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #30 (line in Coconut source)
        _field_defaults = {"values": __new__.__defaults__[0], "hanchor": __new__.__defaults__[1], "vanchor": __new__.__defaults__[2], "angle": __new__.__defaults__[3], "style": __new__.__defaults__[4], "background": __new__.__defaults__[5], "offset": __new__.__defaults__[6]}  #30 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(Plot)(  #45 (line in Coconut source)
            lambda place: _render(  #46 (line in Coconut source)
                self,  #47 (line in Coconut source)
                [(pvadd(mapXY(place, x, y), self.offset), s) for x, y, s in self.values]), [],  #48 (line in Coconut source)
            ([x for x, _, _ in self.values], [y for _, y, _ in self.values]))  #51 (line in Coconut source)


    #: plot_annotation_hanchor :: Lens' (PlotAnnotation x y) HTextAnchor

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values', 'hanchor', 'vanchor', 'angle', 'style', 'background', 'offset'))  #45 (line in Coconut source)

plot_annotation_hanchor: Lens = field("hanchor")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
#: plot_annotation_vanchor :: Lens' (PlotAnnotation x y) VTextAnchor
plot_annotation_vanchor: Lens = field("vanchor")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
#: plot_annotation_angle :: Lens' (PlotAnnotation x y) Double
plot_annotation_angle: Lens = field("angle")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
#: plot_annotation_style :: Lens' (PlotAnnotation x y) FontStyle
plot_annotation_style: Lens = field("style")  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
#: plot_annotation_background :: Lens' (PlotAnnotation x y) Rectangle
plot_annotation_background: Lens = field("background")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
#: plot_annotation_offset :: Lens' (PlotAnnotation x y) Vector
plot_annotation_offset: Lens = field("offset")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
#: plot_annotation_values :: Lens' (PlotAnnotation x y) [(x, y, String)]
plot_annotation_values: Lens = field("values")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _render(a: PlotAnnotation, texts: _coconut.typing.Sequence[(_coconut.typing.Tuple[Point, str])]) -> BackendProgram[Unit]:  #71 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_background(a, p, s)) for [p, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        @_coconut_tco  #72 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #72 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #72 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #72 (line in Coconut source)
                p = _coconut.unmatched  #72 (line in Coconut source)
                s = _coconut.unmatched  #72 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, s))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #72 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, s))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_0[0]  #72 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_0[1]  #72 (line in Coconut source)
            if _coconut_match_kwargs:  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, s))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            p = _coconut_match_set_name_p  #72 (line in Coconut source)
            s = _coconut_match_set_name_s  #72 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #72 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
            return _coconut_tail_call_of(_background)(a, p, s)  #72 (line in Coconut source)

    if TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(drawTextsR(a.hanchor, a.vanchor, a.angle, p, s)) for [p, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #73 (line in Coconut source)
    else:  #72 (line in Coconut source)
        @_coconut_tco  #72 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #72 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #72 (line in Coconut source)
                _coconut_match_set_name_s = _coconut.unmatched  #72 (line in Coconut source)
                p = _coconut.unmatched  #72 (line in Coconut source)
                s = _coconut.unmatched  #72 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, s))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #72 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, s))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_1[0]  #72 (line in Coconut source)
            _coconut_match_set_name_s = _coconut_match_temp_1[1]  #72 (line in Coconut source)
            if _coconut_match_kwargs:  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, s))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            p = _coconut_match_set_name_p  #72 (line in Coconut source)
            s = _coconut_match_set_name_s  #72 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #72 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
            return _coconut_tail_call_of(drawTextsR)(a.hanchor, a.vanchor, a.angle, p, s)  #73 (line in Coconut source)

    return _coconut_tail_call_of(withFontStyle)(a.style, (seqM)(mapM_((((lambda _coconut_lambda_arg_0: ([(_background(a, p, s)) for [p, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), texts), mapM_(  #72 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(drawTextsR(a.hanchor, a.vanchor, a.angle, p, s)) for [p, s] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), texts)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #71 (line in Coconut source)


@do  #77 (line in Coconut source)
@_coconut_lazy_annotated  #78 (line in Coconut source)
async def _background(  #78 (line in Coconut source)
    a: PlotAnnotation,  #79 (line in Coconut source)
    p: Point,  #80 (line in Coconut source)
    s: str  #81 (line in Coconut source)
    ) -> BackendProgram[PickFn[T.Any]]:  #82 (line in Coconut source)
    around = await textDrawRect(a.hanchor, a.vanchor, p, s)  #83 (line in Coconut source)
    more_x, more_y = a.background.minsize  #84 (line in Coconut source)
    return drawRectangle(  #85 (line in Coconut source)
        Point(around.start.x - more_x / 2, around.start.y - more_y / 2),  #86 (line in Coconut source)
        a.background._replace(minsize=(  #87 (line in Coconut source)
            around.end.x - around.start.x + more_x,  #88 (line in Coconut source)
            around.end.y - around.start.y + more_y)))  #89 (line in Coconut source)



__all__ = [  #94 (line in Coconut source)
    "PlotAnnotation",  #95 (line in Coconut source)
    "plot_annotation_hanchor",  #96 (line in Coconut source)
    "plot_annotation_vanchor",  #97 (line in Coconut source)
    "plot_annotation_angle",  #98 (line in Coconut source)
    "plot_annotation_style",  #99 (line in Coconut source)
    "plot_annotation_background",  #100 (line in Coconut source)
    "plot_annotation_offset",  #101 (line in Coconut source)
    "plot_annotation_values"]  #102 (line in Coconut source)
