#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbe6463f8

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Graphics/Rendering/Chart/Legend.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Legend (the Chart package): what each plot's title is,
beside a small part of the plot.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #10 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #11 (line in Coconut source)
from prelude.Data.List import intersperse  #12 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #13 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Left  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Centre  #14 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #15 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import Grid  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import aboveN  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import besideN  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import gridToRenderable  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Grid import tval  #16 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Renderable  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import label  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import spacer  #17 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import spacer1  #17 (line in Coconut source)


class _coconut_union_LegendOrientation(_coconut.union_base):  #20 (line in Coconut source)
    """
    data LegendOrientation = LORows Int | LOCols Int
    -- how many titles there are in each row, or in each column
    """  #24 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    if TYPE_CHECKING:  #20 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LORows], _coconut.typing.Type[LOCols]], ...]]'  #20 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LegendOrientation]]'  #20 (line in Coconut source)
    else:  #20 (line in Coconut source)
        _coconut_union_variants = ('LORows', 'LOCols')  #20 (line in Coconut source)
_coconut.class_named(_coconut_py_str('LegendOrientation'))(_coconut_union_LegendOrientation)  #20 (line in Coconut source)
class LORows(_coconut_union_LegendOrientation, _coconut.typing.NamedTuple("LORows", [("amount", 'int')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('amount',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        amount: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #25 (line in Coconut source)
class LOCols(_coconut_union_LegendOrientation, _coconut.typing.NamedTuple("LOCols", [("amount", 'int')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('amount',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        amount: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (amount,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('amount',))  #26 (line in Coconut source)


if TYPE_CHECKING:  #20 (line in Coconut source)
    LegendOrientation = LORows | LOCols  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _coconut_union_LegendOrientation.__union_variants__ = (LORows, LOCols)  #20 (line in Coconut source)
    _coconut_union_LegendOrientation.__union__ = _coconut_union_LegendOrientation  #20 (line in Coconut source)
    LegendOrientation = _coconut_union_LegendOrientation  #20 (line in Coconut source)

class _coconut_union_LegendPosition(_coconut.union_base):  #29 (line in Coconut source)
    """
    data LegendPosition = LegendAbove | LegendBelow | LegendRight | LegendLeft
    """  #32 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LegendAbove], _coconut.typing.Type[LegendBelow], _coconut.typing.Type[LegendRight], _coconut.typing.Type[LegendLeft]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LegendPosition]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('LegendAbove', 'LegendBelow', 'LegendRight', 'LegendLeft')  #29 (line in Coconut source)
_coconut.class_named(_coconut_py_str('LegendPosition'))(_coconut_union_LegendPosition)  #29 (line in Coconut source)
class LegendAbove(_coconut_union_LegendPosition, _coconut.collections.namedtuple("LegendAbove", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class LegendBelow(_coconut_union_LegendPosition, _coconut.collections.namedtuple("LegendBelow", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class LegendRight(_coconut_union_LegendPosition, _coconut.collections.namedtuple("LegendRight", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class LegendLeft(_coconut_union_LegendPosition, _coconut.collections.namedtuple("LegendLeft", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)



if TYPE_CHECKING:  #29 (line in Coconut source)
    LegendPosition = LegendAbove | LegendBelow | LegendRight | LegendLeft  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_LegendPosition.__union_variants__ = (LegendAbove, LegendBelow, LegendRight, LegendLeft)  #29 (line in Coconut source)
    _coconut_union_LegendPosition.__union__ = _coconut_union_LegendPosition  #29 (line in Coconut source)
    LegendPosition = _coconut_union_LegendPosition  #29 (line in Coconut source)

class LegendStyle(_coconut.typing.NamedTuple("LegendStyle", [("label_style", 'FontStyle'), ("margin", 'float'), ("plot_size", 'float'), ("orientation", 'LegendOrientation'), ("position", 'LegendPosition')])):  #39 (line in Coconut source)
    """
    data LegendStyle = LegendStyle {_legend_label_style, _legend_margin, _legend_plot_size, _legend_orientation, _legend_position}
    """  #48 (line in Coconut source)


#: legend_label_style :: Lens' LegendStyle FontStyle
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('label_style', 'margin', 'plot_size', 'orientation', 'position')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        label_style: FontStyle  #39 (line in Coconut source)
        margin: float  #39 (line in Coconut source)
        plot_size: float  #39 (line in Coconut source)
        orientation: LegendOrientation  #39 (line in Coconut source)
        position: LegendPosition  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (label_style, margin, plot_size, orientation, position,) = _coconut.data_field_getters(5)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    def __new__(cls,  #39 (line in Coconut source)
        label_style: FontStyle=FontStyle(),  #40 (line in Coconut source)
        margin: float=20.0,  #41 (line in Coconut source)
        plot_size: float=20.0,  #42 (line in Coconut source)
        orientation: LegendOrientation=LORows(4),  #43 (line in Coconut source)
        position: LegendPosition=LegendBelow()):  #44 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (label_style, margin, plot_size, orientation, position))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #39 (line in Coconut source)
        _field_defaults = {"label_style": __new__.__defaults__[0], "margin": __new__.__defaults__[1], "plot_size": __new__.__defaults__[2], "orientation": __new__.__defaults__[3], "position": __new__.__defaults__[4]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('label_style', 'margin', 'plot_size', 'orientation', 'position'))  #39 (line in Coconut source)

legend_label_style: Lens = field("label_style")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
#: legend_margin :: Lens' LegendStyle Double
legend_margin: Lens = field("margin")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
#: legend_plot_size :: Lens' LegendStyle Double
legend_plot_size: Lens = field("plot_size")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
#: legend_orientation :: Lens' LegendStyle LegendOrientation
legend_orientation: Lens = field("orientation")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
#: legend_position :: Lens' LegendStyle LegendPosition
legend_position: Lens = field("position")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    _Draw = _coconut.TypeAliasType("_Draw", '_coconut.typing.Callable[[Rect], BackendProgram[Unit]]')  # type: _coconut.typing.TypeAlias  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _Draw = _coconut_type_alias('_Draw', '_coconut.typing.Callable[[Rect], BackendProgram[Unit]]', _coconut.globals())  #63 (line in Coconut source)



class Legend(_coconut.typing.NamedTuple("Legend", [("style", 'LegendStyle'), ("items", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Draw])]')])):  #66 (line in Coconut source)
    """
    data Legend x y = Legend LegendStyle [(String, Rect -> BackendProgram ())]
    """  #69 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('style', 'items')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        style: LegendStyle  #66 (line in Coconut source)
        items: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _Draw])]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (style, items,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

    @_coconut_tco  #70 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[T.Any]:  #70 (line in Coconut source)
        return _coconut_tail_call_of(legendToRenderable)(self)  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('style', 'items'))  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def legendToRenderable(legend: Legend) -> Renderable[str]:  #73 (line in Coconut source)
    """
    legendToRenderable :: Legend x y -> Renderable String
    -- items with the same title are drawn beside each other
    """  #77 (line in Coconut source)
    style = legend.style  #78 (line in Coconut source)
    text = _coconut_partial(label, style.label_style, HTA_Left(), VTA_Centre())  #79 (line in Coconut source)
    apart = tval(spacer((style.margin, style.margin / 2)))  #80 (line in Coconut source)
    near = tval(spacer1(text("X")))  #81 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(title) for [title, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #82 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
            _coconut_match_check_0 = False  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_sentinel  #82 (line in Coconut source)
                title = _coconut_sentinel  #82 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #82 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #82 (line in Coconut source)
                    _coconut_match_set_name_title = _coconut_match_temp_0[0]  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                title = _coconut_match_set_name_title  #82 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #82 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'titles = legend.items |> collectby$((def ((title, _)) => title), value_func=(def ((_, draw)) => draw))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)
            if _coconut_match_check_0 is False:  #82 (line in Coconut source)
                raise _coconut_FunctionMatchError('titles = legend.items |> collectby$((def ((title, _)) => title), value_func=(def ((_, draw)) => draw))', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
            return title  #82 (line in Coconut source)

    if TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(draw) for [_coconut_wildcard, draw] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #82 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
            _coconut_match_check_1 = False  #82 (line in Coconut source)
            if TYPE_CHECKING:  #82 (line in Coconut source)
                _coconut_match_set_name_draw = _coconut_sentinel  #82 (line in Coconut source)
                draw = _coconut_sentinel  #82 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #82 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #82 (line in Coconut source)
                    _coconut_match_set_name_draw = _coconut_match_temp_1[1]  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                draw = _coconut_match_set_name_draw  #82 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #82 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'titles = legend.items |> collectby$((def ((title, _)) => title), value_func=(def ((_, draw)) => draw))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #82 (line in Coconut source)
            if _coconut_match_check_1 is False:  #82 (line in Coconut source)
                raise _coconut_FunctionMatchError('titles = legend.items |> collectby$((def ((title, _)) => title), value_func=(def ((_, draw)) => draw))', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)
            return draw  #82 (line in Coconut source)

    titles = (collectby)((((lambda _coconut_lambda_arg_0: ([(title) for [title, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), legend.items, value_func=(((lambda _coconut_lambda_arg_0: ([(draw) for [_coconut_wildcard, draw] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #82 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def item(title: str, draws: _coconut.typing.Sequence[_Draw]) -> Grid[Renderable[str]]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(besideN)([  #85 (line in Coconut source)
                *intersperse(near, [tval(_picture(style.plot_size, title, draw)) for draw in draws]),  #87 (line in Coconut source)
                near,  #88 (line in Coconut source)
                tval(text(title))])  #89 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(item, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "_Draw": lambda: _Draw, "Grid": lambda: Grid, "Renderable": lambda: Renderable})  #84 (line in Coconut source)


    items = [item(title, draws) for title, draws in titles.items()]  #93 (line in Coconut source)
    _coconut_case_match_to_0 = style.orientation  #94 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #95 (line in Coconut source)
        _coconut_match_set_name_amount = _coconut_sentinel  #95 (line in Coconut source)
        amount = _coconut_sentinel  #95 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, LORows):  #95 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is LORows and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, LORows, 'LORows', 1)  #95 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #95 (line in Coconut source)
            _coconut_match_set_name_amount = _coconut_match_temp_2[0]  #95 (line in Coconut source)
            _coconut_case_match_check_0 = True  #95 (line in Coconut source)
    if _coconut_case_match_check_0:  #95 (line in Coconut source)
        amount = _coconut_match_set_name_amount  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
        if TYPE_CHECKING:  #95 (line in Coconut source)
            try: assert _coconut.isinstance(style.orientation, LORows)  #95 (line in Coconut source)
            finally: pass  #95 (line in Coconut source)
        n, across, down = (amount, besideN, aboveN)  #95 (line in Coconut source)
    else:  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
            try: assert not _coconut.isinstance(style.orientation, LORows)  #96 (line in Coconut source)
            finally: pass  #96 (line in Coconut source)
            _coconut_match_set_name_amount = _coconut_sentinel  #96 (line in Coconut source)
            amount = _coconut_sentinel  #96 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, LOCols):  #96 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is LOCols and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, LOCols, 'LOCols', 1)  #96 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #96 (line in Coconut source)
                _coconut_match_set_name_amount = _coconut_match_temp_3[0]  #96 (line in Coconut source)
                _coconut_case_match_check_0 = True  #96 (line in Coconut source)
        if _coconut_case_match_check_0:  #96 (line in Coconut source)
            amount = _coconut_match_set_name_amount  #96 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                try: assert _coconut.isinstance(style.orientation, LOCols)  #96 (line in Coconut source)
                finally: pass  #96 (line in Coconut source)
            n, across, down = (amount, aboveN, besideN)  #96 (line in Coconut source)
        else:  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, LORows) or _coconut.isinstance(_coconut_case_match_to_0, LOCols):  #94 (line in Coconut source)
                    _coconut.match_already_handled()  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #94 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #94 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #94 (line in Coconut source)
                raise _coconut_MatchError('n, across, down = match style.orientation:', _coconut_case_match_to_0)  #94 (line in Coconut source)

    groups = [across(intersperse(apart, items[i:i + n])) for i in range(0, len(items), n)]  #97 (line in Coconut source)
    return _coconut_tail_call_of(gridToRenderable)(down(intersperse(apart, groups)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(legendToRenderable)  #73 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _picture(width: float, title: str, draw: _Draw) -> Renderable[str]:  #101 (line in Coconut source)
    return _coconut_tail_call_of(Renderable)(  #102 (line in Coconut source)
        pure((width, 0)),  #103 (line in Coconut source)
        lambda size: draw(Rect(Point(0, 0), Point(*size))).__fmap__(lambda _: const(Just(title))))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picture)  #101 (line in Coconut source)


__all__ = [  #108 (line in Coconut source)
    "LegendOrientation",  #109 (line in Coconut source)
    "LORows",  #110 (line in Coconut source)
    "LOCols",  #111 (line in Coconut source)
    "LegendPosition",  #112 (line in Coconut source)
    "LegendAbove",  #113 (line in Coconut source)
    "LegendBelow",  #114 (line in Coconut source)
    "LegendRight",  #115 (line in Coconut source)
    "LegendLeft",  #116 (line in Coconut source)
    "LegendStyle",  #117 (line in Coconut source)
    "legend_label_style",  #118 (line in Coconut source)
    "legend_margin",  #119 (line in Coconut source)
    "legend_plot_size",  #120 (line in Coconut source)
    "legend_orientation",  #121 (line in Coconut source)
    "legend_position",  #122 (line in Coconut source)
    "Legend",  #123 (line in Coconut source)
    "legendToRenderable"]  #124 (line in Coconut source)
