#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf098ed00

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Plot/AreaSpots.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Plot.AreaSpots (the Chart package): spots whose areas
show a third value, and whose colors can show a fourth.

    AreaSpots("cities", values=[(longitude, latitude, people), …])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.foldable import mapM_  #11 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #13 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #14 (line in Coconut source)
from prelude.Data.Colour import Colour  #15 (line in Coconut source)
from prelude.Data.Colour import withOpacity  #15 (line in Coconut source)
from prelude.Data.Colour import AnyColour  #16 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24read  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Axis.Types import toValue  #18 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #19 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import defaultColorSeq  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import drawPoint  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import filledCircles  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import hollowCircles  #20 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #26 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import Plot  #27 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Plot.Types import mapXY  #27 (line in Coconut source)


_blue: Colour = T.cast(Colour, _coconut_iter_getitem(defaultColorSeq, 0))  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


_coconut_typevar_Z_0 = _coconut.typing.TypeVar("_coconut_typevar_Z_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_AreaSpots(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, _coconut_typevar_Z_0])]', 'float', 'AnyColour', 'Colour', 'float', 'float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Z_0, _coconut_typevar_X_0, _coconut_typevar_Y_0]):  #33 (line in Coconut source)
        __match_args__ = ('title', 'values', 'linethick', 'linecolour', 'fillcolour', 'opacity', 'max_radius')  #33 (line in Coconut source)
        def __new__(cls,  #33 (line in Coconut source)
            title: 'str',  #34 (line in Coconut source)
            values: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, _coconut_typevar_Z_0])]',  #35 (line in Coconut source)
            linethick: 'float',  #36 (line in Coconut source)
            linecolour: 'AnyColour',  #37 (line in Coconut source)
            fillcolour: 'Colour',  #38 (line in Coconut source)
            opacity: 'float',  #39 (line in Coconut source)
            max_radius: 'float'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def title(self) -> 'str':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, _coconut_typevar_Z_0])]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def linethick(self) -> 'float':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def linecolour(self) -> 'AnyColour':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def fillcolour(self) -> 'Colour':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def opacity(self) -> 'float':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def max_radius(self) -> 'float':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_AreaSpots(_coconut.typing.NamedTuple("AreaSpots", [("title", 'str'), ("values", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, _coconut_typevar_Z_0])]'), ("linethick", 'float'), ("linecolour", 'AnyColour'), ("fillcolour", 'Colour'), ("opacity", 'float'), ("max_radius", 'float')]), _coconut.typing.Generic[_coconut_typevar_Z_0, _coconut_typevar_X_0, _coconut_typevar_Y_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class AreaSpots(_coconut_data_fields_AreaSpots[_coconut_typevar_Z_0, _coconut_typevar_X_0, _coconut_typevar_Y_0], _coconut.typing.Generic[_coconut_typevar_Z_0, _coconut_typevar_X_0, _coconut_typevar_Y_0]):  #33 (line in Coconut source)
    """
    data AreaSpots z x y = AreaSpots {_area_spots_title, _area_spots_linethick, _area_spots_linecolour, _area_spots_fillcolour, _area_spots_opacity, _area_spots_max_radius, _area_spots_values}
    """  #44 (line in Coconut source)

    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('title', 'values', 'linethick', 'linecolour', 'fillcolour', 'opacity', 'max_radius')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        title: str  #33 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, _coconut_typevar_Z_0])]  #33 (line in Coconut source)
        linethick: float  #33 (line in Coconut source)
        linecolour: AnyColour  #33 (line in Coconut source)
        fillcolour: Colour  #33 (line in Coconut source)
        opacity: float  #33 (line in Coconut source)
        max_radius: float  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, values, linethick, linecolour, fillcolour, opacity, max_radius,) = _coconut.data_field_getters(7)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    def __new__(cls,  #33 (line in Coconut source)
        title: str="",  #34 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_0, _coconut_typevar_Y_0, _coconut_typevar_Z_0])]=(),  #35 (line in Coconut source)
        linethick: float=0.1,  #36 (line in Coconut source)
        linecolour: AnyColour=_blue,  #37 (line in Coconut source)
        fillcolour: Colour=_blue,  #38 (line in Coconut source)
        opacity: float=0.2,  #39 (line in Coconut source)
        max_radius: float=20.0):  #40 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, values, linethick, linecolour, fillcolour, opacity, max_radius))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #33 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "values": __new__.__defaults__[1], "linethick": __new__.__defaults__[2], "linecolour": __new__.__defaults__[3], "fillcolour": __new__.__defaults__[4], "opacity": __new__.__defaults__[5], "max_radius": __new__.__defaults__[6]}  #33 (line in Coconut source)

    @_coconut_tco  #46 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_0, _coconut_typevar_Y_0]:  #46 (line in Coconut source)
        spot = _coconut_partial(_spot,  #47 (line in Coconut source)
            self.linethick, self.linecolour, withOpacity(self.fillcolour, self.opacity))  #48 (line in Coconut source)
        radii = _radii(self.max_radius, [z for _, _, z in self.values])  #50 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                place = _coconut.typing.cast(_coconut.typing.Any, None)  #51 (line in Coconut source)
            else:  #51 (line in Coconut source)
                try: place = _coconut_lambda_locals_0['place'] if 'place' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #51 (line in Coconut source)
                except _coconut.NameError: pass  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(spot(radius, mapXY(place, x, y))) for [radius, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, y, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #53 (line in Coconut source)
            else:  #51 (line in Coconut source)
                @_coconut_tco  #51 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #51 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)
                    if TYPE_CHECKING:  #51 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_sentinel  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #51 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #51 (line in Coconut source)
                        radius = _coconut_sentinel  #51 (line in Coconut source)
                        x = _coconut_sentinel  #51 (line in Coconut source)
                        y = _coconut_sentinel  #51 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #51 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #51 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #51 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #51 (line in Coconut source)
                            _coconut_match_set_name_radius = _coconut_match_temp_0[0]  #51 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_temp_0[1]  #51 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 3):  #51 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #51 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_1[1]  #51 (line in Coconut source)
                                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                    _coconut_match_check_0 = True  #51 (line in Coconut source)
                    if _coconut_match_check_0:  #51 (line in Coconut source)
                        radius = _coconut_match_set_name_radius  #51 (line in Coconut source)
                        x = _coconut_match_set_name_x  #51 (line in Coconut source)
                        y = _coconut_match_set_name_y  #51 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #51 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((radius, (x, y, _))) => spot(radius, mapXY(place, x, y))), list(zip(radii, self.values))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #51 (line in Coconut source)
                        raise _coconut_FunctionMatchError('(def ((radius, (x, y, _))) => spot(radius, mapXY(place, x, y))), list(zip(radii, self.values))', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)
                    return _coconut_tail_call_of(spot)(radius, mapXY(place, x, y))  #53 (line in Coconut source)

            return _coconut_lambda_0  #51 (line in Coconut source)
        return _coconut_tail_call_of(Plot)(  #51 (line in Coconut source)
            lambda place: mapM_(  #52 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(spot(radius, mapXY(place, x, y))) for [radius, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, y, _coconut_wildcard] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: place, ))))), list(zip(radii, self.values))),  #53 (line in Coconut source)
            [(self.title, _coconut_partial(_in_legend, spot)),],  #55 (line in Coconut source)
            ([x for x, _, _ in self.values], [y for _, y, _ in self.values]))  #56 (line in Coconut source)


#: area_spots_title :: Lens' (AreaSpots z x y) String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'values', 'linethick', 'linecolour', 'fillcolour', 'opacity', 'max_radius'))  #51 (line in Coconut source)

area_spots_title: Lens = field("title")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
#: area_spots_linethick :: Lens' (AreaSpots z x y) Double
area_spots_linethick: Lens = field("linethick")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
#: area_spots_linecolour :: Lens' (AreaSpots z x y) (AlphaColour Double)
area_spots_linecolour: Lens = field("linecolour")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
#: area_spots_fillcolour :: Lens' (AreaSpots z x y) (Colour Double)
area_spots_fillcolour: Lens = field("fillcolour")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
#: area_spots_opacity :: Lens' (AreaSpots z x y) Double
area_spots_opacity: Lens = field("opacity")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
#: area_spots_max_radius :: Lens' (AreaSpots z x y) Double
area_spots_max_radius: Lens = field("max_radius")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
#: area_spots_values :: Lens' (AreaSpots z x y) [(x, y, z)]
area_spots_values: Lens = field("values")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


def _radii(largest: float, zs: _coconut.typing.Sequence[T.Any]) -> _coconut.typing.Sequence[float]:  #76 (line in Coconut source)
    """So that areas are in proportion to some values."""  #77 (line in Coconut source)
    most = max(map(toValue, zs), default=0)  #78 (line in Coconut source)
    return [largest * (toValue(z) / most)**0.5 if most > 0 else 0.0 for z in zs]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_radii)  #76 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _spot(  #82 (line in Coconut source)
    thick: float,  #83 (line in Coconut source)
    line: AnyColour,  #84 (line in Coconut source)
    fill: AnyColour,  #85 (line in Coconut source)
    radius: float,  #86 (line in Coconut source)
    p: Point  #87 (line in Coconut source)
    ) -> BackendProgram[Unit]:  #88 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(drawPoint(filledCircles(radius, fill), p), drawPoint(  #89 (line in Coconut source)
        hollowCircles(radius, thick, line), p))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spot)  #82 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _in_legend(  #94 (line in Coconut source)
    spot: _coconut.typing.Callable[[float, Point], BackendProgram[Unit]],  #95 (line in Coconut source)
    r: Rect  #96 (line in Coconut source)
    ) -> BackendProgram[Unit]:  #97 (line in Coconut source)
    return _coconut_tail_call_of(spot)(  #98 (line in Coconut source)
        min(r.end.x - r.start.x, r.end.y - r.start.y) / 2,  #99 (line in Coconut source)
        Point((r.start.x + r.end.x) / 2, (r.start.y + r.end.y) / 2))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_legend)  #94 (line in Coconut source)


