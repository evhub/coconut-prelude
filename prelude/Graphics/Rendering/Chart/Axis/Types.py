#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdfcf1312

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../../prelude-source/Graphics/Rendering/Chart/Axis/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rendering.Chart.Axis.Types (the Chart package): axes, and the values
that can be on one.

What an axis is like comes from the values that are on it: autoAxis(xs) is
different for ints, floats, and times. Python's ints, floats, Fractions,
Decimals, dates, and datetimes can be plotted, and so can Data.Time's. For
another type, define

    def __toValue__(self) -> float
    @staticmethod
    def __fromValue__(d: float) -> …
    @staticmethod
    def __autoAxis__(xs) -> AxisData[…]

(or an @instance). Where Haskell's functions find a type's fromValue by
themselves, these are given a value to be like first.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)
from decimal import Decimal as _Decimal  #21 (line in Coconut source)
from fractions import Fraction as _Fraction  #22 (line in Coconut source)

from prelude.base.classes import pure  #24 (line in Coconut source)
from prelude.base.do_notation import do  #25 (line in Coconut source)
from prelude.base.foldable import mapM  #26 (line in Coconut source)
from prelude.base.foldable import mapM_  #26 (line in Coconut source)
from prelude.base.instances import defines  #27 (line in Coconut source)
from prelude.base.instances import method  #27 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #29 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #30 (line in Coconut source)
from prelude.Data.Colour import black  #31 (line in Coconut source)
from prelude.Data.Colour.Names import lightgrey  #32 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import BackendProgram  #33 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withFontStyle  #33 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Impl import withLineStyle  #33 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Centre  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Left  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Right  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTextAnchor  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineCapButt  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineCapSquare  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Bottom  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Centre  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Top  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTextAnchor  #34 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignStrokePoints  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import dashedLine  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import drawTextA  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import strokePointPath  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import textDimension  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import textDrawRect  #48 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Bottom  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Left  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Right  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Top  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Range  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectEdge  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectSize  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Vector  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import pvadd  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import vscale  #57 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import PickFn  #71 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Renderable  #71 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def toValue(x: T.Any) -> float:  #74 (line in Coconut source)
        """
    toValue :: PlotValue a => a -> Double
    """  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'float'})  #77 (line in Coconut source)
    def toValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    toValue :: PlotValue a => a -> Double
    """  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #74 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                x = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, (int, float)):  #79 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)

                if type(x) in (int, float, bool):  #79 (line in Coconut source)
                    return float(x)  #79 (line in Coconut source)
                return _coconut_tail_call_of(_to_value)(x)  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                x = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #80 (line in Coconut source)
                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                    _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)

                return _coconut_tail_call_of(_to_value)(x)  #80 (line in Coconut source)



        if _coconut_match_check_0 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toValue:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _to_value(x: T.Any) -> float:  #83 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'float'})  #84 (line in Coconut source)
    def _to_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #83 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #85 (line in Coconut source)
                x = _coconut_sentinel  #85 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                if (defines)(x, "__toValue__"):  #85 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toValue__"))()  #85 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_1 = False  #85 (line in Coconut source)

        if not _coconut_match_check_1:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #86 (line in Coconut source)
                x = _coconut_sentinel  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (int, float, _Fraction, _Decimal)):  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)

                return float(x)  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if TYPE_CHECKING:  #87 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #87 (line in Coconut source)
                x = _coconut_sentinel  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, tuple):  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                if not x:  #87 (line in Coconut source)

                    return 0.0  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    _coconut_match_check_1 = False  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                x = _coconut_sentinel  #88 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #88 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #88 (line in Coconut source)
                if not _coconut_match_kwargs:  #88 (line in Coconut source)
                    _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)

                return _coconut_tail_call_of(_time().doubleFromTimeValue)(x)  #88 (line in Coconut source)



        if _coconut_match_check_1 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_value:', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def fromValue(like: T.Any, d: float) -> T.Any:  #91 (line in Coconut source)
        """
    fromValue :: PlotValue a => Double -> a
    -- of the same type as the first argument
    """  #91 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('0 like, d', {"like": 'T.Any', "d": 'float', "return": 'T.Any'})  #95 (line in Coconut source)
    def fromValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """
    fromValue :: PlotValue a => Double -> a
    -- of the same type as the first argument
    """  #91 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #91 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #91 (line in Coconut source)
        if not _coconut_match_check_2:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #97 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #97 (line in Coconut source)
                like = _coconut_sentinel  #97 (line in Coconut source)
                d = _coconut_sentinel  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #97 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #97 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_6  #97 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_7  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_2 = True  #97 (line in Coconut source)
            if _coconut_match_check_2:  #97 (line in Coconut source)
                like = _coconut_match_set_name_like  #97 (line in Coconut source)
                d = _coconut_match_set_name_d  #97 (line in Coconut source)
                if (defines)(like, "__fromValue__"):  #97 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__fromValue__"))(d)  #97 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut_match_check_2 = False  #97 (line in Coconut source)

        if not _coconut_match_check_2:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #98 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_sentinel  #98 (line in Coconut source)
                d = _coconut_sentinel  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #98 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #98 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_9  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_2 = True  #98 (line in Coconut source)
            if _coconut_match_check_2:  #98 (line in Coconut source)
                _coconut_match_check_2 = False  #98 (line in Coconut source)
                if not _coconut_match_check_2:  #98 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_8, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_match_temp_8, bool, 'bool', 0) is not None)):  #98 (line in Coconut source)
                        _coconut_match_check_2 = True  #98 (line in Coconut source)

                if not _coconut_match_check_2:  #98 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8  #98 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_10, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_match_temp_10, int, 'int', 0) is not None)):  #98 (line in Coconut source)
                        _coconut_match_check_2 = True  #98 (line in Coconut source)


            if _coconut_match_check_2:  #98 (line in Coconut source)
                d = _coconut_match_set_name_d  #98 (line in Coconut source)

                return round(d)  #98 (line in Coconut source)

        if not _coconut_match_check_2:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #99 (line in Coconut source)
                like = _coconut_sentinel  #99 (line in Coconut source)
                d = _coconut_sentinel  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #99 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #99 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, (float, _Fraction, _Decimal)):  #99 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_11  #99 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_12  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_2 = True  #99 (line in Coconut source)
            if _coconut_match_check_2:  #99 (line in Coconut source)
                like = _coconut_match_set_name_like  #99 (line in Coconut source)
                d = _coconut_match_set_name_d  #99 (line in Coconut source)

                return _coconut_tail_call_of(type(like))(d)  #99 (line in Coconut source)

        if not _coconut_match_check_2:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #100 (line in Coconut source)
                like = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], tuple):  #100 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_args[0]  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_2 = True  #100 (line in Coconut source)
            if _coconut_match_check_2:  #100 (line in Coconut source)
                like = _coconut_match_set_name_like  #100 (line in Coconut source)
                if not like:  #100 (line in Coconut source)

                    return ()  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    _coconut_match_check_2 = False  #100 (line in Coconut source)

        if not _coconut_match_check_2:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #101 (line in Coconut source)
                like = _coconut_sentinel  #101 (line in Coconut source)
                d = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #101 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #101 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_13  #101 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_14  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_2 = True  #101 (line in Coconut source)
            if _coconut_match_check_2:  #101 (line in Coconut source)
                like = _coconut_match_set_name_like  #101 (line in Coconut source)
                d = _coconut_match_set_name_d  #101 (line in Coconut source)

                return _coconut_tail_call_of(_time().timeValueFromDouble)(like, d)  #101 (line in Coconut source)



        if _coconut_match_check_2 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromValue:', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




def _time() -> T.Any:  #104 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis import Time  #105 (line in Coconut source)
    return Time  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time)  #104 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #109 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    AxisFn = _coconut.TypeAliasType("AxisFn", '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]', type_params=(_coconut_typevar_X_0,))  # type: _coconut.typing.TypeAlias  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    AxisFn = _coconut_type_alias('AxisFn', '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]', _coconut.globals(), None, None, (_coconut_typevar_X_0,))  #109 (line in Coconut source)



@_coconut_tco  #112 (line in Coconut source)
def autoAxis(xs: _coconut.typing.Iterable[T.Any]) -> AxisData[T.Any]:  #112 (line in Coconut source)
    """
    autoAxis :: PlotValue a => AxisFn a
    -- an axis for some values. If there aren't any, there's no type to go by,
    --  and it's one for floats
    """  #117 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Floating import LinearAxisParams  #118 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Floating import autoScaledAxis  #118 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Int import autoScaledIntAxis  #119 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Int import defaultIntAxis  #119 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Unit import unitAxis  #120 (line in Coconut source)
    values = tuple(xs)  #121 (line in Coconut source)
# (any float makes it an axis for floats)
    like = next(filter(lambda x: not (isinstance)(x, int), values), values[0] if values else 0.0)  #123 (line in Coconut source)
    if (defines)(like, "__autoAxis__"):  #125 (line in Coconut source)
        return _coconut_tail_call_of(method(like, "__autoAxis__"))(values)  #125 (line in Coconut source)
    if (isinstance)(like, int):  #126 (line in Coconut source)
        return _coconut_tail_call_of(autoScaledIntAxis)(defaultIntAxis, values)  #126 (line in Coconut source)
    if (isinstance)(like, (float, _Fraction, _Decimal)):  #127 (line in Coconut source)
        return _coconut_tail_call_of(autoScaledAxis)(LinearAxisParams(), values)  #127 (line in Coconut source)
    if like == ():  #128 (line in Coconut source)
        return unitAxis  #128 (line in Coconut source)
    return _coconut_tail_call_of(_time().autoTimeValueAxis)(values)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoAxis)  #112 (line in Coconut source)


class AxisVisibility(_coconut.typing.NamedTuple("AxisVisibility", [("show_line", 'bool'), ("show_ticks", 'bool'), ("show_labels", 'bool')])):  #133 (line in Coconut source)
    """
    data AxisVisibility = AxisVisibility {_axis_show_line, _axis_show_ticks, _axis_show_labels :: Bool}
    """  #136 (line in Coconut source)


#: axis_show_line :: Lens' AxisVisibility Bool
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('show_line', 'show_ticks', 'show_labels')  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        show_line: bool  #133 (line in Coconut source)
        show_ticks: bool  #133 (line in Coconut source)
        show_labels: bool  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (show_line, show_ticks, show_labels,) = _coconut.data_field_getters(3)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    def __new__(cls, show_line: bool=True, show_ticks: bool=True, show_labels: bool=True):  #133 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (show_line, show_ticks, show_labels))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #133 (line in Coconut source)
        _field_defaults = {"show_line": __new__.__defaults__[0], "show_ticks": __new__.__defaults__[1], "show_labels": __new__.__defaults__[2]}  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('show_line', 'show_ticks', 'show_labels'))  #133 (line in Coconut source)

axis_show_line: Lens = field("show_line")  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)
#: axis_show_ticks :: Lens' AxisVisibility Bool
axis_show_ticks: Lens = field("show_ticks")  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)
#: axis_show_labels :: Lens' AxisVisibility Bool
axis_show_labels: Lens = field("show_labels")  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #147 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    class _coconut_data_fields_AxisData(_coconut.typing.Tuple['_coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]', '_coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]', '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]', '_coconut.typing.Sequence[_coconut_typevar_X_1]', 'AxisVisibility'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_1]):  #147 (line in Coconut source)
        __match_args__ = ('viewport', 'tropweiv', 'ticks', 'labels', 'grid', 'visibility')  #147 (line in Coconut source)
        def __new__(cls,  #147 (line in Coconut source)
            viewport: '_coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]',  #148 (line in Coconut source)
            tropweiv: '_coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]',  #149 (line in Coconut source)
            ticks: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]',  #150 (line in Coconut source)
            labels: '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]',  #151 (line in Coconut source)
            grid: '_coconut.typing.Sequence[_coconut_typevar_X_1]',  #152 (line in Coconut source)
            visibility: 'AxisVisibility'):  #153 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def viewport(self) -> '_coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def tropweiv(self) -> '_coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def ticks(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def labels(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def grid(self) -> '_coconut.typing.Sequence[_coconut_typevar_X_1]':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
        @_coconut.property  #147 (line in Coconut source)
        def visibility(self) -> 'AxisVisibility':  #147 (line in Coconut source)
            raise _coconut.NotImplementedError()  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    class _coconut_data_fields_AxisData(_coconut.typing.NamedTuple("AxisData", [("viewport", '_coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]'), ("tropweiv", '_coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]'), ("ticks", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]'), ("labels", '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]'), ("grid", '_coconut.typing.Sequence[_coconut_typevar_X_1]'), ("visibility", 'AxisVisibility')]), _coconut.typing.Generic[_coconut_typevar_X_1]):  #147 (line in Coconut source)
        __slots__ = ()  #147 (line in Coconut source)
class AxisData(_coconut_data_fields_AxisData[_coconut_typevar_X_1], _coconut.typing.Generic[_coconut_typevar_X_1]):  #147 (line in Coconut source)
    """
    data AxisData x = AxisData {_axis_visibility, _axis_viewport, _axis_tropweiv, _axis_ticks, _axis_labels, _axis_grid}
    -- where values go in a range of the picture, and the other way around;
    --  the ticks, which have lengths; rows of labels; and where to have lines
    """  #159 (line in Coconut source)


#: axis_visibility :: Lens' (AxisData x) AxisVisibility
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('viewport', 'tropweiv', 'ticks', 'labels', 'grid', 'visibility')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        viewport: _coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]  #147 (line in Coconut source)
        tropweiv: _coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]  #147 (line in Coconut source)
        ticks: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]  #147 (line in Coconut source)
        labels: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]  #147 (line in Coconut source)
        grid: _coconut.typing.Sequence[_coconut_typevar_X_1]  #147 (line in Coconut source)
        visibility: AxisVisibility  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (viewport, tropweiv, ticks, labels, grid, visibility,) = _coconut.data_field_getters(6)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    def __new__(cls,  #147 (line in Coconut source)
        viewport: _coconut.typing.Callable[[Range, _coconut_typevar_X_1], float],  #148 (line in Coconut source)
        tropweiv: _coconut.typing.Callable[[Range, float], _coconut_typevar_X_1],  #149 (line in Coconut source)
        ticks: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]=(),  #150 (line in Coconut source)
        labels: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]=(),  #151 (line in Coconut source)
        grid: _coconut.typing.Sequence[_coconut_typevar_X_1]=(),  #152 (line in Coconut source)
        visibility: AxisVisibility=AxisVisibility()):  #153 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (viewport, tropweiv, ticks, labels, grid, visibility))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3]}  #147 (line in Coconut source)
        _field_defaults = {"ticks": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "grid": __new__.__defaults__[2], "visibility": __new__.__defaults__[3]}  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('viewport', 'tropweiv', 'ticks', 'labels', 'grid', 'visibility'))  #147 (line in Coconut source)

axis_visibility: Lens = field("visibility")  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
#: axis_viewport :: Lens' (AxisData x) (Range -> x -> Double)
axis_viewport: Lens = field("viewport")  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)
#: axis_tropweiv :: Lens' (AxisData x) (Range -> Double -> x)
axis_tropweiv: Lens = field("tropweiv")  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)
#: axis_ticks :: Lens' (AxisData x) [(x, Double)]
axis_ticks: Lens = field("ticks")  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)
#: axis_labels :: Lens' (AxisData x) [[(x, String)]]
axis_labels: Lens = field("labels")  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)
#: axis_grid :: Lens' (AxisData x) [x]
axis_grid: Lens = field("grid")  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)


#: defaultAxisLineStyle :: LineStyle
defaultAxisLineStyle: LineStyle = solidLine(1, black)  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)

#: defaultGridLineStyle :: LineStyle
defaultGridLineStyle: LineStyle = dashedLine(1, (5, 5), lightgrey)  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


class AxisStyle(_coconut.typing.NamedTuple("AxisStyle", [("line_style", 'LineStyle'), ("label_style", 'FontStyle'), ("grid_style", 'LineStyle'), ("label_gap", 'float')])):  #183 (line in Coconut source)
    """
    data AxisStyle = AxisStyle {_axis_line_style, _axis_label_style, _axis_grid_style, _axis_label_gap}
    """  #191 (line in Coconut source)


#: axis_line_style :: Lens' AxisStyle LineStyle
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('line_style', 'label_style', 'grid_style', 'label_gap')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        line_style: LineStyle  #183 (line in Coconut source)
        label_style: FontStyle  #183 (line in Coconut source)
        grid_style: LineStyle  #183 (line in Coconut source)
        label_gap: float  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line_style, label_style, grid_style, label_gap,) = _coconut.data_field_getters(4)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    def __new__(cls,  #183 (line in Coconut source)
        line_style: LineStyle=defaultAxisLineStyle,  #184 (line in Coconut source)
        label_style: FontStyle=FontStyle(),  #185 (line in Coconut source)
        grid_style: LineStyle=defaultGridLineStyle,  #186 (line in Coconut source)
        label_gap: float=10.0):  #187 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (line_style, label_style, grid_style, label_gap))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #183 (line in Coconut source)
        _field_defaults = {"line_style": __new__.__defaults__[0], "label_style": __new__.__defaults__[1], "grid_style": __new__.__defaults__[2], "label_gap": __new__.__defaults__[3]}  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line_style', 'label_style', 'grid_style', 'label_gap'))  #183 (line in Coconut source)

axis_line_style: Lens = field("line_style")  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)
#: axis_label_style :: Lens' AxisStyle FontStyle
axis_label_style: Lens = field("label_style")  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)
#: axis_grid_style :: Lens' AxisStyle LineStyle
axis_grid_style: Lens = field("grid_style")  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
#: axis_label_gap :: Lens' AxisStyle Double
axis_label_gap: Lens = field("label_gap")  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #204 (line in Coconut source)
if TYPE_CHECKING:  #204 (line in Coconut source)
    class _coconut_data_fields_AxisT(_coconut.typing.Tuple['RectEdge', 'AxisStyle', 'bool', 'AxisData[_coconut_typevar_X_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_2]):  #204 (line in Coconut source)
        __match_args__ = ('edge', 'style', 'reverse', 'axis')  #204 (line in Coconut source)
        def __new__(cls, edge: 'RectEdge', style: 'AxisStyle', reverse: 'bool', axis: 'AxisData[_coconut_typevar_X_2]'):  #204 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #204 (line in Coconut source)
        @_coconut.property  #204 (line in Coconut source)
        def edge(self) -> 'RectEdge':  #204 (line in Coconut source)
            raise _coconut.NotImplementedError()  #204 (line in Coconut source)
        @_coconut.property  #204 (line in Coconut source)
        def style(self) -> 'AxisStyle':  #204 (line in Coconut source)
            raise _coconut.NotImplementedError()  #204 (line in Coconut source)
        @_coconut.property  #204 (line in Coconut source)
        def reverse(self) -> 'bool':  #204 (line in Coconut source)
            raise _coconut.NotImplementedError()  #204 (line in Coconut source)
        @_coconut.property  #204 (line in Coconut source)
        def axis(self) -> 'AxisData[_coconut_typevar_X_2]':  #204 (line in Coconut source)
            raise _coconut.NotImplementedError()  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    class _coconut_data_fields_AxisT(_coconut.typing.NamedTuple("AxisT", [("edge", 'RectEdge'), ("style", 'AxisStyle'), ("reverse", 'bool'), ("axis", 'AxisData[_coconut_typevar_X_2]')]), _coconut.typing.Generic[_coconut_typevar_X_2]):  #204 (line in Coconut source)
        __slots__ = ()  #204 (line in Coconut source)
class AxisT(_coconut_data_fields_AxisT[_coconut_typevar_X_2], _coconut.typing.Generic[_coconut_typevar_X_2]):  #204 (line in Coconut source)
    """
    data AxisT x = AxisT RectEdge AxisStyle Bool (AxisData x)
    -- an axis along one edge of a plot
    """  #208 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('edge', 'style', 'reverse', 'axis')  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        edge: RectEdge  #204 (line in Coconut source)
        style: AxisStyle  #204 (line in Coconut source)
        reverse: bool  #204 (line in Coconut source)
        axis: AxisData[_coconut_typevar_X_2]  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (edge, style, reverse, axis,) = _coconut.data_field_getters(4)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)

    @_coconut_tco  #209 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[_coconut_typevar_X_2]:  #209 (line in Coconut source)
        return _coconut_tail_call_of(axisToRenderable)(self)  #209 (line in Coconut source)


# Changes to an axis:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('edge', 'style', 'reverse', 'axis'))  #209 (line in Coconut source)

_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def axisGridHide(ad: AxisData[_coconut_typevar_X_3]) -> AxisData[_coconut_typevar_X_3]:  #215 (line in Coconut source)
    """
    axisGridHide :: AxisData x -> AxisData x
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(grid=[])  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisGridHide)  #215 (line in Coconut source)


