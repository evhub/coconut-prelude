#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb71631fc

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Render/Chrome.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Render.Chrome: what's around the data: axes with their labels, titles, and
legends, and how much room those need.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import maybe  #9 (line in Coconut source)
from prelude.Granite.Color import Color  #10 (line in Coconut source)
from prelude.Granite.Color import Default  #10 (line in Coconut source)
from prelude.Granite.Color import nearestColor  #10 (line in Coconut source)
from prelude.Granite.Color import parseHex  #10 (line in Coconut source)
from prelude.Granite.Internal.Util import estLabelWidthPx  #11 (line in Coconut source)
from prelude.Granite.Internal.Util import truncatePx  #11 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorEnd  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorMiddle  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import AnchorStart  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import Mark  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import MAxisLine  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import MPolyline  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import MRect  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import MText  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import Point  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import Rect  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import Style  #12 (line in Coconut source)
from prelude.Granite.Render.Scene import TextStyle  #12 (line in Coconut source)
from prelude.Granite.Scale import TrainedScale  #26 (line in Coconut source)
from prelude.Granite.Spec import RGB  #27 (line in Coconut source)
from prelude.Granite.Spec import ColorSpec  #27 (line in Coconut source)
from prelude.Granite.Spec import Coord  #27 (line in Coconut source)
from prelude.Granite.Spec import CoordCartesian  #27 (line in Coconut source)
from prelude.Granite.Spec import CoordFlip  #27 (line in Coconut source)
from prelude.Granite.Spec import CoordPolar  #27 (line in Coconut source)
from prelude.Granite.Spec import Hex  #27 (line in Coconut source)
from prelude.Granite.Spec import NamedColor  #27 (line in Coconut source)
from prelude.Granite.Spec import PolarAes  #27 (line in Coconut source)
from prelude.Granite.Spec import PolarCCW  #27 (line in Coconut source)
from prelude.Granite.Spec import PolarCW  #27 (line in Coconut source)
from prelude.Granite.Spec import PolarDir  #27 (line in Coconut source)
from prelude.Granite.Spec import Size  #27 (line in Coconut source)
from prelude.Granite.Spec import SizeChars  #27 (line in Coconut source)
from prelude.Granite.Spec import SizePixels  #27 (line in Coconut source)
from prelude.Granite.Spec import SizeResponsive  #27 (line in Coconut source)
from prelude.Granite.Spec import Theme  #27 (line in Coconut source)
from prelude.Granite.Spec import ThetaX  #27 (line in Coconut source)
from prelude.Granite.Spec import ThetaY  #27 (line in Coconut source)
from prelude.Text.Read import readMaybe  #48 (line in Coconut source)


class PlotBox(_coconut.NamedTuple("PlotBox", [("boxSceneW", 'float'), ("boxSceneH", 'float'), ("boxX", 'float'), ("boxY", 'float'), ("boxW", 'float'), ("boxH", 'float')])):  #51 (line in Coconut source)
    """
    data PlotBox = PlotBox { boxSceneW, boxSceneH, boxX, boxY, boxW, boxH :: Double }
    -- where the data is, in a picture of a size
    """  #62 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('boxSceneW', 'boxSceneH', 'boxX', 'boxY', 'boxW', 'boxH')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        boxSceneW: float  #51 (line in Coconut source)
        boxSceneH: float  #51 (line in Coconut source)
        boxX: float  #51 (line in Coconut source)
        boxY: float  #51 (line in Coconut source)
        boxW: float  #51 (line in Coconut source)
        boxH: float  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (boxSceneW, boxSceneH, boxX, boxY, boxW, boxH,) = _coconut.data_field_getters(6)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    __record_syntax__ = True  #64 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('boxSceneW', 'boxSceneH', 'boxX', 'boxY', 'boxW', 'boxH'))  #64 (line in Coconut source)

if TYPE_CHECKING:  #67 (line in Coconut source)
    def sceneDims(size: Size, theme: Theme) -> (_coconut.typing.Tuple[float, float]):  #67 (line in Coconut source)
        """How many pixels wide and high a chart is."""  #67 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #67 (line in Coconut source)
            if _coconut.isinstance(size, _coconut.unhandled_data_type(SizeChars, 2)[0] or SizeChars) or _coconut.isinstance(size, _coconut.unhandled_data_type(SizePixels, 2)[0] or SizePixels) or _coconut.isinstance(size, _coconut.unhandled_data_type(SizeResponsive, 1)[0] or SizeResponsive):  #67 (line in Coconut source)
                pass  #67 (line in Coconut source)
            else:  #67 (line in Coconut source)
                _coconut.match_must_be_total(size)  #67 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, SizeChars, 'SizeChars', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SizePixels, 'SizePixels', 2)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SizeResponsive, 'SizeResponsive', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        if _coconut.isinstance(size, SizeChars):  #70 (line in Coconut source)
            _coconut_case_w_0 = _coconut.data_fields_tuple(_coconut.fields_of(SizeChars)(size))[0]  #70 (line in Coconut source)
            _coconut_case_h_0 = _coconut.data_fields_tuple(_coconut.fields_of(SizeChars)(size))[1]  #70 (line in Coconut source)
            return (_coconut_case_w_0 * theme.themePxPerChar, _coconut_case_h_0 * theme.themePxPerLine)  #70 (line in Coconut source)
        if _coconut.isinstance(size, SizePixels):  #71 (line in Coconut source)
            _coconut_case_w_1 = _coconut.data_fields_tuple(_coconut.fields_of(SizePixels)(size))[0]  #71 (line in Coconut source)
            _coconut_case_h_1 = _coconut.data_fields_tuple(_coconut.fields_of(SizePixels)(size))[1]  #71 (line in Coconut source)
            return (_coconut_case_w_1, _coconut_case_h_1)  #71 (line in Coconut source)
        if _coconut.isinstance(size, SizeResponsive):  #72 (line in Coconut source)
            ratio = _coconut.data_fields_tuple(_coconut.fields_of(SizeResponsive)(size))[0]  #72 (line in Coconut source)
            return (320 * ratio, 320)  #72 (line in Coconut source)


        raise _coconut.NotImplementedError  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_match_params('1 size, theme', {"size": 'Size', "theme": 'Theme', "return": '(_coconut.typing.Tuple[float, float])'})  #67 (line in Coconut source)
    def sceneDims(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """How many pixels wide and high a chart is."""  #67 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("theme" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #70 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("theme")  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SizeChars if TYPE_CHECKING or _coconut_type(SizeChars) is _coconut_type else _coconut_checkable(SizeChars)):  #70 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, SizeChars, 'SizeChars', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    _coconut_match_set_name_theme = _coconut_match_temp_1  #70 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_2[0]  #70 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_2[1]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #70 (line in Coconut source)
                        _coconut_match_check_0 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, SizeChars, 'SizeChars', 2, ())  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                w = _coconut_match_set_name_w  #70 (line in Coconut source)
                h = _coconut_match_set_name_h  #70 (line in Coconut source)
                theme = _coconut_match_set_name_theme  #70 (line in Coconut source)

                return (w * theme.themePxPerChar, h * theme.themePxPerLine)  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 2:  #71 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, SizePixels if TYPE_CHECKING or _coconut_type(SizePixels) is _coconut_type else _coconut_checkable(SizePixels)):  #71 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, SizePixels, 'SizePixels', 2)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_w = _coconut_match_temp_4[0]  #71 (line in Coconut source)
                        _coconut_match_set_name_h = _coconut_match_temp_4[1]  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #71 (line in Coconut source)
                        _coconut_match_check_0 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, SizePixels, 'SizePixels', 2, ())  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                w = _coconut_match_set_name_w  #71 (line in Coconut source)
                h = _coconut_match_set_name_h  #71 (line in Coconut source)

                return (w, h)  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 2:  #72 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, SizeResponsive if TYPE_CHECKING or _coconut_type(SizeResponsive) is _coconut_type else _coconut_checkable(SizeResponsive)):  #72 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, SizeResponsive, 'SizeResponsive', 1)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #72 (line in Coconut source)
                        _coconut_match_set_name_ratio = _coconut_match_temp_6[0]  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_0 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #72 (line in Coconut source)
                        _coconut_match_check_0 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, SizeResponsive, 'SizeResponsive', 1, ())  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                ratio = _coconut_match_set_name_ratio  #72 (line in Coconut source)

                return (320 * ratio, 320)  #72 (line in Coconut source)



        if not _coconut_match_check_0:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sceneDims', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #67 (line in Coconut source)




