#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaa9ebd86

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../../prelude-source/Graphics/Vty/Platform/Unix/Output.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Platform.Unix.Output: what to write to a terminal, from what
terminfo says it can do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



import os as _os  #6 (line in Coconut source)
import struct as _struct  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.Data.IORef import IORef  #14 (line in Coconut source)
from prelude.Data.IORef import newIORef  #14 (line in Coconut source)
from prelude.Data.IORef import readIORef  #14 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #14 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #15 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Attr  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import FixedAttr  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import Style  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import blink  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import bold  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import dim  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import hasStyle  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import italic  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import reverseVideo  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import standout  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import strikethrough  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes import underline  #16 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color  #30 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color240  #30 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode  #30 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode16  #30 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode240  #30 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode8  #30 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import FullColor  #30 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ISOColor  #30 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import NoColor  #30 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import RGBColor  #30 (line in Coconut source)
from prelude.Graphics.Vty.Config import VtyUserConfig  #42 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyBold  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyDim  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyItalic  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyReverseVideo  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyStandout  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyStrikethrough  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyUnderline  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ColorToDefault  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import DisplayAttrDiff  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import DisplayColorDiff  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import EndLink  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import LinkTo  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import RemoveItalic  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import RemoveStandout  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import RemoveStrikethrough  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import RemoveUnderline  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import SetColor  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import StyleStateChange  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import URLDiff  #43 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import fixDisplayAttr  #43 (line in Coconut source)
from prelude.Graphics.Vty.Image import DisplayRegion  #65 (line in Coconut source)
from prelude.Graphics.Vty.Output import BracketedPaste  #66 (line in Coconut source)
from prelude.Graphics.Vty.Output import DisplayContext  #66 (line in Coconut source)
from prelude.Graphics.Vty.Output import Focus  #66 (line in Coconut source)
from prelude.Graphics.Vty.Output import Hyperlink  #66 (line in Coconut source)
from prelude.Graphics.Vty.Output import Mode  #66 (line in Coconut source)
from prelude.Graphics.Vty.Output import Mouse  #66 (line in Coconut source)
from prelude.Graphics.Vty.Output import Output  #66 (line in Coconut source)
from prelude.Graphics.Vty.Output import initialAssumedState  #66 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Settings import UnixSettings  #76 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import Terminal  #77 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import getCapability  #77 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import setupTerm  #77 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetNum  #77 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput  #77 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput1  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def detectColorMode(name: str) -> IO[ColorMode]:  #82 (line in Coconut source)
    """
    detectColorMode :: String -> IO ColorMode
    -- which colors a terminal has; those with every color say so in the
    --  environment variable COLORTERM
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(setupTerm(name).__fmap__)(lambda terminal: _color_mode(  #88 (line in Coconut source)
        fromMaybe(0, getCapability(terminal, tiGetNum("colors"))),  #89 (line in Coconut source)
        _os.environ.get("COLORTERM", "")))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(detectColorMode)  #82 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def _color_mode(colors: int, colorterm: str) -> ColorMode:  #94 (line in Coconut source)

        if colors < 8:  #96 (line in Coconut source)
            return NoColor()  #96 (line in Coconut source)
        if colors < 16:  #97 (line in Coconut source)
            return ColorMode8()  #97 (line in Coconut source)
        if colors == 16:  #98 (line in Coconut source)
            return ColorMode16()  #98 (line in Coconut source)
        if colors < 256:  #99 (line in Coconut source)
            return ColorMode240(colors - 16)  #99 (line in Coconut source)
        if (colorterm == "truecolor" or colorterm == "24bit"):  #100 (line in Coconut source)
            return FullColor()  #100 (line in Coconut source)
        return ColorMode240(240)  #101 (line in Coconut source)


# Looking up what a terminal can do:


else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('2 colors, colorterm', {"colors": 'int', "colorterm": 'str', "return": 'ColorMode'})  #95 (line in Coconut source)
    def _color_mode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #94 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #96 (line in Coconut source)
                if colors < 8:  #96 (line in Coconut source)

                    return _coconut_tail_call_of(NoColor)()  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut_match_check_0 = False  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #97 (line in Coconut source)
                if not _coconut_match_kwargs:  #97 (line in Coconut source)
                    _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #97 (line in Coconut source)
                if colors < 16:  #97 (line in Coconut source)

                    return _coconut_tail_call_of(ColorMode8)()  #97 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut_match_check_0 = False  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if _coconut_match_args_len == 2:  #98 (line in Coconut source)
                if _coconut_match_args[0] == 16:  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)

                return _coconut_tail_call_of(ColorMode16)()  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #99 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #99 (line in Coconut source)
                if colors < 256:  #99 (line in Coconut source)

                    return _coconut_tail_call_of(ColorMode240)(colors - 16)  #99 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut_match_check_0 = False  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 2:  #100 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_check_0 = False  #100 (line in Coconut source)
                if not _coconut_match_check_0:  #100 (line in Coconut source)
                    if _coconut_match_temp_0 == "truecolor":  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  #100 (line in Coconut source)

                if not _coconut_match_check_0:  #100 (line in Coconut source)
                    if _coconut_match_temp_0 == "24bit":  #100 (line in Coconut source)
                        _coconut_match_check_0 = True  #100 (line in Coconut source)


            if _coconut_match_check_0:  #100 (line in Coconut source)

                return _coconut_tail_call_of(FullColor)()  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if _coconut_match_args_len == 2:  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)

                return _coconut_tail_call_of(ColorMode240)(240)  #101 (line in Coconut source)






        if _coconut_match_check_0 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _color_mode:', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




@_coconut_tco  #107 (line in Coconut source)
def _probe(terminal: Terminal, name: str) -> _coconut.typing.Optional[bytes]:  #107 (line in Coconut source)
    _coconut_case_match_to_0 = getCapability(terminal, tiGetOutput1(name))  #108 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
    if TYPE_CHECKING:  #109 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #109 (line in Coconut source)
        _coconut_match_set_name_output = _coconut_sentinel  #109 (line in Coconut source)
        output = _coconut_sentinel  #109 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #109 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #109 (line in Coconut source)
            _coconut_match_set_name_output = _coconut_match_temp_1[0]  #109 (line in Coconut source)
            _coconut_case_match_check_0 = True  #109 (line in Coconut source)
    if _coconut_case_match_check_0:  #109 (line in Coconut source)
        output = _coconut_match_set_name_output  #109 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
        return _coconut_tail_call_of(output.encode)("latin-1")  #109 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #110 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #110 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #110 (line in Coconut source)
                _coconut_case_match_check_0 = True  #110 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #110 (line in Coconut source)
            return None  #110 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #108 (line in Coconut source)
                _coconut.match_already_handled()  #108 (line in Coconut source)
            else:  #108 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #108 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #108 (line in Coconut source)

    raise _coconut_MatchError('match getCapability(terminal, tiGetOutput1(name)):', _coconut_case_match_to_0)  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_probe)  #107 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _require(terminal: Terminal, name: str) -> bytes:  #113 (line in Coconut source)
    _coconut_where_output_0 = _probe(terminal, name)  #115 (line in Coconut source)


    if _coconut_where_output_0 is not None:  #114 (line in Coconut source)
        return _coconut_where_output_0  #114 (line in Coconut source)
    return _coconut_tail_call_of(error)(f'Terminal does not define required capability "{name}"')  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_require)  #113 (line in Coconut source)


def _with_parameters(terminal: Terminal, name: str) -> _coconut.typing.Optional[(_coconut.typing.Callable[..., bytes])]:  #118 (line in Coconut source)
    _coconut_case_match_to_1 = getCapability(terminal, tiGetOutput(name))  #119 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #120 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #120 (line in Coconut source)
        _coconut_match_set_name_output = _coconut_sentinel  #120 (line in Coconut source)
        output = _coconut_sentinel  #120 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #120 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #120 (line in Coconut source)
            _coconut_match_set_name_output = _coconut_match_temp_3[0]  #120 (line in Coconut source)
            _coconut_case_match_check_1 = True  #120 (line in Coconut source)
    if _coconut_case_match_check_1:  #120 (line in Coconut source)
        output = _coconut_match_set_name_output  #120 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #120 (line in Coconut source)
        return lambda *params: output(*params).encode("latin-1")  #120 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #121 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #121 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #121 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #121 (line in Coconut source)
                _coconut_case_match_check_1 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #121 (line in Coconut source)
            return None  #121 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #119 (line in Coconut source)
        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #119 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #119 (line in Coconut source)
                _coconut.match_already_handled()  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #119 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #119 (line in Coconut source)

    raise _coconut_MatchError('match getCapability(terminal, tiGetOutput(name)):', _coconut_case_match_to_1)  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_parameters)  #118 (line in Coconut source)


class _Styles(_coconut.typing.NamedTuple("_Styles", [("set_all", '_coconut.typing.Optional[(_coconut.typing.Callable[..., bytes])]'), ("changes", 'T.Any'), ("start_italic", 'bytes'), ("start_strikethrough", 'bytes')])):  #124 (line in Coconut source)
    """
    How to change how text looks: all at once (except for italic and
    strikethrough), or one change at a time, for those that it has.
    """  #133 (line in Coconut source)


    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('set_all', 'changes', 'start_italic', 'start_strikethrough')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        set_all: _coconut.typing.Optional[(_coconut.typing.Callable[..., bytes])]  #124 (line in Coconut source)
        changes: T.Any  #124 (line in Coconut source)
        start_italic: bytes  #124 (line in Coconut source)
        start_strikethrough: bytes  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (set_all, changes, start_italic, start_strikethrough,) = _coconut.data_field_getters(4)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('set_all', 'changes', 'start_italic', 'start_strikethrough'))  #124 (line in Coconut source)

def _styles(terminal: Terminal) -> _Styles:  #136 (line in Coconut source)
    known = [  #137 (line in Coconut source)
        (ApplyStandout(), "smso"),  #138 (line in Coconut source)
        (RemoveStandout(), "rmso"),  #139 (line in Coconut source)
        (ApplyItalic(), "sitm"),  #140 (line in Coconut source)
        (RemoveItalic(), "ritm"),  #141 (line in Coconut source)
        (ApplyStrikethrough(), "smxx"),  #142 (line in Coconut source)
        (RemoveStrikethrough(), "rmxx"),  #143 (line in Coconut source)
        (ApplyUnderline(), "smul"),  #144 (line in Coconut source)
        (RemoveUnderline(), "rmul"),  #145 (line in Coconut source)
        (ApplyReverseVideo(), "rev"),  #146 (line in Coconut source)
        (ApplyDim(), "dim"),  #147 (line in Coconut source)
        (ApplyBold(), "bold")]  #148 (line in Coconut source)
    changes = frozendict(  #150 (line in Coconut source)
        ((change, output)  #151 (line in Coconut source)
        for change, name in known  #152 (line in Coconut source)
        for output in [_probe(terminal, name),]  #153 (line in Coconut source)
        if output is not None))  #154 (line in Coconut source)
    return _Styles(  #156 (line in Coconut source)
        _with_parameters(terminal, "sgr"),  #157 (line in Coconut source)
        changes,  #158 (line in Coconut source)
        changes.get(ApplyItalic(), b""),  #159 (line in Coconut source)
        changes.get(ApplyStrikethrough(), b""))  #160 (line in Coconut source)


# (blink can only be started with all of them)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styles)  #136 (line in Coconut source)


_starts: _coconut.typing.Sequence[(_coconut.typing.Tuple[Style, StyleStateChange])] = (  #165 (line in Coconut source)
    (standout, ApplyStandout()),  #166 (line in Coconut source)
    (underline, ApplyUnderline()),  #167 (line in Coconut source)
    (italic, ApplyItalic()),  #168 (line in Coconut source)
    (strikethrough, ApplyStrikethrough()),  #169 (line in Coconut source)
    (reverseVideo, ApplyReverseVideo()),  #170 (line in Coconut source)
    (dim, ApplyDim()),  #171 (line in Coconut source)
    (bold, ApplyBold()))  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

_sgr_order: _coconut.typing.Sequence[Style] = (standout, underline, reverseVideo, blink, dim, bold)  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #175 (line in Coconut source)


def _set_all(styles: _Styles, style: Style) -> bytes:  #178 (line in Coconut source)
    """Everything at once, which also makes the colors the default."""  #179 (line in Coconut source)
    return b"" if styles.set_all is None else b"".join([  #180 (line in Coconut source)
        styles.set_all(*(int(hasStyle(style, s)) for s in _sgr_order), 0, 0, 0),  #181 (line in Coconut source)
        styles.start_italic if hasStyle(style, italic) else b"",  #182 (line in Coconut source)
        styles.start_strikethrough if hasStyle(style, strikethrough) else b""])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #178 (line in Coconut source)


class _Colors(_coconut.typing.NamedTuple("_Colors", [("foreground", '_coconut.typing.Callable[[int], bytes]'), ("background", '_coconut.typing.Callable[[int], bytes]'), ("order", 'T.Tuple[int, ...]')])):  #187 (line in Coconut source)
    """How to change colors, some terminals having an order of their own for the first 8."""  #192 (line in Coconut source)


    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('foreground', 'background', 'order')  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        foreground: _coconut.typing.Callable[[int], bytes]  #187 (line in Coconut source)
        background: _coconut.typing.Callable[[int], bytes]  #187 (line in Coconut source)
        order: T.Tuple[int, ...]  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foreground, background, order,) = _coconut.data_field_getters(3)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foreground', 'background', 'order'))  #187 (line in Coconut source)

def _colors(terminal: Terminal) -> _Colors:  #195 (line in Coconut source)
    setters = [  #196 (line in Coconut source)
        _with_parameters(terminal, name) for name in ("setaf", "setab", "setf", "setb")]  #197 (line in Coconut source)
    _coconut_case_match_to_2 = setters  #199 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #200 (line in Coconut source)
    if TYPE_CHECKING:  #200 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #200 (line in Coconut source)
        _coconut_match_set_name_fore = _coconut_sentinel  #200 (line in Coconut source)
        _coconut_match_set_name_back = _coconut_sentinel  #200 (line in Coconut source)
        fore = _coconut_sentinel  #200 (line in Coconut source)
        back = _coconut_sentinel  #200 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 4):  #200 (line in Coconut source)
        _coconut_match_set_name_fore = _coconut_case_match_to_2[0]  #200 (line in Coconut source)
        _coconut_match_set_name_back = _coconut_case_match_to_2[1]  #200 (line in Coconut source)
        _coconut_case_match_check_2 = True  #200 (line in Coconut source)
    if _coconut_case_match_check_2:  #200 (line in Coconut source)
        fore = _coconut_match_set_name_fore  #200 (line in Coconut source)
        back = _coconut_match_set_name_back  #200 (line in Coconut source)
    if _coconut_case_match_check_2 and not (fore is not None and back is not None):  #200 (line in Coconut source)
        _coconut_case_match_check_2 = False  #200 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #200 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [fore, back, _, _] if fore is not None and back is not None:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            assert fore is not None and back is not None  #200 (line in Coconut source)
        return _Colors(fore, back, tuple(range(8)))  #201 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #202 (line in Coconut source)
            _coconut_match_set_name_fore = _coconut_sentinel  #202 (line in Coconut source)
            _coconut_match_set_name_back = _coconut_sentinel  #202 (line in Coconut source)
            fore = _coconut_sentinel  #202 (line in Coconut source)
            back = _coconut_sentinel  #202 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 4):  #202 (line in Coconut source)
            _coconut_match_set_name_fore = _coconut_case_match_to_2[2]  #202 (line in Coconut source)
            _coconut_match_set_name_back = _coconut_case_match_to_2[3]  #202 (line in Coconut source)
            _coconut_case_match_check_2 = True  #202 (line in Coconut source)
        if _coconut_case_match_check_2:  #202 (line in Coconut source)
            fore = _coconut_match_set_name_fore  #202 (line in Coconut source)
            back = _coconut_match_set_name_back  #202 (line in Coconut source)
        if _coconut_case_match_check_2 and not (fore is not None and back is not None):  #202 (line in Coconut source)
            _coconut_case_match_check_2 = False  #202 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #202 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [_, _, fore, back] if fore is not None and back is not None:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                assert fore is not None and back is not None  #202 (line in Coconut source)
            return _Colors(fore, back, (0, 4, 2, 6, 1, 5, 3, 7))  #203 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #204 (line in Coconut source)
        return _Colors(const(b""), const(b""), tuple(range(8)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_colors)  #195 (line in Coconut source)


def _window_size(fd: int) -> (_coconut.typing.Tuple[int, int]):  #209 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_h_0 = _os.get_terminal_size(fd)  #211 (line in Coconut source)


    return _coconut_where_w_0, _coconut_where_h_0  #210 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_window_size)  #209 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _write_color(colors: _Colors, in_back: bool, color: Color) -> bytes:  #214 (line in Coconut source)
    setter = colors.background if in_back else colors.foreground  #215 (line in Coconut source)
    _coconut_case_match_to_3 = color  #216 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #217 (line in Coconut source)
    if TYPE_CHECKING:  #217 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #217 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #217 (line in Coconut source)
        _coconut_match_set_name_g = _coconut_sentinel  #217 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #217 (line in Coconut source)
        r = _coconut_sentinel  #217 (line in Coconut source)
        g = _coconut_sentinel  #217 (line in Coconut source)
        b = _coconut_sentinel  #217 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, RGBColor):  #217 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, RGBColor, 'RGBColor', 3)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #217 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_5[0]  #217 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_match_temp_5[1]  #217 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_5[2]  #217 (line in Coconut source)
            _coconut_case_match_check_3 = True  #217 (line in Coconut source)
    if _coconut_case_match_check_3:  #217 (line in Coconut source)
        r = _coconut_match_set_name_r  #217 (line in Coconut source)
        g = _coconut_match_set_name_g  #217 (line in Coconut source)
        b = _coconut_match_set_name_b  #217 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #217 (line in Coconut source)
        return f"\x1b[{48 if in_back else 38};2;{r};{g};{b}m".encode()  #218 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #219 (line in Coconut source)
        if TYPE_CHECKING:  #219 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #219 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_sentinel  #219 (line in Coconut source)
            code = _coconut_sentinel  #219 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Color240):  #219 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, Color240, 'Color240', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #219 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_6[0]  #219 (line in Coconut source)
                _coconut_case_match_check_3 = True  #219 (line in Coconut source)
        if _coconut_case_match_check_3:  #219 (line in Coconut source)
            code = _coconut_match_set_name_code  #219 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #219 (line in Coconut source)
            return _coconut_tail_call_of(setter)(16 + code)  #220 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #221 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_sentinel  #221 (line in Coconut source)
            code = _coconut_sentinel  #221 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, ISOColor):  #221 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_3, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #221 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_7[0]  #221 (line in Coconut source)
                _coconut_case_match_check_3 = True  #221 (line in Coconut source)
        if _coconut_case_match_check_3:  #221 (line in Coconut source)
            code = _coconut_match_set_name_code  #221 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #221 (line in Coconut source)
            return _coconut_tail_call_of(setter)(colors.order[code] if code < 8 else code)  #222 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #216 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(RGBColor, 3)[0] or RGBColor) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Color240, 1)[0] or Color240) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(ISOColor, 1)[0] or ISOColor):  #216 (line in Coconut source)
                _coconut.match_already_handled()  #216 (line in Coconut source)
            else:  #216 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #216 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #216 (line in Coconut source)
            try: assert not _coconut.isinstance(color, (_coconut.unhandled_data_type(RGBColor, 3)[0] or RGBColor, _coconut.unhandled_data_type(Color240, 1)[0] or Color240, _coconut.unhandled_data_type(ISOColor, 1)[0] or ISOColor))  #216 (line in Coconut source)
            finally: pass  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_color)  #214 (line in Coconut source)


def _write_colors(colors: _Colors, attr: FixedAttr) -> bytes:  #225 (line in Coconut source)
    return b"".join(  #225 (line in Coconut source)
        (_write_color(colors, in_back, color.x)  #226 (line in Coconut source)
        for in_back,  #227 (line in Coconut source)
        color in ((False, attr.fixedForeColor), (True, attr.fixedBackColor))  #228 (line in Coconut source)
        if (isinstance)(color, Just)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_colors)  #225 (line in Coconut source)


def _write_changes(colors: _Colors, changes: DisplayAttrDiff) -> bytes:  #233 (line in Coconut source)
    return b"".join(  #233 (line in Coconut source)
        (_write_color(colors, in_back, change.color)  #234 (line in Coconut source)
        for in_back,  #235 (line in Coconut source)
        change in ((False, changes.foreColorDiff), (True, changes.backColorDiff))  #236 (line in Coconut source)
        if (isinstance)(change, SetColor)))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_changes)  #233 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    def _write_url(change: URLDiff) -> bytes:  #241 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, LinkTo, 'LinkTo', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EndLink, 'EndLink', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        if _coconut.isinstance(change, LinkTo):  #243 (line in Coconut source)
            url = _coconut.fields_of(LinkTo)(change)[0]  #243 (line in Coconut source)
            return b"\x1b]8;;" + url + b"\a"  #243 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EndLink, _coconut.typing.cast(EndLink, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #244 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_0):  #244 (line in Coconut source)
            return b"\x1b]8;;\a"  #244 (line in Coconut source)
        return b""  #245 (line in Coconut source)


else:  #241 (line in Coconut source)
    @_coconut_match_params('1 change', {"change": 'URLDiff', "return": 'bytes'})  #241 (line in Coconut source)
    def _write_url(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        if not _coconut_match_check_1:  #243 (line in Coconut source)
            if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, LinkTo):  #243 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LinkTo, 'LinkTo', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #243 (line in Coconut source)
                        _coconut_match_set_name_url = _coconut_match_temp_9[0]  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_1 = True  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)
                url = _coconut_match_set_name_url  #243 (line in Coconut source)

                return b"\x1b]8;;" + url + b"\a"  #243 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            if _coconut_match_args_len == 1:  #244 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, EndLink):  #244 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, EndLink, 'EndLink', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_1 = True  #244 (line in Coconut source)
            if _coconut_match_check_1:  #244 (line in Coconut source)

                return b"\x1b]8;;\a"  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #245 (line in Coconut source)
            if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_1 = True  #245 (line in Coconut source)
            if _coconut_match_check_1:  #245 (line in Coconut source)

                return b""  #245 (line in Coconut source)



        if _coconut_match_check_1 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_url:', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




def _to_default(change: DisplayColorDiff) -> bool:  #248 (line in Coconut source)
    return change == ColorToDefault()  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_default)  #248 (line in Coconut source)


def _set_attr(  #251 (line in Coconut source)
    styles: _Styles,  #252 (line in Coconut source)
    colors: _Colors,  #253 (line in Coconut source)
    default: _coconut.typing.Callable[[bool], bytes],  #254 (line in Coconut source)
    links: bool,  #255 (line in Coconut source)
    before: FixedAttr,  #256 (line in Coconut source)
    wanted: Attr,  #257 (line in Coconut source)
    changes: DisplayAttrDiff  #258 (line in Coconut source)
    ) -> bytes:  #259 (line in Coconut source)
    attr = fixDisplayAttr(before, wanted)  #260 (line in Coconut source)
    style = attr.fixedStyle  #261 (line in Coconut source)
# (the default for one color can only be had by going back to it for
#  everything)
    restart = _to_default(changes.foreColorDiff) or _to_default(changes.backColorDiff)  #264 (line in Coconut source)
    needed = (  #265 (line in Coconut source)
        [start for s, start in _starts if hasStyle(style, s)]  #266 (line in Coconut source)
        if restart  #267 (line in Coconut source)
        else list(changes.styleDiffs))  #268 (line in Coconut source)
    link = _write_url(changes.urlDiff) if links else b""  #270 (line in Coconut source)
    if styles.set_all is not None and (  #271 (line in Coconut source)
        any((change not in styles.changes for change in needed))  #272 (line in Coconut source)
        or restart  #273 (line in Coconut source)
        and hasStyle(style, blink)):  #274 (line in Coconut source)
        return link + _set_all(styles, style) + _write_colors(colors, attr)  #276 (line in Coconut source)
    each = b"".join((styles.changes.get(change, b"") for change in needed))  #277 (line in Coconut source)
    return (  #278 (line in Coconut source)
        link + default(False) + each + _write_colors(colors, attr) if restart  #279 (line in Coconut source)
        else link + each + _write_changes(colors, changes))  #280 (line in Coconut source)


# The output itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_attr)  #251 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _write_all(fd: int, content: bytes) -> Unit:  #287 (line in Coconut source)
    while True:  #287 (line in Coconut source)
        if not content:  #288 (line in Coconut source)
            return ()  #288 (line in Coconut source)
        try:  #288 (line in Coconut source)
            _coconut_tre_check_0 = _write_all is _coconut_recursive_func_0  #288 (line in Coconut source)
        except _coconut.NameError:  #288 (line in Coconut source)
            _coconut_tre_check_0 = False  #288 (line in Coconut source)
        if _coconut_tre_check_0:  #288 (line in Coconut source)
            (fd, content,) = (fd, content[_os.write(fd, content):],)  #288 (line in Coconut source)
            continue  #288 (line in Coconut source)
        else:  #288 (line in Coconut source)
            return _coconut_tail_call_of(_write_all)(fd, content[_os.write(fd, content):])  #288 (line in Coconut source)
        return None  #287 (line in Coconut source)


_coconut_recursive_func_0 = _write_all  #287 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #287 (line in Coconut source)


def _set_window_size(fd: int, region: DisplayRegion) -> Unit:  #291 (line in Coconut source)
    from fcntl import ioctl  #292 (line in Coconut source)
    from termios import TIOCSWINSZ  #293 (line in Coconut source)
    width, height = region  #294 (line in Coconut source)
    ioctl(fd, TIOCSWINSZ, _struct.pack("HHHH", height, width, 0, 0))  #295 (line in Coconut source)
    return ()  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_window_size)  #291 (line in Coconut source)


@do  #299 (line in Coconut source)
async def _reserve_terminfo(name: str, fd: int, mode: ColorMode) -> IO[Output]:  #300 (line in Coconut source)
    """A terminal that does what terminfo says."""  #301 (line in Coconut source)
    terminal = await setupTerm(name)  #302 (line in Coconut source)
    styles = _styles(terminal)  #303 (line in Coconut source)
    colors = _colors(terminal)  #304 (line in Coconut source)
    state = await newIORef(initialAssumedState)  #305 (line in Coconut source)
    links = await newIORef(False)  #306 (line in Coconut source)
    write: _coconut.typing.Callable[[bytes], IO[Unit]] = lambda content: IO(lambda: _write_all(fd, content))  #307 (line in Coconut source)
    probe: _coconut.typing.Callable[[str], bytes] = lambda capability: _probe(terminal, capability) or b""  #308 (line in Coconut source)
    move = _with_parameters(terminal, "cup")  #309 (line in Coconut source)
    reset = _require(terminal, "sgr0") + styles.changes.get(RemoveStrikethrough(), b"")  #310 (line in Coconut source)
    default: _coconut.typing.Callable[[bool], bytes] = lambda with_links: reset + (  #311 (line in Coconut source)
        _write_url(EndLink()) if with_links else b"")  #312 (line in Coconut source)

    @do  #315 (line in Coconut source)
    async def set_mode(which: Mode, on: bool) -> IO[Unit]:  #316 (line in Coconut source)
        if which == Hyperlink() and on != await readIORef(links):  #317 (line in Coconut source)
            await writeIORef(links, on)  #318 (line in Coconut source)
            await writeIORef(state, initialAssumedState)  #319 (line in Coconut source)
        return pure(())  #320 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_mode, None, lambda: {"Mode": lambda: Mode, "bool": lambda: bool, "IO": lambda: IO, "Unit": lambda: Unit})  #315 (line in Coconut source)


    @_coconut_tco  #322 (line in Coconut source)
    def context(output: Output, region: DisplayRegion) -> IO[DisplayContext]:  #322 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: DisplayContext(  #322 (line in Coconut source)
            contextDevice=output,  #323 (line in Coconut source)
            contextRegion=region,  #324 (line in Coconut source)
            writeMoveCursor=lambda x, y: move(y, x) if move is not None else b"",  #325 (line in Coconut source)
            writeShowCursor=probe("cnorm"),  #326 (line in Coconut source)
            writeHideCursor=probe("civis"),  #327 (line in Coconut source)
            writeSetAttr=_coconut_partial(_set_attr, styles, colors, default),  #328 (line in Coconut source)
            writeDefaultAttr=default,  #329 (line in Coconut source)
            writeRowEnd=_require(terminal, "el"),  #330 (line in Coconut source)
            inlineHack=IO(lambda: ())))  #331 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(context, None, lambda: {"Output": lambda: Output, "DisplayRegion": lambda: DisplayRegion, "IO": lambda: IO, "DisplayContext": lambda: DisplayContext})  #322 (line in Coconut source)


    if move is None:  #334 (line in Coconut source)
        return error('Terminal does not define required capability "cup"')  #335 (line in Coconut source)
    return pure(Output(  #336 (line in Coconut source)
        terminalID=name,  #337 (line in Coconut source)
        releaseTerminal=write(reset + probe("cnorm")),  #338 (line in Coconut source)
        reserveDisplay=write(probe("smcup") + _require(terminal, "clear")),  #339 (line in Coconut source)
        releaseDisplay=write(probe("rmcup") + probe("cnorm")),  #340 (line in Coconut source)
        setDisplayBounds=lambda region: IO(lambda: _set_window_size(fd, region)),  #341 (line in Coconut source)
        displayBounds=IO(lambda: _window_size(fd)),  #342 (line in Coconut source)
        outputByteBuffer=write,  #343 (line in Coconut source)
        supportsCursorVisibility=bool(probe("civis")),  #344 (line in Coconut source)
        supportsMode=(_coconut_complex_partial(_coconut.operator.eq, {1: Hyperlink()}, 2, ())),  #345 (line in Coconut source)
        setMode=set_mode,  #346 (line in Coconut source)
        getModeStatus=lambda which: readIORef(links) if which == Hyperlink() else IO(  #347 (line in Coconut source)
            lambda: False),  #348 (line in Coconut source)
        assumedStateRef=state,  #350 (line in Coconut source)
        mkDisplayContext=context,  #351 (line in Coconut source)
        ringTerminalBell=write(probe("bel")),  #352 (line in Coconut source)
        supportsBell=IO(lambda: bool(probe("bel"))),  #353 (line in Coconut source)
        supportsItalics=IO(lambda: bool(probe("sitm") and probe("ritm"))),  #354 (line in Coconut source)
        supportsStrikethrough=IO(lambda: bool(probe("smxx") and probe("rmxx"))),  #355 (line in Coconut source)
        outputColorMode=mode,  #356 (line in Coconut source)
        setOutputWindowTitle=const(IO(lambda: ()))))  #357 (line in Coconut source)


#: What turns each mode on and off, in terminals like xterm.

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reserve_terminfo)  #299 (line in Coconut source)


_switches: T.Dict[Mode, (_coconut.typing.Tuple[bytes, bytes])] = {  #362 (line in Coconut source)
    Mouse(): (b"\x1b[?1000h\x1b[?1002h\x1b[?1006h", b"\x1b[?1000l\x1b[?1002l\x1b[?1006l"),  #363 (line in Coconut source)
    Focus(): (b"\x1b[?1004h", b"\x1b[?1004l"),  #364 (line in Coconut source)
    BracketedPaste(): (b"\x1b[?2004h", b"\x1b[?2004l")}  #365 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #362 (line in Coconut source)


def _title(title: str) -> bytes:  #369 (line in Coconut source)
    _coconut_where_shown_0 = "".join((c if c.isprintable() else repr(c)[1:-1] for c in title))  #371 (line in Coconut source)


    return f"\x1b]2;{_coconut_where_shown_0}\a".encode()  #370 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title)  #369 (line in Coconut source)


@do  #374 (line in Coconut source)
async def _reserve_xterm(name: str, fd: int, mode: ColorMode) -> IO[Output]:  #375 (line in Coconut source)
    """A terminal that can also tell about the mouse, and so on."""  #376 (line in Coconut source)
    basic = await _reserve_terminfo("xterm" if name == "xterm-color" else name, fd, mode)  #377 (line in Coconut source)
    on: T.Dict[Mode, IORef[bool]] = {which: unIO(newIORef(False)) for which in _switches}  #378 (line in Coconut source)

    @do  #380 (line in Coconut source)
    async def set_mode(which: Mode, wanted: bool) -> IO[Unit]:  #381 (line in Coconut source)
        if which not in on:  #382 (line in Coconut source)
            return basic.setMode(which, wanted)  #383 (line in Coconut source)
        if wanted != await readIORef(on[which]):  #384 (line in Coconut source)
            await basic.outputByteBuffer(_switches[which][0 if wanted else 1])  #385 (line in Coconut source)
            await writeIORef(on[which], wanted)  #386 (line in Coconut source)
        return pure(())  #387 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_mode, None, lambda: {"Mode": lambda: Mode, "bool": lambda: bool, "IO": lambda: IO, "Unit": lambda: Unit})  #380 (line in Coconut source)


    @do  #389 (line in Coconut source)
    async def release() -> IO[Unit]:  #390 (line in Coconut source)
        await set_mode(BracketedPaste(), False)  #391 (line in Coconut source)
        await set_mode(Mouse(), False)  #392 (line in Coconut source)
        await set_mode(Focus(), False)  #393 (line in Coconut source)
        return basic.releaseTerminal  #394 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(release, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #389 (line in Coconut source)


    @do  #396 (line in Coconut source)
    async def context(output: Output, region: DisplayRegion) -> IO[DisplayContext]:  #397 (line in Coconut source)
        made: DisplayContext = await basic.mkDisplayContext(output, region)  #398 (line in Coconut source)
# (for the background's color not to be in the rest of the line)
        return pure(made._replace(inlineHack=output.outputByteBuffer(b"\x1b[K")))  #400 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(context, None, lambda: {"Output": lambda: Output, "DisplayRegion": lambda: DisplayRegion, "IO": lambda: IO, "DisplayContext": lambda: DisplayContext})  #396 (line in Coconut source)


    return pure(basic._replace(  #402 (line in Coconut source)
        terminalID=basic.terminalID + " (xterm-color)",  #403 (line in Coconut source)
        releaseTerminal=release(),  #404 (line in Coconut source)
        mkDisplayContext=context,  #405 (line in Coconut source)
        supportsMode=const(True),  #406 (line in Coconut source)
        getModeStatus=lambda which: readIORef(  #407 (line in Coconut source)
            on[which]  #408 (line in Coconut source)
        ) if which in on else basic.getModeStatus(which),  #409 (line in Coconut source)
        setMode=set_mode,  #410 (line in Coconut source)
        setOutputWindowTitle=lambda title: basic.outputByteBuffer(_title(title))))  #411 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reserve_xterm)  #374 (line in Coconut source)


@do  #415 (line in Coconut source)
async def buildOutput(config: VtyUserConfig, settings: UnixSettings) -> IO[Output]:  #416 (line in Coconut source)
    """buildOutput :: VtyUserConfig -> UnixSettings -> IO Output"""  #417 (line in Coconut source)
    name = settings.settingTermName  #418 (line in Coconut source)
    _coconut_case_match_to_4 = config.configPreferredColorMode  #419 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #420 (line in Coconut source)
    if TYPE_CHECKING:  #420 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #420 (line in Coconut source)
        _coconut_match_set_name_preferred = _coconut_sentinel  #420 (line in Coconut source)
        preferred = _coconut_sentinel  #420 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #420 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #420 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #420 (line in Coconut source)
            _coconut_match_set_name_preferred = _coconut_match_temp_12[0]  #420 (line in Coconut source)
            _coconut_case_match_check_4 = True  #420 (line in Coconut source)
    if _coconut_case_match_check_4:  #420 (line in Coconut source)
        preferred = _coconut_match_set_name_preferred  #420 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #420 (line in Coconut source)
        if TYPE_CHECKING:  #420 (line in Coconut source)
            try: assert _coconut.isinstance(config.configPreferredColorMode, Just)  #420 (line in Coconut source)
            finally: pass  #420 (line in Coconut source)
        mode = preferred  #420 (line in Coconut source)
    else:  #421 (line in Coconut source)
        if TYPE_CHECKING:  #421 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #421 (line in Coconut source)
            try: assert not _coconut.isinstance(config.configPreferredColorMode, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #421 (line in Coconut source)
            finally: pass  #421 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #421 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #421 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #421 (line in Coconut source)
                _coconut_case_match_check_4 = True  #421 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #421 (line in Coconut source)
            if TYPE_CHECKING:  #421 (line in Coconut source)
                try: assert _coconut.isinstance(config.configPreferredColorMode, Nothing)  #421 (line in Coconut source)
                finally: pass  #421 (line in Coconut source)
            mode = await detectColorMode(name)  #421 (line in Coconut source)
        else:  #419 (line in Coconut source)
            if TYPE_CHECKING:  #419 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #419 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #419 (line in Coconut source)
                    _coconut.match_already_handled()  #419 (line in Coconut source)
                else:  #419 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #419 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #419 (line in Coconut source)

            if _coconut_case_match_check_4 is False:  #419 (line in Coconut source)
                raise _coconut_MatchError('mode = match config.configPreferredColorMode:', _coconut_case_match_to_4)  #419 (line in Coconut source)

    reserve = (  #422 (line in Coconut source)
        _reserve_xterm  #423 (line in Coconut source)
        if name.startswith(("xterm", "screen", "tmux", "rxvt"))  #424 (line in Coconut source)
        else _reserve_terminfo)  #425 (line in Coconut source)
    return reserve(name, settings.settingOutputFd, mode)  #427 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildOutput)  #415 (line in Coconut source)


__all__ = [  #430 (line in Coconut source)
    "detectColorMode",  #431 (line in Coconut source)
    "buildOutput"]  #432 (line in Coconut source)