_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def axisGridAtTicks(ad: AxisData[_coconut_typevar_X_4]) -> AxisData[_coconut_typevar_X_4]:  #222 (line in Coconut source)
    """
    axisGridAtTicks :: AxisData x -> AxisData x
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(grid=[x for x, _ in ad.ticks])  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisGridAtTicks)  #222 (line in Coconut source)


_coconut_typevar_X_5 = _coconut.typing.TypeVar("_coconut_typevar_X_5", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def axisGridAtBigTicks(ad: AxisData[_coconut_typevar_X_5]) -> AxisData[_coconut_typevar_X_5]:  #229 (line in Coconut source)
    """
    axisGridAtBigTicks :: AxisData x -> AxisData x
    -- at the ticks that are longer than the shortest
    """  #233 (line in Coconut source)
    shortest = min((abs(size) for _, size in ad.ticks), default=0)  #234 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(grid=[x for x, size in ad.ticks if size > shortest])  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisGridAtBigTicks)  #229 (line in Coconut source)


_coconut_typevar_X_6 = _coconut.typing.TypeVar("_coconut_typevar_X_6", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def axisGridAtLabels(ad: AxisData[_coconut_typevar_X_6]) -> AxisData[_coconut_typevar_X_6]:  #238 (line in Coconut source)
    """
    axisGridAtLabels :: AxisData x -> AxisData x
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(grid=[x for row in ad.labels[:1] for x, _ in row])  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisGridAtLabels)  #238 (line in Coconut source)


