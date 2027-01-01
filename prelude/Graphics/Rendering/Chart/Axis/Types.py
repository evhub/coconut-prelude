#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc71c3261

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)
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
from prelude.Graphics.Rendering.Chart.Backend.Types import FontStyle  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Centre  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Left  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTA_Right  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import HTextAnchor  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineCapButt  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineCapSquare  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import LineStyle  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Bottom  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Centre  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTA_Top  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Backend.Types import VTextAnchor  #38 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import alignStrokePoints  #52 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import dashedLine  #52 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import drawTextA  #52 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import solidLine  #52 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import strokePointPath  #52 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import textDimension  #52 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Drawing import textDrawRect  #52 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Bottom  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Left  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Right  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import E_Top  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Point  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Range  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Rect  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectEdge  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import RectSize  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import Vector  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import pvadd  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Geometry import vscale  #61 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import PickFn  #75 (line in Coconut source)
from prelude.Graphics.Rendering.Chart.Renderable import Renderable  #75 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def toValue(x: T.Any) -> float:  #78 (line in Coconut source)
        """
    toValue :: PlotValue a => a -> Double
    """  #78 (line in Coconut source)

        _coconut_case_item_0 = x  #83 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #83 (line in Coconut source)
            return (float(_coconut_case_x_0) if type(_coconut_case_x_0) in (int, float, bool) else _to_value(_coconut_case_x_0))  #84 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #86 (line in Coconut source)
        return _to_value(_coconut_case_x_1)  #86 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'float'})  #78 (line in Coconut source)
    def toValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    toValue :: PlotValue a => a -> Double
    """  #78 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, (int, float)):  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                if type(x) in (int, float, bool):  #84 (line in Coconut source)
                    return float(x)  #84 (line in Coconut source)
                return _coconut_tail_call_of(_to_value)(x)  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)

                return _coconut_tail_call_of(_to_value)(x)  #86 (line in Coconut source)



        if _coconut_match_check_0 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toValue', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def _to_value(x: T.Any) -> float:  #89 (line in Coconut source)

        _coconut_case_x_2 = x  #91 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__toValue__"):  #91 (line in Coconut source)
            return method(_coconut_case_x_2, "__toValue__")()  #91 (line in Coconut source)
        _coconut_case_item_1 = x  #92 (line in Coconut source)
        if _coconut.bool():  #92 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #92 (line in Coconut source)
            return float(_coconut_case_x_3)  #92 (line in Coconut source)
        _coconut_case_item_2 = x  #93 (line in Coconut source)
        if _coconut.bool():  #93 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #93 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, tuple)  #93 (line in Coconut source)
            if not _coconut_case_x_4:  #93 (line in Coconut source)
                return 0.0  #93 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #94 (line in Coconut source)
        return _time().doubleFromTimeValue(_coconut_case_x_5)  #94 (line in Coconut source)


else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'float'})  #89 (line in Coconut source)
    def _to_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #89 (line in Coconut source)
        if not _coconut_match_check_1:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)
                if (defines)(x, "__toValue__"):  #91 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toValue__"))()  #91 (line in Coconut source)
                else:  #91 (line in Coconut source)
                    _coconut_match_check_1 = False  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, (int, float, _Fraction, _Decimal)):  #92 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #92 (line in Coconut source)
                    if not _coconut_match_kwargs:  #92 (line in Coconut source)
                        _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)

                return float(x)  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, tuple):  #93 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)
                if not x:  #93 (line in Coconut source)

                    return 0.0  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut_match_check_1 = False  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)

                return _coconut_tail_call_of(_time().doubleFromTimeValue)(x)  #94 (line in Coconut source)



        if _coconut_match_check_1 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_value', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




if TYPE_CHECKING:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def fromValue(like: T.Any, d: float) -> T.Any:  #97 (line in Coconut source)
        """
    fromValue :: PlotValue a => Double -> a
    -- of the same type as the first argument
    """  #97 (line in Coconut source)

        _coconut_case_like_0 = like  #103 (line in Coconut source)
        if (defines)(_coconut_case_like_0, "__fromValue__"):  #103 (line in Coconut source)
            return method(_coconut_case_like_0, "__fromValue__")(d)  #103 (line in Coconut source)
        if (_coconut.isinstance(like, bool) or _coconut.isinstance(like, int)):  #104 (line in Coconut source)
            return round(d)  #104 (line in Coconut source)
        _coconut_case_item_3 = like  #105 (line in Coconut source)
        if _coconut.bool():  #105 (line in Coconut source)
            _coconut_case_like_1 = _coconut_sentinel  #105 (line in Coconut source)
            return type(_coconut_case_like_1)(d)  #105 (line in Coconut source)
        _coconut_case_item_4 = like  #106 (line in Coconut source)
        if _coconut.bool():  #106 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, tuple)  #106 (line in Coconut source)
            _coconut_case_like_2 = _coconut_case_item_4  #106 (line in Coconut source)
            if not _coconut_case_like_2:  #106 (line in Coconut source)
                return ()  #106 (line in Coconut source)
        _coconut_case_like_3 = _coconut_sentinel  #107 (line in Coconut source)
        return _time().timeValueFromDouble(_coconut_case_like_3, d)  #107 (line in Coconut source)


else:  #97 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    @_coconut_match_params('0 like, d', {"like": 'T.Any', "d": 'float', "return": 'T.Any'})  #97 (line in Coconut source)
    def fromValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)
        """
    fromValue :: PlotValue a => Double -> a
    -- of the same type as the first argument
    """  #97 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #97 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
        if not _coconut_match_check_2:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #103 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #103 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_6  #103 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_7  #103 (line in Coconut source)
                if not _coconut_match_kwargs:  #103 (line in Coconut source)
                    _coconut_match_check_2 = True  #103 (line in Coconut source)
            if _coconut_match_check_2:  #103 (line in Coconut source)
                like = _coconut_match_set_name_like  #103 (line in Coconut source)
                d = _coconut_match_set_name_d  #103 (line in Coconut source)
                if (defines)(like, "__fromValue__"):  #103 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__fromValue__"))(d)  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    _coconut_match_check_2 = False  #103 (line in Coconut source)

        if not _coconut_match_check_2:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #104 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_9  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_2 = True  #104 (line in Coconut source)
            if _coconut_match_check_2:  #104 (line in Coconut source)
                _coconut_match_check_2 = False  #104 (line in Coconut source)
                if not _coconut_match_check_2:  #104 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_8, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_match_temp_8, bool, 'bool', 0) is not None)):  #104 (line in Coconut source)
                        _coconut_match_check_2 = True  #104 (line in Coconut source)

                if not _coconut_match_check_2:  #104 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8  #104 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_10, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_match_temp_10, int, 'int', 0) is not None)):  #104 (line in Coconut source)
                        _coconut_match_check_2 = True  #104 (line in Coconut source)

            if _coconut_match_check_2:  #104 (line in Coconut source)
                d = _coconut_match_set_name_d  #104 (line in Coconut source)

                return round(d)  #104 (line in Coconut source)

        if not _coconut_match_check_2:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #105 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #105 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, (float, _Fraction, _Decimal)):  #105 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_11  #105 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_12  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_2 = True  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                like = _coconut_match_set_name_like  #105 (line in Coconut source)
                d = _coconut_match_set_name_d  #105 (line in Coconut source)

                return _coconut_tail_call_of(type(like))(d)  #105 (line in Coconut source)

        if not _coconut_match_check_2:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("like" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], tuple):  #106 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_args[0]  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_2 = True  #106 (line in Coconut source)
            if _coconut_match_check_2:  #106 (line in Coconut source)
                like = _coconut_match_set_name_like  #106 (line in Coconut source)
                if not like:  #106 (line in Coconut source)

                    return ()  #106 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_2 = False  #106 (line in Coconut source)

        if not _coconut_match_check_2:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("like" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("like")  #107 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #107 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_13  #107 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_14  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_2 = True  #107 (line in Coconut source)
            if _coconut_match_check_2:  #107 (line in Coconut source)
                like = _coconut_match_set_name_like  #107 (line in Coconut source)
                d = _coconut_match_set_name_d  #107 (line in Coconut source)

                return _coconut_tail_call_of(_time().timeValueFromDouble)(like, d)  #107 (line in Coconut source)



        if _coconut_match_check_2 is False:  #97 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromValue', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




def _time() -> T.Any:  #110 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis import Time  #111 (line in Coconut source)
    return Time  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time)  #110 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #115 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    AxisFn = _coconut.TypeAliasType("AxisFn", '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]', type_params=(_coconut_typevar_X_0,))  # type: _coconut.typing.TypeAlias  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    AxisFn = _coconut_type_alias('AxisFn', '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_X_0]], AxisData[_coconut_typevar_X_0]]', _coconut.globals(), None, None, (_coconut_typevar_X_0,))  #115 (line in Coconut source)



@_coconut_tco  #118 (line in Coconut source)
def autoAxis(xs: _coconut.typing.Iterable[T.Any]) -> AxisData[T.Any]:  #118 (line in Coconut source)
    """
    autoAxis :: PlotValue a => AxisFn a
    -- an axis for some values. If there aren't any, there's no type to go by,
    --  and it's one for floats
    """  #123 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Floating import LinearAxisParams  #124 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Floating import autoScaledAxis  #124 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Int import autoScaledIntAxis  #128 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Int import defaultIntAxis  #128 (line in Coconut source)
    from prelude.Graphics.Rendering.Chart.Axis.Unit import unitAxis  #132 (line in Coconut source)
    values = tuple(xs)  #133 (line in Coconut source)
    # (any float makes it an axis for floats)
    like = next(  #135 (line in Coconut source)
        filter(lambda x: not (_coconut.isinstance)(x, int), values), values[0] if values else 0.0)  #136 (line in Coconut source)
    if (defines)(like, "__autoAxis__"):  #139 (line in Coconut source)
        return _coconut_tail_call_of(method(like, "__autoAxis__"))(values)  #139 (line in Coconut source)
    if (_coconut.isinstance)(like, int):  #140 (line in Coconut source)
        return _coconut_tail_call_of(autoScaledIntAxis)(defaultIntAxis, values)  #140 (line in Coconut source)
    if (isinstance)(like, (float, _Fraction, _Decimal)):  #142 (line in Coconut source)
        return _coconut_tail_call_of(autoScaledAxis)(LinearAxisParams(), values)  #141 (line in Coconut source)
    if like == ():  #144 (line in Coconut source)
        return unitAxis  #144 (line in Coconut source)
    return _coconut_tail_call_of(_time().autoTimeValueAxis)(values)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoAxis)  #118 (line in Coconut source)


class AxisVisibility(_coconut.NamedTuple("AxisVisibility", [("show_line", 'bool'), ("show_ticks", 'bool'), ("show_labels", 'bool')])):  #149 (line in Coconut source)
    """
    data AxisVisibility = AxisVisibility {_axis_show_line, _axis_show_ticks, _axis_show_labels :: Bool}
    """  #156 (line in Coconut source)


    #: axis_show_line :: Lens' AxisVisibility Bool
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('show_line', 'show_ticks', 'show_labels')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        show_line: bool  #149 (line in Coconut source)
        show_ticks: bool  #149 (line in Coconut source)
        show_labels: bool  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (show_line, show_ticks, show_labels,) = _coconut.data_field_getters(3)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    def __new__(cls,  #149 (line in Coconut source)
        show_line: bool=True,  #150 (line in Coconut source)
        show_ticks: bool=True,  #151 (line in Coconut source)
        show_labels: bool=True):  #152 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (show_line, show_ticks, show_labels))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #149 (line in Coconut source)
        _field_defaults = {"show_line": __new__.__defaults__[0], "show_ticks": __new__.__defaults__[1], "show_labels": __new__.__defaults__[2]}  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('show_line', 'show_ticks', 'show_labels'))  #149 (line in Coconut source)

axis_show_line: Lens = field("show_line")  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)
#: axis_show_ticks :: Lens' AxisVisibility Bool
axis_show_ticks: Lens = field("show_ticks")  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)
#: axis_show_labels :: Lens' AxisVisibility Bool
axis_show_labels: Lens = field("show_labels")  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)


_coconut_typevar_X_1 = _coconut.typing.TypeVar("_coconut_typevar_X_1", infer_variance=True)  #167 (line in Coconut source)
if TYPE_CHECKING:  #167 (line in Coconut source)
    class _coconut_data_fields_AxisData(_coconut.typing.Tuple['_coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]', '_coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]', '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]', '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]', '_coconut.typing.Sequence[_coconut_typevar_X_1]', 'AxisVisibility'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_1]):  #167 (line in Coconut source)
        __match_args__ = ('viewport', 'tropweiv', 'ticks', 'labels', 'grid', 'visibility')  #167 (line in Coconut source)
        def __new__(cls,  #167 (line in Coconut source)
            viewport: '_coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]',  #168 (line in Coconut source)
            tropweiv: '_coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]',  #169 (line in Coconut source)
            ticks: '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]',  #170 (line in Coconut source)
            labels: '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]',  #171 (line in Coconut source)
            grid: '_coconut.typing.Sequence[_coconut_typevar_X_1]',  #172 (line in Coconut source)
            visibility: 'AxisVisibility'):  #173 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #167 (line in Coconut source)
        @_coconut.property  #167 (line in Coconut source)
        def viewport(self) -> '_coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]':  #167 (line in Coconut source)
            raise _coconut.NotImplementedError()  #167 (line in Coconut source)
        @_coconut.property  #167 (line in Coconut source)
        def tropweiv(self) -> '_coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]':  #167 (line in Coconut source)
            raise _coconut.NotImplementedError()  #167 (line in Coconut source)
        @_coconut.property  #167 (line in Coconut source)
        def ticks(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]':  #167 (line in Coconut source)
            raise _coconut.NotImplementedError()  #167 (line in Coconut source)
        @_coconut.property  #167 (line in Coconut source)
        def labels(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]':  #167 (line in Coconut source)
            raise _coconut.NotImplementedError()  #167 (line in Coconut source)
        @_coconut.property  #167 (line in Coconut source)
        def grid(self) -> '_coconut.typing.Sequence[_coconut_typevar_X_1]':  #167 (line in Coconut source)
            raise _coconut.NotImplementedError()  #167 (line in Coconut source)
        @_coconut.property  #167 (line in Coconut source)
        def visibility(self) -> 'AxisVisibility':  #167 (line in Coconut source)
            raise _coconut.NotImplementedError()  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    class _coconut_data_fields_AxisData(_coconut.NamedTuple("AxisData", [("viewport", '_coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]'), ("tropweiv", '_coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]'), ("ticks", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]'), ("labels", '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]'), ("grid", '_coconut.typing.Sequence[_coconut_typevar_X_1]'), ("visibility", 'AxisVisibility')]), _coconut.typing.Generic[_coconut_typevar_X_1]):  #167 (line in Coconut source)
        __slots__ = ()  #167 (line in Coconut source)
class AxisData(_coconut_data_fields_AxisData[_coconut_typevar_X_1], _coconut.typing.Generic[_coconut_typevar_X_1]):  #167 (line in Coconut source)
    """
    data AxisData x = AxisData {_axis_visibility, _axis_viewport, _axis_tropweiv, _axis_ticks, _axis_labels, _axis_grid}
    -- where values go in a range of the picture, and the other way around;
    --  the ticks, which have lengths; rows of labels; and where to have lines
    """  #179 (line in Coconut source)


    #: axis_visibility :: Lens' (AxisData x) AxisVisibility
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('viewport', 'tropweiv', 'ticks', 'labels', 'grid', 'visibility')  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        viewport: _coconut.typing.Callable[[Range, _coconut_typevar_X_1], float]  #167 (line in Coconut source)
        tropweiv: _coconut.typing.Callable[[Range, float], _coconut_typevar_X_1]  #167 (line in Coconut source)
        ticks: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]  #167 (line in Coconut source)
        labels: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]  #167 (line in Coconut source)
        grid: _coconut.typing.Sequence[_coconut_typevar_X_1]  #167 (line in Coconut source)
        visibility: AxisVisibility  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (viewport, tropweiv, ticks, labels, grid, visibility,) = _coconut.data_field_getters(6)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    def __new__(cls,  #167 (line in Coconut source)
        viewport: _coconut.typing.Callable[[Range, _coconut_typevar_X_1], float],  #168 (line in Coconut source)
        tropweiv: _coconut.typing.Callable[[Range, float], _coconut_typevar_X_1],  #169 (line in Coconut source)
        ticks: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, float])]=(),  #170 (line in Coconut source)
        labels: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_1, str])]]=(),  #171 (line in Coconut source)
        grid: _coconut.typing.Sequence[_coconut_typevar_X_1]=(),  #172 (line in Coconut source)
        visibility: AxisVisibility=AxisVisibility()):  #173 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (viewport, tropweiv, ticks, labels, grid, visibility))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3]}  #167 (line in Coconut source)
        _field_defaults = {"ticks": __new__.__defaults__[0], "labels": __new__.__defaults__[1], "grid": __new__.__defaults__[2], "visibility": __new__.__defaults__[3]}  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('viewport', 'tropweiv', 'ticks', 'labels', 'grid', 'visibility'))  #167 (line in Coconut source)

axis_visibility: Lens = field("visibility")  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)
#: axis_viewport :: Lens' (AxisData x) (Range -> x -> Double)
axis_viewport: Lens = field("viewport")  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)
#: axis_tropweiv :: Lens' (AxisData x) (Range -> Double -> x)
axis_tropweiv: Lens = field("tropweiv")  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
#: axis_ticks :: Lens' (AxisData x) [(x, Double)]
axis_ticks: Lens = field("ticks")  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
#: axis_labels :: Lens' (AxisData x) [[(x, String)]]
axis_labels: Lens = field("labels")  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
#: axis_grid :: Lens' (AxisData x) [x]
axis_grid: Lens = field("grid")  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)


#: defaultAxisLineStyle :: LineStyle
defaultAxisLineStyle: LineStyle = solidLine(1, black)  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)

#: defaultGridLineStyle :: LineStyle
defaultGridLineStyle: LineStyle = dashedLine(1, (5, 5), lightgrey)  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)


class AxisStyle(_coconut.NamedTuple("AxisStyle", [("line_style", 'LineStyle'), ("label_style", 'FontStyle'), ("grid_style", 'LineStyle'), ("label_gap", 'float')])):  #203 (line in Coconut source)
    """
    data AxisStyle = AxisStyle {_axis_line_style, _axis_label_style, _axis_grid_style, _axis_label_gap}
    """  #211 (line in Coconut source)


    #: axis_line_style :: Lens' AxisStyle LineStyle
    __slots__ = ()  #203 (line in Coconut source)
    _coconut_is_data = True  #203 (line in Coconut source)
    __match_args__ = ('line_style', 'label_style', 'grid_style', 'label_gap')  #203 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #203 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #203 (line in Coconut source)
    def __eq__(self, other):  #203 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #203 (line in Coconut source)
    def __hash__(self):  #203 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        line_style: LineStyle  #203 (line in Coconut source)
        label_style: FontStyle  #203 (line in Coconut source)
        grid_style: LineStyle  #203 (line in Coconut source)
        label_gap: float  #203 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #203 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #203 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #203 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #203 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #203 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line_style, label_style, grid_style, label_gap,) = _coconut.data_field_getters(4)  #203 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #203 (line in Coconut source)
    def __new__(cls,  #203 (line in Coconut source)
        line_style: LineStyle=defaultAxisLineStyle,  #204 (line in Coconut source)
        label_style: FontStyle=FontStyle(),  #205 (line in Coconut source)
        grid_style: LineStyle=defaultGridLineStyle,  #206 (line in Coconut source)
        label_gap: float=10.0):  #207 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (line_style, label_style, grid_style, label_gap))  #203 (line in Coconut source)
    if not TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #203 (line in Coconut source)
        _field_defaults = {"line_style": __new__.__defaults__[0], "label_style": __new__.__defaults__[1], "grid_style": __new__.__defaults__[2], "label_gap": __new__.__defaults__[3]}  #203 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line_style', 'label_style', 'grid_style', 'label_gap'))  #203 (line in Coconut source)

axis_line_style: Lens = field("line_style")  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)
#: axis_label_style :: Lens' AxisStyle FontStyle
axis_label_style: Lens = field("label_style")  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)
#: axis_grid_style :: Lens' AxisStyle LineStyle
axis_grid_style: Lens = field("grid_style")  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)
#: axis_label_gap :: Lens' AxisStyle Double
axis_label_gap: Lens = field("label_gap")  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #221 (line in Coconut source)


_coconut_typevar_X_2 = _coconut.typing.TypeVar("_coconut_typevar_X_2", infer_variance=True)  #224 (line in Coconut source)
if TYPE_CHECKING:  #224 (line in Coconut source)
    class _coconut_data_fields_AxisT(_coconut.typing.Tuple['RectEdge', 'AxisStyle', 'bool', 'AxisData[_coconut_typevar_X_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_2]):  #224 (line in Coconut source)
        __match_args__ = ('edge', 'style', 'reverse', 'axis')  #224 (line in Coconut source)
        def __new__(cls, edge: 'RectEdge', style: 'AxisStyle', reverse: 'bool', axis: 'AxisData[_coconut_typevar_X_2]'):  #224 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #224 (line in Coconut source)
        @_coconut.property  #224 (line in Coconut source)
        def edge(self) -> 'RectEdge':  #224 (line in Coconut source)
            raise _coconut.NotImplementedError()  #224 (line in Coconut source)
        @_coconut.property  #224 (line in Coconut source)
        def style(self) -> 'AxisStyle':  #224 (line in Coconut source)
            raise _coconut.NotImplementedError()  #224 (line in Coconut source)
        @_coconut.property  #224 (line in Coconut source)
        def reverse(self) -> 'bool':  #224 (line in Coconut source)
            raise _coconut.NotImplementedError()  #224 (line in Coconut source)
        @_coconut.property  #224 (line in Coconut source)
        def axis(self) -> 'AxisData[_coconut_typevar_X_2]':  #224 (line in Coconut source)
            raise _coconut.NotImplementedError()  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    class _coconut_data_fields_AxisT(_coconut.NamedTuple("AxisT", [("edge", 'RectEdge'), ("style", 'AxisStyle'), ("reverse", 'bool'), ("axis", 'AxisData[_coconut_typevar_X_2]')]), _coconut.typing.Generic[_coconut_typevar_X_2]):  #224 (line in Coconut source)
        __slots__ = ()  #224 (line in Coconut source)
class AxisT(_coconut_data_fields_AxisT[_coconut_typevar_X_2], _coconut.typing.Generic[_coconut_typevar_X_2]):  #224 (line in Coconut source)
    """
    data AxisT x = AxisT RectEdge AxisStyle Bool (AxisData x)
    -- an axis along one edge of a plot
    """  #228 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('edge', 'style', 'reverse', 'axis')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        edge: RectEdge  #224 (line in Coconut source)
        style: AxisStyle  #224 (line in Coconut source)
        reverse: bool  #224 (line in Coconut source)
        axis: AxisData[_coconut_typevar_X_2]  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (edge, style, reverse, axis,) = _coconut.data_field_getters(4)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)

    @_coconut_tco  #229 (line in Coconut source)
    def __toRenderable__(self) -> Renderable[_coconut_typevar_X_2]:  #229 (line in Coconut source)
        return _coconut_tail_call_of(axisToRenderable)(self)  #229 (line in Coconut source)


    # Changes to an axis:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('edge', 'style', 'reverse', 'axis'))  #229 (line in Coconut source)

_coconut_typevar_X_3 = _coconut.typing.TypeVar("_coconut_typevar_X_3", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def axisGridHide(ad: AxisData[_coconut_typevar_X_3]) -> AxisData[_coconut_typevar_X_3]:  #235 (line in Coconut source)
    """
    axisGridHide :: AxisData x -> AxisData x
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(grid=[])  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisGridHide)  #235 (line in Coconut source)