class Margins(_coconut.NamedTuple("Margins", [("marHasTitle", 'bool'), ("marHasRightLegend", 'bool'), ("marHasBottomLegend", 'bool'), ("marExtraBottom", 'float'), ("marLeftWanted", 'float')])):  #75 (line in Coconut source)
    """
    data Margins = Margins
      { marHasTitle, marHasRightLegend, marHasBottomLegend :: Bool, marExtraBottom, marLeftWanted :: Double }
    """  #85 (line in Coconut source)

    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('marHasTitle', 'marHasRightLegend', 'marHasBottomLegend', 'marExtraBottom', 'marLeftWanted')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        marHasTitle: bool  #75 (line in Coconut source)
        marHasRightLegend: bool  #75 (line in Coconut source)
        marHasBottomLegend: bool  #75 (line in Coconut source)
        marExtraBottom: float  #75 (line in Coconut source)
        marLeftWanted: float  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (marHasTitle, marHasRightLegend, marHasBottomLegend, marExtraBottom, marLeftWanted,) = _coconut.data_field_getters(5)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    __record_syntax__ = True  #87 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('marHasTitle', 'marHasRightLegend', 'marHasBottomLegend', 'marExtraBottom', 'marLeftWanted'))  #87 (line in Coconut source)

def computePlotBox(size: Size, theme: Theme, m: Margins) -> PlotBox:  #90 (line in Coconut source)
    """
    computePlotBox :: Size -> Theme -> Margins -> PlotBox
    """  #93 (line in Coconut source)
    _coconut_where_scene_w_0, _coconut_where_scene_h_0 = sceneDims(size, theme)  #102 (line in Coconut source)
    _coconut_where_top_0 = theme.themeTitleSize + 20 if m.marHasTitle else 10  #103 (line in Coconut source)
    _coconut_where_bottom_0 = (30 if m.marHasBottomLegend else 0) + max(  #104 (line in Coconut source)
        theme.themeFontSize * 1.8 + 8, m.marExtraBottom)  #105 (line in Coconut source)
    _coconut_where_left_0 = max(theme.themeFontSize * 5, m.marLeftWanted)  #107 (line in Coconut source)


    return PlotBox(  #94 (line in Coconut source)
        _coconut_where_scene_w_0, _coconut_where_scene_h_0, _coconut_where_left_0, _coconut_where_top_0,  #98 (line in Coconut source)
        max(1, _coconut_where_scene_w_0 - _coconut_where_left_0 - _right_margin(m.marHasRightLegend)),  #99 (line in Coconut source)
        max(1, _coconut_where_scene_h_0 - _coconut_where_top_0 - _coconut_where_bottom_0))  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(computePlotBox)  #90 (line in Coconut source)


def _right_margin(legend: bool) -> float:  #110 (line in Coconut source)
    return 120 if legend else 20  #110 (line in Coconut source)


# How the labels below fit


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right_margin)  #110 (line in Coconut source)


class _coconut_union_XPolicy(_coconut.union_base):  #116 (line in Coconut source)
    """What to do with labels that don't all fit: leave some out, or turn them."""  #117 (line in Coconut source)

    __slots__ = ()  #116 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XUpright], _coconut.typing.Type[XThin], _coconut.typing.Type[XRotate]], ...]]'  #116 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XPolicy]]'  #116 (line in Coconut source)
    else:  #116 (line in Coconut source)
        _coconut_union_variants = ('XUpright', 'XThin', 'XRotate')  #116 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_XPolicy = _coconut.class_named(_coconut_py_str('XPolicy'))(_coconut_union_XPolicy)  #116 (line in Coconut source)
class XUpright(_coconut_union_XPolicy, _coconut.collections.namedtuple("XUpright", ()), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ()  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)

class XThin(_coconut_union_XPolicy, _coconut.collections.namedtuple("XThin", ()), _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ()  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)

class XRotate(_coconut_union_XPolicy, _coconut.collections.namedtuple("XRotate", ()), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ()  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)



if TYPE_CHECKING:  #116 (line in Coconut source)
    XPolicy: _coconut.typing.TypeAlias = XUpright | XThin | XRotate  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    _coconut_union_XPolicy.__union_variants__ = (XUpright, XThin, XRotate)  #116 (line in Coconut source)
    _coconut_union_XPolicy.__union__ = _coconut_union_XPolicy  #116 (line in Coconut source)
    XPolicy = _coconut_union_XPolicy  #116 (line in Coconut source)

class _coconut_union_XLabelMode(_coconut.union_base):  #124 (line in Coconut source)
    """What's decided for the whole chart, or by each panel (which turns none)."""  #125 (line in Coconut source)

    __slots__ = ()  #124 (line in Coconut source)
    if TYPE_CHECKING:  #124 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[XFixed], _coconut.typing.Type[XLocalNoRotate]], ...]]'  #124 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_XLabelMode]]'  #124 (line in Coconut source)
    else:  #124 (line in Coconut source)
        _coconut_union_variants = ('XFixed', 'XLocalNoRotate')  #124 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_XLabelMode = _coconut.class_named(_coconut_py_str('XLabelMode'))(_coconut_union_XLabelMode)  #124 (line in Coconut source)
class XFixed(_coconut_union_XLabelMode, _coconut.NamedTuple("XFixed", [("policy", 'XPolicy')]), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('policy',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        policy: XPolicy  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (policy,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('policy',))  #127 (line in Coconut source)
class XLocalNoRotate(_coconut_union_XLabelMode, _coconut.collections.namedtuple("XLocalNoRotate", ()), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ()  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)



#: xModeNoRotate :: XLabelMode
if TYPE_CHECKING:  #124 (line in Coconut source)
    XLabelMode: _coconut.typing.TypeAlias = XFixed | XLocalNoRotate  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    _coconut_union_XLabelMode.__union_variants__ = (XFixed, XLocalNoRotate)  #124 (line in Coconut source)
    _coconut_union_XLabelMode.__union__ = _coconut_union_XLabelMode  #124 (line in Coconut source)
    XLabelMode = _coconut_union_XLabelMode  #124 (line in Coconut source)

xModeNoRotate = XLocalNoRotate()  #132 (line in Coconut source)


def _policy(fontSize: float, room: float, labels: _coconut.typing.Sequence[str]) -> XPolicy:  #135 (line in Coconut source)
    return (XUpright()  #136 (line in Coconut source)
        if _widest(fontSize, labels) <= room  #137 (line in Coconut source)
        else XThin()  #138 (line in Coconut source)
        if all(map(_is_number, labels))  #139 (line in Coconut source)
        else XRotate())  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_policy)  #135 (line in Coconut source)


def _widest(fontSize: float, labels: _coconut.typing.Iterable[str]) -> float:  #144 (line in Coconut source)
    return max(_coconut.map(_coconut_partial(estLabelWidthPx, fontSize), labels), default=0)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_widest)  #144 (line in Coconut source)


def _is_number(label: str) -> bool:  #148 (line in Coconut source)
    return set(label.strip()) <= set("0123456789.eE+-") and bool(  #149 (line in Coconut source)
        readMaybe(label.strip(), float))  #150 (line in Coconut source)


# how long a label that's turned can be, and how much of that is its height
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #148 (line in Coconut source)


_TURNED_LIMIT = 130  #155 (line in Coconut source)
_SIN_45 = math.sqrt(2) / 2  #156 (line in Coconut source)


class AxisLayout(_coconut.NamedTuple("AxisLayout", [("alMode", 'XLabelMode'), ("alExtraBottom", 'float'), ("alLeftWanted", 'float')])):  #159 (line in Coconut source)
    """
    data AxisLayout = AxisLayout { alMode :: XLabelMode, alExtraBottom, alLeftWanted :: Double }
    """  #162 (line in Coconut source)


    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('alMode', 'alExtraBottom', 'alLeftWanted')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        alMode: XLabelMode  #159 (line in Coconut source)
        alExtraBottom: float  #159 (line in Coconut source)
        alLeftWanted: float  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (alMode, alExtraBottom, alLeftWanted,) = _coconut.data_field_getters(3)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('alMode', 'alExtraBottom', 'alLeftWanted'))  #159 (line in Coconut source)