_coconut_typevar_X_7 = _coconut.typing.TypeVar("_coconut_typevar_X_7", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def axisLabelsOverride(labels: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_7, str])], ad: AxisData[_coconut_typevar_X_7]) -> AxisData[_coconut_typevar_X_7]:  #245 (line in Coconut source)
    """
    axisLabelsOverride :: [(x, String)] -> AxisData x -> AxisData x
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(labels=[labels,])  #249 (line in Coconut source)


# Drawing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisLabelsOverride)  #245 (line in Coconut source)


_coconut_typevar_X_8 = _coconut.typing.TypeVar("_coconut_typevar_X_8", infer_variance=True)  #255 (line in Coconut source)

@_coconut_tco  #255 (line in Coconut source)
def axisToRenderable(axis: AxisT[_coconut_typevar_X_8]) -> Renderable[_coconut_typevar_X_8]:  #255 (line in Coconut source)
    """
    axisToRenderable :: AxisT x -> Renderable x
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(Renderable)(_minsize(axis), _coconut_partial(_render, axis))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisToRenderable)  #255 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #262 (line in Coconut source)
    def _by_edge(edge: RectEdge, across: _coconut_typevar_A_0, down: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #262 (line in Coconut source)
        """What's first for a horizontal axis, or else the second."""  #262 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    @_coconut_match_params('1 edge, across, down', {"edge": 'RectEdge'})  #262 (line in Coconut source)
    def _by_edge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)
        """What's first for a horizontal axis, or else the second."""  #262 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        if TYPE_CHECKING:  #262 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #262 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        if not _coconut_match_check_3:  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_set_name_across = _coconut_sentinel  #265 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_sentinel  #265 (line in Coconut source)
                across = _coconut_sentinel  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("across" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_set_name_across = _coconut_match_args[1]  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_3 = True  #265 (line in Coconut source)
            if _coconut_match_check_3:  #265 (line in Coconut source)
                _coconut_match_check_3 = False  #265 (line in Coconut source)
                if not _coconut_match_check_3:  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, E_Top):  #265 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, E_Top, 'E_Top', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #265 (line in Coconut source)
                            _coconut_match_check_3 = True  #265 (line in Coconut source)

                if not _coconut_match_check_3:  #265 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15  #265 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, E_Bottom):  #265 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, E_Bottom, 'E_Bottom', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #265 (line in Coconut source)
                            _coconut_match_check_3 = True  #265 (line in Coconut source)


            if _coconut_match_check_3:  #265 (line in Coconut source)
                across = _coconut_match_set_name_across  #265 (line in Coconut source)

                return across  #265 (line in Coconut source)

        if not _coconut_match_check_3:  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_sentinel  #266 (line in Coconut source)
                down = _coconut_sentinel  #266 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("down" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("down")  #266 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_temp_19  #266 (line in Coconut source)
                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                    _coconut_match_check_3 = True  #266 (line in Coconut source)
            if _coconut_match_check_3:  #266 (line in Coconut source)
                down = _coconut_match_set_name_down  #266 (line in Coconut source)

                return down  #266 (line in Coconut source)



        if _coconut_match_check_3 is False:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _by_edge[A]:', _coconut_match_args, _coconut_match_kwargs)  #262 (line in Coconut source)