_coconut_typevar_X_4 = _coconut.typing.TypeVar("_coconut_typevar_X_4", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def axisGridAtTicks(ad: AxisData[_coconut_typevar_X_4]) -> AxisData[_coconut_typevar_X_4]:  #242 (line in Coconut source)
    """
    axisGridAtTicks :: AxisData x -> AxisData x
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(grid=[x for x, _ in ad.ticks])  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisGridAtTicks)  #242 (line in Coconut source)


_coconut_typevar_X_5 = _coconut.typing.TypeVar("_coconut_typevar_X_5", infer_variance=True)  #249 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def axisGridAtBigTicks(ad: AxisData[_coconut_typevar_X_5]) -> AxisData[_coconut_typevar_X_5]:  #249 (line in Coconut source)
    """
    axisGridAtBigTicks :: AxisData x -> AxisData x
    -- at the ticks that are longer than the shortest
    """  #253 (line in Coconut source)
    shortest = min((abs(size) for _, size in ad.ticks), default=0)  #254 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(grid=[x for x, size in ad.ticks if size > shortest])  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisGridAtBigTicks)  #249 (line in Coconut source)


_coconut_typevar_X_6 = _coconut.typing.TypeVar("_coconut_typevar_X_6", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def axisGridAtLabels(ad: AxisData[_coconut_typevar_X_6]) -> AxisData[_coconut_typevar_X_6]:  #258 (line in Coconut source)
    """
    axisGridAtLabels :: AxisData x -> AxisData x
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(grid=[x for row in ad.labels[:1] for x, _ in row])  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisGridAtLabels)  #258 (line in Coconut source)