def axisLayout(  #165 (line in Coconut source)
    theme: Theme,  #166 (line in Coconut source)
    size: Size,  #167 (line in Coconut source)
    legend: bool,  #168 (line in Coconut source)
    faceted: bool,  #169 (line in Coconut source)
    bottom: _coconut.typing.Sequence[str],  #170 (line in Coconut source)
    left: _coconut.typing.Sequence[str]  #171 (line in Coconut source)
    ) -> AxisLayout:  #172 (line in Coconut source)
    """
    axisLayout :: Theme -> Size -> Bool -> Bool -> [Text] -> [Text] -> AxisLayout
    -- from the labels below the chart and to the left of it
    """  #176 (line in Coconut source)
    _coconut_where_width_0, _coconut_where___0 = sceneDims(size, theme)  #182 (line in Coconut source)
    _coconut_where_font_0 = theme.themeFontSize  #183 (line in Coconut source)
    _coconut_where_most_0 = 0.42 * _coconut_where_width_0  #184 (line in Coconut source)
    _coconut_where_wanted_0 = min(_coconut_where_most_0, max(_coconut_where_font_0 * 5, _widest(_coconut_where_font_0, left) + 12))  #185 (line in Coconut source)
    _coconut_where_room_0 = max(1, _coconut_where_width_0 - _coconut_where_wanted_0 - _right_margin(legend)) / max(1, len(bottom))  #186 (line in Coconut source)
    _coconut_where_policy_0 = _policy(_coconut_where_font_0, _coconut_where_room_0, bottom)  #187 (line in Coconut source)
    _coconut_where_turned_0 = not faceted and (_coconut.isinstance)(_coconut_where_policy_0, XRotate)  #188 (line in Coconut source)
    _coconut_where_extent_0 = _SIN_45 * min(_widest(_coconut_where_font_0, bottom), _TURNED_LIMIT)  #189 (line in Coconut source)


    # Axes


    return AxisLayout(  #177 (line in Coconut source)
        XLocalNoRotate() if faceted else XFixed(_coconut_where_policy_0), _coconut_where_font_0 + 4 +  #178 (line in Coconut source)
        _coconut_where_extent_0 + 8 if _coconut_where_turned_0 else 0,  #179 (line in Coconut source)
        min(_coconut_where_most_0, max(_coconut_where_wanted_0, _coconut_where_extent_0 if _coconut_where_turned_0 else 0)))  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisLayout)  #165 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def axesMarks(theme: Theme, box: PlotBox, coord: Coord, mode: XLabelMode, xs: TrainedScale, ys: TrainedScale) -> _coconut.typing.Sequence[Mark]:  #195 (line in Coconut source)
        """
    axesMarks :: Theme -> PlotBox -> Coord -> XLabelMode -> TrainedScale -> TrainedScale -> [Mark]
    """  #195 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #195 (line in Coconut source)
            if _coconut.isinstance(coord, _coconut.unhandled_data_type(CoordCartesian, 0)[0] or CoordCartesian) or _coconut.isinstance(coord, _coconut.unhandled_data_type(CoordFlip, 0)[0] or CoordFlip):  #195 (line in Coconut source)
                pass  #195 (line in Coconut source)
            elif _coconut.isinstance(coord, _coconut.unhandled_data_type(CoordPolar, 3)[0] or CoordPolar):  #195 (line in Coconut source)
                _coconut.match_unhandled(coord)  #195 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[0]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ThetaX, 0)[0] or ThetaX) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(ThetaY, 0)[0] or ThetaY):  #195 (line in Coconut source)
                    pass  #195 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(coord)  #195 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, CoordCartesian, 'CoordCartesian', 0)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, CoordFlip, 'CoordFlip', 0)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, CoordPolar, 'CoordPolar', 3)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ThetaX, 'ThetaX', 0)  # type: _coconut_matched_fields  #211 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, CoordPolar, 'CoordPolar', 3)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ThetaY, 'ThetaY', 0)  # type: _coconut_matched_fields  #213 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(CoordCartesian, _coconut.typing.cast(CoordCartesian, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #207 (line in Coconut source)
        if _coconut.is_instance(coord, _coconut_case_instance_0):  #207 (line in Coconut source)
            return _cartesian(theme, box, False, mode, xs, ys)  #208 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CoordFlip, _coconut.typing.cast(CoordFlip, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #209 (line in Coconut source)
        if _coconut.is_instance(coord, _coconut_case_instance_1):  #209 (line in Coconut source)
            return _cartesian(theme, box, True, mode, ys, xs)  #210 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(ThetaX, _coconut.typing.cast(ThetaX, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #211 (line in Coconut source)
        if _coconut.isinstance(coord, CoordPolar) and _coconut.bool():  #211 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[0]  #211 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_2)  #211 (line in Coconut source)
            _coconut_case_start_0 = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[1]  #211 (line in Coconut source)
            _coconut_case_way_0 = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[2]  #211 (line in Coconut source)
            return _polar(theme, box, _coconut_case_start_0, _coconut_case_way_0, xs, ys)  #212 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(ThetaY, _coconut.typing.cast(ThetaY, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #213 (line in Coconut source)
        if _coconut.isinstance(coord, CoordPolar) and _coconut.bool():  #213 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[0]  #213 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_3)  #213 (line in Coconut source)
            _coconut_case_start_1 = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[1]  #213 (line in Coconut source)
            _coconut_case_way_1 = _coconut.data_fields_tuple(_coconut.fields_of(CoordPolar)(coord))[2]  #213 (line in Coconut source)
            return _polar(theme, box, _coconut_case_start_1, _coconut_case_way_1, ys, xs)  #214 (line in Coconut source)


        raise _coconut.NotImplementedError  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('3 theme, box, coord, mode, xs, ys', {"theme": 'Theme', "box": 'PlotBox', "coord": 'Coord', "mode": 'XLabelMode', "xs": 'TrainedScale', "ys": 'TrainedScale', "return": '_coconut.typing.Sequence[Mark]'})  #195 (line in Coconut source)
    def axesMarks(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """
    axesMarks :: Theme -> PlotBox -> Coord -> XLabelMode -> TrainedScale -> TrainedScale -> [Mark]
    """  #195 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #195 (line in Coconut source)
        if not TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_sentinel  #195 (line in Coconut source)
        if not _coconut_match_check_1:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("theme" not in _coconut_match_kwargs) and ("box" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("mode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("ys" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_set_name_theme = _coconut_match_args[0]  #207 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_args[1]  #207 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #207 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("mode")  #207 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("xs")  #207 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("ys")  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, CoordCartesian if TYPE_CHECKING or _coconut_type(CoordCartesian) is _coconut_type else _coconut_checkable(CoordCartesian)):  #207 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_8, CoordCartesian, 'CoordCartesian', 0)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_temp_9  #207 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_10  #207 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_11  #207 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_1 = True  #207 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #207 (line in Coconut source)
                        _coconut_match_check_1 = None  #207 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, CoordCartesian, 'CoordCartesian', 0, ())  #207 (line in Coconut source)
            if _coconut_match_check_1:  #207 (line in Coconut source)
                theme = _coconut_match_set_name_theme  #207 (line in Coconut source)
                box = _coconut_match_set_name_box  #207 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #207 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #207 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #207 (line in Coconut source)

                return _coconut_tail_call_of(_cartesian)(theme, box, False, mode, xs, ys)  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("theme" not in _coconut_match_kwargs) and ("box" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("mode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("ys" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_set_name_theme = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_args[1]  #209 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #209 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("mode")  #209 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("xs")  #209 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("ys")  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, CoordFlip if TYPE_CHECKING or _coconut_type(CoordFlip) is _coconut_type else _coconut_checkable(CoordFlip)):  #209 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_13, CoordFlip, 'CoordFlip', 0)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    _coconut_match_set_name_mode = _coconut_match_temp_14  #209 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_15  #209 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_16  #209 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_1 = True  #209 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #209 (line in Coconut source)
                        _coconut_match_check_1 = None  #209 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, CoordFlip, 'CoordFlip', 0, ())  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                theme = _coconut_match_set_name_theme  #209 (line in Coconut source)
                box = _coconut_match_set_name_box  #209 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #209 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #209 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #209 (line in Coconut source)

                return _coconut_tail_call_of(_cartesian)(theme, box, True, mode, ys, xs)  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            if not TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], CoordPolar if TYPE_CHECKING or _coconut_type(CoordPolar) is _coconut_type else _coconut_checkable(CoordPolar))) if 4 <= _coconut_match_args_len <= 6 else False  #211 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #211 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ("theme" not in _coconut_match_kwargs) and ("box" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("ys" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                    _coconut_match_set_name_theme = _coconut_match_args[0]  #211 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_args[1]  #211 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2]  #211 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("xs")  #211 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("ys")  #211 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, CoordPolar if TYPE_CHECKING or _coconut_type(CoordPolar) is _coconut_type else _coconut_checkable(CoordPolar))):  #211 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_18, CoordPolar, 'CoordPolar', 3)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_19  #211 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_20  #211 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #211 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_7[0]  #211 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_7[1]  #211 (line in Coconut source)
                            _coconut_match_set_name_way = _coconut_match_temp_7[2]  #211 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_21, ThetaX if TYPE_CHECKING or _coconut_type(ThetaX) is _coconut_type else _coconut_checkable(ThetaX)):  #211 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, ThetaX, 'ThetaX', 0)  # type: _coconut_matched_fields  #211 (line in Coconut source)
                                if _coconut_match_temp_22 is not None:  #211 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                                        _coconut_match_check_1 = True  #211 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #211 (line in Coconut source)
                                    _coconut_match_check_1 = None  #211 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_21, ThetaX, 'ThetaX', 0, ())  #211 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #211 (line in Coconut source)
                            _coconut_match_check_1 = None  #211 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_18, CoordPolar, 'CoordPolar', 3, ())  #211 (line in Coconut source)
                if _coconut_match_check_1:  #211 (line in Coconut source)
                    theme = _coconut_match_set_name_theme  #211 (line in Coconut source)
                    box = _coconut_match_set_name_box  #211 (line in Coconut source)
                    start = _coconut_match_set_name_start  #211 (line in Coconut source)
                    way = _coconut_match_set_name_way  #211 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #211 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #211 (line in Coconut source)

                    return _coconut_tail_call_of(_polar)(theme, box, start, way, xs, ys)  #212 (line in Coconut source)

        if not _coconut_match_check_1:  #213 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #213 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
                if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ("theme" not in _coconut_match_kwargs) and ("box" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("ys" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                    _coconut_match_set_name_theme = _coconut_match_args[0]  #213 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_args[1]  #213 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[2]  #213 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("xs")  #213 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("ys")  #213 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_23, CoordPolar if TYPE_CHECKING or _coconut_type(CoordPolar) is _coconut_type else _coconut_checkable(CoordPolar))):  #213 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_23, CoordPolar, 'CoordPolar', 3) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #213 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_24  #213 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_25  #213 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #213 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_26[0]  #213 (line in Coconut source)
                            _coconut_match_set_name_start = _coconut_match_temp_26[1]  #213 (line in Coconut source)
                            _coconut_match_set_name_way = _coconut_match_temp_26[2]  #213 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_27, ThetaY if TYPE_CHECKING or _coconut_type(ThetaY) is _coconut_type else _coconut_checkable(ThetaY)):  #213 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, ThetaY, 'ThetaY', 0)  # type: _coconut_matched_fields  #213 (line in Coconut source)
                                if _coconut_match_temp_28 is not None:  #213 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                                        _coconut_match_check_1 = True  #213 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #213 (line in Coconut source)
                                    _coconut_match_check_1 = None  #213 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_27, ThetaY, 'ThetaY', 0, ())  #213 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #213 (line in Coconut source)
                            _coconut_match_check_1 = None  #213 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_23, CoordPolar, 'CoordPolar', 3, ())  #213 (line in Coconut source)
                if _coconut_match_check_1:  #213 (line in Coconut source)
                    theme = _coconut_match_set_name_theme  #213 (line in Coconut source)
                    box = _coconut_match_set_name_box  #213 (line in Coconut source)
                    start = _coconut_match_set_name_start  #213 (line in Coconut source)
                    way = _coconut_match_set_name_way  #213 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #213 (line in Coconut source)
                    ys = _coconut_match_set_name_ys  #213 (line in Coconut source)

                    return _coconut_tail_call_of(_polar)(theme, box, start, way, ys, xs)  #214 (line in Coconut source)



        if not _coconut_match_check_1:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def axesMarks', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #195 (line in Coconut source)




def _cartesian(  #217 (line in Coconut source)
    theme: Theme,  #218 (line in Coconut source)
    box: PlotBox,  #219 (line in Coconut source)
    flipped: bool,  #220 (line in Coconut source)
    mode: XLabelMode,  #221 (line in Coconut source)
    xs: TrainedScale,  #222 (line in Coconut source)
    ys: TrainedScale) -> _coconut.typing.Sequence[Mark]:  #223 (line in Coconut source)
    _coconut_where_corner_0 = Point(box.boxX, box.boxY + box.boxH)  #231 (line in Coconut source)
    _coconut_where_spine_0 = Style(styleStroke=Just(colorOfSpec(theme.themeAxisColor)))  #232 (line in Coconut source)


    return (  #225 (line in Coconut source)
        MAxisLine(_coconut_where_corner_0, Point(box.boxX + box.boxW, box.boxY + box.boxH), _coconut_where_spine_0),  #226 (line in Coconut source)
        MAxisLine(Point(box.boxX, box.boxY), _coconut_where_corner_0, _coconut_where_spine_0),  #227 (line in Coconut source)
        *_x_labels(theme, box, mode, xs),  #228 (line in Coconut source)
        *_y_labels(theme, box, flipped, ys))  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cartesian)  #217 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _x_labels(  #235 (line in Coconut source)
    theme: Theme,  #236 (line in Coconut source)
    box: PlotBox,  #237 (line in Coconut source)
    mode: XLabelMode,  #238 (line in Coconut source)
    xs: TrainedScale  #239 (line in Coconut source)
    ) -> T.List[Mark]:  #240 (line in Coconut source)
    _coconut_where_font_1 = theme.themeFontSize  #242 (line in Coconut source)
    _coconut_where_labels_0 = [  #243 (line in Coconut source)
        (box.boxX + xs.tsProject(v) * box.boxW, label) for v, label in _shown(xs)]  #244 (line in Coconut source)
    _coconut_where_room_1 = box.boxW / max(1, len(_coconut_where_labels_0))  #246 (line in Coconut source)


    return _coconut_tail_call_of(_placed_labels)(theme, box, _chosen(mode, _coconut_where_font_1, _coconut_where_room_1, _coconut_where_labels_0), _coconut_where_labels_0)  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_x_labels)  #235 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    def _chosen(mode: XLabelMode, font: float, room: float, labels: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]) -> XPolicy:  #249 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #249 (line in Coconut source)
            if _coconut.isinstance(mode, XFixed) or _coconut.isinstance(mode, XLocalNoRotate):  #249 (line in Coconut source)
                pass  #249 (line in Coconut source)
            else:  #249 (line in Coconut source)
                _coconut.match_must_be_total(mode)  #249 (line in Coconut source)
        if _coconut.isinstance(mode, XFixed):  #251 (line in Coconut source)
            policy = mode.policy  #251 (line in Coconut source)
            return policy  #251 (line in Coconut source)
        if _coconut.isinstance(mode, XLocalNoRotate):  #252 (line in Coconut source)
            _coconut_where_policy_1 = _policy(font, room, [label for _, label in labels])  #254 (line in Coconut source)


            return XUpright() if (_coconut.isinstance)(_coconut_where_policy_1, XRotate) else _coconut_where_policy_1  #253 (line in Coconut source)

        raise _coconut.NotImplementedError  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    @_coconut_match_params('1 mode, font, room, labels', {"mode": 'XLabelMode', "font": 'float', "room": 'float', "labels": '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]', "return": 'XPolicy'})  #249 (line in Coconut source)
    def _chosen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        if not _coconut_match_check_2:  #251 (line in Coconut source)
            if _coconut_match_args_len == 4:  #251 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, XFixed):  #251 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is XFixed and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, XFixed, 'XFixed', 1)  #251 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_policy = _coconut_match_temp_30[0]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #251 (line in Coconut source)

                return policy  #251 (line in Coconut source)

        if not _coconut_match_check_2:  #252 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("font" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("room" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("labels" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #252 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("font")  #252 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("room")  #252 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("labels")  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, XLocalNoRotate):  #252 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is XLocalNoRotate and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, XLocalNoRotate, 'XLocalNoRotate', 0)  #252 (line in Coconut source)
                    _coconut_match_set_name_font = _coconut_match_temp_32  #252 (line in Coconut source)
                    _coconut_match_set_name_room = _coconut_match_temp_33  #252 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_34  #252 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_2 = True  #252 (line in Coconut source)
            if _coconut_match_check_2:  #252 (line in Coconut source)
                font = _coconut_match_set_name_font  #252 (line in Coconut source)
                room = _coconut_match_set_name_room  #252 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #252 (line in Coconut source)

                _coconut_where_policy_1 = _policy(font, room, [label for _, label in labels])  #254 (line in Coconut source)


                return XUpright() if (_coconut.isinstance)(_coconut_where_policy_1, XRotate) else _coconut_where_policy_1  #253 (line in Coconut source)


        if _coconut_match_check_2 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chosen', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




if TYPE_CHECKING:  #257 (line in Coconut source)
    def _placed_labels(theme: Theme, box: PlotBox, policy: XPolicy, labels: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]) -> T.List[Mark]:  #257 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #257 (line in Coconut source)
            if _coconut.isinstance(policy, XUpright) or _coconut.isinstance(policy, XThin) or _coconut.isinstance(policy, XRotate):  #257 (line in Coconut source)
                pass  #257 (line in Coconut source)
            else:  #257 (line in Coconut source)
                _coconut.match_must_be_total(policy)  #257 (line in Coconut source)
        if _coconut.isinstance(policy, XUpright):  #264 (line in Coconut source)
            return (list)(_coconut.map(_coconut_partial(_below, theme, box, False, box.boxW / max(1, len(labels))), labels))  #265 (line in Coconut source)
        if _coconut.isinstance(policy, XThin):  #266 (line in Coconut source)
            _coconut_where_kept_0 = _thinned(  #271 (line in Coconut source)
                len(labels),  #272 (line in Coconut source)
                _widest(theme.themeFontSize, [label for _, label in labels]),  #273 (line in Coconut source)
                box.boxW)  #274 (line in Coconut source)
            return [  #267 (line in Coconut source)
                _below(theme, box, False, box.boxW / max(1, len(_coconut_where_kept_0)), labels[i])  #268 (line in Coconut source)
                for i in _coconut_where_kept_0]  #269 (line in Coconut source)

        if _coconut.isinstance(policy, XRotate):  #276 (line in Coconut source)
            return (list)(_coconut.map(_coconut_partial(_below, theme, box, True, _TURNED_LIMIT), labels))  #277 (line in Coconut source)


        raise _coconut.NotImplementedError  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    @_coconut_match_params('3 theme, box, policy, labels', {"theme": 'Theme', "box": 'PlotBox', "policy": 'XPolicy', "labels": '_coconut.typing.Sequence[(_coconut.typing.Tuple[float, str])]', "return": 'T.List[Mark]'})  #257 (line in Coconut source)
    def _placed_labels(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #257 (line in Coconut source)
        if not _coconut_match_check_3:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #264 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("theme" not in _coconut_match_kwargs) and ("box" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("labels" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                _coconut_match_set_name_theme = _coconut_match_args[0]  #264 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_args[1]  #264 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2]  #264 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("labels")  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, XUpright):  #264 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is XUpright and _coconut.len(_coconut_match_temp_36) == 0 else _coconut_match_data_fields(_coconut_match_temp_36, XUpright, 'XUpright', 0)  #264 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_37  #264 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_3 = True  #264 (line in Coconut source)
            if _coconut_match_check_3:  #264 (line in Coconut source)
                theme = _coconut_match_set_name_theme  #264 (line in Coconut source)
                box = _coconut_match_set_name_box  #264 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #264 (line in Coconut source)

                return (list)(_coconut.map(_coconut_partial(_below, theme, box, False, box.boxW / max(1, len(labels))), labels))  #265 (line in Coconut source)

        if not _coconut_match_check_3:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #266 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("theme" not in _coconut_match_kwargs) and ("box" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("labels" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_set_name_theme = _coconut_match_args[0]  #266 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_args[1]  #266 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2]  #266 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("labels")  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, XThin):  #266 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is XThin and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, XThin, 'XThin', 0)  #266 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_40  #266 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_3 = True  #266 (line in Coconut source)
            if _coconut_match_check_3:  #266 (line in Coconut source)
                theme = _coconut_match_set_name_theme  #266 (line in Coconut source)
                box = _coconut_match_set_name_box  #266 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #266 (line in Coconut source)

                _coconut_where_kept_0 = _thinned(  #271 (line in Coconut source)
                    len(labels),  #272 (line in Coconut source)
                    _widest(theme.themeFontSize, [label for _, label in labels]),  #273 (line in Coconut source)
                    box.boxW)  #274 (line in Coconut source)
                return [_below(theme, box, False, box.boxW / max(1, len(_coconut_where_kept_0)), labels[i])  #268 (line in Coconut source)
                    for i in _coconut_where_kept_0]  #269 (line in Coconut source)


        if not _coconut_match_check_3:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("theme" not in _coconut_match_kwargs) and ("box" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("labels" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_set_name_theme = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_set_name_box = _coconut_match_args[1]  #276 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2]  #276 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("labels")  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, XRotate):  #276 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is XRotate and _coconut.len(_coconut_match_temp_42) == 0 else _coconut_match_data_fields(_coconut_match_temp_42, XRotate, 'XRotate', 0)  #276 (line in Coconut source)
                    _coconut_match_set_name_labels = _coconut_match_temp_43  #276 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_3 = True  #276 (line in Coconut source)
            if _coconut_match_check_3:  #276 (line in Coconut source)
                theme = _coconut_match_set_name_theme  #276 (line in Coconut source)
                box = _coconut_match_set_name_box  #276 (line in Coconut source)
                labels = _coconut_match_set_name_labels  #276 (line in Coconut source)

                return (list)(_coconut.map(_coconut_partial(_below, theme, box, True, _TURNED_LIMIT), labels))  #277 (line in Coconut source)



        if _coconut_match_check_3 is False:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _placed_labels', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)




@_coconut_tco  #280 (line in Coconut source)
def _below(  #280 (line in Coconut source)
    theme: Theme,  #281 (line in Coconut source)
    box: PlotBox,  #282 (line in Coconut source)
    turned: bool,  #283 (line in Coconut source)
    room: float,  #284 (line in Coconut source)
    label: (_coconut.typing.Tuple[float, str])  #285 (line in Coconut source)
    ) -> Mark:  #286 (line in Coconut source)
    _coconut_where_text_0, _coconut_where_title_0 = truncatePx(theme.themeFontSize, room, label[1])  #298 (line in Coconut source)


    return _coconut_tail_call_of(MText)(  #287 (line in Coconut source)
        Point(label[0], box.boxY + box.boxH + theme.themeFontSize + 4),  #288 (line in Coconut source)
        _coconut_where_text_0,  #289 (line in Coconut source)
        TextStyle(  #290 (line in Coconut source)
            colorOfSpec(theme.themeTextColor),  #291 (line in Coconut source)
            theme.themeFontSize,  #292 (line in Coconut source)
            AnchorEnd() if turned else AnchorMiddle(),  #293 (line in Coconut source)
            -45 if turned else 0, _coconut_where_title_0))  #294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_below)  #280 (line in Coconut source)


def _thinned(n: int, widest: float, width: float) -> T.List[int]:  #301 (line in Coconut source)
    """Which labels to leave, evenly."""  #302 (line in Coconut source)
    _coconut_where_fit_0 = max(2, min(n, math.floor(width / max(1, widest))))  #308 (line in Coconut source)


    return (  #303 (line in Coconut source)
        list(range(n))  #304 (line in Coconut source)
        if n <= 2  #305 (line in Coconut source)
        else list(dict.fromkeys((round(j * (n - 1) / (_coconut_where_fit_0 - 1)) for j in range(_coconut_where_fit_0)))))  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_thinned)  #301 (line in Coconut source)


def _y_labels(  #311 (line in Coconut source)
    theme: Theme,  #312 (line in Coconut source)
    box: PlotBox,  #313 (line in Coconut source)
    flipped: bool,  #314 (line in Coconut source)
    ys: TrainedScale  #315 (line in Coconut source)
    ) -> T.List[Mark]:  #316 (line in Coconut source)
    _coconut_where_top_1 = box.boxY  #337 (line in Coconut source)


    return [  #317 (line in Coconut source)
        MText(  #318 (line in Coconut source)
            Point(  #319 (line in Coconut source)
                box.boxX - 6, (  #320 (line in Coconut source)
                    _coconut_where_top_1 + part if flipped else _coconut_where_top_1 + box.boxH - part  #322 (line in Coconut source)
                ) + theme.themeFontSize / 3),  #323 (line in Coconut source)
            text,  #325 (line in Coconut source)
            TextStyle(  #326 (line in Coconut source)
                textFill=colorOfSpec(theme.themeTextColor),  #327 (line in Coconut source)
                textSize=theme.themeFontSize,  #328 (line in Coconut source)
                textAnchor=AnchorEnd(),  #329 (line in Coconut source)
                textTitle=title))  #330 (line in Coconut source)
        for v, label in _shown(ys)  #333 (line in Coconut source)
        for part in [ys.tsProject(v) * box.boxH,]  #334 (line in Coconut source)
        for text, title in [truncatePx(theme.themeFontSize, box.boxX - 10, label),]]  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_y_labels)  #311 (line in Coconut source)


if TYPE_CHECKING:  #340 (line in Coconut source)
    def polarPlace(aes: PolarAes, start: float, way: PolarDir, box: PlotBox, xs: TrainedScale, ys: TrainedScale) -> (_coconut.typing.Callable[[float, float], Point]):  #340 (line in Coconut source)
        """Where data is in polar coordinates: a function of the angle's and the radius's values."""  #340 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #340 (line in Coconut source)
            if _coconut.isinstance(aes, _coconut.unhandled_data_type(ThetaX, 0)[0] or ThetaX) or _coconut.isinstance(aes, _coconut.unhandled_data_type(ThetaY, 0)[0] or ThetaY):  #340 (line in Coconut source)
                pass  #340 (line in Coconut source)
            else:  #340 (line in Coconut source)
                _coconut.match_must_be_total(aes)  #340 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ThetaX, 'ThetaX', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ThetaY, 'ThetaY', 0)  # type: _coconut_matched_fields  #354 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(ThetaX, _coconut.typing.cast(ThetaX, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #350 (line in Coconut source)
        if _coconut.is_instance(aes, _coconut_case_instance_4):  #350 (line in Coconut source)
            return lambda x, y: _at_angle(  #351 (line in Coconut source)
                box, _angle(start, way, xs, x), ys.tsProject(y) * _radius(box))  #352 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(ThetaY, _coconut.typing.cast(ThetaY, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #354 (line in Coconut source)
        if _coconut.is_instance(aes, _coconut_case_instance_5):  #354 (line in Coconut source)
            return lambda x, y: _at_angle(  #355 (line in Coconut source)
                box, _angle(start, way, ys, y), xs.tsProject(x) * _radius(box))  #356 (line in Coconut source)


        raise _coconut.NotImplementedError  #340 (line in Coconut source)
else:  #340 (line in Coconut source)
    @_coconut_match_params('1 aes, start, way, box, xs, ys', {"aes": 'PolarAes', "start": 'float', "way": 'PolarDir', "box": 'PlotBox', "xs": 'TrainedScale', "ys": 'TrainedScale', "return": '(_coconut.typing.Callable[[float, float], Point])'})  #340 (line in Coconut source)
    def polarPlace(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #340 (line in Coconut source)
        """Where data is in polar coordinates: a function of the angle's and the radius's values."""  #340 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #340 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #340 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #340 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #340 (line in Coconut source)
        if not _coconut_match_check_4:  #350 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("way" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("box" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("ys" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #350 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #350 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("way")  #350 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("box")  #350 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("xs")  #350 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("ys")  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, ThetaX if TYPE_CHECKING or _coconut_type(ThetaX) is _coconut_type else _coconut_checkable(ThetaX)):  #350 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_45, ThetaX, 'ThetaX', 0)  # type: _coconut_matched_fields  #350 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_46  #350 (line in Coconut source)
                    _coconut_match_set_name_way = _coconut_match_temp_47  #350 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_temp_48  #350 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_49  #350 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_50  #350 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_4 = True  #350 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #350 (line in Coconut source)
                        _coconut_match_check_4 = None  #350 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_45, ThetaX, 'ThetaX', 0, ())  #350 (line in Coconut source)
            if _coconut_match_check_4:  #350 (line in Coconut source)
                start = _coconut_match_set_name_start  #350 (line in Coconut source)
                way = _coconut_match_set_name_way  #350 (line in Coconut source)
                box = _coconut_match_set_name_box  #350 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #350 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #350 (line in Coconut source)

                return lambda x, y: _at_angle(  #351 (line in Coconut source)
                    box, _angle(start, way, xs, x), ys.tsProject(y) * _radius(box))  #352 (line in Coconut source)

        if not _coconut_match_check_4:  #354 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #354 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("way" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("box" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("ys" in _coconut_match_kwargs)):  #354 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #354 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #354 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("way")  #354 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("box")  #354 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("xs")  #354 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("ys")  #354 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, ThetaY if TYPE_CHECKING or _coconut_type(ThetaY) is _coconut_type else _coconut_checkable(ThetaY)):  #354 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_52, ThetaY, 'ThetaY', 0)  # type: _coconut_matched_fields  #354 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_53  #354 (line in Coconut source)
                    _coconut_match_set_name_way = _coconut_match_temp_54  #354 (line in Coconut source)
                    _coconut_match_set_name_box = _coconut_match_temp_55  #354 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_56  #354 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_57  #354 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #354 (line in Coconut source)
                        if not _coconut_match_kwargs:  #354 (line in Coconut source)
                            _coconut_match_check_4 = True  #354 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #354 (line in Coconut source)
                        _coconut_match_check_4 = None  #354 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_52, ThetaY, 'ThetaY', 0, ())  #354 (line in Coconut source)
            if _coconut_match_check_4:  #354 (line in Coconut source)
                start = _coconut_match_set_name_start  #354 (line in Coconut source)
                way = _coconut_match_set_name_way  #354 (line in Coconut source)
                box = _coconut_match_set_name_box  #354 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #354 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #354 (line in Coconut source)

                return lambda x, y: _at_angle(  #355 (line in Coconut source)
                    box, _angle(start, way, ys, y), xs.tsProject(x) * _radius(box))  #356 (line in Coconut source)



        if not _coconut_match_check_4:  #340 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def polarPlace', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #340 (line in Coconut source)




def _radius(box: PlotBox) -> float:  #360 (line in Coconut source)
    return min(box.boxW, box.boxH) / 2  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_radius)  #360 (line in Coconut source)


if TYPE_CHECKING:  #363 (line in Coconut source)
    def _angle(start: float, way: PolarDir, scale: TrainedScale, v: float) -> float:  #363 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #363 (line in Coconut source)
            if _coconut.isinstance(way, _coconut.unhandled_data_type(PolarCW, 0)[0] or PolarCW) or _coconut.isinstance(way, _coconut.unhandled_data_type(PolarCCW, 0)[0] or PolarCCW):  #363 (line in Coconut source)
                pass  #363 (line in Coconut source)
            else:  #363 (line in Coconut source)
                _coconut.match_must_be_total(way)  #363 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, PolarCW, 'PolarCW', 0)  # type: _coconut_matched_fields  #365 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, PolarCCW, 'PolarCCW', 0)  # type: _coconut_matched_fields  #366 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(PolarCW, _coconut.typing.cast(PolarCW, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #365 (line in Coconut source)
        if _coconut.is_instance(way, _coconut_case_instance_6):  #365 (line in Coconut source)
            return start + scale.tsProject(v) * 2 * math.pi  #365 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(PolarCCW, _coconut.typing.cast(PolarCCW, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #366 (line in Coconut source)
        if _coconut.is_instance(way, _coconut_case_instance_7):  #366 (line in Coconut source)
            return start - scale.tsProject(v) * 2 * math.pi  #366 (line in Coconut source)


        raise _coconut.NotImplementedError  #363 (line in Coconut source)
else:  #363 (line in Coconut source)
    @_coconut_match_params('2 start, way, scale, v', {"start": 'float', "way": 'PolarDir', "scale": 'TrainedScale', "v": 'float', "return": 'float'})  #363 (line in Coconut source)
    def _angle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #363 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #363 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #363 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #363 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #363 (line in Coconut source)
        if not _coconut_match_check_5:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #365 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("start" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("scale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #365 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1]  #365 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("scale")  #365 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #365 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, PolarCW if TYPE_CHECKING or _coconut_type(PolarCW) is _coconut_type else _coconut_checkable(PolarCW)):  #365 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_59, PolarCW, 'PolarCW', 0)  # type: _coconut_matched_fields  #365 (line in Coconut source)
                    _coconut_match_set_name_scale = _coconut_match_temp_60  #365 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_61  #365 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #365 (line in Coconut source)
                        if not _coconut_match_kwargs:  #365 (line in Coconut source)
                            _coconut_match_check_5 = True  #365 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #365 (line in Coconut source)
                        _coconut_match_check_5 = None  #365 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_59, PolarCW, 'PolarCW', 0, ())  #365 (line in Coconut source)
            if _coconut_match_check_5:  #365 (line in Coconut source)
                start = _coconut_match_set_name_start  #365 (line in Coconut source)
                scale = _coconut_match_set_name_scale  #365 (line in Coconut source)
                v = _coconut_match_set_name_v  #365 (line in Coconut source)

                return start + scale.tsProject(v) * 2 * math.pi  #365 (line in Coconut source)

        if not _coconut_match_check_5:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #366 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("start" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("scale" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #366 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[0]  #366 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1]  #366 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("scale")  #366 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, PolarCCW if TYPE_CHECKING or _coconut_type(PolarCCW) is _coconut_type else _coconut_checkable(PolarCCW)):  #366 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_63, PolarCCW, 'PolarCCW', 0)  # type: _coconut_matched_fields  #366 (line in Coconut source)
                    _coconut_match_set_name_scale = _coconut_match_temp_64  #366 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_65  #366 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_5 = True  #366 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #366 (line in Coconut source)
                        _coconut_match_check_5 = None  #366 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_63, PolarCCW, 'PolarCCW', 0, ())  #366 (line in Coconut source)
            if _coconut_match_check_5:  #366 (line in Coconut source)
                start = _coconut_match_set_name_start  #366 (line in Coconut source)
                scale = _coconut_match_set_name_scale  #366 (line in Coconut source)
                v = _coconut_match_set_name_v  #366 (line in Coconut source)

                return start - scale.tsProject(v) * 2 * math.pi  #366 (line in Coconut source)



        if not _coconut_match_check_5:  #363 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _angle', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #363 (line in Coconut source)




@_coconut_tco  #369 (line in Coconut source)
def _at_angle(  #369 (line in Coconut source)
    box: PlotBox,  #370 (line in Coconut source)
    angle: float,  #371 (line in Coconut source)
    r: float,  #372 (line in Coconut source)
    dx: float=0,  #373 (line in Coconut source)
    dy: float=0  #374 (line in Coconut source)
    ) -> Point:  #375 (line in Coconut source)
    return _coconut_tail_call_of(Point)(  #376 (line in Coconut source)
        box.boxX + box.boxW / 2 + r * math.cos(angle) + dx,  #377 (line in Coconut source)
        box.boxY + box.boxH / 2 + r * math.sin(angle) + dy)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_angle)  #369 (line in Coconut source)