_coconut_typevar_Z_1 = _coconut.typing.TypeVar("_coconut_typevar_Z_1", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_Y_1 = _coconut.typing.TypeVar("_coconut_typevar_Y_1", infer_variance=True)  #104 (line in Coconut source)
if TYPE_CHECKING:  #104 (line in Coconut source)
    class _coconut_data_fields_AreaSpots4D(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, _coconut_typevar_Y_1, _coconut_typevar_Z_1, _coconut_typevar_C_0])]', 'float', '_coconut.typing.Sequence[Colour]', 'float', 'float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_Z_1, _coconut_typevar_C_0, _coconut_typevar_X_1, _coconut_typevar_Y_1]):  #104 (line in Coconut source)
        __match_args__ = ('title', 'values', 'linethick', 'palette', 'opacity', 'max_radius')  #104 (line in Coconut source)
        def __new__(cls,  #104 (line in Coconut source)
            title: 'str',  #105 (line in Coconut source)
            values: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, _coconut_typevar_Y_1, _coconut_typevar_Z_1, _coconut_typevar_C_0])]',  #106 (line in Coconut source)
            linethick: 'float',  #107 (line in Coconut source)
            palette: '_coconut.typing.Sequence[Colour]',  #108 (line in Coconut source)
            opacity: 'float',  #109 (line in Coconut source)
            max_radius: 'float'):  #110 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def title(self) -> 'str':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def values(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, _coconut_typevar_Y_1, _coconut_typevar_Z_1, _coconut_typevar_C_0])]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def linethick(self) -> 'float':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def palette(self) -> '_coconut.typing.Sequence[Colour]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def opacity(self) -> 'float':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def max_radius(self) -> 'float':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    class _coconut_data_fields_AreaSpots4D(_coconut.typing.NamedTuple("AreaSpots4D", [("title", 'str'), ("values", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, _coconut_typevar_Y_1, _coconut_typevar_Z_1, _coconut_typevar_C_0])]'), ("linethick", 'float'), ("palette", '_coconut.typing.Sequence[Colour]'), ("opacity", 'float'), ("max_radius", 'float')]), _coconut.typing.Generic[_coconut_typevar_Z_1, _coconut_typevar_C_0, _coconut_typevar_X_1, _coconut_typevar_Y_1]):  #104 (line in Coconut source)
        __slots__ = ()  #104 (line in Coconut source)