@do  #269 (line in Coconut source)
async def _minsize(axis: AxisT) -> BackendProgram[RectSize]:  #270 (line in Coconut source)
    style, ad = axis.style, axis.axis  #271 (line in Coconut source)
    rows = [[text for _, text in row] for row in ad.labels] if ad.visibility.show_labels else []  #272 (line in Coconut source)
    sizes: _coconut.typing.Sequence[_coconut.typing.Sequence[RectSize]] = await withFontStyle(style.label_style, mapM(_coconut_partial(mapM, textDimension), rows))  #273 (line in Coconut source)
    ticks = max((-size for _, size in ad.ticks), default=0) if ad.visibility.show_ticks else 0  #274 (line in Coconut source)
# (along the axis, and away from it)
    along, away = _by_edge(axis.edge, (0, 1), (1, 0))  #276 (line in Coconut source)
    length = max((size[along] for row in sizes for size in row), default=0)  #277 (line in Coconut source)
    depth = max(0, ticks) + sum((style.label_gap + max((size[away] for size in row), default=0) for row in sizes))  #278 (line in Coconut source)
# (labels that aren't there still leave a gap, as in Haskell)
    thick = depth if sizes else depth + style.label_gap  #280 (line in Coconut source)
    return pure(_by_edge(axis.edge, (length, thick), (thick, length)))  #281 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_minsize)  #269 (line in Coconut source)