def _polar(  #382 (line in Coconut source)
    theme: Theme,  #383 (line in Coconut source)
    box: PlotBox,  #384 (line in Coconut source)
    start: float,  #385 (line in Coconut source)
    way: PolarDir,  #386 (line in Coconut source)
    angles: TrainedScale,  #387 (line in Coconut source)
    radii: TrainedScale) -> _coconut.typing.Sequence[Mark]:  #388 (line in Coconut source)
    _coconut_where_grid_0 = Style(  #409 (line in Coconut source)
        styleStroke=Just(colorOfSpec(theme.themeGridColor)), styleStrokeWidth=0.5)  #410 (line in Coconut source)
    _coconut_where_text_1 = TextStyle(colorOfSpec(theme.themeTextColor), theme.themeFontSize)  #412 (line in Coconut source)
    _coconut_where_rings_0 = [  #413 (line in Coconut source)
        (radii.tsProject(v) * _radius(box), label)  #414 (line in Coconut source)
        for v, label in _shown(radii)  #415 (line in Coconut source)
        if radii.tsProject(v) > 1e-6]  #416 (line in Coconut source)
    _coconut_where_spokes_0 = [(_angle(start, way, angles, v), label) for v, label in _shown(angles)]  #418 (line in Coconut source)


    return (  #390 (line in Coconut source)
        *(_ring(box, r, _coconut_where_grid_0) for r, _ in _coconut_where_rings_0), *(  #391 (line in Coconut source)
            MPolyline([_at_angle(box, 0, 0), _at_angle(box, a, _radius(box))], _coconut_where_grid_0)  #393 (line in Coconut source)
            for a, _ in _coconut_where_spokes_0),  #394 (line in Coconut source)
        _ring(  #396 (line in Coconut source)
            box, _radius(box), Style(styleStroke=Just(colorOfSpec(theme.themeAxisColor)))), *(  #397 (line in Coconut source)
            MText(  #400 (line in Coconut source)
                _at_angle(box, a, _radius(box) + 10, 0, theme.themeFontSize / 3),  #401 (line in Coconut source)
                label,  #402 (line in Coconut source)
                _coconut_where_text_1._replace(textAnchor=AnchorMiddle()))  #403 (line in Coconut source)
            for a, label in _coconut_where_spokes_0),  #405 (line in Coconut source)
        *(MText(_at_angle(box, start, r, 3, -2), label, _coconut_where_text_1) for r, label in _coconut_where_rings_0))  #407 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_polar)  #382 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def _ring(box: PlotBox, r: float, sty: Style) -> Mark:  #421 (line in Coconut source)
    return _coconut_tail_call_of(MPolyline)([_at_angle(box, i / 64 * 2 * math.pi, r) for i in range(65)], sty)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ring)  #421 (line in Coconut source)


