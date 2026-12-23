#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x57eda2e2

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../../prelude-source/Graphics/Vty/Platform/Unix/Output.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Platform.Unix.Output: what to write to a terminal, from what
terminfo says it can do.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
from prelude.Graphics.Vty.Attributes.Color import Color  #19 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color240  #19 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode  #19 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode16  #19 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode240  #19 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode8  #19 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import FullColor  #19 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ISOColor  #19 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import NoColor  #19 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import RGBColor  #19 (line in Coconut source)
from prelude.Graphics.Vty.Config import VtyUserConfig  #22 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyBold  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyDim  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyItalic  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyReverseVideo  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyStandout  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyStrikethrough  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ApplyUnderline  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import ColorToDefault  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import DisplayAttrDiff  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import DisplayColorDiff  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import EndLink  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import LinkTo  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import RemoveItalic  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import RemoveStandout  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import RemoveStrikethrough  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import RemoveUnderline  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import SetColor  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import StyleStateChange  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import URLDiff  #23 (line in Coconut source)
from prelude.Graphics.Vty.DisplayAttributes import fixDisplayAttr  #23 (line in Coconut source)
from prelude.Graphics.Vty.Image import DisplayRegion  #28 (line in Coconut source)
from prelude.Graphics.Vty.Output import BracketedPaste  #29 (line in Coconut source)
from prelude.Graphics.Vty.Output import DisplayContext  #29 (line in Coconut source)
from prelude.Graphics.Vty.Output import Focus  #29 (line in Coconut source)
from prelude.Graphics.Vty.Output import Hyperlink  #29 (line in Coconut source)
from prelude.Graphics.Vty.Output import Mode  #29 (line in Coconut source)
from prelude.Graphics.Vty.Output import Mouse  #29 (line in Coconut source)
from prelude.Graphics.Vty.Output import Output  #29 (line in Coconut source)
from prelude.Graphics.Vty.Output import initialAssumedState  #29 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Settings import UnixSettings  #32 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import Terminal  #33 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import getCapability  #33 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import setupTerm  #33 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetNum  #33 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput  #33 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput1  #33 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def detectColorMode(name: str) -> IO[ColorMode]:  #38 (line in Coconut source)
    """
    detectColorMode :: String -> IO ColorMode
    -- which colors a terminal has; those with every color say so in the
    --  environment variable COLORTERM
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(setupTerm(name).__fmap__)(lambda terminal: _color_mode(  #44 (line in Coconut source)
        fromMaybe(0, getCapability(terminal, tiGetNum("colors"))), _os.environ.get("COLORTERM", "")))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(detectColorMode)  #38 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def _color_mode(colors: int, colorterm: str) -> ColorMode:  #49 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('2 colors, colorterm', {"colors": 'int', "colorterm": 'str', "return": 'ColorMode'})  #50 (line in Coconut source)
    def _color_mode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        if TYPE_CHECKING:  #49 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #49 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_sentinel  #51 (line in Coconut source)
                colors = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #51 (line in Coconut source)
                if colors < 8:  #51 (line in Coconut source)

                    return _coconut_tail_call_of(NoColor)()  #51 (line in Coconut source)
                else:  #51 (line in Coconut source)
                    _coconut_match_check_0 = False  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #52 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_sentinel  #52 (line in Coconut source)
                colors = _coconut_sentinel  #52 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #52 (line in Coconut source)
                if colors < 16:  #52 (line in Coconut source)

                    return _coconut_tail_call_of(ColorMode8)()  #52 (line in Coconut source)
                else:  #52 (line in Coconut source)
                    _coconut_match_check_0 = False  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
            if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                if _coconut_match_args[0] == 16:  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)

                return _coconut_tail_call_of(ColorMode16)()  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #54 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_sentinel  #54 (line in Coconut source)
                colors = _coconut_sentinel  #54 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("colors" not in _coconut_match_kwargs):  #54 (line in Coconut source)
                _coconut_match_set_name_colors = _coconut_match_args[0]  #54 (line in Coconut source)
                if not _coconut_match_kwargs:  #54 (line in Coconut source)
                    _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                colors = _coconut_match_set_name_colors  #54 (line in Coconut source)
                if colors < 256:  #54 (line in Coconut source)

                    return _coconut_tail_call_of(ColorMode240)(colors - 16)  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut_match_check_0 = False  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #55 (line in Coconut source)
            if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_check_0 = False  #55 (line in Coconut source)
                if not _coconut_match_check_0:  #55 (line in Coconut source)
                    if _coconut_match_temp_0 == "truecolor":  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)

                if not _coconut_match_check_0:  #55 (line in Coconut source)
                    if _coconut_match_temp_0 == "24bit":  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)


            if _coconut_match_check_0:  #55 (line in Coconut source)

                return _coconut_tail_call_of(FullColor)()  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
            if _coconut_match_args_len == 2:  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)

                return _coconut_tail_call_of(ColorMode240)(240)  #56 (line in Coconut source)


# Looking up what a terminal can do:



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _color_mode:', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




@_coconut_tco  #62 (line in Coconut source)
def _probe(terminal: Terminal, name: str) -> _coconut.typing.Optional[bytes]:  #62 (line in Coconut source)
    _coconut_case_match_to_0 = getCapability(terminal, tiGetOutput1(name))  #63 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
    if TYPE_CHECKING:  #64 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #64 (line in Coconut source)
        _coconut_match_set_name_output = _coconut_sentinel  #64 (line in Coconut source)
        output = _coconut_sentinel  #64 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #64 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #64 (line in Coconut source)
            _coconut_match_set_name_output = _coconut_match_temp_1[0]  #64 (line in Coconut source)
            _coconut_case_match_check_0 = True  #64 (line in Coconut source)
    if _coconut_case_match_check_0:  #64 (line in Coconut source)
        output = _coconut_match_set_name_output  #64 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
        return _coconut_tail_call_of(output.encode)("latin-1")  #64 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #65 (line in Coconut source)
        if TYPE_CHECKING:  #65 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #65 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #65 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #65 (line in Coconut source)
                _coconut_case_match_check_0 = True  #65 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
            return None  #65 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #63 (line in Coconut source)
                _coconut.match_already_handled()  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #63 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #63 (line in Coconut source)

    raise _coconut_MatchError('match getCapability(terminal, tiGetOutput1(name)):', _coconut_case_match_to_0)  #63 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_probe)  #62 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _require(terminal: Terminal, name: str) -> bytes:  #68 (line in Coconut source)
    _coconut_where_output_0 = _probe(terminal, name)  #70 (line in Coconut source)


    if _coconut_where_output_0 is not None:  #69 (line in Coconut source)
        return _coconut_where_output_0  #69 (line in Coconut source)
    return _coconut_tail_call_of(error)(f'Terminal does not define required capability "{name}"')  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_require)  #68 (line in Coconut source)


def _with_parameters(terminal: Terminal, name: str) -> _coconut.typing.Optional[(_coconut.typing.Callable[..., bytes])]:  #73 (line in Coconut source)
    _coconut_case_match_to_1 = getCapability(terminal, tiGetOutput(name))  #74 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #75 (line in Coconut source)
        _coconut_match_set_name_output = _coconut_sentinel  #75 (line in Coconut source)
        output = _coconut_sentinel  #75 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #75 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #75 (line in Coconut source)
            _coconut_match_set_name_output = _coconut_match_temp_3[0]  #75 (line in Coconut source)
            _coconut_case_match_check_1 = True  #75 (line in Coconut source)
    if _coconut_case_match_check_1:  #75 (line in Coconut source)
        output = _coconut_match_set_name_output  #75 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #75 (line in Coconut source)
        return lambda *params: output(*params).encode("latin-1")  #75 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #76 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #76 (line in Coconut source)
                _coconut_case_match_check_1 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #76 (line in Coconut source)
            return None  #76 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #74 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #74 (line in Coconut source)
                _coconut.match_already_handled()  #74 (line in Coconut source)
            else:  #74 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #74 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #74 (line in Coconut source)

    raise _coconut_MatchError('match getCapability(terminal, tiGetOutput(name)):', _coconut_case_match_to_1)  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_parameters)  #73 (line in Coconut source)


class _Styles(_coconut.typing.NamedTuple("_Styles", [("set_all", '_coconut.typing.Optional[(_coconut.typing.Callable[..., bytes])]'), ("changes", 'T.Any'), ("start_italic", 'bytes'), ("start_strikethrough", 'bytes')])):  #79 (line in Coconut source)
    """
    How to change how text looks: all at once (except for italic and
    strikethrough), or one change at a time, for those that it has.
    """  #88 (line in Coconut source)


    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('set_all', 'changes', 'start_italic', 'start_strikethrough')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        set_all: _coconut.typing.Optional[(_coconut.typing.Callable[..., bytes])]  #79 (line in Coconut source)
        changes: T.Any  #79 (line in Coconut source)
        start_italic: bytes  #79 (line in Coconut source)
        start_strikethrough: bytes  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (set_all, changes, start_italic, start_strikethrough,) = _coconut.data_field_getters(4)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('set_all', 'changes', 'start_italic', 'start_strikethrough'))  #79 (line in Coconut source)

def _styles(terminal: Terminal) -> _Styles:  #91 (line in Coconut source)
    known = [  #92 (line in Coconut source)
        (ApplyStandout(), "smso"),  #93 (line in Coconut source)
        (RemoveStandout(), "rmso"),  #94 (line in Coconut source)
        (ApplyItalic(), "sitm"),  #95 (line in Coconut source)
        (RemoveItalic(), "ritm"),  #96 (line in Coconut source)
        (ApplyStrikethrough(), "smxx"),  #97 (line in Coconut source)
        (RemoveStrikethrough(), "rmxx"),  #98 (line in Coconut source)
        (ApplyUnderline(), "smul"),  #99 (line in Coconut source)
        (RemoveUnderline(), "rmul"),  #100 (line in Coconut source)
        (ApplyReverseVideo(), "rev"),  #101 (line in Coconut source)
        (ApplyDim(), "dim"),  #102 (line in Coconut source)
        (ApplyBold(), "bold")]  #103 (line in Coconut source)
    changes = frozendict(  #105 (line in Coconut source)
        ((change, output) for change, name in known for output in [_probe(terminal, name),] if output is not None))  #106 (line in Coconut source)
    return _Styles(  #108 (line in Coconut source)
        _with_parameters(terminal, "sgr"),  #109 (line in Coconut source)
        changes,  #110 (line in Coconut source)
        changes.get(ApplyItalic(), b""),  #111 (line in Coconut source)
        changes.get(ApplyStrikethrough(), b""))  #112 (line in Coconut source)


# (blink can only be started with all of them)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styles)  #91 (line in Coconut source)


_starts: _coconut.typing.Sequence[(_coconut.typing.Tuple[Style, StyleStateChange])] = (  #117 (line in Coconut source)
    (standout, ApplyStandout()),  #118 (line in Coconut source)
    (underline, ApplyUnderline()),  #119 (line in Coconut source)
    (italic, ApplyItalic()),  #120 (line in Coconut source)
    (strikethrough, ApplyStrikethrough()),  #121 (line in Coconut source)
    (reverseVideo, ApplyReverseVideo()),  #122 (line in Coconut source)
    (dim, ApplyDim()),  #123 (line in Coconut source)
    (bold, ApplyBold()))  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

_sgr_order: _coconut.typing.Sequence[Style] = (standout, underline, reverseVideo, blink, dim, bold)  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


def _set_all(styles: _Styles, style: Style) -> bytes:  #130 (line in Coconut source)
    """Everything at once, which also makes the colors the default."""  #131 (line in Coconut source)
    return b"" if styles.set_all is None else b"".join([  #132 (line in Coconut source)
        styles.set_all(*(int(hasStyle(style, s)) for s in _sgr_order), 0, 0, 0),  #133 (line in Coconut source)
        styles.start_italic if hasStyle(style, italic) else b"",  #134 (line in Coconut source)
        styles.start_strikethrough if hasStyle(style, strikethrough) else b""])  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #130 (line in Coconut source)


class _Colors(_coconut.typing.NamedTuple("_Colors", [("foreground", '_coconut.typing.Callable[[int], bytes]'), ("background", '_coconut.typing.Callable[[int], bytes]'), ("order", 'T.Tuple[int, ...]')])):  #139 (line in Coconut source)
    """How to change colors, some terminals having an order of their own for the first 8."""  #140 (line in Coconut source)


    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('foreground', 'background', 'order')  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        foreground: _coconut.typing.Callable[[int], bytes]  #139 (line in Coconut source)
        background: _coconut.typing.Callable[[int], bytes]  #139 (line in Coconut source)
        order: T.Tuple[int, ...]  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foreground, background, order,) = _coconut.data_field_getters(3)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foreground', 'background', 'order'))  #139 (line in Coconut source)

def _colors(terminal: Terminal) -> _Colors:  #143 (line in Coconut source)
    setters = [_with_parameters(terminal, name) for name in ("setaf", "setab", "setf", "setb")]  #144 (line in Coconut source)
    _coconut_case_match_to_2 = setters  #145 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #146 (line in Coconut source)
        _coconut_match_set_name_fore = _coconut_sentinel  #146 (line in Coconut source)
        _coconut_match_set_name_back = _coconut_sentinel  #146 (line in Coconut source)
        fore = _coconut_sentinel  #146 (line in Coconut source)
        back = _coconut_sentinel  #146 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 4):  #146 (line in Coconut source)
        _coconut_match_set_name_fore = _coconut_case_match_to_2[0]  #146 (line in Coconut source)
        _coconut_match_set_name_back = _coconut_case_match_to_2[1]  #146 (line in Coconut source)
        _coconut_case_match_check_2 = True  #146 (line in Coconut source)
    if _coconut_case_match_check_2:  #146 (line in Coconut source)
        fore = _coconut_match_set_name_fore  #146 (line in Coconut source)
        back = _coconut_match_set_name_back  #146 (line in Coconut source)
    if _coconut_case_match_check_2 and not (fore is not None and back is not None):  #146 (line in Coconut source)
        _coconut_case_match_check_2 = False  #146 (line in Coconut source)
    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #146 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [fore, back, _, _] if fore is not None and back is not None:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            assert fore is not None and back is not None  #146 (line in Coconut source)
        return _Colors(fore, back, tuple(range(8)))  #147 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #148 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #148 (line in Coconut source)
            _coconut_match_set_name_fore = _coconut_sentinel  #148 (line in Coconut source)
            _coconut_match_set_name_back = _coconut_sentinel  #148 (line in Coconut source)
            fore = _coconut_sentinel  #148 (line in Coconut source)
            back = _coconut_sentinel  #148 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 4):  #148 (line in Coconut source)
            _coconut_match_set_name_fore = _coconut_case_match_to_2[2]  #148 (line in Coconut source)
            _coconut_match_set_name_back = _coconut_case_match_to_2[3]  #148 (line in Coconut source)
            _coconut_case_match_check_2 = True  #148 (line in Coconut source)
        if _coconut_case_match_check_2:  #148 (line in Coconut source)
            fore = _coconut_match_set_name_fore  #148 (line in Coconut source)
            back = _coconut_match_set_name_back  #148 (line in Coconut source)
        if _coconut_case_match_check_2 and not (fore is not None and back is not None):  #148 (line in Coconut source)
            _coconut_case_match_check_2 = False  #148 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #148 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [_, _, fore, back] if fore is not None and back is not None:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #148 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                assert fore is not None and back is not None  #148 (line in Coconut source)
            return _Colors(fore, back, (0, 4, 2, 6, 1, 5, 3, 7))  #149 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #150 (line in Coconut source)
        return _Colors(const(b""), const(b""), tuple(range(8)))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_colors)  #143 (line in Coconut source)


def _window_size(fd: int) -> (_coconut.typing.Tuple[int, int]):  #155 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_h_0 = _os.get_terminal_size(fd)  #157 (line in Coconut source)


    return _coconut_where_w_0, _coconut_where_h_0  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_window_size)  #155 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _write_color(colors: _Colors, in_back: bool, color: Color) -> bytes:  #160 (line in Coconut source)
    setter = colors.background if in_back else colors.foreground  #161 (line in Coconut source)
    _coconut_case_match_to_3 = color  #162 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #163 (line in Coconut source)
    if TYPE_CHECKING:  #163 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #163 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #163 (line in Coconut source)
        _coconut_match_set_name_g = _coconut_sentinel  #163 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #163 (line in Coconut source)
        r = _coconut_sentinel  #163 (line in Coconut source)
        g = _coconut_sentinel  #163 (line in Coconut source)
        b = _coconut_sentinel  #163 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, RGBColor):  #163 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, RGBColor, 'RGBColor', 3)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #163 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_5[0]  #163 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_match_temp_5[1]  #163 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_5[2]  #163 (line in Coconut source)
            _coconut_case_match_check_3 = True  #163 (line in Coconut source)
    if _coconut_case_match_check_3:  #163 (line in Coconut source)
        r = _coconut_match_set_name_r  #163 (line in Coconut source)
        g = _coconut_match_set_name_g  #163 (line in Coconut source)
        b = _coconut_match_set_name_b  #163 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #163 (line in Coconut source)
        return f"\x1b[{48 if in_back else 38};2;{r};{g};{b}m".encode()  #164 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #165 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_sentinel  #165 (line in Coconut source)
            code = _coconut_sentinel  #165 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Color240):  #165 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, Color240, 'Color240', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #165 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_6[0]  #165 (line in Coconut source)
                _coconut_case_match_check_3 = True  #165 (line in Coconut source)
        if _coconut_case_match_check_3:  #165 (line in Coconut source)
            code = _coconut_match_set_name_code  #165 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #165 (line in Coconut source)
            return _coconut_tail_call_of(setter)(16 + code)  #166 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #167 (line in Coconut source)
        if TYPE_CHECKING:  #167 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #167 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_sentinel  #167 (line in Coconut source)
            code = _coconut_sentinel  #167 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, ISOColor):  #167 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_3, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #167 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_7[0]  #167 (line in Coconut source)
                _coconut_case_match_check_3 = True  #167 (line in Coconut source)
        if _coconut_case_match_check_3:  #167 (line in Coconut source)
            code = _coconut_match_set_name_code  #167 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #167 (line in Coconut source)
            return _coconut_tail_call_of(setter)(colors.order[code] if code < 8 else code)  #168 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #162 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(RGBColor, 3)[0] or RGBColor) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Color240, 1)[0] or Color240) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(ISOColor, 1)[0] or ISOColor):  #162 (line in Coconut source)
                _coconut.match_already_handled()  #162 (line in Coconut source)
            else:  #162 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #162 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #162 (line in Coconut source)
            try: assert not _coconut.isinstance(color, (_coconut.unhandled_data_type(RGBColor, 3)[0] or RGBColor, _coconut.unhandled_data_type(Color240, 1)[0] or Color240, _coconut.unhandled_data_type(ISOColor, 1)[0] or ISOColor))  #162 (line in Coconut source)
            finally: pass  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_color)  #160 (line in Coconut source)


def _write_colors(colors: _Colors, attr: FixedAttr) -> bytes:  #171 (line in Coconut source)
    return b"".join(  #171 (line in Coconut source)
        (_write_color(colors, in_back, color.x)  #172 (line in Coconut source)
        for in_back, color in ((False, attr.fixedForeColor), (True, attr.fixedBackColor)) if (isinstance)(color, Just)))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_colors)  #171 (line in Coconut source)


def _write_changes(colors: _Colors, changes: DisplayAttrDiff) -> bytes:  #177 (line in Coconut source)
    return b"".join(  #177 (line in Coconut source)
        (_write_color(colors, in_back, change.color)  #178 (line in Coconut source)
        for in_back, change in ((False, changes.foreColorDiff), (True, changes.backColorDiff))  #179 (line in Coconut source)
        if (isinstance)(change, SetColor)))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_changes)  #177 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    def _write_url(change: URLDiff) -> bytes:  #184 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    @_coconut_match_params('1 change', {"change": 'URLDiff', "return": 'bytes'})  #184 (line in Coconut source)
    def _write_url(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        if TYPE_CHECKING:  #184 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #184 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        if not _coconut_match_check_1:  #186 (line in Coconut source)
            if TYPE_CHECKING:  #186 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_sentinel  #186 (line in Coconut source)
                url = _coconut_sentinel  #186 (line in Coconut source)
            if _coconut_match_args_len == 1:  #186 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, LinkTo):  #186 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LinkTo, 'LinkTo', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_url = _coconut_match_temp_9[0]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                url = _coconut_match_set_name_url  #186 (line in Coconut source)

                return b"\x1b]8;;" + url + b"\a"  #186 (line in Coconut source)

        if not _coconut_match_check_1:  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #187 (line in Coconut source)
            if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, EndLink):  #187 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, EndLink, 'EndLink', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_1 = True  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)

                return b"\x1b]8;;\a"  #187 (line in Coconut source)

        if not _coconut_match_check_1:  #188 (line in Coconut source)
            if TYPE_CHECKING:  #188 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #188 (line in Coconut source)
            if _coconut_match_args_len == 1:  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_1 = True  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)

                return b""  #188 (line in Coconut source)



        if _coconut_match_check_1 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_url:', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




def _to_default(change: DisplayColorDiff) -> bool:  #191 (line in Coconut source)
    return change == ColorToDefault()  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_default)  #191 (line in Coconut source)


def _set_attr(  #194 (line in Coconut source)
    styles: _Styles,  #195 (line in Coconut source)
    colors: _Colors,  #196 (line in Coconut source)
    default: _coconut.typing.Callable[[bool], bytes],  #197 (line in Coconut source)
    links: bool,  #198 (line in Coconut source)
    before: FixedAttr,  #199 (line in Coconut source)
    wanted: Attr,  #200 (line in Coconut source)
    changes: DisplayAttrDiff,  #201 (line in Coconut source)
    ) -> bytes:  #202 (line in Coconut source)
    attr = fixDisplayAttr(before, wanted)  #203 (line in Coconut source)
    style = attr.fixedStyle  #204 (line in Coconut source)
# (the default for one color can only be had by going back to it for
#  everything)
    restart = _to_default(changes.foreColorDiff) or _to_default(changes.backColorDiff)  #207 (line in Coconut source)
    needed = [start for s, start in _starts if hasStyle(style, s)] if restart else list(changes.styleDiffs)  #208 (line in Coconut source)
    link = _write_url(changes.urlDiff) if links else b""  #209 (line in Coconut source)
    if styles.set_all is not None and (  #210 (line in Coconut source)
        any((change not in styles.changes for change in needed)) or restart and hasStyle(style, blink)):  #211 (line in Coconut source)
        return link + _set_all(styles, style) + _write_colors(colors, attr)  #213 (line in Coconut source)
    each = b"".join((styles.changes.get(change, b"") for change in needed))  #214 (line in Coconut source)
    return (  #215 (line in Coconut source)
        link + default(False) + each + _write_colors(colors, attr) if restart  #216 (line in Coconut source)
        else link + each + _write_changes(colors, changes))  #217 (line in Coconut source)


# The output itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_attr)  #194 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _write_all(fd: int, content: bytes) -> Unit:  #224 (line in Coconut source)
    while True:  #224 (line in Coconut source)
        if not content:  #225 (line in Coconut source)
            return ()  #225 (line in Coconut source)
        try:  #225 (line in Coconut source)
            _coconut_tre_check_0 = _write_all is _coconut_recursive_func_0  #225 (line in Coconut source)
        except _coconut.NameError:  #225 (line in Coconut source)
            _coconut_tre_check_0 = False  #225 (line in Coconut source)
        if _coconut_tre_check_0:  #225 (line in Coconut source)
            (fd, content,) = (fd, content[_os.write(fd, content):],)  #225 (line in Coconut source)
            continue  #225 (line in Coconut source)
        else:  #225 (line in Coconut source)
            return _coconut_tail_call_of(_write_all)(fd, content[_os.write(fd, content):])  #225 (line in Coconut source)
        return None  #224 (line in Coconut source)


_coconut_recursive_func_0 = _write_all  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #224 (line in Coconut source)


def _set_window_size(fd: int, region: DisplayRegion) -> Unit:  #228 (line in Coconut source)
    from fcntl import ioctl  #229 (line in Coconut source)
    from termios import TIOCSWINSZ  #230 (line in Coconut source)
    width, height = region  #231 (line in Coconut source)
    ioctl(fd, TIOCSWINSZ, _struct.pack("HHHH", height, width, 0, 0))  #232 (line in Coconut source)
    return ()  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_window_size)  #228 (line in Coconut source)


@do  #236 (line in Coconut source)
async def _reserve_terminfo(name: str, fd: int, mode: ColorMode) -> IO[Output]:  #237 (line in Coconut source)
    """A terminal that does what terminfo says."""  #238 (line in Coconut source)
    terminal = await setupTerm(name)  #239 (line in Coconut source)
    styles = _styles(terminal)  #240 (line in Coconut source)
    colors = _colors(terminal)  #241 (line in Coconut source)
    state = await newIORef(initialAssumedState)  #242 (line in Coconut source)
    links = await newIORef(False)  #243 (line in Coconut source)
    write: _coconut.typing.Callable[[bytes], IO[Unit]] = lambda content: IO(lambda: _write_all(fd, content))  #244 (line in Coconut source)
    probe: _coconut.typing.Callable[[str], bytes] = lambda capability: _probe(terminal, capability) or b""  #245 (line in Coconut source)
    move = _with_parameters(terminal, "cup")  #246 (line in Coconut source)
    reset = _require(terminal, "sgr0") + styles.changes.get(RemoveStrikethrough(), b"")  #247 (line in Coconut source)
    default: _coconut.typing.Callable[[bool], bytes] = lambda with_links: reset + (_write_url(EndLink()) if with_links else b"")  #248 (line in Coconut source)

    @do  #250 (line in Coconut source)
    async def set_mode(which: Mode, on: bool) -> IO[Unit]:  #251 (line in Coconut source)
        if which == Hyperlink() and on != await readIORef(links):  #252 (line in Coconut source)
            await writeIORef(links, on)  #253 (line in Coconut source)
            await writeIORef(state, initialAssumedState)  #254 (line in Coconut source)
        return pure(())  #255 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_mode, None, lambda: {"Mode": lambda: Mode, "bool": lambda: bool, "IO": lambda: IO, "Unit": lambda: Unit})  #250 (line in Coconut source)


    @_coconut_tco  #257 (line in Coconut source)
    def context(output: Output, region: DisplayRegion) -> IO[DisplayContext]:  #257 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: DisplayContext(  #257 (line in Coconut source)
            contextDevice=output,  #258 (line in Coconut source)
            contextRegion=region,  #259 (line in Coconut source)
            writeMoveCursor=lambda x, y: move(y, x) if move is not None else b"",  #260 (line in Coconut source)
            writeShowCursor=probe("cnorm"),  #261 (line in Coconut source)
            writeHideCursor=probe("civis"),  #262 (line in Coconut source)
            writeSetAttr=_coconut_partial(_set_attr, styles, colors, default),  #263 (line in Coconut source)
            writeDefaultAttr=default,  #264 (line in Coconut source)
            writeRowEnd=_require(terminal, "el"),  #265 (line in Coconut source)
            inlineHack=IO(lambda: ())))  #266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(context, None, lambda: {"Output": lambda: Output, "DisplayRegion": lambda: DisplayRegion, "IO": lambda: IO, "DisplayContext": lambda: DisplayContext})  #257 (line in Coconut source)


    if move is None:  #269 (line in Coconut source)
        return error('Terminal does not define required capability "cup"')  #270 (line in Coconut source)
    return pure(Output(  #271 (line in Coconut source)
        terminalID=name,  #272 (line in Coconut source)
        releaseTerminal=write(reset + probe("cnorm")),  #273 (line in Coconut source)
        reserveDisplay=write(probe("smcup") + _require(terminal, "clear")),  #274 (line in Coconut source)
        releaseDisplay=write(probe("rmcup") + probe("cnorm")),  #275 (line in Coconut source)
        setDisplayBounds=lambda region: IO(lambda: _set_window_size(fd, region)),  #276 (line in Coconut source)
        displayBounds=IO(lambda: _window_size(fd)),  #277 (line in Coconut source)
        outputByteBuffer=write,  #278 (line in Coconut source)
        supportsCursorVisibility=bool(probe("civis")),  #279 (line in Coconut source)
        supportsMode=(_coconut_complex_partial(_coconut.operator.eq, {1: Hyperlink()}, 2, ())),  #280 (line in Coconut source)
        setMode=set_mode,  #281 (line in Coconut source)
        getModeStatus=lambda which: readIORef(links) if which == Hyperlink() else IO(lambda: False),  #282 (line in Coconut source)
        assumedStateRef=state,  #283 (line in Coconut source)
        mkDisplayContext=context,  #284 (line in Coconut source)
        ringTerminalBell=write(probe("bel")),  #285 (line in Coconut source)
        supportsBell=IO(lambda: bool(probe("bel"))),  #286 (line in Coconut source)
        supportsItalics=IO(lambda: bool(probe("sitm") and probe("ritm"))),  #287 (line in Coconut source)
        supportsStrikethrough=IO(lambda: bool(probe("smxx") and probe("rmxx"))),  #288 (line in Coconut source)
        outputColorMode=mode,  #289 (line in Coconut source)
        setOutputWindowTitle=const(IO(lambda: ()))))  #290 (line in Coconut source)


#: What turns each mode on and off, in terminals like xterm.

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reserve_terminfo)  #236 (line in Coconut source)


_switches: T.Dict[Mode, (_coconut.typing.Tuple[bytes, bytes])] = {  #295 (line in Coconut source)
    Mouse(): (b"\x1b[?1000h\x1b[?1002h\x1b[?1006h", b"\x1b[?1000l\x1b[?1002l\x1b[?1006l"),  #296 (line in Coconut source)
    Focus(): (b"\x1b[?1004h", b"\x1b[?1004l"),  #297 (line in Coconut source)
    BracketedPaste(): (b"\x1b[?2004h", b"\x1b[?2004l")}  #298 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)


def _title(title: str) -> bytes:  #302 (line in Coconut source)
    _coconut_where_shown_0 = "".join((c if c.isprintable() else repr(c)[1:-1] for c in title))  #304 (line in Coconut source)


    return f"\x1b]2;{_coconut_where_shown_0}\a".encode()  #303 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title)  #302 (line in Coconut source)


@do  #307 (line in Coconut source)
async def _reserve_xterm(name: str, fd: int, mode: ColorMode) -> IO[Output]:  #308 (line in Coconut source)
    """A terminal that can also tell about the mouse, and so on."""  #309 (line in Coconut source)
    basic = await _reserve_terminfo("xterm" if name == "xterm-color" else name, fd, mode)  #310 (line in Coconut source)
    on: T.Dict[Mode, IORef[bool]] = {which: unIO(newIORef(False)) for which in _switches}  #311 (line in Coconut source)

    @do  #313 (line in Coconut source)
    async def set_mode(which: Mode, wanted: bool) -> IO[Unit]:  #314 (line in Coconut source)
        if which not in on:  #315 (line in Coconut source)
            return basic.setMode(which, wanted)  #316 (line in Coconut source)
        if wanted != await readIORef(on[which]):  #317 (line in Coconut source)
            await basic.outputByteBuffer(_switches[which][0 if wanted else 1])  #318 (line in Coconut source)
            await writeIORef(on[which], wanted)  #319 (line in Coconut source)
        return pure(())  #320 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_mode, None, lambda: {"Mode": lambda: Mode, "bool": lambda: bool, "IO": lambda: IO, "Unit": lambda: Unit})  #313 (line in Coconut source)


    @do  #322 (line in Coconut source)
    async def release() -> IO[Unit]:  #323 (line in Coconut source)
        await set_mode(BracketedPaste(), False)  #324 (line in Coconut source)
        await set_mode(Mouse(), False)  #325 (line in Coconut source)
        await set_mode(Focus(), False)  #326 (line in Coconut source)
        return basic.releaseTerminal  #327 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(release, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #322 (line in Coconut source)


    @do  #329 (line in Coconut source)
    async def context(output: Output, region: DisplayRegion) -> IO[DisplayContext]:  #330 (line in Coconut source)
        made: DisplayContext = await basic.mkDisplayContext(output, region)  #331 (line in Coconut source)
# (for the background's color not to be in the rest of the line)
        return pure(made._replace(inlineHack=output.outputByteBuffer(b"\x1b[K")))  #333 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(context, None, lambda: {"Output": lambda: Output, "DisplayRegion": lambda: DisplayRegion, "IO": lambda: IO, "DisplayContext": lambda: DisplayContext})  #329 (line in Coconut source)


    return pure(basic._replace(  #335 (line in Coconut source)
        terminalID=basic.terminalID + " (xterm-color)",  #336 (line in Coconut source)
        releaseTerminal=release(),  #337 (line in Coconut source)
        mkDisplayContext=context,  #338 (line in Coconut source)
        supportsMode=const(True),  #339 (line in Coconut source)
        getModeStatus=lambda which: readIORef(on[which]) if which in on else basic.getModeStatus(which),  #340 (line in Coconut source)
        setMode=set_mode,  #341 (line in Coconut source)
        setOutputWindowTitle=lambda title: basic.outputByteBuffer(_title(title))))  #342 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reserve_xterm)  #307 (line in Coconut source)


@do  #346 (line in Coconut source)
async def buildOutput(config: VtyUserConfig, settings: UnixSettings) -> IO[Output]:  #347 (line in Coconut source)
    """buildOutput :: VtyUserConfig -> UnixSettings -> IO Output"""  #348 (line in Coconut source)
    name = settings.settingTermName  #349 (line in Coconut source)
    _coconut_case_match_to_4 = config.configPreferredColorMode  #350 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #351 (line in Coconut source)
    if TYPE_CHECKING:  #351 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #351 (line in Coconut source)
        _coconut_match_set_name_preferred = _coconut_sentinel  #351 (line in Coconut source)
        preferred = _coconut_sentinel  #351 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #351 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #351 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #351 (line in Coconut source)
            _coconut_match_set_name_preferred = _coconut_match_temp_12[0]  #351 (line in Coconut source)
            _coconut_case_match_check_4 = True  #351 (line in Coconut source)
    if _coconut_case_match_check_4:  #351 (line in Coconut source)
        preferred = _coconut_match_set_name_preferred  #351 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            try: assert _coconut.isinstance(config.configPreferredColorMode, Just)  #351 (line in Coconut source)
            finally: pass  #351 (line in Coconut source)
        mode = preferred  #351 (line in Coconut source)
    else:  #352 (line in Coconut source)
        if TYPE_CHECKING:  #352 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #352 (line in Coconut source)
            try: assert not _coconut.isinstance(config.configPreferredColorMode, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #352 (line in Coconut source)
            finally: pass  #352 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #352 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #352 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #352 (line in Coconut source)
                _coconut_case_match_check_4 = True  #352 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                try: assert _coconut.isinstance(config.configPreferredColorMode, Nothing)  #352 (line in Coconut source)
                finally: pass  #352 (line in Coconut source)
            mode = await detectColorMode(name)  #352 (line in Coconut source)
        else:  #350 (line in Coconut source)
            if TYPE_CHECKING:  #350 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #350 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #350 (line in Coconut source)
                    _coconut.match_already_handled()  #350 (line in Coconut source)
                else:  #350 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #350 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #350 (line in Coconut source)

            if _coconut_case_match_check_4 is False:  #350 (line in Coconut source)
                raise _coconut_MatchError('mode = match config.configPreferredColorMode:', _coconut_case_match_to_4)  #350 (line in Coconut source)

    reserve = _reserve_xterm if name.startswith(("xterm", "screen", "tmux", "rxvt")) else _reserve_terminfo  #353 (line in Coconut source)
    return reserve(name, settings.settingOutputFd, mode)  #354 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildOutput)  #346 (line in Coconut source)


__all__ = [  #357 (line in Coconut source)
    "detectColorMode",  #358 (line in Coconut source)
    "buildOutput"]  #359 (line in Coconut source)
