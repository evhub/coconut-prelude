#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52401b9b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/System/Console/ANSI/Codes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.ANSI.Codes: the text that makes terminals do things.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.enum import fromEnum  #7 (line in Coconut source)
from prelude.Data.Colour.SRGB import toSRGB24  #8 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SGR  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import Background  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import BoldIntensity  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import ConsoleLayer  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import CurlyUnderline  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import DashedUnderline  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import DottedUnderline  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import DoubleUnderline  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import FaintIntensity  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import Foreground  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import NoBlink  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import NoUnderline  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import NormalIntensity  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import RapidBlink  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import Reset  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetBlinkSpeed  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetColor  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetConsoleIntensity  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetDefaultColor  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetItalicized  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetPaletteColor  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetRGBColor  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetSwapForegroundBackground  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetUnderlining  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SetVisible  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SingleUnderline  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import SlowBlink  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import Underlining  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import Vivid  #9 (line in Coconut source)
from prelude.System.Console.ANSI.Types import xtermSystem  #9 (line in Coconut source)


def csi(args: _coconut.typing.Iterable[int], code: str) -> str:  #43 (line in Coconut source)
    """
    csi :: [Int] -> String -> String
    -- a control sequence, with its parameters and the characters that name it
    """  #47 (line in Coconut source)
    return f"\x1b[{';'.join(_coconut.map(str, args))}{code}"  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(csi)  #43 (line in Coconut source)


def osc(kind: str, text: str) -> str:  #51 (line in Coconut source)
    """
    osc :: String -> String -> String
    -- an operating system command
    """  #55 (line in Coconut source)
    return f"\x1b]{kind};{text}\x1b\\"  #56 (line in Coconut source)