def _shown(scale: TrainedScale) -> T.List[(_coconut.typing.Tuple[float, str])]:  #425 (line in Coconut source)
    """The ticks of an axis, with their labels, without those beyond its ends."""  #426 (line in Coconut source)
    return [  #427 (line in Coconut source)
        (v, label)  #428 (line in Coconut source)
        for v, label in zip(scale.tsBreaks, scale.tsLabels)  #429 (line in Coconut source)
        if scale.tsDomain[0] - 1e-9 <= v <= scale.tsDomain[1] + 1e-9]  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #425 (line in Coconut source)


def domainLabels(scale: TrainedScale) -> T.List[str]:  #434 (line in Coconut source)
    """
    domainLabels :: TrainedScale -> [Text]
    """  #437 (line in Coconut source)
    return [label for _, label in _shown(scale)]  #438 (line in Coconut source)


# Titles and legends


if not TYPE_CHECKING: _coconut_lazy_annotate_def(domainLabels)  #434 (line in Coconut source)


def titleMarks(theme: Theme, box: PlotBox, title: Maybe[str]) -> _coconut.typing.Sequence[Mark]:  #444 (line in Coconut source)
    """
    titleMarks :: Theme -> PlotBox -> Maybe Text -> [Mark]
    """  #447 (line in Coconut source)
    return [  #448 (line in Coconut source)
        MText(  #449 (line in Coconut source)
            Point(box.boxX + box.boxW / 2, box.boxY - 8),  #450 (line in Coconut source)
            text,  #451 (line in Coconut source)
            TextStyle(  #452 (line in Coconut source)
                colorOfSpec(theme.themeTextColor), theme.themeTitleSize, AnchorMiddle()))  #453 (line in Coconut source)
        for text in [maybe("", ident, title),]  #456 (line in Coconut source)
        if text]  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(titleMarks)  #444 (line in Coconut source)