_coconut_typevar_X_7 = _coconut.typing.TypeVar("_coconut_typevar_X_7", infer_variance=True)  #265 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def axisLabelsOverride(labels: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_X_7, str])], ad: AxisData[_coconut_typevar_X_7]) -> AxisData[_coconut_typevar_X_7]:  #265 (line in Coconut source)
    """
    axisLabelsOverride :: [(x, String)] -> AxisData x -> AxisData x
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(ad._replace)(labels=[labels,])  #269 (line in Coconut source)


# Drawing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisLabelsOverride)  #265 (line in Coconut source)


_coconut_typevar_X_8 = _coconut.typing.TypeVar("_coconut_typevar_X_8", infer_variance=True)  #275 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def axisToRenderable(axis: AxisT[_coconut_typevar_X_8]) -> Renderable[_coconut_typevar_X_8]:  #275 (line in Coconut source)
    """
    axisToRenderable :: AxisT x -> Renderable x
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(Renderable)(_minsize(axis), _coconut_partial(_render, axis))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisToRenderable)  #275 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #282 (line in Coconut source)
    def _by_edge(edge: RectEdge, across: _coconut_typevar_A_0, down: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #282 (line in Coconut source)
        """What's first for a horizontal axis, or else the second."""  #282 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, E_Top, 'E_Top', 0)  # type: _coconut_matched_fields  #285 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, E_Bottom, 'E_Bottom', 0)  # type: _coconut_matched_fields  #285 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(E_Top, _coconut.typing.cast(E_Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #285 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(E_Bottom, _coconut.typing.cast(E_Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #285 (line in Coconut source)
        if (_coconut.is_instance(edge, _coconut_case_instance_0) or _coconut.is_instance(edge, _coconut_case_instance_1)):  #285 (line in Coconut source)
            return across  #285 (line in Coconut source)
        return down  #286 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_match_params('1 edge, across, down', {"edge": 'RectEdge'})  #282 (line in Coconut source)
    def _by_edge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """What's first for a horizontal axis, or else the second."""  #282 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        if not _coconut_match_check_3:  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("across" not in _coconut_match_kwargs):  #285 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #285 (line in Coconut source)
                _coconut_match_set_name_across = _coconut_match_args[1]  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_3 = True  #285 (line in Coconut source)
            if _coconut_match_check_3:  #285 (line in Coconut source)
                _coconut_match_check_3 = False  #285 (line in Coconut source)
                if not _coconut_match_check_3:  #285 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, E_Top if TYPE_CHECKING or _coconut_type(E_Top) is _coconut_type else _coconut_checkable(E_Top)):  #285 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, E_Top, 'E_Top', 0)  # type: _coconut_matched_fields  #285 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #285 (line in Coconut source)
                            _coconut_match_check_3 = True  #285 (line in Coconut source)

                if not _coconut_match_check_3:  #285 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15  #285 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, E_Bottom if TYPE_CHECKING or _coconut_type(E_Bottom) is _coconut_type else _coconut_checkable(E_Bottom)):  #285 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, E_Bottom, 'E_Bottom', 0)  # type: _coconut_matched_fields  #285 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #285 (line in Coconut source)
                            _coconut_match_check_3 = True  #285 (line in Coconut source)

            if _coconut_match_check_3:  #285 (line in Coconut source)
                across = _coconut_match_set_name_across  #285 (line in Coconut source)

                return across  #285 (line in Coconut source)

        if not _coconut_match_check_3:  #286 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("down" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("down")  #286 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_temp_19  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_3 = True  #286 (line in Coconut source)
            if _coconut_match_check_3:  #286 (line in Coconut source)
                down = _coconut_match_set_name_down  #286 (line in Coconut source)

                return down  #286 (line in Coconut source)



        if _coconut_match_check_3 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _by_edge[A]', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




@do  #289 (line in Coconut source)
@_coconut_lazy_annotated  #290 (line in Coconut source)
async def _minsize(axis: AxisT) -> BackendProgram[RectSize]:  #290 (line in Coconut source)
    style, ad = axis.style, axis.axis  #291 (line in Coconut source)
    rows = (  #292 (line in Coconut source)
        [[text for _, text in row] for row in ad.labels]  #293 (line in Coconut source)
        if ad.visibility.show_labels  #294 (line in Coconut source)
        else [])  #295 (line in Coconut source)
    sizes: _coconut.typing.Sequence[_coconut.typing.Sequence[RectSize]] = await withFontStyle(  #297 (line in Coconut source)
        style.label_style, mapM(_coconut_partial(mapM, textDimension), rows))  #298 (line in Coconut source)
    ticks = (  #300 (line in Coconut source)
        max((-size for _, size in ad.ticks), default=0)  #301 (line in Coconut source)
        if ad.visibility.show_ticks  #302 (line in Coconut source)
        else 0)  #303 (line in Coconut source)
    # (along the axis, and away from it)
    along, away = _by_edge(axis.edge, (0, 1), (1, 0))  #306 (line in Coconut source)
    length = max((size[along] for row in sizes for size in row), default=0)  #307 (line in Coconut source)
    depth = max(0, ticks) + sum(  #308 (line in Coconut source)
        (style.label_gap + max((size[away] for size in row), default=0) for row in sizes))  #309 (line in Coconut source)
    # (labels that aren't there still leave a gap, as in Haskell)
    thick = depth if sizes else depth + style.label_gap  #312 (line in Coconut source)
    return pure(_by_edge(axis.edge, (length, thick), (thick, length)))  #313 (line in Coconut source)



@do  #316 (line in Coconut source)
@_coconut_lazy_annotated  #317 (line in Coconut source)
async def axisOverhang(axis: AxisT) -> BackendProgram[(_coconut.typing.Tuple[float, float])]:  #317 (line in Coconut source)
    """
    axisOverhang :: Ord x => AxisT x -> BackendProgram (Double, Double)
    -- how far the first and last labels go beyond the axis's ends
    """  #321 (line in Coconut source)
    if TYPE_CHECKING:  #322 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(toValue(x)) for [x, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #325 (line in Coconut source)
    else:  #322 (line in Coconut source)
        @_coconut_tco  #322 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #322 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)
            if TYPE_CHECKING:  #322 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #322 (line in Coconut source)
                x = _coconut.unmatched  #325 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #325 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #322 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, _))', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_args[0]  #322 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #322 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, _))', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #322 (line in Coconut source)
            if _coconut_match_kwargs:  #322 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, _))', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)
            x = _coconut_match_set_name_x  #322 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #322 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #322 (line in Coconut source)
            return _coconut_tail_call_of(toValue)(x)  #325 (line in Coconut source)

    labels = [  #322 (line in Coconut source)
        text  #323 (line in Coconut source)
        for _,  #324 (line in Coconut source)
        text in sorted(flatten(axis.axis.labels), key=(((lambda _coconut_lambda_arg_0: ([(toValue(x)) for [x, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))]  #325 (line in Coconut source)
    sizes: _coconut.typing.Sequence[RectSize] = await withFontStyle(  #327 (line in Coconut source)
        axis.style.label_style, mapM(textDimension, labels[:1] + labels[-1:]))  #328 (line in Coconut source)
    along = _by_edge(axis.edge, 0, 1)  #330 (line in Coconut source)
    return pure((sizes[0][along] / 2, sizes[-1][along] / 2) if sizes else (0, 0))  #331 (line in Coconut source)



_coconut_typevar_X_9 = _coconut.typing.TypeVar("_coconut_typevar_X_9", infer_variance=True)  #334 (line in Coconut source)
if TYPE_CHECKING:  #334 (line in Coconut source)
    class _coconut_data_fields__Mapping(_coconut.typing.Tuple['Point', 'Point', 'Vector', '_coconut.typing.Callable[[_coconut_typevar_X_9], Point]', '_coconut.typing.Callable[[Point], _coconut_typevar_X_9]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_X_9]):  #334 (line in Coconut source)
        __match_args__ = ('start', 'end', 'tick', 'place', 'value')  #334 (line in Coconut source)
        def __new__(cls,  #334 (line in Coconut source)
            start: 'Point',  #335 (line in Coconut source)
            end: 'Point',  #336 (line in Coconut source)
            tick: 'Vector',  #337 (line in Coconut source)
            place: '_coconut.typing.Callable[[_coconut_typevar_X_9], Point]',  #338 (line in Coconut source)
            value: '_coconut.typing.Callable[[Point], _coconut_typevar_X_9]'):  #339 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #334 (line in Coconut source)
        @_coconut.property  #334 (line in Coconut source)
        def start(self) -> 'Point':  #334 (line in Coconut source)
            raise _coconut.NotImplementedError()  #334 (line in Coconut source)
        @_coconut.property  #334 (line in Coconut source)
        def end(self) -> 'Point':  #334 (line in Coconut source)
            raise _coconut.NotImplementedError()  #334 (line in Coconut source)
        @_coconut.property  #334 (line in Coconut source)
        def tick(self) -> 'Vector':  #334 (line in Coconut source)
            raise _coconut.NotImplementedError()  #334 (line in Coconut source)
        @_coconut.property  #334 (line in Coconut source)
        def place(self) -> '_coconut.typing.Callable[[_coconut_typevar_X_9], Point]':  #334 (line in Coconut source)
            raise _coconut.NotImplementedError()  #334 (line in Coconut source)
        @_coconut.property  #334 (line in Coconut source)
        def value(self) -> '_coconut.typing.Callable[[Point], _coconut_typevar_X_9]':  #334 (line in Coconut source)
            raise _coconut.NotImplementedError()  #334 (line in Coconut source)
else:  #334 (line in Coconut source)
    class _coconut_data_fields__Mapping(_coconut.NamedTuple("_Mapping", [("start", 'Point'), ("end", 'Point'), ("tick", 'Vector'), ("place", '_coconut.typing.Callable[[_coconut_typevar_X_9], Point]'), ("value", '_coconut.typing.Callable[[Point], _coconut_typevar_X_9]')]), _coconut.typing.Generic[_coconut_typevar_X_9]):  #334 (line in Coconut source)
        __slots__ = ()  #334 (line in Coconut source)
class _Mapping(_coconut_data_fields__Mapping[_coconut_typevar_X_9], _coconut.typing.Generic[_coconut_typevar_X_9]):  #334 (line in Coconut source)
    """Where an axis goes, the way to its ticks' ends, and its values' places."""  #341 (line in Coconut source)


    __slots__ = ()  #334 (line in Coconut source)
    _coconut_is_data = True  #334 (line in Coconut source)
    __match_args__ = ('start', 'end', 'tick', 'place', 'value')  #334 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #334 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #334 (line in Coconut source)
    def __eq__(self, other):  #334 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #334 (line in Coconut source)
    def __hash__(self):  #334 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #334 (line in Coconut source)
    if not TYPE_CHECKING:  #334 (line in Coconut source)
        start: Point  #334 (line in Coconut source)
        end: Point  #334 (line in Coconut source)
        tick: Vector  #334 (line in Coconut source)
        place: _coconut.typing.Callable[[_coconut_typevar_X_9], Point]  #334 (line in Coconut source)
        value: _coconut.typing.Callable[[Point], _coconut_typevar_X_9]  #334 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #334 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #334 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #334 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #334 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #334 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #334 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end, tick, place, value,) = _coconut.data_field_getters(5)  #334 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #334 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end', 'tick', 'place', 'value'))  #334 (line in Coconut source)

_coconut_typevar_X_10 = _coconut.typing.TypeVar("_coconut_typevar_X_10", infer_variance=True)  #344 (line in Coconut source)

def _mapping(axis: AxisT[_coconut_typevar_X_10], size: RectSize) -> _Mapping[_coconut_typevar_X_10]:  #344 (line in Coconut source)
    w, h = size  #345 (line in Coconut source)
    ad = axis.axis  #346 (line in Coconut source)
    across = (w, 0) if axis.reverse else (0, w)  #347 (line in Coconut source)
    up = (0, h) if axis.reverse else (h, 0)  #348 (line in Coconut source)
    x_at = lambda y: lambda x: Point(ad.viewport(across, x), y)  #349 (line in Coconut source)
    y_at = lambda x: lambda y: Point(x, ad.viewport(up, y))  #350 (line in Coconut source)
    @_coconut_tco  #351 (line in Coconut source)
    def _coconut_lambda_1(p: Point):  #351 (line in Coconut source)
        return _coconut_tail_call_of(ad.tropweiv)(across, p.x)  #351 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"Point": lambda: Point})  #351 (line in Coconut source)



    x_of = _coconut_lambda_1  #351 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    def _coconut_lambda_2(p: Point):  #352 (line in Coconut source)
        return _coconut_tail_call_of(ad.tropweiv)(up, p.y)  #352 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"Point": lambda: Point})  #352 (line in Coconut source)



    y_of = _coconut_lambda_2  #352 (line in Coconut source)
    _coconut_case_match_to_0 = axis.edge  #353 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #354 (line in Coconut source)
    if TYPE_CHECKING:  #354 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #354 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, E_Top if TYPE_CHECKING or _coconut_type(E_Top) is _coconut_type else _coconut_checkable(E_Top)):  #354 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_0, E_Top, 'E_Top', 0)  # type: _coconut_matched_fields  #354 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #354 (line in Coconut source)
            _coconut_case_match_check_0 = True  #354 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #354 (line in Coconut source)
        return _Mapping(Point(0, h), Point(w, h), Vector(0, 1), x_at(h), x_of)  #354 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #355 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #355 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, E_Bottom if TYPE_CHECKING or _coconut_type(E_Bottom) is _coconut_type else _coconut_checkable(E_Bottom)):  #355 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_0, E_Bottom, 'E_Bottom', 0)  # type: _coconut_matched_fields  #355 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #355 (line in Coconut source)
                _coconut_case_match_check_0 = True  #355 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #355 (line in Coconut source)
            return _Mapping(  #355 (line in Coconut source)
                Point(0, 0), Point(w, 0), Vector(0, -1), x_at(0), x_of)  #356 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #358 (line in Coconut source)
        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #358 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, E_Left if TYPE_CHECKING or _coconut_type(E_Left) is _coconut_type else _coconut_checkable(E_Left)):  #358 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_0, E_Left, 'E_Left', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #358 (line in Coconut source)
                _coconut_case_match_check_0 = True  #358 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #358 (line in Coconut source)
            return _Mapping(Point(w, h), Point(w, 0), Vector(1, 0), y_at(w), y_of)  #358 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #359 (line in Coconut source)
        if TYPE_CHECKING:  #359 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #359 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, E_Right if TYPE_CHECKING or _coconut_type(E_Right) is _coconut_type else _coconut_checkable(E_Right)):  #359 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, E_Right, 'E_Right', 0)  # type: _coconut_matched_fields  #359 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #359 (line in Coconut source)
                _coconut_case_match_check_0 = True  #359 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #359 (line in Coconut source)
            return _Mapping(Point(0, h), Point(0, 0), Vector(-1, 0), y_at(0), y_of)  #359 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #353 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(E_Top, 0)[0] or E_Top) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(E_Bottom, 0)[0] or E_Bottom) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(E_Left, 0)[0] or E_Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(E_Right, 0)[0] or E_Right):  #353 (line in Coconut source)
                _coconut.match_already_handled()  #353 (line in Coconut source)
            else:  #353 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #353 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #353 (line in Coconut source)

    raise _coconut_MatchError('return match axis.edge:', _coconut_case_match_to_0)  #353 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping)  #344 (line in Coconut source)


if TYPE_CHECKING:  #362 (line in Coconut source)
    def _label_side(edge: RectEdge) -> (_coconut.typing.Tuple[HTextAnchor, VTextAnchor, Vector]):  #362 (line in Coconut source)
        """How labels are anchored, and which way they are from the axis."""  #362 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #362 (line in Coconut source)
            if _coconut.isinstance(edge, _coconut.unhandled_data_type(E_Top, 0)[0] or E_Top) or _coconut.isinstance(edge, _coconut.unhandled_data_type(E_Bottom, 0)[0] or E_Bottom) or _coconut.isinstance(edge, _coconut.unhandled_data_type(E_Left, 0)[0] or E_Left) or _coconut.isinstance(edge, _coconut.unhandled_data_type(E_Right, 0)[0] or E_Right):  #362 (line in Coconut source)
                pass  #362 (line in Coconut source)
            else:  #362 (line in Coconut source)
                _coconut.match_must_be_total(edge)  #362 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, E_Top, 'E_Top', 0)  # type: _coconut_matched_fields  #365 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, E_Bottom, 'E_Bottom', 0)  # type: _coconut_matched_fields  #366 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, E_Left, 'E_Left', 0)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, E_Right, 'E_Right', 0)  # type: _coconut_matched_fields  #368 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(E_Top, _coconut.typing.cast(E_Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #365 (line in Coconut source)
        if _coconut.is_instance(edge, _coconut_case_instance_2):  #365 (line in Coconut source)
            return (HTA_Centre(), VTA_Bottom(), Vector(0, -1))  #365 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(E_Bottom, _coconut.typing.cast(E_Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #366 (line in Coconut source)
        if _coconut.is_instance(edge, _coconut_case_instance_3):  #366 (line in Coconut source)
            return (HTA_Centre(), VTA_Top(), Vector(0, 1))  #366 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(E_Left, _coconut.typing.cast(E_Left, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #367 (line in Coconut source)
        if _coconut.is_instance(edge, _coconut_case_instance_4):  #367 (line in Coconut source)
            return (HTA_Right(), VTA_Centre(), Vector(-1, 0))  #367 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(E_Right, _coconut.typing.cast(E_Right, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #368 (line in Coconut source)
        if _coconut.is_instance(edge, _coconut_case_instance_5):  #368 (line in Coconut source)
            return (HTA_Left(), VTA_Centre(), Vector(1, 0))  #368 (line in Coconut source)


        raise _coconut.NotImplementedError  #362 (line in Coconut source)
else:  #362 (line in Coconut source)
    @_coconut_match_params('1 edge', {"edge": 'RectEdge', "return": '(_coconut.typing.Tuple[HTextAnchor, VTextAnchor, Vector])'})  #362 (line in Coconut source)
    def _label_side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #362 (line in Coconut source)
        """How labels are anchored, and which way they are from the axis."""  #362 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #362 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #362 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #362 (line in Coconut source)
        if not _coconut_match_check_4:  #365 (line in Coconut source)
            if _coconut_match_args_len == 1:  #365 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, E_Top if TYPE_CHECKING or _coconut_type(E_Top) is _coconut_type else _coconut_checkable(E_Top)):  #365 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, E_Top, 'E_Top', 0)  # type: _coconut_matched_fields  #365 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_4 = True  #365 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #365 (line in Coconut source)
                        _coconut_match_check_4 = None  #365 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_25, E_Top, 'E_Top', 0, ())  #365 (line in Coconut source)
            if _coconut_match_check_4:  #365 (line in Coconut source)

                return (HTA_Centre(), VTA_Bottom(), Vector(0, -1))  #365 (line in Coconut source)

        if not _coconut_match_check_4:  #366 (line in Coconut source)
            if _coconut_match_args_len == 1:  #366 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, E_Bottom if TYPE_CHECKING or _coconut_type(E_Bottom) is _coconut_type else _coconut_checkable(E_Bottom)):  #366 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, E_Bottom, 'E_Bottom', 0)  # type: _coconut_matched_fields  #366 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_4 = True  #366 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #366 (line in Coconut source)
                        _coconut_match_check_4 = None  #366 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, E_Bottom, 'E_Bottom', 0, ())  #366 (line in Coconut source)
            if _coconut_match_check_4:  #366 (line in Coconut source)

                return (HTA_Centre(), VTA_Top(), Vector(0, 1))  #366 (line in Coconut source)

        if not _coconut_match_check_4:  #367 (line in Coconut source)
            if _coconut_match_args_len == 1:  #367 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #367 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, E_Left if TYPE_CHECKING or _coconut_type(E_Left) is _coconut_type else _coconut_checkable(E_Left)):  #367 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, E_Left, 'E_Left', 0)  # type: _coconut_matched_fields  #367 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #367 (line in Coconut source)
                        if not _coconut_match_kwargs:  #367 (line in Coconut source)
                            _coconut_match_check_4 = True  #367 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #367 (line in Coconut source)
                        _coconut_match_check_4 = None  #367 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_29, E_Left, 'E_Left', 0, ())  #367 (line in Coconut source)
            if _coconut_match_check_4:  #367 (line in Coconut source)

                return (HTA_Right(), VTA_Centre(), Vector(-1, 0))  #367 (line in Coconut source)

        if not _coconut_match_check_4:  #368 (line in Coconut source)
            if _coconut_match_args_len == 1:  #368 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, E_Right if TYPE_CHECKING or _coconut_type(E_Right) is _coconut_type else _coconut_checkable(E_Right)):  #368 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, E_Right, 'E_Right', 0)  # type: _coconut_matched_fields  #368 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_4 = True  #368 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #368 (line in Coconut source)
                        _coconut_match_check_4 = None  #368 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_31, E_Right, 'E_Right', 0, ())  #368 (line in Coconut source)
            if _coconut_match_check_4:  #368 (line in Coconut source)

                return (HTA_Left(), VTA_Centre(), Vector(1, 0))  #368 (line in Coconut source)



        if not _coconut_match_check_4:  #362 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _label_side', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #362 (line in Coconut source)




@do  #371 (line in Coconut source)
@_coconut_lazy_annotated  #372 (line in Coconut source)
async def _render(axis: AxisT, size: RectSize) -> BackendProgram[PickFn[T.Any]]:  #372 (line in Coconut source)
    style, ad = axis.style, axis.axis  #373 (line in Coconut source)
    mapping = _mapping(axis, size)  #374 (line in Coconut source)
    if ad.visibility.show_line:  #375 (line in Coconut source)
        await withLineStyle(  #376 (line in Coconut source)
            style.line_style._replace(cap=LineCapSquare()),  #377 (line in Coconut source)
            _line(mapping.start, mapping.end))  #378 (line in Coconut source)
    if ad.visibility.show_ticks:  #380 (line in Coconut source)
        if TYPE_CHECKING:  #381 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_line(  #383 (line in Coconut source)
                        mapping.place(x),  #384 (line in Coconut source)
                        pvadd(mapping.place(x), vscale(length, mapping.tick)))) for  #385 (line in Coconut source)
                    [x, length] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #383 (line in Coconut source)
        else:  #381 (line in Coconut source)
            @_coconut_tco  #381 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #381 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #381 (line in Coconut source)
                if TYPE_CHECKING:  #381 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #381 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut.unmatched  #381 (line in Coconut source)
                    x = _coconut.unmatched  #381 (line in Coconut source)
                    length = _coconut.unmatched  #381 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #383 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #381 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #381 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, length))', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #381 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 2)):  #381 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, length))', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33[0]  #381 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_match_temp_33[1]  #381 (line in Coconut source)
                if _coconut_match_kwargs:  #381 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, length))', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)
                x = _coconut_match_set_name_x  #381 (line in Coconut source)
                length = _coconut_match_set_name_length  #381 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #381 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, length))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #381 (line in Coconut source)
                return _coconut_tail_call_of(_line)(  #383 (line in Coconut source)
                            mapping.place(x),  #384 (line in Coconut source)
                            pvadd(mapping.place(x), vscale(length, mapping.tick)))  #385 (line in Coconut source)

        await withLineStyle(style.line_style._replace(cap=LineCapButt()), mapM_((  #381 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(_line(  #383 (line in Coconut source)
                    mapping.place(x),  #384 (line in Coconut source)
                    pvadd(mapping.place(x), vscale(length, mapping.tick)))) for  #385 (line in Coconut source)
                [x, length] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #383 (line in Coconut source)
            ad.ticks))  #388 (line in Coconut source)
    if ad.visibility.show_labels:  #390 (line in Coconut source)
        await withFontStyle(  #391 (line in Coconut source)
            style.label_style, _draw_labels(axis, mapping, style.label_gap, ad.labels))  #392 (line in Coconut source)
    return pure(_coconut_base_compose(mapping.value, (Just, 0, False)))  #394 (line in Coconut source)



@_coconut_tco  #397 (line in Coconut source)
def _line(p: Point, q: Point) -> BackendProgram[Unit]:  #397 (line in Coconut source)
    return _coconut_tail_call_of(alignStrokePoints(  #397 (line in Coconut source)
        [p, q]  #398 (line in Coconut source)
        ).__bind__)(strokePointPath)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #397 (line in Coconut source)


if TYPE_CHECKING:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    def _draw_labels(axis: AxisT, mapping: _Mapping, offset: float, rows: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]) -> BackendProgram[Unit]:  #402 (line in Coconut source)
        """Draws rows of labels, each of them further away than the last."""  #402 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((rows,)))  #410 (line in Coconut source)
        if _coconut.isinstance(rows, _coconut.abc.Sequence) and not _coconut.isinstance(rows, (_coconut.str, _coconut.bytes)) and _coconut.len(rows) >= 1:  #410 (line in Coconut source)
            row = rows[0]  # pyright: ignore[reportGeneralTypeIssues]  #410 (line in Coconut source)
            _coconut_case_rows_0 = _coconut.list(rows)[1:]  #415 (line in Coconut source)
            return _draw_row(axis, mapping, offset, row).__bind__(  #415 (line in Coconut source)
                lambda depth: _draw_labels(axis, mapping, offset + depth + axis.style.label_gap, _coconut_case_rows_0))  #416 (line in Coconut source)
        return pure(())  #418 (line in Coconut source)


else:  #402 (line in Coconut source)
    @_coconut_tco  #402 (line in Coconut source)
    @_coconut_match_params('4 axis, mapping, offset, rows', {"axis": 'AxisT', "mapping": '_Mapping', "offset": 'float', "rows": '_coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]]', "return": 'BackendProgram[Unit]'})  #402 (line in Coconut source)
    def _draw_labels(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)
        """Draws rows of labels, each of them further away than the last."""  #402 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #402 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #402 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
        if not _coconut_match_check_5:  #410 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("axis" not in _coconut_match_kwargs) and ("mapping" not in _coconut_match_kwargs) and ("offset" not in _coconut_match_kwargs):  #410 (line in Coconut source)
                _coconut_match_set_name_axis = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_set_name_mapping = _coconut_match_args[1]  #410 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut_match_args[2]  #410 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3]  #410 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) >= 1):  #410 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_match_temp_34[0]  #410 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut.list(_coconut_match_temp_34)[1:]  #410 (line in Coconut source)
                    _coconut_match_set_name_rows = _coconut_match_temp_35  #410 (line in Coconut source)
                    if not _coconut_match_kwargs:  #410 (line in Coconut source)
                        _coconut_match_check_5 = True  #410 (line in Coconut source)
            if _coconut_match_check_5:  #410 (line in Coconut source)
                axis = _coconut_match_set_name_axis  #410 (line in Coconut source)
                mapping = _coconut_match_set_name_mapping  #410 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #410 (line in Coconut source)
                row = _coconut_match_set_name_row  #410 (line in Coconut source)
                rows = _coconut_match_set_name_rows  #410 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #410 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(axis, mapping, offset, [row] + rows)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #410 (line in Coconut source)

                return _coconut_tail_call_of(_draw_row(axis, mapping, offset, row).__bind__)(  #415 (line in Coconut source)
                    lambda depth: _draw_labels(axis, mapping, offset + depth + axis.style.label_gap, rows))  #416 (line in Coconut source)

        if not _coconut_match_check_5:  #418 (line in Coconut source)
            if _coconut_match_args_len == 4:  #418 (line in Coconut source)
                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                    _coconut_match_check_5 = True  #418 (line in Coconut source)
            if _coconut_match_check_5:  #418 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #418 (line in Coconut source)



        if _coconut_match_check_5 is False:  #402 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _draw_labels', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)




@do  #421 (line in Coconut source)
@_coconut_lazy_annotated  #422 (line in Coconut source)
async def _draw_row(  #422 (line in Coconut source)
    axis: AxisT,  #423 (line in Coconut source)
    mapping: _Mapping,  #424 (line in Coconut source)
    offset: float,  #425 (line in Coconut source)
    row: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]  #426 (line in Coconut source)
    ) -> BackendProgram[float]:  #427 (line in Coconut source)
    """Draws a row of labels, without any that would overlap, and gives its thickness."""  #428 (line in Coconut source)
    hta, vta, away = _label_side(axis.edge)  #429 (line in Coconut source)
    placed = [(pvadd(mapping.place(x), vscale(offset, away)), text) for x, text in row]  #430 (line in Coconut source)
    if TYPE_CHECKING:  #431 (line in Coconut source)
        _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(textDrawRect(hta, vta, p, text)) for [p, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #432 (line in Coconut source)
    else:  #431 (line in Coconut source)
        @_coconut_tco  #431 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #431 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #431 (line in Coconut source)
            if TYPE_CHECKING:  #431 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #431 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #431 (line in Coconut source)
                p = _coconut.unmatched  #432 (line in Coconut source)
                text = _coconut.unmatched  #432 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #432 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #431 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #431 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, text))', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_match_args[0]  #431 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2)):  #431 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, text))', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_36[0]  #431 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_36[1]  #431 (line in Coconut source)
            if _coconut_match_kwargs:  #431 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, text))', _coconut_match_args, _coconut_match_kwargs)  #431 (line in Coconut source)
            p = _coconut_match_set_name_p  #431 (line in Coconut source)
            text = _coconut_match_set_name_text  #431 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #431 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, text))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #431 (line in Coconut source)
            return _coconut_tail_call_of(textDrawRect)(hta, vta, p, text)  #432 (line in Coconut source)

    rects: _coconut.typing.Sequence[Rect] = await mapM(  #431 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(textDrawRect(hta, vta, p, text)) for [p, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)), placed)  #432 (line in Coconut source)
    step = next(filter(lambda n: not _any_overlap(rects[::n]), range(1, len(rects) + 1)), 1)  #434 (line in Coconut source)
    if TYPE_CHECKING:  #435 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(drawTextA(hta, vta, p, text)) for [p, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #435 (line in Coconut source)
    else:  #435 (line in Coconut source)
        @_coconut_tco  #435 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #435 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #435 (line in Coconut source)
            if TYPE_CHECKING:  #435 (line in Coconut source)
                _coconut_match_set_name_p = _coconut.unmatched  #435 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #435 (line in Coconut source)
                p = _coconut.unmatched  #435 (line in Coconut source)
                text = _coconut.unmatched  #435 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #435 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #435 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #435 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, text))', _coconut_match_args, _coconut_match_kwargs)  #435 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_args[0]  #435 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 2)):  #435 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, text))', _coconut_match_args, _coconut_match_kwargs)  #435 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_37[0]  #435 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_37[1]  #435 (line in Coconut source)
            if _coconut_match_kwargs:  #435 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((p, text))', _coconut_match_args, _coconut_match_kwargs)  #435 (line in Coconut source)
            p = _coconut_match_set_name_p  #435 (line in Coconut source)
            text = _coconut_match_set_name_text  #435 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #435 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((p, text))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #435 (line in Coconut source)
            return _coconut_tail_call_of(drawTextA)(hta, vta, p, text)  #435 (line in Coconut source)

    await mapM_((((lambda _coconut_lambda_arg_0: ([(drawTextA(hta, vta, p, text)) for [p, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)), placed[::step])  #435 (line in Coconut source)
    thickness = _by_edge(axis.edge, lambda r: r.end.y - r.start.y, lambda r: r.end.x - r.start.x)  #436 (line in Coconut source)
    return (  #437 (line in Coconut source)
        (pure)(  #441 (line in Coconut source)
        (max)(  #440 (line in Coconut source)
        (map)(thickness, rects),  #439 (line in Coconut source)
        default=0)))  #440 (line in Coconut source)



def _any_overlap(rects: _coconut.typing.Sequence[Rect]) -> bool:  #445 (line in Coconut source)
    return any(starmap(_overlap, zip(rects, rects[1:])))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_overlap)  #445 (line in Coconut source)


def _overlap(a: Rect, b: Rect) -> bool:  #449 (line in Coconut source)
    """Whether two labels touch, or are less than half of one's width apart."""  #450 (line in Coconut source)
    space = (a.end.x - a.start.x) / 2  #451 (line in Coconut source)
    return (  #452 (line in Coconut source)
        a.start.x <= b.end.x + space and b.start.x <= a.end.x + space  #453 (line in Coconut source)
        and a.start.y <= b.end.y and b.start.y <= a.end.y)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_overlap)  #449 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def renderAxisGrid(size: RectSize, axis: AxisT) -> BackendProgram[Unit]:  #458 (line in Coconut source)
    """
    renderAxisGrid :: RectSize -> AxisT z -> BackendProgram ()
    -- lines over the plot
    """  #462 (line in Coconut source)
    place = _mapping(axis, size).place  #463 (line in Coconut source)
    w, h = size  #464 (line in Coconut source)
    line = _by_edge(  #465 (line in Coconut source)
        axis.edge,  #466 (line in Coconut source)
        lambda x: _line(Point(place(x).x, 0), Point(place(x).x, h)),  #467 (line in Coconut source)
        lambda y: _line(Point(0, place(y).y), Point(w, place(y).y)))  #468 (line in Coconut source)
    return _coconut_tail_call_of(withLineStyle)(axis.style.grid_style, mapM_(line, axis.axis.grid))  #470 (line in Coconut source)


# Making axes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAxisGrid)  #458 (line in Coconut source)


_coconut_typevar_X_11 = _coconut.typing.TypeVar("_coconut_typevar_X_11", infer_variance=True)  #476 (line in Coconut source)

@_coconut_tco  #480 (line in Coconut source)
def makeAxis(show_labels: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_X_11]], _coconut.typing.Sequence[str]], values: (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_11], _coconut.typing.Sequence[_coconut_typevar_X_11], _coconut.typing.Sequence[_coconut_typevar_X_11]])) -> AxisData[_coconut_typevar_X_11]:  #476 (line in Coconut source)
    """
    makeAxis :: PlotValue x => ([x] -> [String]) -> ([x], [x], [x]) -> AxisData x
    -- from the values that have labels, ticks, and lines
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(makeAxis_)(toValue, _coconut_partial(fromValue, values[0][0]), show_labels, values)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAxis)  #476 (line in Coconut source)


_coconut_typevar_X_12 = _coconut.typing.TypeVar("_coconut_typevar_X_12", infer_variance=True)  #484 (line in Coconut source)

def makeAxis_(  #484 (line in Coconut source)
    to_value: _coconut.typing.Callable[[_coconut_typevar_X_12], float],  #485 (line in Coconut source)
    from_value: _coconut.typing.Callable[[float], _coconut_typevar_X_12],  #486 (line in Coconut source)
    show_labels: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_X_12]], _coconut.typing.Sequence[str]],  #487 (line in Coconut source)
    values: (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_X_12], _coconut.typing.Sequence[_coconut_typevar_X_12], _coconut.typing.Sequence[_coconut_typevar_X_12]])  #488 (line in Coconut source)
    ) -> AxisData[_coconut_typevar_X_12]:  #489 (line in Coconut source)
    """
    makeAxis' :: Ord x => (x -> Double) -> (Double -> x) -> ([x] -> [String]) -> ([x], [x], [x]) -> AxisData x
    """  #492 (line in Coconut source)
    labelled, ticks, lines = values  #493 (line in Coconut source)
    ends = (min(labelled, key=to_value), max(labelled, key=to_value))  #494 (line in Coconut source)
    texts = show_labels(labelled)  #495 (line in Coconut source)
    if len(texts) != len(labelled):  #496 (line in Coconut source)
        raise ValueError("makeAxis: label function returned the wrong number of labels")  #497 (line in Coconut source)
    return AxisData(  #498 (line in Coconut source)
        _coconut_partial(linMap, to_value, ends),  #499 (line in Coconut source)
        _coconut_partial(invLinMap, from_value, to_value, ends),  #500 (line in Coconut source)
        [(x, 2.0) for x in ticks] + [(x, 5.0) for x in labelled],  #501 (line in Coconut source)
        [list(zip(labelled, texts)),],  #502 (line in Coconut source)
        lines)  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAxis_)  #484 (line in Coconut source)


_coconut_typevar_X_13 = _coconut.typing.TypeVar("_coconut_typevar_X_13", infer_variance=True)  #507 (line in Coconut source)

def linMap(to_value: _coconut.typing.Callable[[_coconut_typevar_X_13], float], ends: (_coconut.typing.Tuple[_coconut_typevar_X_13, _coconut_typevar_X_13]), range_: Range, x: _coconut_typevar_X_13) -> float:  #507 (line in Coconut source)
    """
    linMap :: (a -> Double) -> (a, a) -> Range -> a -> Double
    """  #510 (line in Coconut source)
    v1, v2 = map(to_value, ends)  #511 (line in Coconut source)
    r1, r2 = range_  #512 (line in Coconut source)
    return (r1 + r2) / 2 if v1 == v2 else r1 + (r2 - r1) * (to_value(x) - v1) / (v2 - v1)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linMap)  #507 (line in Coconut source)


_coconut_typevar_X_14 = _coconut.typing.TypeVar("_coconut_typevar_X_14", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #525 (line in Coconut source)
def invLinMap(  #516 (line in Coconut source)
    from_value: _coconut.typing.Callable[[float], _coconut_typevar_X_14],  #517 (line in Coconut source)
    to_value: _coconut.typing.Callable[[_coconut_typevar_X_14], float],  #518 (line in Coconut source)
    ends: (_coconut.typing.Tuple[_coconut_typevar_X_14, _coconut_typevar_X_14]),  #519 (line in Coconut source)
    range_: Range,  #520 (line in Coconut source)
    d: float) -> _coconut_typevar_X_14:  #521 (line in Coconut source)
    """
    invLinMap :: (Double -> a) -> (a -> Double) -> (a, a) -> Range -> Double -> a
    """  #525 (line in Coconut source)
    v1, v2 = map(to_value, ends)  #526 (line in Coconut source)
    r1, r2 = range_  #527 (line in Coconut source)
    return _coconut_tail_call_of(from_value)(v1 if r1 == r2 else v1 + (d - r1) * (v2 - v1) / (r2 - r1))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invLinMap)  #516 (line in Coconut source)


_coconut_typevar_X_15 = _coconut.typing.TypeVar("_coconut_typevar_X_15", infer_variance=True)  #531 (line in Coconut source)

@_coconut_tco  #535 (line in Coconut source)
def vmap(ends: (_coconut.typing.Tuple[_coconut_typevar_X_15, _coconut_typevar_X_15]), range_: Range, x: _coconut_typevar_X_15) -> float:  #531 (line in Coconut source)
    """
    vmap :: PlotValue x => (x, x) -> Range -> x -> Double
    -- where a value goes in a range, if the range's ends are for some values
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(linMap)(toValue, ends, range_, x)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vmap)  #531 (line in Coconut source)


_coconut_typevar_X_16 = _coconut.typing.TypeVar("_coconut_typevar_X_16", infer_variance=True)  #539 (line in Coconut source)

@_coconut_tco  #542 (line in Coconut source)
def invmap(ends: (_coconut.typing.Tuple[_coconut_typevar_X_16, _coconut_typevar_X_16]), range_: Range, d: float) -> _coconut_typevar_X_16:  #539 (line in Coconut source)
    """
    invmap :: PlotValue x => (x, x) -> Range -> Double -> x
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(invLinMap)(_coconut_partial(fromValue, ends[0]), toValue, ends, range_, d)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(invmap)  #539 (line in Coconut source)


__all__ = [  #546 (line in Coconut source)
    "toValue",  #547 (line in Coconut source)
    "fromValue",  #548 (line in Coconut source)
    "AxisFn",  #549 (line in Coconut source)
    "autoAxis",  #550 (line in Coconut source)
    "AxisVisibility",  #551 (line in Coconut source)
    "axis_show_line",  #552 (line in Coconut source)
    "axis_show_ticks",  #553 (line in Coconut source)
    "axis_show_labels",  #554 (line in Coconut source)
    "AxisData",  #555 (line in Coconut source)
    "axis_visibility",  #556 (line in Coconut source)
    "axis_viewport",  #557 (line in Coconut source)
    "axis_tropweiv",  #558 (line in Coconut source)
    "axis_ticks",  #559 (line in Coconut source)
    "axis_labels",  #560 (line in Coconut source)
    "axis_grid",  #561 (line in Coconut source)
    "defaultAxisLineStyle",  #562 (line in Coconut source)
    "defaultGridLineStyle",  #563 (line in Coconut source)
    "AxisStyle",  #564 (line in Coconut source)
    "axis_line_style",  #565 (line in Coconut source)
    "axis_label_style",  #566 (line in Coconut source)
    "axis_grid_style",  #567 (line in Coconut source)
    "axis_label_gap",  #568 (line in Coconut source)
    "AxisT",  #569 (line in Coconut source)
    "axisGridHide",  #570 (line in Coconut source)
    "axisGridAtTicks",  #571 (line in Coconut source)
    "axisGridAtBigTicks",  #572 (line in Coconut source)
    "axisGridAtLabels",  #573 (line in Coconut source)
    "axisLabelsOverride",  #574 (line in Coconut source)
    "axisToRenderable",  #575 (line in Coconut source)
    "axisOverhang",  #576 (line in Coconut source)
    "renderAxisGrid",  #577 (line in Coconut source)
    "makeAxis",  #578 (line in Coconut source)
    "makeAxis_",  #579 (line in Coconut source)
    "linMap",  #580 (line in Coconut source)
    "invLinMap",  #581 (line in Coconut source)
    "vmap",  #582 (line in Coconut source)
    "invmap"]  #583 (line in Coconut source)