# (each is the parameters of a control sequence, as text)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(osc)  #51 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    def _sgr_args(sgr: SGR) -> str:  #60 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #60 (line in Coconut source)
            if _coconut.isinstance(sgr, _coconut.unhandled_data_type(Reset, 0)[0] or Reset) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetConsoleIntensity, 1)[0] or SetConsoleIntensity) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetItalicized, 1)[0] or SetItalicized) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetUnderlining, 1)[0] or SetUnderlining) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetBlinkSpeed, 1)[0] or SetBlinkSpeed) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetVisible, 1)[0] or SetVisible) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetSwapForegroundBackground, 1)[0] or SetSwapForegroundBackground) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetColor, 3)[0] or SetColor) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetPaletteColor, 2)[0] or SetPaletteColor) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetRGBColor, 2)[0] or SetRGBColor) or _coconut.isinstance(sgr, _coconut.unhandled_data_type(SetDefaultColor, 1)[0] or SetDefaultColor):  #60 (line in Coconut source)
                pass  #60 (line in Coconut source)
            else:  #60 (line in Coconut source)
                _coconut.match_must_be_total(sgr)  #60 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Reset, 'Reset', 0)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SetConsoleIntensity, 'SetConsoleIntensity', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SetItalicized, 'SetItalicized', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SetUnderlining, 'SetUnderlining', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SetBlinkSpeed, 'SetBlinkSpeed', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, SetVisible, 'SetVisible', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, SetSwapForegroundBackground, 'SetSwapForegroundBackground', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SetColor, 'SetColor', 3)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Underlining, 'Underlining', 0)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, SetColor, 'SetColor', 3)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, SetPaletteColor, 'SetPaletteColor', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Underlining, 'Underlining', 0)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SetPaletteColor, 'SetPaletteColor', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SetRGBColor, 'SetRGBColor', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Underlining, 'Underlining', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, SetRGBColor, 'SetRGBColor', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, SetDefaultColor, 'SetDefaultColor', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Reset, _coconut.typing.cast(Reset, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #62 (line in Coconut source)
        if _coconut.is_instance(sgr, _coconut_case_instance_0):  #62 (line in Coconut source)
            return "0"  #62 (line in Coconut source)
        if _coconut.isinstance(sgr, SetConsoleIntensity):  #63 (line in Coconut source)
            _coconut_case_intensity_0 = _coconut.data_fields_tuple(_coconut.fields_of(SetConsoleIntensity)(sgr))[0]  #63 (line in Coconut source)
            return _INTENSITIES[type(_coconut_case_intensity_0)]  #63 (line in Coconut source)
        if _coconut.isinstance(sgr, SetItalicized):  #64 (line in Coconut source)
            _coconut_case_on_0 = _coconut.data_fields_tuple(_coconut.fields_of(SetItalicized)(sgr))[0]  #64 (line in Coconut source)
            return "3" if _coconut_case_on_0 else "23"  #64 (line in Coconut source)
        if _coconut.isinstance(sgr, SetUnderlining):  #65 (line in Coconut source)
            underline = _coconut.data_fields_tuple(_coconut.fields_of(SetUnderlining)(sgr))[0]  #65 (line in Coconut source)
            return _UNDERLINES[type(underline)]  #65 (line in Coconut source)
        if _coconut.isinstance(sgr, SetBlinkSpeed):  #66 (line in Coconut source)
            speed = _coconut.data_fields_tuple(_coconut.fields_of(SetBlinkSpeed)(sgr))[0]  #66 (line in Coconut source)
            return _BLINKS[type(speed)]  #66 (line in Coconut source)
        if _coconut.isinstance(sgr, SetVisible):  #67 (line in Coconut source)
            _coconut_case_on_1 = _coconut.data_fields_tuple(_coconut.fields_of(SetVisible)(sgr))[0]  #67 (line in Coconut source)
            return "28" if _coconut_case_on_1 else "8"  #67 (line in Coconut source)
        if _coconut.isinstance(sgr, SetSwapForegroundBackground):  #68 (line in Coconut source)
            _coconut_case_on_2 = _coconut.data_fields_tuple(_coconut.fields_of(SetSwapForegroundBackground)(sgr))[0]  #68 (line in Coconut source)
            return "7" if _coconut_case_on_2 else "27"  #68 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Underlining, _coconut.typing.cast(Underlining, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #69 (line in Coconut source)
        if _coconut.isinstance(sgr, SetColor) and _coconut.bool():  #70 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(SetColor)(sgr))[0]  #70 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_1)  #70 (line in Coconut source)
            _coconut_case_intensity_1 = _coconut.data_fields_tuple(_coconut.fields_of(SetColor)(sgr))[1]  #70 (line in Coconut source)
            _coconut_case_color_0 = _coconut.data_fields_tuple(_coconut.fields_of(SetColor)(sgr))[2]  #70 (line in Coconut source)
            return f"58:5:{xtermSystem(_coconut_case_intensity_1, _coconut_case_color_0)}"  #71 (line in Coconut source)
        if _coconut.isinstance(sgr, SetColor):  #72 (line in Coconut source)
            _coconut_case_layer_0 = _coconut_sentinel  #72 (line in Coconut source)
            _coconut_case_intensity_2 = _coconut.data_fields_tuple(_coconut.fields_of(SetColor)(sgr))[1]  #72 (line in Coconut source)
            _coconut_case_color_1 = _coconut.data_fields_tuple(_coconut.fields_of(SetColor)(sgr))[2]  #72 (line in Coconut source)
            return (str(  #73 (line in Coconut source)
                    fromEnum(_coconut_case_color_1)  #74 (line in Coconut source)
                    + (90 if (isinstance)(_coconut_case_intensity_2, Vivid) else 30)  #75 (line in Coconut source)
                    + (10 if (isinstance)(_coconut_case_layer_0, Background) else 0)))  #76 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Underlining, _coconut.typing.cast(Underlining, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #79 (line in Coconut source)
        if _coconut.isinstance(sgr, SetPaletteColor) and _coconut.bool():  #79 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(SetPaletteColor)(sgr))[0]  #79 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_2)  #79 (line in Coconut source)
            _coconut_case_i_0 = _coconut.data_fields_tuple(_coconut.fields_of(SetPaletteColor)(sgr))[1]  #79 (line in Coconut source)
            return f"58:5:{_coconut_case_i_0}"  #79 (line in Coconut source)
        if _coconut.isinstance(sgr, SetPaletteColor):  #80 (line in Coconut source)
            _coconut_case_layer_1 = _coconut_sentinel  #80 (line in Coconut source)
            _coconut_case_i_1 = _coconut.data_fields_tuple(_coconut.fields_of(SetPaletteColor)(sgr))[1]  #80 (line in Coconut source)
            return f"{_LAYERS[type(_coconut_case_layer_1)]}8;5;{_coconut_case_i_1}"  #80 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Underlining, _coconut.typing.cast(Underlining, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        if _coconut.isinstance(sgr, SetRGBColor) and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(SetRGBColor)(sgr))[0]  #81 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_3)  #81 (line in Coconut source)
            _coconut_case_c_0 = _coconut.data_fields_tuple(_coconut.fields_of(SetRGBColor)(sgr))[1]  #81 (line in Coconut source)
            return "58:2::" + ":".join(  #81 (line in Coconut source)
                _coconut.map(str, tuple.__iter__(toSRGB24(_coconut_case_c_0))))  #82 (line in Coconut source)
        if _coconut.isinstance(sgr, SetRGBColor):  #84 (line in Coconut source)
            _coconut_case_layer_2 = _coconut_sentinel  #84 (line in Coconut source)
            _coconut_case_c_1 = _coconut.data_fields_tuple(_coconut.fields_of(SetRGBColor)(sgr))[1]  #84 (line in Coconut source)
            return f"{_LAYERS[type(_coconut_case_layer_2)]}8;2;" + ";".join(  #84 (line in Coconut source)
                _coconut.map(str, tuple.__iter__(toSRGB24(_coconut_case_c_1))))  #85 (line in Coconut source)
        if _coconut.isinstance(sgr, SetDefaultColor):  #87 (line in Coconut source)
            _coconut_case_layer_3 = _coconut_sentinel  #87 (line in Coconut source)
            return f"{_LAYERS[type(_coconut_case_layer_3)]}9"  #87 (line in Coconut source)


        raise _coconut.NotImplementedError  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    @_coconut_match_params('1 sgr', {"sgr": 'SGR', "return": 'str'})  #60 (line in Coconut source)
    def _sgr_args(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_match_temp_2 = _coconut_match_temp_3 = _coconut_sentinel  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Reset if TYPE_CHECKING or _coconut_type(Reset) is _coconut_type else _coconut_checkable(Reset)):  #62 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Reset, 'Reset', 0)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #62 (line in Coconut source)
                        _coconut_match_check_0 = None  #62 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Reset, 'Reset', 0, ())  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return "0"  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SetConsoleIntensity if TYPE_CHECKING or _coconut_type(SetConsoleIntensity) is _coconut_type else _coconut_checkable(SetConsoleIntensity)):  #63 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SetConsoleIntensity, 'SetConsoleIntensity', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_intensity = _coconut_match_temp_7[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #63 (line in Coconut source)
                        _coconut_match_check_0 = None  #63 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, SetConsoleIntensity, 'SetConsoleIntensity', 1, ())  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                intensity = _coconut_match_set_name_intensity  #63 (line in Coconut source)

                return _INTENSITIES[type(intensity)]  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, SetItalicized if TYPE_CHECKING or _coconut_type(SetItalicized) is _coconut_type else _coconut_checkable(SetItalicized)):  #64 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, SetItalicized, 'SetItalicized', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_on = _coconut_match_temp_9[0]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #64 (line in Coconut source)
                        _coconut_match_check_0 = None  #64 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, SetItalicized, 'SetItalicized', 1, ())  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                on = _coconut_match_set_name_on  #64 (line in Coconut source)

                return "3" if on else "23"  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, SetUnderlining if TYPE_CHECKING or _coconut_type(SetUnderlining) is _coconut_type else _coconut_checkable(SetUnderlining)):  #65 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, SetUnderlining, 'SetUnderlining', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_underline = _coconut_match_temp_11[0]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #65 (line in Coconut source)
                        _coconut_match_check_0 = None  #65 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, SetUnderlining, 'SetUnderlining', 1, ())  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                underline = _coconut_match_set_name_underline  #65 (line in Coconut source)

                return _UNDERLINES[type(underline)]  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, SetBlinkSpeed if TYPE_CHECKING or _coconut_type(SetBlinkSpeed) is _coconut_type else _coconut_checkable(SetBlinkSpeed)):  #66 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, SetBlinkSpeed, 'SetBlinkSpeed', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_speed = _coconut_match_temp_13[0]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #66 (line in Coconut source)
                        _coconut_match_check_0 = None  #66 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, SetBlinkSpeed, 'SetBlinkSpeed', 1, ())  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                speed = _coconut_match_set_name_speed  #66 (line in Coconut source)

                return _BLINKS[type(speed)]  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, SetVisible if TYPE_CHECKING or _coconut_type(SetVisible) is _coconut_type else _coconut_checkable(SetVisible)):  #67 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, SetVisible, 'SetVisible', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_on = _coconut_match_temp_15[0]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #67 (line in Coconut source)
                        _coconut_match_check_0 = None  #67 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, SetVisible, 'SetVisible', 1, ())  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                on = _coconut_match_set_name_on  #67 (line in Coconut source)

                return "28" if on else "8"  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, SetSwapForegroundBackground if TYPE_CHECKING or _coconut_type(SetSwapForegroundBackground) is _coconut_type else _coconut_checkable(SetSwapForegroundBackground)):  #68 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, SetSwapForegroundBackground, 'SetSwapForegroundBackground', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_on = _coconut_match_temp_17[0]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #68 (line in Coconut source)
                        _coconut_match_check_0 = None  #68 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, SetSwapForegroundBackground, 'SetSwapForegroundBackground', 1, ())  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                on = _coconut_match_set_name_on  #68 (line in Coconut source)

                return "7" if on else "27"  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if not TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0],  #69 (line in Coconut source)
                    SetColor if TYPE_CHECKING or  #70 (line in Coconut source)
                    _coconut_type(  #69 (line in Coconut source)
                    SetColor) is _coconut_type else _coconut_checkable(SetColor))) if _coconut_match_args_len == 1 else False  #70 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #69 (line in Coconut source)
                if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #69 (line in Coconut source)
                    if (not TYPE_CHECKING or  #69 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_18, SetColor if TYPE_CHECKING or  #70 (line in Coconut source)
                        _coconut_type(  #69 (line in Coconut source)
                        SetColor) is _coconut_type else _coconut_checkable(SetColor))):  #70 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_18, SetColor, 'SetColor', 3)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #69 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_0[0]  #69 (line in Coconut source)
                            _coconut_match_set_name_intensity = _coconut_match_temp_0[1]  #69 (line in Coconut source)
                            _coconut_match_set_name_color = _coconut_match_temp_0[2]  #69 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_19, Underlining if TYPE_CHECKING or _coconut_type(Underlining) is _coconut_type else _coconut_checkable(Underlining)):  #69 (line in Coconut source)
                                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_19, Underlining, 'Underlining', 0)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                                if _coconut_match_temp_1 is not None:  #69 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                                        _coconut_match_check_0 = True  #69 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #69 (line in Coconut source)
                                    _coconut_match_check_0 = None  #69 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_19, Underlining, 'Underlining', 0, ())  #69 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #69 (line in Coconut source)
                            _coconut_match_check_0 = None  #69 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, SetColor, 'SetColor', 3, ())  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    intensity = _coconut_match_set_name_intensity  #69 (line in Coconut source)
                    color = _coconut_match_set_name_color  #69 (line in Coconut source)

                    return f"58:5:{xtermSystem(intensity, color)}"  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, SetColor if TYPE_CHECKING or _coconut_type(SetColor) is _coconut_type else _coconut_checkable(SetColor))):  #72 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, SetColor, 'SetColor', 3) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_20 else _coconut_match_temp_20  # type: _coconut_matched_fields  #72 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_layer = _coconut_match_temp_21[0]  #72 (line in Coconut source)
                            _coconut_match_set_name_intensity = _coconut_match_temp_21[1]  #72 (line in Coconut source)
                            _coconut_match_set_name_color = _coconut_match_temp_21[2]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_0 = True  #72 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #72 (line in Coconut source)
                            _coconut_match_check_0 = None  #72 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_20, SetColor, 'SetColor', 3, ())  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    layer = _coconut_match_set_name_layer  #72 (line in Coconut source)
                    intensity = _coconut_match_set_name_intensity  #72 (line in Coconut source)
                    color = _coconut_match_set_name_color  #72 (line in Coconut source)

                    return (str(  #73 (line in Coconut source)
                            fromEnum(color)  #74 (line in Coconut source)
                            + (90 if (isinstance)(intensity, Vivid) else 30)  #75 (line in Coconut source)
                            + (10 if (isinstance)(layer, Background) else 0)))  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if not TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], SetPaletteColor if TYPE_CHECKING or _coconut_type(SetPaletteColor) is _coconut_type else _coconut_checkable(SetPaletteColor))) if _coconut_match_args_len == 1 else False  #79 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #79 (line in Coconut source)
                if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #79 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, SetPaletteColor if TYPE_CHECKING or _coconut_type(SetPaletteColor) is _coconut_type else _coconut_checkable(SetPaletteColor))):  #79 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_22, SetPaletteColor, 'SetPaletteColor', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #79 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_2[0]  #79 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_2[1]  #79 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_23 or _coconut.isinstance(_coconut_match_temp_23, Underlining if TYPE_CHECKING or _coconut_type(Underlining) is _coconut_type else _coconut_checkable(Underlining))):  #79 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Underlining, 'Underlining', 0) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #79 (line in Coconut source)
                                if _coconut_match_temp_24 is not None:  #79 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                        _coconut_match_check_0 = True  #79 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #79 (line in Coconut source)
                                    _coconut_match_check_0 = None  #79 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_23, Underlining, 'Underlining', 0, ())  #79 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #79 (line in Coconut source)
                            _coconut_match_check_0 = None  #79 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_22, SetPaletteColor, 'SetPaletteColor', 2, ())  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)
                    i = _coconut_match_set_name_i  #79 (line in Coconut source)

                    return f"58:5:{i}"  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #80 (line in Coconut source)
                if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #80 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, SetPaletteColor if TYPE_CHECKING or _coconut_type(SetPaletteColor) is _coconut_type else _coconut_checkable(SetPaletteColor))):  #80 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, SetPaletteColor, 'SetPaletteColor', 2) if TYPE_CHECKING or _coconut_match_temp_2 is not _coconut_match_temp_25 else _coconut_match_temp_25  # type: _coconut_matched_fields  #80 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #80 (line in Coconut source)
                            _coconut_match_set_name_layer = _coconut_match_temp_26[0]  #80 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_26[1]  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_0 = True  #80 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #80 (line in Coconut source)
                            _coconut_match_check_0 = None  #80 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_25, SetPaletteColor, 'SetPaletteColor', 2, ())  #80 (line in Coconut source)
                if _coconut_match_check_0:  #80 (line in Coconut source)
                    layer = _coconut_match_set_name_layer  #80 (line in Coconut source)
                    i = _coconut_match_set_name_i  #80 (line in Coconut source)

                    return f"{_LAYERS[type(layer)]}8;5;{i}"  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if not TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], SetRGBColor if TYPE_CHECKING or _coconut_type(SetRGBColor) is _coconut_type else _coconut_checkable(SetRGBColor))) if _coconut_match_args_len == 1 else False  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #81 (line in Coconut source)
                if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #81 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_27, SetRGBColor if TYPE_CHECKING or _coconut_type(SetRGBColor) is _coconut_type else _coconut_checkable(SetRGBColor))):  #81 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_27, SetRGBColor, 'SetRGBColor', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #81 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_3[0]  #81 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_3[1]  #81 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_28 or _coconut.isinstance(_coconut_match_temp_28, Underlining if TYPE_CHECKING or _coconut_type(Underlining) is _coconut_type else _coconut_checkable(Underlining))):  #81 (line in Coconut source)
                                _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Underlining, 'Underlining', 0) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_28 else _coconut_match_temp_28  # type: _coconut_matched_fields  #81 (line in Coconut source)
                                if _coconut_match_temp_29 is not None:  #81 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                        _coconut_match_check_0 = True  #81 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #81 (line in Coconut source)
                                    _coconut_match_check_0 = None  #81 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_28, Underlining, 'Underlining', 0, ())  #81 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #81 (line in Coconut source)
                            _coconut_match_check_0 = None  #81 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_27, SetRGBColor, 'SetRGBColor', 2, ())  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    c = _coconut_match_set_name_c  #81 (line in Coconut source)

                    return "58:2::" + ":".join(  #81 (line in Coconut source)
                        _coconut.map(str, tuple.__iter__(toSRGB24(c))))  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #84 (line in Coconut source)
                if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #84 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_30, SetRGBColor if TYPE_CHECKING or _coconut_type(SetRGBColor) is _coconut_type else _coconut_checkable(SetRGBColor))):  #84 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, SetRGBColor, 'SetRGBColor', 2) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_30 else _coconut_match_temp_30  # type: _coconut_matched_fields  #84 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_layer = _coconut_match_temp_31[0]  #84 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_31[1]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #84 (line in Coconut source)
                            _coconut_match_check_0 = None  #84 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_30, SetRGBColor, 'SetRGBColor', 2, ())  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    layer = _coconut_match_set_name_layer  #84 (line in Coconut source)
                    c = _coconut_match_set_name_c  #84 (line in Coconut source)

                    return f"{_LAYERS[type(layer)]}8;2;" + ";".join(  #84 (line in Coconut source)
                        _coconut.map(str, tuple.__iter__(toSRGB24(c))))  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, SetDefaultColor if TYPE_CHECKING or _coconut_type(SetDefaultColor) is _coconut_type else _coconut_checkable(SetDefaultColor)):  #87 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, SetDefaultColor, 'SetDefaultColor', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_33[0]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #87 (line in Coconut source)
                        _coconut_match_check_0 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, SetDefaultColor, 'SetDefaultColor', 1, ())  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #87 (line in Coconut source)

                return f"{_LAYERS[type(layer)]}9"  #87 (line in Coconut source)



        if not _coconut_match_check_0:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sgr_args', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #60 (line in Coconut source)