def legendMarks(theme: Theme, box: PlotBox, entries: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, ColorSpec])]) -> _coconut.typing.Sequence[Mark]:  #461 (line in Coconut source)
    """
    legendMarks :: Theme -> PlotBox -> [(Text, ColorSpec)] -> [Mark]
    """  #464 (line in Coconut source)
    return [  #465 (line in Coconut source)
        mark  #466 (line in Coconut source)
        for i, (name, color) in enumerate(entries)  #467 (line in Coconut source)
        for x in [box.boxX + box.boxW + 15,]  #468 (line in Coconut source)
        for y in [box.boxY + 5 + i * (theme.themeFontSize + 6),]  #469 (line in Coconut source)
        for mark in (  #470 (line in Coconut source)
            MRect(Rect(x, y, 12, 12), Style(styleFill=Just(exactColor(color)))),  #471 (line in Coconut source)
            MText(  #472 (line in Coconut source)
                Point(x + 16, y + theme.themeFontSize - 1),  #473 (line in Coconut source)
                name,  #474 (line in Coconut source)
                TextStyle(  #475 (line in Coconut source)
                    colorOfSpec(theme.themeTextColor), theme.themeFontSize, AnchorStart())))]  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(legendMarks)  #461 (line in Coconut source)


if not TYPE_CHECKING:  #486 (line in Coconut source)
    def _coconut_match_default_0():  #486 (line in Coconut source)
        return Default  #486 (line in Coconut source)