class AreaSpots4D(_coconut_data_fields_AreaSpots4D[_coconut_typevar_Z_1, _coconut_typevar_C_0, _coconut_typevar_X_1, _coconut_typevar_Y_1], _coconut.typing.Generic[_coconut_typevar_Z_1, _coconut_typevar_C_0, _coconut_typevar_X_1, _coconut_typevar_Y_1]):  #104 (line in Coconut source)
    """
    data AreaSpots4D z t x y = AreaSpots4D {_area_spots_4d_title, _area_spots_4d_linethick, _area_spots_4d_palette, _area_spots_4d_opacity, _area_spots_4d_max_radius, _area_spots_4d_values}
    -- whose colors, from the palette, show a fourth value (they go from light
    --  to dark, unlike Haskell's)
    """  #116 (line in Coconut source)

    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('title', 'values', 'linethick', 'palette', 'opacity', 'max_radius')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        title: str  #104 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, _coconut_typevar_Y_1, _coconut_typevar_Z_1, _coconut_typevar_C_0])]  #104 (line in Coconut source)
        linethick: float  #104 (line in Coconut source)
        palette: _coconut.typing.Sequence[Colour]  #104 (line in Coconut source)
        opacity: float  #104 (line in Coconut source)
        max_radius: float  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, values, linethick, palette, opacity, max_radius,) = _coconut.data_field_getters(6)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    def __new__(cls,  #104 (line in Coconut source)
        title: str="",  #105 (line in Coconut source)
        values: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, _coconut_typevar_Y_1, _coconut_typevar_Z_1, _coconut_typevar_C_0])]=(),  #106 (line in Coconut source)
        linethick: float=0.1,  #107 (line in Coconut source)
        palette: _coconut.typing.Sequence[Colour]=tuple(map(sRGB24read, ("#84b9f3", "#519ced", "#257de0", "#1b64be", "#0f4a96"))),  #108 (line in Coconut source)
        opacity: float=0.2,  #109 (line in Coconut source)
        max_radius: float=20.0):  #110 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (title, values, linethick, palette, opacity, max_radius))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #104 (line in Coconut source)
        _field_defaults = {"title": __new__.__defaults__[0], "values": __new__.__defaults__[1], "linethick": __new__.__defaults__[2], "palette": __new__.__defaults__[3], "opacity": __new__.__defaults__[4], "max_radius": __new__.__defaults__[5]}  #104 (line in Coconut source)

    @_coconut_tco  #118 (line in Coconut source)
    def __toPlot__(self) -> Plot[_coconut_typevar_X_1, _coconut_typevar_Y_1]:  #118 (line in Coconut source)
        radii = _radii(self.max_radius, [z for _, _, z, _ in self.values])  #119 (line in Coconut source)
        colours = _chosen(self.palette, [toValue(t) for _, _, _, t in self.values])  #120 (line in Coconut source)
        spot = lambda colour, radius, p: _spot(  #121 (line in Coconut source)
            self.linethick, colour, withOpacity(colour, self.opacity), radius, p)  #122 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                place = _coconut.typing.cast(_coconut.typing.Any, None)  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                try: place = _coconut_lambda_locals_1['place'] if 'place' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #124 (line in Coconut source)
                except _coconut.NameError: pass  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(spot(colour, radius, mapXY(place, x, y))) for [colour, radius, _coconut_lambda_arg_0_2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, y, _x, _y] in ((_coconut_lambda_arg_0_2,) if _coconut.isinstance(_coconut_lambda_arg_0_2, _coconut.abc.Iterable) else ())][0]))  #126 (line in Coconut source)
            else:  #124 (line in Coconut source)
                @_coconut_tco  #124 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #124 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
                    _coconut_match_check_1 = False  #124 (line in Coconut source)
                    if TYPE_CHECKING:  #124 (line in Coconut source)
                        _coconut_match_set_name_colour = _coconut_sentinel  #124 (line in Coconut source)
                        _coconut_match_set_name_radius = _coconut_sentinel  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #124 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #124 (line in Coconut source)
                        _coconut_match_set_name__x = _coconut_sentinel  #124 (line in Coconut source)
                        _coconut_match_set_name__y = _coconut_sentinel  #124 (line in Coconut source)
                        colour = _coconut_sentinel  #124 (line in Coconut source)
                        radius = _coconut_sentinel  #124 (line in Coconut source)
                        x = _coconut_sentinel  #124 (line in Coconut source)
                        y = _coconut_sentinel  #124 (line in Coconut source)
                        _x = _coconut_sentinel  #124 (line in Coconut source)
                        _y = _coconut_sentinel  #124 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #124 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #124 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[0]  #124 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 3):  #124 (line in Coconut source)
                            _coconut_match_set_name_colour = _coconut_match_temp_2[0]  #124 (line in Coconut source)
                            _coconut_match_set_name_radius = _coconut_match_temp_2[1]  #124 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[2]  #124 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 4):  #124 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #124 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_3[1]  #124 (line in Coconut source)
                                _coconut_match_set_name__x = _coconut_match_temp_3[2]  #124 (line in Coconut source)
                                _coconut_match_set_name__y = _coconut_match_temp_3[3]  #124 (line in Coconut source)
                                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                                    _coconut_match_check_1 = True  #124 (line in Coconut source)
                    if _coconut_match_check_1:  #124 (line in Coconut source)
                        colour = _coconut_match_set_name_colour  #124 (line in Coconut source)
                        radius = _coconut_match_set_name_radius  #124 (line in Coconut source)
                        x = _coconut_match_set_name_x  #124 (line in Coconut source)
                        y = _coconut_match_set_name_y  #124 (line in Coconut source)
                        _x = _coconut_match_set_name__x  #124 (line in Coconut source)
                        _y = _coconut_match_set_name__y  #124 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #124 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((colour, radius, (x, y, _x, _y))) => spot(colour, radius, mapXY(place, x, y))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #124 (line in Coconut source)
                        raise _coconut_FunctionMatchError('(def ((colour, radius, (x, y, _x, _y))) => spot(colour, radius, mapXY(place, x, y))),', _coconut_match_args, _coconut_match_kwargs)  #124 (line in Coconut source)
                    return _coconut_tail_call_of(spot)(colour, radius, mapXY(place, x, y))  #126 (line in Coconut source)

            return _coconut_lambda_1  #124 (line in Coconut source)
        return _coconut_tail_call_of(Plot)(  #124 (line in Coconut source)
            lambda place: mapM_(  #125 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(spot(colour, radius, mapXY(place, x, y))) for [colour, radius, _coconut_lambda_arg_0_2] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [x, y, _x, _y] in ((_coconut_lambda_arg_0_2,) if _coconut.isinstance(_coconut_lambda_arg_0_2, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: place, ))))),  #126 (line in Coconut source)
                list(zip(colours, radii, self.values))),  #127 (line in Coconut source)
            [(self.title, _coconut_partial(_in_legend, _coconut_partial(spot, self.palette[0]))),],  #129 (line in Coconut source)
            ([x for x, _, _, _ in self.values], [y for _, y, _, _ in self.values]))  #130 (line in Coconut source)