_LAYERS: T.Dict[T.Any, str] = {Foreground: "3", Background: "4", Underlining: "5"}  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
_INTENSITIES: T.Dict[T.Any, str] = {  #91 (line in Coconut source)
    BoldIntensity: "1", FaintIntensity: "2", NormalIntensity: "22"}  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
_BLINKS: T.Dict[T.Any, str] = {SlowBlink: "5", RapidBlink: "6", NoBlink: "25"}  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
_UNDERLINES: T.Dict[T.Any, str] = {  #95 (line in Coconut source)
    SingleUnderline: "4",  #96 (line in Coconut source)
    DoubleUnderline: "21",  #97 (line in Coconut source)
    CurlyUnderline: "4:3",  #98 (line in Coconut source)
    DottedUnderline: "4:4",  #99 (line in Coconut source)
    DashedUnderline: "4:5",  #100 (line in Coconut source)
    NoUnderline: "24"}  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


def setSGRCode(sgrs: _coconut.typing.Iterable[SGR]) -> str:  #105 (line in Coconut source)
    """
    setSGRCode :: [SGR] -> String
    -- (an empty list is the same as [Reset])
    """  #109 (line in Coconut source)
    return f"\x1b[{';'.join(map(_sgr_args, sgrs))}m"  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSGRCode)  #105 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def cursorUpCode(n: int) -> str:  #113 (line in Coconut source)
    """
    cursorUpCode :: Int -> String
    """  #116 (line in Coconut source)
    if n:  #117 (line in Coconut source)
        return _coconut_tail_call_of(csi)([n,], "A")  #117 (line in Coconut source)
    return ""  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorUpCode)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def cursorDownCode(n: int) -> str:  #120 (line in Coconut source)
    """
    cursorDownCode :: Int -> String
    """  #123 (line in Coconut source)
    if n:  #124 (line in Coconut source)
        return _coconut_tail_call_of(csi)([n,], "B")  #124 (line in Coconut source)
    return ""  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorDownCode)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def cursorForwardCode(n: int) -> str:  #127 (line in Coconut source)
    """
    cursorForwardCode :: Int -> String
    """  #130 (line in Coconut source)
    if n:  #131 (line in Coconut source)
        return _coconut_tail_call_of(csi)([n,], "C")  #131 (line in Coconut source)
    return ""  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorForwardCode)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def cursorBackwardCode(n: int) -> str:  #134 (line in Coconut source)
    """
    cursorBackwardCode :: Int -> String
    """  #137 (line in Coconut source)
    if n:  #138 (line in Coconut source)
        return _coconut_tail_call_of(csi)([n,], "D")  #138 (line in Coconut source)
    return ""  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorBackwardCode)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def cursorUpLineCode(n: int) -> str:  #141 (line in Coconut source)
    """
    cursorUpLineCode :: Int -> String
    -- to the start of the line that's n lines up
    """  #145 (line in Coconut source)
    if n:  #146 (line in Coconut source)
        return _coconut_tail_call_of(csi)([n,], "F")  #146 (line in Coconut source)
    return _coconut_tail_call_of(csi)([1,], "G")  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorUpLineCode)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def cursorDownLineCode(n: int) -> str:  #149 (line in Coconut source)
    """
    cursorDownLineCode :: Int -> String
    -- to the start of the line that's n lines down
    """  #153 (line in Coconut source)
    if n:  #154 (line in Coconut source)
        return _coconut_tail_call_of(csi)([n,], "E")  #154 (line in Coconut source)
    return _coconut_tail_call_of(csi)([1,], "G")  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cursorDownLineCode)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def setCursorColumnCode(n: int) -> str:  #157 (line in Coconut source)
    """
    setCursorColumnCode :: Int -> String
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(csi)([n + 1,], "G")  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCursorColumnCode)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def setCursorPositionCode(row: int, column: int) -> str:  #164 (line in Coconut source)
    """
    setCursorPositionCode :: Int -> Int -> String
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(csi)([row + 1, column + 1], "H")  #168 (line in Coconut source)