if not TYPE_CHECKING:  #487 (line in Coconut source)
    def _coconut_match_default_1():  #487 (line in Coconut source)
        return Default  #487 (line in Coconut source)
if not TYPE_CHECKING:  #488 (line in Coconut source)
    def _coconut_match_default_2():  #488 (line in Coconut source)
        return Default  #488 (line in Coconut source)
if TYPE_CHECKING:  #483 (line in Coconut source)
    @_coconut_tco  #483 (line in Coconut source)
    def exactColor(spec: ColorSpec, default: Color=_coconut.typing.cast(_coconut.typing.Any, ...)) -> Color:  #483 (line in Coconut source)
        """The color that's meant."""  #483 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #483 (line in Coconut source)
            if _coconut.isinstance(spec, _coconut.unhandled_data_type(NamedColor, 1)[0] or NamedColor) or _coconut.isinstance(spec, _coconut.unhandled_data_type(RGB, 3)[0] or RGB) or _coconut.isinstance(spec, _coconut.unhandled_data_type(Hex, 1)[0] or Hex):  #483 (line in Coconut source)
                pass  #483 (line in Coconut source)
            else:  #483 (line in Coconut source)
                _coconut.match_must_be_total(spec)  #483 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, NamedColor, 'NamedColor', 1)  # type: _coconut_matched_fields  #486 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, RGB, 'RGB', 3)  # type: _coconut_matched_fields  #487 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Hex, 'Hex', 1)  # type: _coconut_matched_fields  #488 (line in Coconut source)
        if _coconut.isinstance(spec, NamedColor):  #486 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(NamedColor)(spec))[0]  #486 (line in Coconut source)
            return c  #486 (line in Coconut source)
        if _coconut.isinstance(spec, RGB):  #487 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(RGB)(spec))[0]  #487 (line in Coconut source)
            g = _coconut.data_fields_tuple(_coconut.fields_of(RGB)(spec))[1]  #487 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(RGB)(spec))[2]  #487 (line in Coconut source)
            return Color(r, g, b)  #487 (line in Coconut source)
        if _coconut.isinstance(spec, Hex):  #488 (line in Coconut source)
            digits = _coconut.data_fields_tuple(_coconut.fields_of(Hex)(spec))[0]  #488 (line in Coconut source)
            return maybe(default, ident, parseHex(digits))  #488 (line in Coconut source)


        raise _coconut.NotImplementedError  #483 (line in Coconut source)