@do  #284 (line in Coconut source)
async def axisOverhang(axis: AxisT) -> BackendProgram[(_coconut.typing.Tuple[float, float])]:  #285 (line in Coconut source)
    """
    axisOverhang :: Ord x => AxisT x -> BackendProgram (Double, Double)
    -- how far the first and last labels go beyond the axis's ends
    """  #289 (line in Coconut source)
    if TYPE_CHECKING:  #290 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(toValue(x)) for [x, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #290 (line in Coconut source)
    else:  #290 (line in Coconut source)
        @_coconut_tco  #290 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #290 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)
            _coconut_match_check_4 = False  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #290 (line in Coconut source)
                x = _coconut_sentinel  #290 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
            if _coconut_match_args_len == 1:  #290 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #290 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #290 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[0]  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_4 = True  #290 (line in Coconut source)
            if _coconut_match_check_4:  #290 (line in Coconut source)
                x = _coconut_match_set_name_x  #290 (line in Coconut source)
            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #290 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'labels = [text for _, text in sorted(flatten(axis.axis.labels), key=(def ((x, _)) => toValue(x)))]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #290 (line in Coconut source)
            if _coconut_match_check_4 is False:  #290 (line in Coconut source)
                raise _coconut_FunctionMatchError('labels = [text for _, text in sorted(flatten(axis.axis.labels), key=(def ((x, _)) => toValue(x)))]', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)
            return _coconut_tail_call_of(toValue)(x)  #290 (line in Coconut source)

    labels = [text for _, text in sorted(flatten(axis.axis.labels), key=(((lambda _coconut_lambda_arg_0: ([(toValue(x)) for [x, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))]  #290 (line in Coconut source)
    sizes: _coconut.typing.Sequence[RectSize] = await withFontStyle(axis.style.label_style, mapM(textDimension, labels[:1] + labels[-1:]))  #291 (line in Coconut source)
    along = _by_edge(axis.edge, 0, 1)  #292 (line in Coconut source)
    return pure((sizes[0][along] / 2, sizes[-1][along] / 2) if sizes else (0, 0))  #293 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisOverhang)  #284 (line in Coconut source)


_coconut_typevar_X_9 = _coconut.typing.TypeVar("_coconut_typevar_X_9", infer_variance=True)  #296 (line in Coconut source)
if TYPE_CHECKING:  #296 (line in Coconut source)
    class _coconut_data_fields__Mapping(_coconut.typing.Tuple['Point', 'Point', 'Vector', '_coconut.typing.Callable[[_coconut_typevar_X_9], Point]', '_coconut.typing.Callable[[Point], _coconut_typevar_X_9]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_9]):  #296 (line in Coconut source)
        __match_args__ = ('start', 'end', 'tick', 'place', 'value')  #296 (line in Coconut source)
        def __new__(cls, start: 'Point', end: 'Point', tick: 'Vector', place: '_coconut.typing.Callable[[_coconut_typevar_X_9], Point]', value: '_coconut.typing.Callable[[Point], _coconut_typevar_X_9]'):  #296 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def start(self) -> 'Point':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def end(self) -> 'Point':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def tick(self) -> 'Vector':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def place(self) -> '_coconut.typing.Callable[[_coconut_typevar_X_9], Point]':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
        @_coconut.property  #296 (line in Coconut source)
        def value(self) -> '_coconut.typing.Callable[[Point], _coconut_typevar_X_9]':  #296 (line in Coconut source)
            raise _coconut.NotImplementedError()  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    class _coconut_data_fields__Mapping(_coconut.typing.NamedTuple("_Mapping", [("start", 'Point'), ("end", 'Point'), ("tick", 'Vector'), ("place", '_coconut.typing.Callable[[_coconut_typevar_X_9], Point]'), ("value", '_coconut.typing.Callable[[Point], _coconut_typevar_X_9]')]), _coconut.typing.Generic[_coconut_typevar_X_9]):  #296 (line in Coconut source)
        __slots__ = ()  #296 (line in Coconut source)
class _Mapping(_coconut_data_fields__Mapping[_coconut_typevar_X_9], _coconut.typing.Generic[_coconut_typevar_X_9]):  #296 (line in Coconut source)
    """Where an axis goes, the way to its ticks' ends, and its values' places."""  #297 (line in Coconut source)


    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ('start', 'end', 'tick', 'place', 'value')  #296 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        start: Point  #296 (line in Coconut source)
        end: Point  #296 (line in Coconut source)
        tick: Vector  #296 (line in Coconut source)
        place: _coconut.typing.Callable[[_coconut_typevar_X_9], Point]  #296 (line in Coconut source)
        value: _coconut.typing.Callable[[Point], _coconut_typevar_X_9]  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, tick, place, value,) = _coconut.data_field_getters(5)  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'tick', 'place', 'value'))  #296 (line in Coconut source)

_coconut_typevar_X_10 = _coconut.typing.TypeVar("_coconut_typevar_X_10", infer_variance=True)  #300 (line in Coconut source)

def _mapping(axis: AxisT[_coconut_typevar_X_10], size: RectSize) -> _Mapping[_coconut_typevar_X_10]:  #300 (line in Coconut source)
    w, h = size  #301 (line in Coconut source)
    ad = axis.axis  #302 (line in Coconut source)
    across = (w, 0) if axis.reverse else (0, w)  #303 (line in Coconut source)
    up = (0, h) if axis.reverse else (h, 0)  #304 (line in Coconut source)
    x_at = lambda y: lambda x: Point(ad.viewport(across, x), y)  #305 (line in Coconut source)
    y_at = lambda x: lambda y: Point(x, ad.viewport(up, y))  #306 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def _coconut_lambda_1(p: Point):  #307 (line in Coconut source)
        return _coconut_tail_call_of(ad.tropweiv)(across, p.x)  #307 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"Point": lambda: Point})  #307 (line in Coconut source)



    x_of = _coconut_lambda_1  #307 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def _coconut_lambda_2(p: Point):  #308 (line in Coconut source)
        return _coconut_tail_call_of(ad.tropweiv)(up, p.y)  #308 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"Point": lambda: Point})  #308 (line in Coconut source)



    y_of = _coconut_lambda_2  #308 (line in Coconut source)
    _coconut_case_match_to_0 = axis.edge  #309 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #310 (line in Coconut source)
    if TYPE_CHECKING:  #310 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #310 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, E_Top):  #310 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_0, E_Top, 'E_Top', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #310 (line in Coconut source)
            _coconut_case_match_check_0 = True  #310 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #310 (line in Coconut source)
        return _Mapping(Point(0, h), Point(w, h), Vector(0, 1), x_at(h), x_of)  #310 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #311 (line in Coconut source)
        if TYPE_CHECKING:  #311 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #311 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, E_Bottom):  #311 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_0, E_Bottom, 'E_Bottom', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #311 (line in Coconut source)
                _coconut_case_match_check_0 = True  #311 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #311 (line in Coconut source)
            return _Mapping(Point(0, 0), Point(w, 0), Vector(0, -1), x_at(0), x_of)  #311 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #312 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, E_Left):  #312 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_0, E_Left, 'E_Left', 0)  # type: _coconut_matched_fields  #312 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #312 (line in Coconut source)
                _coconut_case_match_check_0 = True  #312 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #312 (line in Coconut source)
            return _Mapping(Point(w, h), Point(w, 0), Vector(1, 0), y_at(w), y_of)  #312 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #313 (line in Coconut source)
        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #313 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, E_Right):  #313 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, E_Right, 'E_Right', 0)  # type: _coconut_matched_fields  #313 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #313 (line in Coconut source)
                _coconut_case_match_check_0 = True  #313 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #313 (line in Coconut source)
            return _Mapping(Point(0, h), Point(0, 0), Vector(-1, 0), y_at(0), y_of)  #313 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #309 (line in Coconut source)
        if TYPE_CHECKING:  #309 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #309 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(E_Top, 0)[0] or E_Top) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(E_Bottom, 0)[0] or E_Bottom) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(E_Left, 0)[0] or E_Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(E_Right, 0)[0] or E_Right):  #309 (line in Coconut source)
                _coconut.match_already_handled()  #309 (line in Coconut source)
            else:  #309 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #309 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #309 (line in Coconut source)

    raise _coconut_MatchError('return match axis.edge:', _coconut_case_match_to_0)  #309 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping)  #300 (line in Coconut source)


if TYPE_CHECKING:  #316 (line in Coconut source)
    def _label_side(edge: RectEdge) -> (_coconut.typing.Tuple[HTextAnchor, VTextAnchor, Vector]):  #316 (line in Coconut source)
        """How labels are anchored, and which way they are from the axis."""  #316 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #316 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(edge: RectEdge) -> None:  #316 (line in Coconut source)
        if _coconut.isinstance(edge, _coconut.unhandled_data_type(E_Top, 0)[0] or E_Top) or _coconut.isinstance(edge, _coconut.unhandled_data_type(E_Bottom, 0)[0] or E_Bottom) or _coconut.isinstance(edge, _coconut.unhandled_data_type(E_Left, 0)[0] or E_Left) or _coconut.isinstance(edge, _coconut.unhandled_data_type(E_Right, 0)[0] or E_Right):  #316 (line in Coconut source)
            pass  #316 (line in Coconut source)
        else:  #316 (line in Coconut source)
            _coconut.match_must_be_total(edge)  #316 (line in Coconut source)

else:  #316 (line in Coconut source)
    @_coconut_match_params('1 edge', {"edge": 'RectEdge', "return": '(_coconut.typing.Tuple[HTextAnchor, VTextAnchor, Vector])'})  #316 (line in Coconut source)
    def _label_side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)
        """How labels are anchored, and which way they are from the axis."""  #316 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #316 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

        if TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #316 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        if not _coconut_match_check_5:  #319 (line in Coconut source)
            if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, E_Top):  #319 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, E_Top, 'E_Top', 0)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_5 = True  #319 (line in Coconut source)
            if _coconut_match_check_5:  #319 (line in Coconut source)

                return (HTA_Centre(), VTA_Bottom(), Vector(0, -1))  #319 (line in Coconut source)

        if not _coconut_match_check_5:  #320 (line in Coconut source)
            if TYPE_CHECKING:  #320 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #320 (line in Coconut source)
            if _coconut_match_args_len == 1:  #320 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, E_Bottom):  #320 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, E_Bottom, 'E_Bottom', 0)  # type: _coconut_matched_fields  #320 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_5 = True  #320 (line in Coconut source)
            if _coconut_match_check_5:  #320 (line in Coconut source)

                return (HTA_Centre(), VTA_Top(), Vector(0, 1))  #320 (line in Coconut source)

        if not _coconut_match_check_5:  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #321 (line in Coconut source)
            if _coconut_match_args_len == 1:  #321 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, E_Left):  #321 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, E_Left, 'E_Left', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_5 = True  #321 (line in Coconut source)
            if _coconut_match_check_5:  #321 (line in Coconut source)

                return (HTA_Right(), VTA_Centre(), Vector(-1, 0))  #321 (line in Coconut source)

        if not _coconut_match_check_5:  #322 (line in Coconut source)
            if TYPE_CHECKING:  #322 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #322 (line in Coconut source)
            if _coconut_match_args_len == 1:  #322 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, E_Right):  #322 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, E_Right, 'E_Right', 0)  # type: _coconut_matched_fields  #322 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_5 = True  #322 (line in Coconut source)
            if _coconut_match_check_5:  #322 (line in Coconut source)

                return (HTA_Left(), VTA_Centre(), Vector(1, 0))  #322 (line in Coconut source)



        if _coconut_match_check_5 is False:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _label_side:', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)




@do  #325 (line in Coconut source)
async def _render(axis: AxisT, size: RectSize) -> BackendProgram[PickFn[T.Any]]:  #326 (line in Coconut source)
    style, ad = axis.style, axis.axis  #327 (line in Coconut source)
    mapping = _mapping(axis, size)  #328 (line in Coconut source)
    if ad.visibility.show_line:  #329 (line in Coconut source)
        await withLineStyle(style.line_style._replace(cap=LineCapSquare()), _line(mapping.start, mapping.end))  #330 (line in Coconut source)
    if ad.visibility.show_ticks:  #331 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_line(mapping.place(x), pvadd(mapping.place(x), vscale(length, mapping.tick)))) for [x, length] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #333 (line in Coconut source)
        else:  #332 (line in Coconut source)
            @_coconut_tco  #332 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #332 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
                _coconut_match_check_6 = False  #332 (line in Coconut source)
                if TYPE_CHECKING:  #332 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #332 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_sentinel  #332 (line in Coconut source)
                    x = _coconut_sentinel  #332 (line in Coconut source)
                    length = _coconut_sentinel  #332 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #333 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
                if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #332 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 2):  #332 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #332 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_33[1]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_6 = True  #332 (line in Coconut source)
                if _coconut_match_check_6:  #332 (line in Coconut source)
                    x = _coconut_match_set_name_x  #332 (line in Coconut source)
                    length = _coconut_match_set_name_length  #332 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #332 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((x, length)) => _line(mapping.place(x), pvadd(mapping.place(x), vscale(length, mapping.tick)))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)
                if _coconut_match_check_6 is False:  #332 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((x, length)) => _line(mapping.place(x), pvadd(mapping.place(x), vscale(length, mapping.tick)))),', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)
                return _coconut_tail_call_of(_line)(mapping.place(x), pvadd(mapping.place(x), vscale(length, mapping.tick)))  #333 (line in Coconut source)

        await withLineStyle(style.line_style._replace(cap=LineCapButt()), mapM_(  #332 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(_line(mapping.place(x), pvadd(mapping.place(x), vscale(length, mapping.tick)))) for [x, length] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #333 (line in Coconut source)
            ad.ticks))  #334 (line in Coconut source)
    if ad.visibility.show_labels:  #336 (line in Coconut source)
        await withFontStyle(style.label_style, _draw_labels(axis, mapping, style.label_gap, ad.labels))  #337 (line in Coconut source)
    return pure(_coconut_base_compose(mapping.value, (Just, 0, False)))  #338 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #325 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def _line(p: Point, q: Point) -> BackendProgram[Unit]:  #341 (line in Coconut source)
    return _coconut_tail_call_of(alignStrokePoints([p, q]).__bind__)(strokePointPath)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #341 (line in Coconut source)


if TYPE_CHECKING:  #344 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    def _draw_labels(axis: AxisT, mapping: _Mapping, offset: float, rows: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]) -> BackendProgram[Unit]:  #344 (line in Coconut source)
        """Draws rows of labels, each of them further away than the last."""  #344 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #344 (line in Coconut source)
else:  #344 (line in Coconut source)
    @_coconut_tco  #344 (line in Coconut source)
    @_coconut_match_params('4 axis, mapping, offset, rows', {"axis": 'AxisT', "mapping": '_Mapping', "offset": 'float', "rows": '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]', "return": 'BackendProgram[Unit]'})  #345 (line in Coconut source)
    def _draw_labels(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #344 (line in Coconut source)
        """Draws rows of labels, each of them further away than the last."""  #344 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #344 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #344 (line in Coconut source)

        if TYPE_CHECKING:  #344 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #344 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #344 (line in Coconut source)
        if not _coconut_match_check_7:  #347 (line in Coconut source)
            if TYPE_CHECKING:  #347 (line in Coconut source)
                _coconut_match_set_name_axis = _coconut_sentinel  #347 (line in Coconut source)
                _coconut_match_set_name_mapping = _coconut_sentinel  #347 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_sentinel  #347 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_sentinel  #347 (line in Coconut source)
                _coconut_match_set_name_rows = _coconut_sentinel  #347 (line in Coconut source)
                axis = _coconut_sentinel  #347 (line in Coconut source)
                mapping = _coconut_sentinel  #347 (line in Coconut source)
                offset = _coconut_sentinel  #347 (line in Coconut source)
                row = _coconut_sentinel  #347 (line in Coconut source)
                rows = _coconut_sentinel  #347 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("axis" not in _coconut_match_kwargs) and ("mapping" not in _coconut_match_kwargs) and ("offset" not in _coconut_match_kwargs):  #347 (line in Coconut source)
                _coconut_match_set_name_axis = _coconut_match_args[0]  #347 (line in Coconut source)
                _coconut_match_set_name_mapping = _coconut_match_args[1]  #347 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_match_args[2]  #347 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3]  #347 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_34) >= 1):  #347 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_34[0]  #347 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut.list(_coconut_match_temp_34)[1:]  #347 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_35  #347 (line in Coconut source)
                    if not _coconut_match_kwargs:  #347 (line in Coconut source)
                        _coconut_match_check_7 = True  #347 (line in Coconut source)
            if _coconut_match_check_7:  #347 (line in Coconut source)
                axis = _coconut_match_set_name_axis  #347 (line in Coconut source)
                mapping = _coconut_match_set_name_mapping  #347 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #347 (line in Coconut source)
                row = _coconut_match_set_name_row  #347 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #347 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #347 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _draw_labels:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #347 (line in Coconut source)

                return _coconut_tail_call_of(_draw_row(axis, mapping, offset, row).__bind__)(  #347 (line in Coconut source)
                    lambda depth: _draw_labels(axis, mapping, offset + depth + axis.style.label_gap, rows))  #348 (line in Coconut source)

        if not _coconut_match_check_7:  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #350 (line in Coconut source)
            if _coconut_match_args_len == 4:  #350 (line in Coconut source)
                if not _coconut_match_kwargs:  #350 (line in Coconut source)
                    _coconut_match_check_7 = True  #350 (line in Coconut source)
            if _coconut_match_check_7:  #350 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #350 (line in Coconut source)



        if _coconut_match_check_7 is False:  #344 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _draw_labels:', _coconut_match_args, _coconut_match_kwargs)  #344 (line in Coconut source)




@do  #353 (line in Coconut source)
async def _draw_row(axis: AxisT, mapping: _Mapping, offset: float, row: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]) -> BackendProgram[float]:  #354 (line in Coconut source)
    """Draws a row of labels, without any that would overlap, and gives its thickness."""  #355 (line in Coconut source)
    hta, vta, away = _label_side(axis.edge)  #356 (line in Coconut source)
    placed = [(pvadd(mapping.place(x), vscale(offset, away)), text) for x, text in row]  #357 (line in Coconut source)
    if TYPE_CHECKING:  #358 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(textDrawRect(hta, vta, p, text)) for [p, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #358 (line in Coconut source)
    else:  #358 (line in Coconut source)
        @_coconut_tco  #358 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #358 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #358 (line in Coconut source)
            _coconut_match_check_8 = False  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #358 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #358 (line in Coconut source)
                p = _coconut_sentinel  #358 (line in Coconut source)
                text = _coconut_sentinel  #358 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #358 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #358 (line in Coconut source)
            if _coconut_match_args_len == 1:  #358 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #358 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 2):  #358 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_36[0]  #358 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_36[1]  #358 (line in Coconut source)
                    if not _coconut_match_kwargs:  #358 (line in Coconut source)
                        _coconut_match_check_8 = True  #358 (line in Coconut source)
            if _coconut_match_check_8:  #358 (line in Coconut source)
                p = _coconut_match_set_name_p  #358 (line in Coconut source)
                text = _coconut_match_set_name_text  #358 (line in Coconut source)
            if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #358 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'rects: Rect[] = await mapM((def ((p, text)) => textDrawRect(hta, vta, p, text)), placed)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #358 (line in Coconut source)
            if _coconut_match_check_8 is False:  #358 (line in Coconut source)
                raise _coconut_FunctionMatchError('rects: Rect[] = await mapM((def ((p, text)) => textDrawRect(hta, vta, p, text)), placed)', _coconut_match_args, _coconut_match_kwargs)  #358 (line in Coconut source)
            return _coconut_tail_call_of(textDrawRect)(hta, vta, p, text)  #358 (line in Coconut source)

    rects: _coconut.typing.Sequence[Rect] = await mapM((((lambda _coconut_lambda_arg_0: ([(textDrawRect(hta, vta, p, text)) for [p, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), placed)  #358 (line in Coconut source)
    step = next(filter(lambda n: not _any_overlap(rects[::n]), range(1, len(rects) + 1)), 1)  #359 (line in Coconut source)
    if TYPE_CHECKING:  #360 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(drawTextA(hta, vta, p, text)) for [p, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #360 (line in Coconut source)
    else:  #360 (line in Coconut source)
        @_coconut_tco  #360 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #360 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)
            _coconut_match_check_9 = False  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #360 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #360 (line in Coconut source)
                p = _coconut_sentinel  #360 (line in Coconut source)
                text = _coconut_sentinel  #360 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #360 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #360 (line in Coconut source)
            if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #360 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 2):  #360 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_37[0]  #360 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_37[1]  #360 (line in Coconut source)
                    if not _coconut_match_kwargs:  #360 (line in Coconut source)
                        _coconut_match_check_9 = True  #360 (line in Coconut source)
            if _coconut_match_check_9:  #360 (line in Coconut source)
                p = _coconut_match_set_name_p  #360 (line in Coconut source)
                text = _coconut_match_set_name_text  #360 (line in Coconut source)
            if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #360 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'await mapM_((def ((p, text)) => drawTextA(hta, vta, p, text)), placed[::step])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #360 (line in Coconut source)
            if _coconut_match_check_9 is False:  #360 (line in Coconut source)
                raise _coconut_FunctionMatchError('await mapM_((def ((p, text)) => drawTextA(hta, vta, p, text)), placed[::step])', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)
            return _coconut_tail_call_of(drawTextA)(hta, vta, p, text)  #360 (line in Coconut source)

    await mapM_((((lambda _coconut_lambda_arg_0: ([(drawTextA(hta, vta, p, text)) for [p, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), placed[::step])  #360 (line in Coconut source)
    thickness = _by_edge(axis.edge, lambda r: r.end.y - r.start.y, lambda r: r.end.x - r.start.x)  #361 (line in Coconut source)
    return pure(max(map(thickness, rects), default=0))  #362 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_draw_row)  #353 (line in Coconut source)


def _any_overlap(rects: _coconut.typing.Sequence[Rect]) -> bool:  #365 (line in Coconut source)
    return any(starmap(_overlap, zip(rects, rects[1:])))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_overlap)  #365 (line in Coconut source)


def _overlap(a: Rect, b: Rect) -> bool:  #369 (line in Coconut source)
    """Whether two labels touch, or are less than half of one's width apart."""  #370 (line in Coconut source)
    space = (a.end.x - a.start.x) / 2  #371 (line in Coconut source)
    return (  #372 (line in Coconut source)
        a.start.x <= b.end.x + space and b.start.x <= a.end.x + space  #373 (line in Coconut source)
        and a.start.y <= b.end.y and b.start.y <= a.end.y)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overlap)  #369 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def renderAxisGrid(size: RectSize, axis: AxisT) -> BackendProgram[Unit]:  #378 (line in Coconut source)
    """
    renderAxisGrid :: RectSize -> AxisT z -> BackendProgram ()
    -- lines over the plot
    """  #382 (line in Coconut source)
    place = _mapping(axis, size).place  #383 (line in Coconut source)
    w, h = size  #384 (line in Coconut source)
    line = _by_edge(  #385 (line in Coconut source)
        axis.edge,  #386 (line in Coconut source)
        lambda x: _line(Point(place(x).x, 0), Point(place(x).x, h)),  #387 (line in Coconut source)
        lambda y: _line(Point(0, place(y).y), Point(w, place(y).y)))  #388 (line in Coconut source)
    return _coconut_tail_call_of(withLineStyle)(axis.style.grid_style, mapM_(line, axis.axis.grid))  #390 (line in Coconut source)


# Making axes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAxisGrid)  #378 (line in Coconut source)


_coconut_typevar_X_11 = _coconut.typing.TypeVar("_coconut_typevar_X_11", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def makeAxis(show_labels: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_X_11]], _coconut.typing.Sequence[str]], values: (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_11], _coconut.typing.Sequence[_coconut_typevar_X_11], _coconut.typing.Sequence[_coconut_typevar_X_11]])) -> AxisData[_coconut_typevar_X_11]:  #396 (line in Coconut source)
    """
    makeAxis :: PlotValue x => ([x] -> [String]) -> ([x], [x], [x]) -> AxisData x
    -- from the values that have labels, ticks, and lines
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(makeAxis_)(toValue, _coconut_partial(fromValue, values[0][0]), show_labels, values)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAxis)  #396 (line in Coconut source)


_coconut_typevar_X_12 = _coconut.typing.TypeVar("_coconut_typevar_X_12", infer_variance=True)  #404 (line in Coconut source)

def makeAxis_(  #404 (line in Coconut source)
    to_value: _coconut.typing.Callable[[_coconut_typevar_X_12], float],  #405 (line in Coconut source)
    from_value: _coconut.typing.Callable[[float], _coconut_typevar_X_12],  #406 (line in Coconut source)
    show_labels: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_X_12]], _coconut.typing.Sequence[str]],  #407 (line in Coconut source)
    values: (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_12], _coconut.typing.Sequence[_coconut_typevar_X_12], _coconut.typing.Sequence[_coconut_typevar_X_12]]),  #408 (line in Coconut source)
    ) -> AxisData[_coconut_typevar_X_12]:  #409 (line in Coconut source)
    """
    makeAxis' :: Ord x => (x -> Double) -> (Double -> x) -> ([x] -> [String]) -> ([x], [x], [x]) -> AxisData x
    """  #412 (line in Coconut source)
    labelled, ticks, lines = values  #413 (line in Coconut source)
    ends = (min(labelled, key=to_value), max(labelled, key=to_value))  #414 (line in Coconut source)
    texts = show_labels(labelled)  #415 (line in Coconut source)
    if len(texts) != len(labelled):  #416 (line in Coconut source)
        raise ValueError("makeAxis: label function returned the wrong number of labels")  #417 (line in Coconut source)
    return AxisData(  #418 (line in Coconut source)
        _coconut_partial(linMap, to_value, ends),  #419 (line in Coconut source)
        _coconut_partial(invLinMap, from_value, to_value, ends),  #420 (line in Coconut source)
        [(x, 2.0) for x in ticks] + [(x, 5.0) for x in labelled],  #421 (line in Coconut source)
        [list(zip(labelled, texts)),],  #422 (line in Coconut source)
        lines)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAxis_)  #404 (line in Coconut source)


_coconut_typevar_X_13 = _coconut.typing.TypeVar("_coconut_typevar_X_13", infer_variance=True)  #427 (line in Coconut source)

def linMap(to_value: _coconut.typing.Callable[[_coconut_typevar_X_13], float], ends: (_coconut.typing.Tuple[_coconut_typevar_X_13, _coconut_typevar_X_13]), range_: Range, x: _coconut_typevar_X_13) -> float:  #427 (line in Coconut source)
    """
    linMap :: (a -> Double) -> (a, a) -> Range -> a -> Double
    """  #430 (line in Coconut source)
    v1, v2 = map(to_value, ends)  #431 (line in Coconut source)
    r1, r2 = range_  #432 (line in Coconut source)
    return (r1 + r2) / 2 if v1 == v2 else r1 + (r2 - r1) * (to_value(x) - v1) / (v2 - v1)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linMap)  #427 (line in Coconut source)


_coconut_typevar_X_14 = _coconut.typing.TypeVar("_coconut_typevar_X_14", infer_variance=True)  #436 (line in Coconut source)

@_coconut_tco  #436 (line in Coconut source)
def invLinMap(from_value: _coconut.typing.Callable[[float], _coconut_typevar_X_14], to_value: _coconut.typing.Callable[[_coconut_typevar_X_14], float], ends: (_coconut.typing.Tuple[_coconut_typevar_X_14, _coconut_typevar_X_14]), range_: Range, d: float) -> _coconut_typevar_X_14:  #436 (line in Coconut source)
    """
    invLinMap :: (Double -> a) -> (a -> Double) -> (a, a) -> Range -> Double -> a
    """  #439 (line in Coconut source)
    v1, v2 = map(to_value, ends)  #440 (line in Coconut source)
    r1, r2 = range_  #441 (line in Coconut source)
    return _coconut_tail_call_of(from_value)(v1 if r1 == r2 else v1 + (d - r1) * (v2 - v1) / (r2 - r1))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invLinMap)  #436 (line in Coconut source)


_coconut_typevar_X_15 = _coconut.typing.TypeVar("_coconut_typevar_X_15", infer_variance=True)  #445 (line in Coconut source)

@_coconut_tco  #445 (line in Coconut source)
def vmap(ends: (_coconut.typing.Tuple[_coconut_typevar_X_15, _coconut_typevar_X_15]), range_: Range, x: _coconut_typevar_X_15) -> float:  #445 (line in Coconut source)
    """
    vmap :: PlotValue x => (x, x) -> Range -> x -> Double
    -- where a value goes in a range, if the range's ends are for some values
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(linMap)(toValue, ends, range_, x)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vmap)  #445 (line in Coconut source)


_coconut_typevar_X_16 = _coconut.typing.TypeVar("_coconut_typevar_X_16", infer_variance=True)  #453 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def invmap(ends: (_coconut.typing.Tuple[_coconut_typevar_X_16, _coconut_typevar_X_16]), range_: Range, d: float) -> _coconut_typevar_X_16:  #453 (line in Coconut source)
    """
    invmap :: PlotValue x => (x, x) -> Range -> Double -> x
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(invLinMap)(_coconut_partial(fromValue, ends[0]), toValue, ends, range_, d)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invmap)  #453 (line in Coconut source)


__all__ = [  #460 (line in Coconut source)
    "toValue",  #461 (line in Coconut source)
    "fromValue",  #462 (line in Coconut source)
    "AxisFn",  #463 (line in Coconut source)
    "autoAxis",  #464 (line in Coconut source)
    "AxisVisibility",  #465 (line in Coconut source)
    "axis_show_line",  #466 (line in Coconut source)
    "axis_show_ticks",  #467 (line in Coconut source)
    "axis_show_labels",  #468 (line in Coconut source)
    "AxisData",  #469 (line in Coconut source)
    "axis_visibility",  #470 (line in Coconut source)
    "axis_viewport",  #471 (line in Coconut source)
    "axis_tropweiv",  #472 (line in Coconut source)
    "axis_ticks",  #473 (line in Coconut source)
    "axis_labels",  #474 (line in Coconut source)
    "axis_grid",  #475 (line in Coconut source)
    "defaultAxisLineStyle",  #476 (line in Coconut source)
    "defaultGridLineStyle",  #477 (line in Coconut source)
    "AxisStyle",  #478 (line in Coconut source)
    "axis_line_style",  #479 (line in Coconut source)
    "axis_label_style",  #480 (line in Coconut source)
    "axis_grid_style",  #481 (line in Coconut source)
    "axis_label_gap",  #482 (line in Coconut source)
    "AxisT",  #483 (line in Coconut source)
    "axisGridHide",  #484 (line in Coconut source)
    "axisGridAtTicks",  #485 (line in Coconut source)
    "axisGridAtBigTicks",  #486 (line in Coconut source)
    "axisGridAtLabels",  #487 (line in Coconut source)
    "axisLabelsOverride",  #488 (line in Coconut source)
    "axisToRenderable",  #489 (line in Coconut source)
    "axisOverhang",  #490 (line in Coconut source)
    "renderAxisGrid",  #491 (line in Coconut source)
    "makeAxis",  #492 (line in Coconut source)
    "makeAxis_",  #493 (line in Coconut source)
    "linMap",  #494 (line in Coconut source)
    "invLinMap",  #495 (line in Coconut source)
    "vmap",  #496 (line in Coconut source)
    "invmap"]  #497 (line in Coconut source)