#: saveCursorCode :: String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCursorPositionCode)  #164 (line in Coconut source)


saveCursorCode = "\x1b7"  #172 (line in Coconut source)

#: restoreCursorCode :: String
restoreCursorCode = "\x1b8"  #175 (line in Coconut source)

#: reportCursorPositionCode :: String
#: -- makes the terminal type the position (which getCursorPosition reads)
reportCursorPositionCode = csi([], "6n")  #179 (line in Coconut source)

#: clearFromCursorToScreenEndCode :: String
clearFromCursorToScreenEndCode = csi([0,], "J")  #182 (line in Coconut source)

#: clearFromCursorToLineEndCode :: String
clearFromCursorToLineEndCode = csi([0,], "K")  #185 (line in Coconut source)

#: clearFromCursorToScreenBeginningCode :: String
clearFromCursorToScreenBeginningCode = csi([1,], "J")  #188 (line in Coconut source)

#: clearFromCursorToLineBeginningCode :: String
clearFromCursorToLineBeginningCode = csi([1,], "K")  #191 (line in Coconut source)

#: clearScreenCode :: String
#: -- (without moving the cursor)
clearScreenCode = csi([2,], "J")  #195 (line in Coconut source)

#: clearLineCode :: String
clearLineCode = csi([2,], "K")  #198 (line in Coconut source)