else:  #483 (line in Coconut source)
    @_coconut_tco  #483 (line in Coconut source)
    @_coconut_match_params('1 spec, default=...', {"spec": 'ColorSpec', "default": 'Color', "return": 'Color'})  #483 (line in Coconut source)
    def exactColor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #483 (line in Coconut source)
        """The color that's meant."""  #483 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #483 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #483 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #483 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #483 (line in Coconut source)
        if not _coconut_match_check_6:  #486 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #486 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "default" in _coconut_match_kwargs)):  #486 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #486 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default") if "default" in _coconut_match_kwargs else _coconut_sentinel  #486 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, NamedColor if TYPE_CHECKING or _coconut_type(NamedColor) is _coconut_type else _coconut_checkable(NamedColor)):  #486 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_67, NamedColor, 'NamedColor', 1)  # type: _coconut_matched_fields  #486 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #486 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_69[0]  #486 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_68 is _coconut_sentinel:  #486 (line in Coconut source)
                            _coconut_match_temp_68 = _coconut_match_default_0()  #486 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_68  #486 (line in Coconut source)
                        if not _coconut_match_kwargs:  #486 (line in Coconut source)
                            _coconut_match_check_6 = True  #486 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #486 (line in Coconut source)
                        _coconut_match_check_6 = None  #486 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_67, NamedColor, 'NamedColor', 1, ())  #486 (line in Coconut source)
            if _coconut_match_check_6:  #486 (line in Coconut source)
                c = _coconut_match_set_name_c  #486 (line in Coconut source)
                default = _coconut_match_set_name_default  #486 (line in Coconut source)

                return c  #486 (line in Coconut source)

        if not _coconut_match_check_6:  #487 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #487 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "default" in _coconut_match_kwargs)):  #487 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #487 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default") if "default" in _coconut_match_kwargs else _coconut_sentinel  #487 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, RGB if TYPE_CHECKING or _coconut_type(RGB) is _coconut_type else _coconut_checkable(RGB)):  #487 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_70, RGB, 'RGB', 3)  # type: _coconut_matched_fields  #487 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #487 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_72[0]  #487 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_72[1]  #487 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_72[2]  #487 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_71 is _coconut_sentinel:  #487 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut_match_default_1()  #487 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_71  #487 (line in Coconut source)
                        if not _coconut_match_kwargs:  #487 (line in Coconut source)
                            _coconut_match_check_6 = True  #487 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_72 is None:  #487 (line in Coconut source)
                        _coconut_match_check_6 = None  #487 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_70, RGB, 'RGB', 3, ())  #487 (line in Coconut source)
            if _coconut_match_check_6:  #487 (line in Coconut source)
                r = _coconut_match_set_name_r  #487 (line in Coconut source)
                g = _coconut_match_set_name_g  #487 (line in Coconut source)
                b = _coconut_match_set_name_b  #487 (line in Coconut source)
                default = _coconut_match_set_name_default  #487 (line in Coconut source)

                return _coconut_tail_call_of(Color)(r, g, b)  #487 (line in Coconut source)

        if not _coconut_match_check_6:  #488 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #488 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "default" in _coconut_match_kwargs)):  #488 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0]  #488 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default") if "default" in _coconut_match_kwargs else _coconut_sentinel  #488 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, Hex if TYPE_CHECKING or _coconut_type(Hex) is _coconut_type else _coconut_checkable(Hex)):  #488 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_73, Hex, 'Hex', 1)  # type: _coconut_matched_fields  #488 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #488 (line in Coconut source)
                        _coconut_match_set_name_digits = _coconut_match_temp_75[0]  #488 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_match_temp_74 is _coconut_sentinel:  #488 (line in Coconut source)
                            _coconut_match_temp_74 = _coconut_match_default_2()  #488 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_74  #488 (line in Coconut source)
                        if not _coconut_match_kwargs:  #488 (line in Coconut source)
                            _coconut_match_check_6 = True  #488 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_75 is None:  #488 (line in Coconut source)
                        _coconut_match_check_6 = None  #488 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_73, Hex, 'Hex', 1, ())  #488 (line in Coconut source)
            if _coconut_match_check_6:  #488 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #488 (line in Coconut source)
                default = _coconut_match_set_name_default  #488 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(default, ident, parseHex(digits))  #488 (line in Coconut source)



        if not _coconut_match_check_6:  #483 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def exactColor', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_4)  #483 (line in Coconut source)




if TYPE_CHECKING:  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    def colorOfSpec(spec: ColorSpec) -> Color:  #491 (line in Coconut source)
        """One of a terminal's colors, for what's around the data."""  #491 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #491 (line in Coconut source)
            if _coconut.isinstance(spec, _coconut.unhandled_data_type(NamedColor, 1)[0] or NamedColor) or _coconut.isinstance(spec, _coconut.unhandled_data_type(RGB, 3)[0] or RGB) or _coconut.isinstance(spec, _coconut.unhandled_data_type(Hex, 1)[0] or Hex):  #491 (line in Coconut source)
                pass  #491 (line in Coconut source)
            else:  #491 (line in Coconut source)
                _coconut.match_must_be_total(spec)  #491 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, NamedColor, 'NamedColor', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, RGB, 'RGB', 3)  # type: _coconut_matched_fields  #495 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Hex, 'Hex', 1)  # type: _coconut_matched_fields  #496 (line in Coconut source)
        if _coconut.isinstance(spec, NamedColor):  #494 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(NamedColor)(spec))[0]  #494 (line in Coconut source)
            return c  #494 (line in Coconut source)
        if _coconut.isinstance(spec, RGB):  #495 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(RGB)(spec))[0]  #495 (line in Coconut source)
            g = _coconut.data_fields_tuple(_coconut.fields_of(RGB)(spec))[1]  #495 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(RGB)(spec))[2]  #495 (line in Coconut source)
            return nearestColor(Color(r, g, b))  #495 (line in Coconut source)
        if _coconut.isinstance(spec, Hex):  #496 (line in Coconut source)
            digits = _coconut.data_fields_tuple(_coconut.fields_of(Hex)(spec))[0]  #496 (line in Coconut source)
            return maybe(Default, nearestColor, parseHex(digits))  #496 (line in Coconut source)


        raise _coconut.NotImplementedError  #491 (line in Coconut source)
else:  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    @_coconut_match_params('1 spec', {"spec": 'ColorSpec', "return": 'Color'})  #491 (line in Coconut source)
    def colorOfSpec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #491 (line in Coconut source)
        """One of a terminal's colors, for what's around the data."""  #491 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #491 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #491 (line in Coconut source)
        if not _coconut_match_check_7:  #494 (line in Coconut source)
            if _coconut_match_args_len == 1:  #494 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #494 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, NamedColor if TYPE_CHECKING or _coconut_type(NamedColor) is _coconut_type else _coconut_checkable(NamedColor)):  #494 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, NamedColor, 'NamedColor', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #494 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_77[0]  #494 (line in Coconut source)
                        if not _coconut_match_kwargs:  #494 (line in Coconut source)
                            _coconut_match_check_7 = True  #494 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_77 is None:  #494 (line in Coconut source)
                        _coconut_match_check_7 = None  #494 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_76, NamedColor, 'NamedColor', 1, ())  #494 (line in Coconut source)
            if _coconut_match_check_7:  #494 (line in Coconut source)
                c = _coconut_match_set_name_c  #494 (line in Coconut source)

                return c  #494 (line in Coconut source)

        if not _coconut_match_check_7:  #495 (line in Coconut source)
            if _coconut_match_args_len == 1:  #495 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #495 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, RGB if TYPE_CHECKING or _coconut_type(RGB) is _coconut_type else _coconut_checkable(RGB)):  #495 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, RGB, 'RGB', 3)  # type: _coconut_matched_fields  #495 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #495 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_79[0]  #495 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_79[1]  #495 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_79[2]  #495 (line in Coconut source)
                        if not _coconut_match_kwargs:  #495 (line in Coconut source)
                            _coconut_match_check_7 = True  #495 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #495 (line in Coconut source)
                        _coconut_match_check_7 = None  #495 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_78, RGB, 'RGB', 3, ())  #495 (line in Coconut source)
            if _coconut_match_check_7:  #495 (line in Coconut source)
                r = _coconut_match_set_name_r  #495 (line in Coconut source)
                g = _coconut_match_set_name_g  #495 (line in Coconut source)
                b = _coconut_match_set_name_b  #495 (line in Coconut source)

                return _coconut_tail_call_of(nearestColor)(Color(r, g, b))  #495 (line in Coconut source)

        if not _coconut_match_check_7:  #496 (line in Coconut source)
            if _coconut_match_args_len == 1:  #496 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #496 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, Hex if TYPE_CHECKING or _coconut_type(Hex) is _coconut_type else _coconut_checkable(Hex)):  #496 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, Hex, 'Hex', 1)  # type: _coconut_matched_fields  #496 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #496 (line in Coconut source)
                        _coconut_match_set_name_digits = _coconut_match_temp_81[0]  #496 (line in Coconut source)
                        if not _coconut_match_kwargs:  #496 (line in Coconut source)
                            _coconut_match_check_7 = True  #496 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_81 is None:  #496 (line in Coconut source)
                        _coconut_match_check_7 = None  #496 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_80, Hex, 'Hex', 1, ())  #496 (line in Coconut source)
            if _coconut_match_check_7:  #496 (line in Coconut source)
                digits = _coconut_match_set_name_digits  #496 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(Default, nearestColor, parseHex(digits))  #496 (line in Coconut source)



        if not _coconut_match_check_7:  #491 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def colorOfSpec', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_5)  #491 (line in Coconut source)




__all__ = [  #499 (line in Coconut source)
    "axesMarks",  #500 (line in Coconut source)
    "axisLayout",  #501 (line in Coconut source)
    "AxisLayout",  #502 (line in Coconut source)
    "colorOfSpec",  #503 (line in Coconut source)
    "computePlotBox",  #504 (line in Coconut source)
    "domainLabels",  #505 (line in Coconut source)
    "exactColor",  #506 (line in Coconut source)
    "legendMarks",  #507 (line in Coconut source)
    "Margins",  #508 (line in Coconut source)
    "PlotBox",  #509 (line in Coconut source)
    "polarPlace",  #510 (line in Coconut source)
    "sceneDims",  #511 (line in Coconut source)
    "titleMarks",  #512 (line in Coconut source)
    "XFixed",  #513 (line in Coconut source)
    "XLabelMode",  #514 (line in Coconut source)
    "XLocalNoRotate",  #515 (line in Coconut source)
    "xModeNoRotate",  #516 (line in Coconut source)
    "XPolicy",  #517 (line in Coconut source)
    "XRotate",  #518 (line in Coconut source)
    "XThin",  #519 (line in Coconut source)
    "XUpright"]  #520 (line in Coconut source)