#: area_spots_4d_title :: Lens' (AreaSpots4D z t x y) String

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'values', 'linethick', 'palette', 'opacity', 'max_radius'))  #124 (line in Coconut source)

area_spots_4d_title: Lens = field("title")  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)
#: area_spots_4d_linethick :: Lens' (AreaSpots4D z t x y) Double
area_spots_4d_linethick: Lens = field("linethick")  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)
#: area_spots_4d_palette :: Lens' (AreaSpots4D z t x y) [Colour Double]
area_spots_4d_palette: Lens = field("palette")  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)
#: area_spots_4d_opacity :: Lens' (AreaSpots4D z t x y) Double
area_spots_4d_opacity: Lens = field("opacity")  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)
#: area_spots_4d_max_radius :: Lens' (AreaSpots4D z t x y) Double
area_spots_4d_max_radius: Lens = field("max_radius")  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)
#: area_spots_4d_values :: Lens' (AreaSpots4D z t x y) [(x, y, z, t)]
area_spots_4d_values: Lens = field("values")  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


def _chosen(palette: _coconut.typing.Sequence[Colour], ts: _coconut.typing.Sequence[float]) -> _coconut.typing.Sequence[Colour]:  #148 (line in Coconut source)
    lo, hi = min(ts, default=0), max(ts, default=0)  #149 (line in Coconut source)
    return [  #150 (line in Coconut source)
        palette[  #151 (line in Coconut source)
            0  #152 (line in Coconut source)
            if lo == hi  #153 (line in Coconut source)
            else min(len(palette) - 1, int(len(palette) * (t - lo) / (hi - lo)))]  #154 (line in Coconut source)
        for t in ts]  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #148 (line in Coconut source)


__all__ = [  #160 (line in Coconut source)
    "AreaSpots",  #161 (line in Coconut source)
    "area_spots_title",  #162 (line in Coconut source)
    "area_spots_linethick",  #163 (line in Coconut source)
    "area_spots_linecolour",  #164 (line in Coconut source)
    "area_spots_fillcolour",  #165 (line in Coconut source)
    "area_spots_opacity",  #166 (line in Coconut source)
    "area_spots_max_radius",  #167 (line in Coconut source)
    "area_spots_values",  #168 (line in Coconut source)
    "AreaSpots4D",  #169 (line in Coconut source)
    "area_spots_4d_title",  #170 (line in Coconut source)
    "area_spots_4d_linethick",  #171 (line in Coconut source)
    "area_spots_4d_palette",  #172 (line in Coconut source)
    "area_spots_4d_opacity",  #173 (line in Coconut source)
    "area_spots_4d_max_radius",  #174 (line in Coconut source)
    "area_spots_4d_values"]  #175 (line in Coconut source)