#: enableLineWrapCode :: String
enableLineWrapCode = csi([], "?7h")  #201 (line in Coconut source)

#: disableLineWrapCode :: String
disableLineWrapCode = csi([], "?7l")  #204 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def scrollPageUpCode(n: int) -> str:  #207 (line in Coconut source)
    """
    scrollPageUpCode :: Int -> String
    """  #210 (line in Coconut source)
    if n:  #211 (line in Coconut source)
        return _coconut_tail_call_of(csi)([n,], "S")  #211 (line in Coconut source)
    return ""  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrollPageUpCode)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def scrollPageDownCode(n: int) -> str:  #214 (line in Coconut source)
    """
    scrollPageDownCode :: Int -> String
    """  #217 (line in Coconut source)
    if n:  #218 (line in Coconut source)
        return _coconut_tail_call_of(csi)([n,], "T")  #218 (line in Coconut source)
    return ""  #218 (line in Coconut source)


#: useAlternateScreenBufferCode :: String
#: -- a screen that goes away again, for full-screen programs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(scrollPageDownCode)  #214 (line in Coconut source)


useAlternateScreenBufferCode = csi([], "?1049h")  #223 (line in Coconut source)

#: useNormalScreenBufferCode :: String
useNormalScreenBufferCode = csi([], "?1049l")  #226 (line in Coconut source)

#: hideCursorCode :: String
hideCursorCode = csi([], "?25l")  #229 (line in Coconut source)

#: showCursorCode :: String
showCursorCode = csi([], "?25h")  #232 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def reportLayerColorCode(layer: ConsoleLayer) -> str:  #235 (line in Coconut source)
    """
    reportLayerColorCode :: ConsoleLayer -> String
    """  #238 (line in Coconut source)
    if (isinstance)(layer, Underlining):  #241 (line in Coconut source)
        return ""  #240 (line in Coconut source)
    return _coconut_tail_call_of(osc)("10" if (isinstance)(layer, Foreground) else "11", "?")  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportLayerColorCode)  #235 (line in Coconut source)


def hyperlinkWithParamsCode(params: T.Any, uri: str, text: str) -> str:  #246 (line in Coconut source)
    """
    hyperlinkWithParamsCode :: [(String, String)] -> String -> String -> String
    """  #249 (line in Coconut source)
    return (  #250 (line in Coconut source)
        osc("8", f"{':'.join([f'{k}={v}' for k, v in dict(params).items()])};{uri}")  #251 (line in Coconut source)
        + text  #252 (line in Coconut source)
        + osc("8", ";"))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlinkWithParamsCode)  #246 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def hyperlinkWithIdCode(link_id: str, uri: str, text: str) -> str:  #257 (line in Coconut source)
    """
    hyperlinkWithIdCode :: String -> String -> String -> String
    -- links with the same id are highlighted together
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(hyperlinkWithParamsCode)({"id": link_id}, uri, text)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlinkWithIdCode)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def hyperlinkCode(uri: str, text: str) -> str:  #265 (line in Coconut source)
    """
    hyperlinkCode :: String -> String -> String
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(hyperlinkWithParamsCode)({}, uri, text)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlinkCode)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def setTitleCode(title: str) -> str:  #272 (line in Coconut source)
    """
    setTitleCode :: String -> String
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(osc)("0", "".join([x for x in title if x.isprintable()]))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTitleCode)  #272 (line in Coconut source)


__all__ = [  #279 (line in Coconut source)
    "csi",  #280 (line in Coconut source)
    "osc",  #281 (line in Coconut source)
    "setSGRCode",  #282 (line in Coconut source)
    "cursorUpCode",  #283 (line in Coconut source)
    "cursorDownCode",  #284 (line in Coconut source)
    "cursorForwardCode",  #285 (line in Coconut source)
    "cursorBackwardCode",  #286 (line in Coconut source)
    "cursorUpLineCode",  #287 (line in Coconut source)
    "cursorDownLineCode",  #288 (line in Coconut source)
    "setCursorColumnCode",  #289 (line in Coconut source)
    "setCursorPositionCode",  #290 (line in Coconut source)
    "saveCursorCode",  #291 (line in Coconut source)
    "restoreCursorCode",  #292 (line in Coconut source)
    "reportCursorPositionCode",  #293 (line in Coconut source)
    "clearFromCursorToScreenEndCode",  #294 (line in Coconut source)
    "clearFromCursorToLineEndCode",  #295 (line in Coconut source)
    "clearFromCursorToScreenBeginningCode",  #296 (line in Coconut source)
    "clearFromCursorToLineBeginningCode",  #297 (line in Coconut source)
    "clearScreenCode",  #298 (line in Coconut source)
    "clearLineCode",  #299 (line in Coconut source)
    "enableLineWrapCode",  #300 (line in Coconut source)
    "disableLineWrapCode",  #301 (line in Coconut source)
    "scrollPageUpCode",  #302 (line in Coconut source)
    "scrollPageDownCode",  #303 (line in Coconut source)
    "useAlternateScreenBufferCode",  #304 (line in Coconut source)
    "useNormalScreenBufferCode",  #305 (line in Coconut source)
    "hideCursorCode",  #306 (line in Coconut source)
    "showCursorCode",  #307 (line in Coconut source)
    "reportLayerColorCode",  #308 (line in Coconut source)
    "hyperlinkWithParamsCode",  #309 (line in Coconut source)
    "hyperlinkWithIdCode",  #310 (line in Coconut source)
    "hyperlinkCode",  #311 (line in Coconut source)
    "setTitleCode"]  #312 (line in Coconut source)
