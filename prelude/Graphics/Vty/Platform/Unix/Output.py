#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1895a37e

# Compiled with Coconut version 3.4.0-post_dev144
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



import os as _os  #6 (line in Coconut source)
import struct as _struct  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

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
    @_coconut_match_params('2 colors, colorterm', {"colors": 'int', "colorterm": 'str', "return": 'ColorMode'})  #94 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def _color_mode', _coconut_match_args, _coconut_match_kwargs)  #94 (line in Coconut source)




@_coconut_tco  #107 (line in Coconut source)
def _probe(terminal: Terminal, name: str) -> _coconut.typing.Optional[bytes]:  #107 (line in Coconut source)
    _coconut_case_match_to_0 = getCapability(terminal, tiGetOutput1(name))  #108 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
    if TYPE_CHECKING:  #109 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #109 (line in Coconut source)
        _coconut_match_set_name_output = _coconut.unmatched  #109 (line in Coconut source)
        output = _coconut.unmatched  #109 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #109 (line in Coconut source)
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
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #110 (line in Coconut source)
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
    _coconut_where_output_0 = _probe(terminal, name)  #118 (line in Coconut source)


    if _coconut_where_output_0 is not None:  #116 (line in Coconut source)
        return _coconut_where_output_0  #116 (line in Coconut source)
    return _coconut_tail_call_of(error)(f'Terminal does not define required capability "{name}"')  #116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_require)  #113 (line in Coconut source)


def _with_parameters(terminal: Terminal, name: str) -> _coconut.typing.Optional[(_coconut.typing.Callable[..., bytes])]:  #121 (line in Coconut source)
    _coconut_case_match_to_1 = getCapability(terminal, tiGetOutput(name))  #122 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #123 (line in Coconut source)
    if TYPE_CHECKING:  #123 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #123 (line in Coconut source)
        _coconut_match_set_name_output = _coconut.unmatched  #123 (line in Coconut source)
        output = _coconut.unmatched  #123 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #123 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #123 (line in Coconut source)
            _coconut_match_set_name_output = _coconut_match_temp_3[0]  #123 (line in Coconut source)
            _coconut_case_match_check_1 = True  #123 (line in Coconut source)
    if _coconut_case_match_check_1:  #123 (line in Coconut source)
        output = _coconut_match_set_name_output  #123 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #123 (line in Coconut source)
        return lambda *params: output(*params).encode("latin-1")  #123 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #124 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #124 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #124 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #124 (line in Coconut source)
                _coconut_case_match_check_1 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #124 (line in Coconut source)
            return None  #124 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #122 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #122 (line in Coconut source)
                _coconut.match_already_handled()  #122 (line in Coconut source)
            else:  #122 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #122 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #122 (line in Coconut source)

    raise _coconut_MatchError('match getCapability(terminal, tiGetOutput(name)):', _coconut_case_match_to_1)  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_parameters)  #121 (line in Coconut source)


class _Styles(_coconut.NamedTuple("_Styles", [("set_all", '_coconut.typing.Optional[(_coconut.typing.Callable[..., bytes])]'), ("changes", 'T.Any'), ("start_italic", 'bytes'), ("start_strikethrough", 'bytes')])):  #127 (line in Coconut source)
    """
    How to change how text looks: all at once (except for italic and
    strikethrough), or one change at a time, for those that it has.
    """  #136 (line in Coconut source)


    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('set_all', 'changes', 'start_italic', 'start_strikethrough')  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        set_all: _coconut.typing.Optional[(_coconut.typing.Callable[..., bytes])]  #127 (line in Coconut source)
        changes: T.Any  #127 (line in Coconut source)
        start_italic: bytes  #127 (line in Coconut source)
        start_strikethrough: bytes  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (set_all, changes, start_italic, start_strikethrough,) = _coconut.data_field_getters(4)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('set_all', 'changes', 'start_italic', 'start_strikethrough'))  #127 (line in Coconut source)

def _styles(terminal: Terminal) -> _Styles:  #139 (line in Coconut source)
    known = [  #140 (line in Coconut source)
        (ApplyStandout(), "smso"),  #141 (line in Coconut source)
        (RemoveStandout(), "rmso"),  #142 (line in Coconut source)
        (ApplyItalic(), "sitm"),  #143 (line in Coconut source)
        (RemoveItalic(), "ritm"),  #144 (line in Coconut source)
        (ApplyStrikethrough(), "smxx"),  #145 (line in Coconut source)
        (RemoveStrikethrough(), "rmxx"),  #146 (line in Coconut source)
        (ApplyUnderline(), "smul"),  #147 (line in Coconut source)
        (RemoveUnderline(), "rmul"),  #148 (line in Coconut source)
        (ApplyReverseVideo(), "rev"),  #149 (line in Coconut source)
        (ApplyDim(), "dim"),  #150 (line in Coconut source)
        (ApplyBold(), "bold")]  #151 (line in Coconut source)
    changes = frozendict(  #153 (line in Coconut source)
        ((change, output)  #154 (line in Coconut source)
        for change, name in known  #155 (line in Coconut source)
        for output in [_probe(terminal, name),]  #156 (line in Coconut source)
        if output is not None))  #157 (line in Coconut source)
    return _Styles(  #159 (line in Coconut source)
        _with_parameters(terminal, "sgr"),  #160 (line in Coconut source)
        changes,  #161 (line in Coconut source)
        changes.get(ApplyItalic(), b""),  #162 (line in Coconut source)
        changes.get(ApplyStrikethrough(), b""))  #163 (line in Coconut source)


# (blink can only be started with all of them)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_styles)  #139 (line in Coconut source)


_starts: _coconut.typing.Sequence[(_coconut.typing.Tuple[Style, StyleStateChange])] = (  #168 (line in Coconut source)
    (standout, ApplyStandout()),  #169 (line in Coconut source)
    (underline, ApplyUnderline()),  #170 (line in Coconut source)
    (italic, ApplyItalic()),  #171 (line in Coconut source)
    (strikethrough, ApplyStrikethrough()),  #172 (line in Coconut source)
    (reverseVideo, ApplyReverseVideo()),  #173 (line in Coconut source)
    (dim, ApplyDim()),  #174 (line in Coconut source)
    (bold, ApplyBold()))  #175 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)

_sgr_order: _coconut.typing.Sequence[Style] = (standout, underline, reverseVideo, blink, dim, bold)  #178 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #178 (line in Coconut source)


def _set_all(styles: _Styles, style: Style) -> bytes:  #181 (line in Coconut source)
    """Everything at once, which also makes the colors the default."""  #182 (line in Coconut source)
    return b"" if styles.set_all is None else b"".join([  #183 (line in Coconut source)
        styles.set_all(*(int(hasStyle(style, s)) for s in _sgr_order), 0, 0, 0),  #184 (line in Coconut source)
        styles.start_italic if hasStyle(style, italic) else b"",  #185 (line in Coconut source)
        styles.start_strikethrough if hasStyle(style, strikethrough) else b""])  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_all)  #181 (line in Coconut source)


class _Colors(_coconut.NamedTuple("_Colors", [("foreground", '_coconut.typing.Callable[[int], bytes]'), ("background", '_coconut.typing.Callable[[int], bytes]'), ("order", 'T.Tuple[int, ...]')])):  #190 (line in Coconut source)
    """How to change colors, some terminals having an order of their own for the first 8."""  #195 (line in Coconut source)


    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('foreground', 'background', 'order')  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        foreground: _coconut.typing.Callable[[int], bytes]  #190 (line in Coconut source)
        background: _coconut.typing.Callable[[int], bytes]  #190 (line in Coconut source)
        order: T.Tuple[int, ...]  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (foreground, background, order,) = _coconut.data_field_getters(3)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('foreground', 'background', 'order'))  #190 (line in Coconut source)

def _colors(terminal: Terminal) -> _Colors:  #198 (line in Coconut source)
    setters = [  #199 (line in Coconut source)
        _with_parameters(terminal, name) for name in ("setaf", "setab", "setf", "setb")]  #200 (line in Coconut source)
    _coconut_case_match_to_2 = setters  #202 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #203 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #203 (line in Coconut source)
        _coconut_match_set_name_fore = _coconut.unmatched  #203 (line in Coconut source)
        _coconut_match_set_name_back = _coconut.unmatched  #203 (line in Coconut source)
        fore = _coconut.unmatched  #203 (line in Coconut source)
        back = _coconut.unmatched  #203 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 4):  #203 (line in Coconut source)
        _coconut_match_set_name_fore = _coconut_case_match_to_2[0]  #203 (line in Coconut source)
        _coconut_match_set_name_back = _coconut_case_match_to_2[1]  #203 (line in Coconut source)
        _coconut_case_match_check_2 = True  #203 (line in Coconut source)
    if _coconut_case_match_check_2:  #203 (line in Coconut source)
        fore = _coconut_match_set_name_fore  #203 (line in Coconut source)
        back = _coconut_match_set_name_back  #203 (line in Coconut source)
    if _coconut_case_match_check_2 and not (fore is not None and back is not None):  #203 (line in Coconut source)
        _coconut_case_match_check_2 = False  #203 (line in Coconut source)

    if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #203 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [fore, back, _, _]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            assert fore is not None and back is not None  #203 (line in Coconut source)
        return _Colors(fore, back, tuple(range(8)))  #204 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #205 (line in Coconut source)
        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #205 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #205 (line in Coconut source)
            _coconut_match_set_name_fore = _coconut.unmatched  #205 (line in Coconut source)
            _coconut_match_set_name_back = _coconut.unmatched  #205 (line in Coconut source)
            fore = _coconut.unmatched  #205 (line in Coconut source)
            back = _coconut.unmatched  #205 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 4):  #205 (line in Coconut source)
            _coconut_match_set_name_fore = _coconut_case_match_to_2[2]  #205 (line in Coconut source)
            _coconut_match_set_name_back = _coconut_case_match_to_2[3]  #205 (line in Coconut source)
            _coconut_case_match_check_2 = True  #205 (line in Coconut source)
        if _coconut_case_match_check_2:  #205 (line in Coconut source)
            fore = _coconut_match_set_name_fore  #205 (line in Coconut source)
            back = _coconut_match_set_name_back  #205 (line in Coconut source)
        if _coconut_case_match_check_2 and not (fore is not None and back is not None):  #205 (line in Coconut source)
            _coconut_case_match_check_2 = False  #205 (line in Coconut source)

        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #205 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [_, _, fore, back]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                assert fore is not None and back is not None  #205 (line in Coconut source)
            return _Colors(fore, back, (0, 4, 2, 6, 1, 5, 3, 7))  #206 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            fore = back = _coconut_sentinel  #207 (line in Coconut source)
        # (it has none, so none will be asked for)
        return _Colors(const(b""), const(b""), tuple(range(8)))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_colors)  #198 (line in Coconut source)


def _window_size(fd: int) -> (_coconut.typing.Tuple[int, int]):  #212 (line in Coconut source)
    _coconut_where_w_0, _coconut_where_h_0 = _os.get_terminal_size(fd)  #214 (line in Coconut source)


    return _coconut_where_w_0, _coconut_where_h_0  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_window_size)  #212 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _write_color(colors: _Colors, in_back: bool, color: Color) -> bytes:  #217 (line in Coconut source)
    setter = colors.background if in_back else colors.foreground  #218 (line in Coconut source)
    _coconut_case_match_to_3 = color  #219 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #220 (line in Coconut source)
    if TYPE_CHECKING:  #220 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #220 (line in Coconut source)
        _coconut_match_set_name_r = _coconut.unmatched  #220 (line in Coconut source)
        _coconut_match_set_name_g = _coconut.unmatched  #220 (line in Coconut source)
        _coconut_match_set_name_b = _coconut.unmatched  #220 (line in Coconut source)
        r = _coconut.unmatched  #220 (line in Coconut source)
        g = _coconut.unmatched  #220 (line in Coconut source)
        b = _coconut.unmatched  #220 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, RGBColor if TYPE_CHECKING or _coconut_type(RGBColor) is _coconut_type else _coconut_checkable(RGBColor)):  #220 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, RGBColor, 'RGBColor', 3)  # type: _coconut_matched_fields  #220 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #220 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_5[0]  #220 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_match_temp_5[1]  #220 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_5[2]  #220 (line in Coconut source)
            _coconut_case_match_check_3 = True  #220 (line in Coconut source)
    if _coconut_case_match_check_3:  #220 (line in Coconut source)
        r = _coconut_match_set_name_r  #220 (line in Coconut source)
        g = _coconut_match_set_name_g  #220 (line in Coconut source)
        b = _coconut_match_set_name_b  #220 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #220 (line in Coconut source)
        return f"\x1b[{48 if in_back else 38};2;{r};{g};{b}m".encode()  #221 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #222 (line in Coconut source)
            _coconut_match_set_name_code = _coconut.unmatched  #222 (line in Coconut source)
            code = _coconut.unmatched  #222 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Color240 if TYPE_CHECKING or _coconut_type(Color240) is _coconut_type else _coconut_checkable(Color240)):  #222 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, Color240, 'Color240', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #222 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_6[0]  #222 (line in Coconut source)
                _coconut_case_match_check_3 = True  #222 (line in Coconut source)
        if _coconut_case_match_check_3:  #222 (line in Coconut source)
            code = _coconut_match_set_name_code  #222 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #222 (line in Coconut source)
            return _coconut_tail_call_of(setter)(16 + code)  #223 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #224 (line in Coconut source)
            _coconut_match_set_name_code = _coconut.unmatched  #224 (line in Coconut source)
            code = _coconut.unmatched  #224 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, ISOColor if TYPE_CHECKING or _coconut_type(ISOColor) is _coconut_type else _coconut_checkable(ISOColor)):  #224 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_3, ISOColor, 'ISOColor', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #224 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_7[0]  #224 (line in Coconut source)
                _coconut_case_match_check_3 = True  #224 (line in Coconut source)
        if _coconut_case_match_check_3:  #224 (line in Coconut source)
            code = _coconut_match_set_name_code  #224 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #224 (line in Coconut source)
            return _coconut_tail_call_of(setter)(colors.order[code] if code < 8 else code)  #225 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #219 (line in Coconut source)
        if TYPE_CHECKING:  #219 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #219 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(RGBColor, 3)[0] or RGBColor) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Color240, 1)[0] or Color240) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(ISOColor, 1)[0] or ISOColor):  #219 (line in Coconut source)
                _coconut.match_already_handled()  #219 (line in Coconut source)
            else:  #219 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #219 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #219 (line in Coconut source)
            assert not _coconut.isinstance(color, (_coconut.unhandled_data_type(RGBColor, 3)[0] or RGBColor, _coconut.unhandled_data_type(Color240, 1)[0] or Color240, _coconut.unhandled_data_type(ISOColor, 1)[0] or ISOColor))  #219 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_color)  #217 (line in Coconut source)


def _write_colors(colors: _Colors, attr: FixedAttr) -> bytes:  #228 (line in Coconut source)
    return b"".join(  #228 (line in Coconut source)
        (_write_color(colors, in_back, color.x)  #229 (line in Coconut source)
        for in_back,  #230 (line in Coconut source)
        color in ((False, attr.fixedForeColor), (True, attr.fixedBackColor))  #231 (line in Coconut source)
        if (isinstance)(color, Just)))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_colors)  #228 (line in Coconut source)


def _write_changes(colors: _Colors, changes: DisplayAttrDiff) -> bytes:  #236 (line in Coconut source)
    return b"".join(  #236 (line in Coconut source)
        (_write_color(colors, in_back, change.color)  #237 (line in Coconut source)
        for in_back,  #238 (line in Coconut source)
        change in ((False, changes.foreColorDiff), (True, changes.backColorDiff))  #239 (line in Coconut source)
        if (isinstance)(change, SetColor)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_changes)  #236 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    def _write_url(change: URLDiff) -> bytes:  #244 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, LinkTo, 'LinkTo', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EndLink, 'EndLink', 0)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        if _coconut.isinstance(change, LinkTo):  #246 (line in Coconut source)
            url = _coconut.data_fields_tuple(_coconut.fields_of(LinkTo)(change))[0]  #246 (line in Coconut source)
            return b"\x1b]8;;" + url + b"\a"  #246 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(EndLink, _coconut.typing.cast(EndLink, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #247 (line in Coconut source)
        if _coconut.is_instance(change, _coconut_case_instance_0):  #247 (line in Coconut source)
            return b"\x1b]8;;\a"  #247 (line in Coconut source)
        return b""  #248 (line in Coconut source)


else:  #244 (line in Coconut source)
    @_coconut_match_params('1 change', {"change": 'URLDiff', "return": 'bytes'})  #244 (line in Coconut source)
    def _write_url(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        if not _coconut_match_check_1:  #246 (line in Coconut source)
            if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, LinkTo if TYPE_CHECKING or _coconut_type(LinkTo) is _coconut_type else _coconut_checkable(LinkTo)):  #246 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, LinkTo, 'LinkTo', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_url = _coconut_match_temp_9[0]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_1 = True  #246 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #246 (line in Coconut source)
                        _coconut_match_check_1 = None  #246 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, LinkTo, 'LinkTo', 1, ())  #246 (line in Coconut source)
            if _coconut_match_check_1:  #246 (line in Coconut source)
                url = _coconut_match_set_name_url  #246 (line in Coconut source)

                return b"\x1b]8;;" + url + b"\a"  #246 (line in Coconut source)

        if not _coconut_match_check_1:  #247 (line in Coconut source)
            if _coconut_match_args_len == 1:  #247 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, EndLink if TYPE_CHECKING or _coconut_type(EndLink) is _coconut_type else _coconut_checkable(EndLink)):  #247 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, EndLink, 'EndLink', 0)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_1 = True  #247 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #247 (line in Coconut source)
                        _coconut_match_check_1 = None  #247 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, EndLink, 'EndLink', 0, ())  #247 (line in Coconut source)
            if _coconut_match_check_1:  #247 (line in Coconut source)

                return b"\x1b]8;;\a"  #247 (line in Coconut source)

        if not _coconut_match_check_1:  #248 (line in Coconut source)
            if _coconut_match_args_len == 1:  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)

                return b""  #248 (line in Coconut source)



        if not _coconut_match_check_1:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_url', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #244 (line in Coconut source)




def _to_default(change: DisplayColorDiff) -> bool:  #251 (line in Coconut source)
    return change == ColorToDefault()  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_default)  #251 (line in Coconut source)


def _set_attr(  #254 (line in Coconut source)
    styles: _Styles,  #255 (line in Coconut source)
    colors: _Colors,  #256 (line in Coconut source)
    default: _coconut.typing.Callable[[bool], bytes],  #257 (line in Coconut source)
    links: bool,  #258 (line in Coconut source)
    before: FixedAttr,  #259 (line in Coconut source)
    wanted: Attr,  #260 (line in Coconut source)
    changes: DisplayAttrDiff  #261 (line in Coconut source)
    ) -> bytes:  #262 (line in Coconut source)
    attr = fixDisplayAttr(before, wanted)  #263 (line in Coconut source)
    style = attr.fixedStyle  #264 (line in Coconut source)
    # (the default for one color can only be had by going back to it for
    #  everything)
    restart = _to_default(changes.foreColorDiff) or _to_default(changes.backColorDiff)  #267 (line in Coconut source)
    needed = (  #268 (line in Coconut source)
        [start for s, start in _starts if hasStyle(style, s)]  #269 (line in Coconut source)
        if restart  #270 (line in Coconut source)
        else list(changes.styleDiffs))  #271 (line in Coconut source)
    link = _write_url(changes.urlDiff) if links else b""  #273 (line in Coconut source)
    if styles.set_all is not None and (  #274 (line in Coconut source)
        any((change not in styles.changes for change in needed))  #275 (line in Coconut source)
        or restart  #276 (line in Coconut source)
        and hasStyle(style, blink)):  #277 (line in Coconut source)
        return link + _set_all(styles, style) + _write_colors(colors, attr)  #279 (line in Coconut source)
    each = b"".join((styles.changes.get(change, b"") for change in needed))  #280 (line in Coconut source)
    return (  #281 (line in Coconut source)
        link + default(False) + each + _write_colors(colors, attr) if restart  #282 (line in Coconut source)
        else link + each + _write_changes(colors, changes))  #283 (line in Coconut source)


# The output itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_attr)  #254 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def _write_all(fd: int, content: bytes) -> Unit:  #290 (line in Coconut source)
    while True:  #290 (line in Coconut source)
        if not content:  #291 (line in Coconut source)
            return ()  #291 (line in Coconut source)
        try:  #291 (line in Coconut source)
            _coconut_tre_check_0 = _write_all is _coconut_recursive_func_0  #291 (line in Coconut source)
        except _coconut.NameError:  #291 (line in Coconut source)
            _coconut_tre_check_0 = False  #291 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #291 (line in Coconut source)
            (fd, content,) = (fd, content[_os.write(fd, content):],)  #291 (line in Coconut source)
            continue  #291 (line in Coconut source)
        else:  #291 (line in Coconut source)
            return _coconut_tail_call_of(_write_all)(fd, content[_os.write(fd, content):])  #291 (line in Coconut source)
        return None  #290 (line in Coconut source)


_coconut_recursive_func_0 = _write_all  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #290 (line in Coconut source)


def _set_window_size(fd: int, region: DisplayRegion) -> Unit:  #294 (line in Coconut source)
    from fcntl import ioctl  #295 (line in Coconut source)
    from termios import TIOCSWINSZ  #296 (line in Coconut source)
    width, height = region  #297 (line in Coconut source)
    ioctl(fd, TIOCSWINSZ, _struct.pack("HHHH", height, width, 0, 0))  #298 (line in Coconut source)
    return ()  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_window_size)  #294 (line in Coconut source)


@do  #302 (line in Coconut source)
@_coconut_lazy_annotated  #303 (line in Coconut source)
async def _reserve_terminfo(name: str, fd: int, mode: ColorMode) -> IO[Output]:  #303 (line in Coconut source)
    """A terminal that does what terminfo says."""  #304 (line in Coconut source)
    terminal = await setupTerm(name)  #305 (line in Coconut source)
    styles = _styles(terminal)  #306 (line in Coconut source)
    colors = _colors(terminal)  #307 (line in Coconut source)
    state = await newIORef(initialAssumedState)  #308 (line in Coconut source)
    links = await newIORef(False)  #309 (line in Coconut source)
    write: _coconut.typing.Callable[[bytes], IO[Unit]] = lambda content: IO(lambda: _write_all(fd, content))  #310 (line in Coconut source)
    probe: _coconut.typing.Callable[[str], bytes] = lambda capability: _probe(terminal, capability) or b""  #311 (line in Coconut source)
    move = _with_parameters(terminal, "cup")  #312 (line in Coconut source)
    reset = _require(terminal, "sgr0") + styles.changes.get(RemoveStrikethrough(), b"")  #313 (line in Coconut source)
    default: _coconut.typing.Callable[[bool], bytes] = lambda with_links: reset + (  #314 (line in Coconut source)
        _write_url(EndLink()) if with_links else b"")  #315 (line in Coconut source)

    @do  #318 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Mode": lambda: not TYPE_CHECKING and Mode, "bool": lambda: not TYPE_CHECKING and bool, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #319 (line in Coconut source)
    async def set_mode(which: Mode, on: bool) -> IO[Unit]:  #319 (line in Coconut source)
        if which == Hyperlink() and on != await readIORef(links):  #320 (line in Coconut source)
            await writeIORef(links, on)  #321 (line in Coconut source)
            await writeIORef(state, initialAssumedState)  #322 (line in Coconut source)
        return pure(())  #323 (line in Coconut source)


    @_coconut_tco  #325 (line in Coconut source)
    def context(  #325 (line in Coconut source)
        output: Output,  #326 (line in Coconut source)
        region: DisplayRegion) -> IO[DisplayContext]:  #327 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: DisplayContext(  #328 (line in Coconut source)
            contextDevice=output,  #329 (line in Coconut source)
            contextRegion=region,  #330 (line in Coconut source)
            writeMoveCursor=lambda x, y: move(y, x) if move is not None else b"",  #331 (line in Coconut source)
            writeShowCursor=probe("cnorm"),  #332 (line in Coconut source)
            writeHideCursor=probe("civis"),  #333 (line in Coconut source)
            writeSetAttr=_coconut_partial(_set_attr, styles, colors, default),  #334 (line in Coconut source)
            writeDefaultAttr=default,  #335 (line in Coconut source)
            writeRowEnd=_require(terminal, "el"),  #336 (line in Coconut source)
            inlineHack=IO(lambda: ())))  #337 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(context, None,  #325 (line in Coconut source)
        lambda: {"Output": lambda: Output,  #326 (line in Coconut source)
        "DisplayRegion": lambda: DisplayRegion,  #327 (line in Coconut source)
        "IO": lambda: IO, "DisplayContext": lambda: DisplayContext})  #328 (line in Coconut source)


    if move is None:  #340 (line in Coconut source)
        return error('Terminal does not define required capability "cup"')  #341 (line in Coconut source)
    return pure(Output(  #342 (line in Coconut source)
        terminalID=name,  #343 (line in Coconut source)
        releaseTerminal=write(reset + probe("cnorm")),  #344 (line in Coconut source)
        reserveDisplay=write(probe("smcup") + _require(terminal, "clear")),  #345 (line in Coconut source)
        releaseDisplay=write(probe("rmcup") + probe("cnorm")),  #346 (line in Coconut source)
        setDisplayBounds=lambda region: IO(lambda: _set_window_size(fd, region)),  #347 (line in Coconut source)
        displayBounds=IO(lambda: _window_size(fd)),  #348 (line in Coconut source)
        outputByteBuffer=write,  #349 (line in Coconut source)
        supportsCursorVisibility=bool(probe("civis")),  #350 (line in Coconut source)
        supportsMode=(_coconut_complex_partial(_coconut.operator.eq, {1: Hyperlink()}, 2, ())),  #351 (line in Coconut source)
        setMode=set_mode,  #352 (line in Coconut source)
        getModeStatus=lambda which: readIORef(links) if which == Hyperlink() else IO(  #353 (line in Coconut source)
            lambda: False),  #354 (line in Coconut source)
        assumedStateRef=state,  #356 (line in Coconut source)
        mkDisplayContext=context,  #357 (line in Coconut source)
        ringTerminalBell=write(probe("bel")),  #358 (line in Coconut source)
        supportsBell=IO(lambda: bool(probe("bel"))),  #359 (line in Coconut source)
        supportsItalics=IO(lambda: bool(probe("sitm") and probe("ritm"))),  #360 (line in Coconut source)
        supportsStrikethrough=IO(lambda: bool(probe("smxx") and probe("rmxx"))),  #361 (line in Coconut source)
        outputColorMode=mode,  #362 (line in Coconut source)
        setOutputWindowTitle=const(IO(lambda: ()))))  #363 (line in Coconut source)


#: What turns each mode on and off, in terminals like xterm.

_switches: T.Dict[Mode, (_coconut.typing.Tuple[bytes, bytes])] = {  #368 (line in Coconut source)
    Mouse(): (  #369 (line in Coconut source)
        b"\x1b[?1000h\x1b[?1002h\x1b[?1006h", b"\x1b[?1000l\x1b[?1002l\x1b[?1006l"),  #370 (line in Coconut source)
    Focus(): (b"\x1b[?1004h", b"\x1b[?1004l"),  #372 (line in Coconut source)
    BracketedPaste(): (b"\x1b[?2004h", b"\x1b[?2004l")}  #373 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #368 (line in Coconut source)


def _title(title: str) -> bytes:  #377 (line in Coconut source)
    _coconut_where_shown_0 = "".join([c if c.isprintable() else repr(c)[1:-1] for c in title])  #379 (line in Coconut source)


    return f"\x1b]2;{_coconut_where_shown_0}\a".encode()  #378 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title)  #377 (line in Coconut source)


@do  #382 (line in Coconut source)
@_coconut_lazy_annotated  #383 (line in Coconut source)
async def _reserve_xterm(name: str, fd: int, mode: ColorMode) -> IO[Output]:  #383 (line in Coconut source)
    """A terminal that can also tell about the mouse, and so on."""  #384 (line in Coconut source)
    basic = await _reserve_terminfo("xterm" if name == "xterm-color" else name, fd, mode)  #385 (line in Coconut source)
    on: T.Dict[Mode, IORef[bool]] = {which: unIO(newIORef(False)) for which in _switches}  #386 (line in Coconut source)

    @do  #388 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Mode": lambda: not TYPE_CHECKING and Mode, "bool": lambda: not TYPE_CHECKING and bool, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #389 (line in Coconut source)
    async def set_mode(which: Mode, wanted: bool) -> IO[Unit]:  #389 (line in Coconut source)
        if which not in on:  #390 (line in Coconut source)
            return basic.setMode(which, wanted)  #391 (line in Coconut source)
        if wanted != await readIORef(on[which]):  #392 (line in Coconut source)
            await basic.outputByteBuffer(_switches[which][0 if wanted else 1])  #393 (line in Coconut source)
            await writeIORef(on[which], wanted)  #394 (line in Coconut source)
        return pure(())  #395 (line in Coconut source)


    @do  #397 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #398 (line in Coconut source)
    async def release() -> IO[Unit]:  #398 (line in Coconut source)
        await set_mode(BracketedPaste(), False)  #399 (line in Coconut source)
        await set_mode(Mouse(), False)  #400 (line in Coconut source)
        await set_mode(Focus(), False)  #401 (line in Coconut source)
        return basic.releaseTerminal  #402 (line in Coconut source)


    @do  #404 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Output": lambda: not TYPE_CHECKING and Output, "DisplayRegion": lambda: not TYPE_CHECKING and DisplayRegion, "IO": lambda: not TYPE_CHECKING and IO, "DisplayContext": lambda: not TYPE_CHECKING and DisplayContext})  #405 (line in Coconut source)
    async def context(output: Output, region: DisplayRegion) -> IO[DisplayContext]:  #405 (line in Coconut source)
        made: DisplayContext = await basic.mkDisplayContext(output, region)  #406 (line in Coconut source)
        # (for the background's color not to be in the rest of the line)
        return pure(made._replace(inlineHack=output.outputByteBuffer(b"\x1b[K")))  #408 (line in Coconut source)


    return pure(basic._replace(  #410 (line in Coconut source)
        terminalID=basic.terminalID + " (xterm-color)",  #411 (line in Coconut source)
        releaseTerminal=release(),  #412 (line in Coconut source)
        mkDisplayContext=context,  #413 (line in Coconut source)
        supportsMode=const(True),  #414 (line in Coconut source)
        getModeStatus=lambda which: readIORef(  #415 (line in Coconut source)
            on[which]  #416 (line in Coconut source)
        ) if which in on else basic.getModeStatus(which),  #417 (line in Coconut source)
        setMode=set_mode,  #418 (line in Coconut source)
        setOutputWindowTitle=lambda title: basic.outputByteBuffer(_title(title))))  #419 (line in Coconut source)



@do  #423 (line in Coconut source)
@_coconut_lazy_annotated  #424 (line in Coconut source)
async def buildOutput(config: VtyUserConfig, settings: UnixSettings) -> IO[Output]:  #424 (line in Coconut source)
    """buildOutput :: VtyUserConfig -> UnixSettings -> IO Output"""  #425 (line in Coconut source)
    name = settings.settingTermName  #426 (line in Coconut source)
    _coconut_case_match_to_4 = config.configPreferredColorMode  #427 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #428 (line in Coconut source)
    if TYPE_CHECKING:  #428 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #428 (line in Coconut source)
        _coconut_match_set_name_preferred = _coconut.unmatched  #428 (line in Coconut source)
        preferred = _coconut.unmatched  #428 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #428 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #428 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #428 (line in Coconut source)
            _coconut_match_set_name_preferred = _coconut_match_temp_12[0]  #428 (line in Coconut source)
            _coconut_case_match_check_4 = True  #428 (line in Coconut source)
    if _coconut_case_match_check_4:  #428 (line in Coconut source)
        preferred = _coconut_match_set_name_preferred  #428 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #428 (line in Coconut source)
        if TYPE_CHECKING:  #428 (line in Coconut source)
            assert _coconut.isinstance(config.configPreferredColorMode, Just)  #428 (line in Coconut source)
        mode = preferred  #428 (line in Coconut source)
    else:  #429 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #429 (line in Coconut source)
            assert not _coconut.isinstance(config.configPreferredColorMode, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #429 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #429 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #429 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #429 (line in Coconut source)
                _coconut_case_match_check_4 = True  #429 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #429 (line in Coconut source)
            if TYPE_CHECKING:  #429 (line in Coconut source)
                assert _coconut.isinstance(config.configPreferredColorMode, Nothing)  #429 (line in Coconut source)
            mode = await detectColorMode(name)  #429 (line in Coconut source)
        else:  #427 (line in Coconut source)
            if TYPE_CHECKING:  #427 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #427 (line in Coconut source)
                    _coconut.match_already_handled()  #427 (line in Coconut source)
                else:  #427 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_4)  #427 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #427 (line in Coconut source)

            if _coconut_case_match_check_4 is False:  #427 (line in Coconut source)
                raise _coconut_MatchError('mode = match config.configPreferredColorMode:', _coconut_case_match_to_4)  #427 (line in Coconut source)

    reserve = (  #430 (line in Coconut source)
        _reserve_xterm  #431 (line in Coconut source)
        if name.startswith(("xterm", "screen", "tmux", "rxvt"))  #432 (line in Coconut source)
        else _reserve_terminfo)  #433 (line in Coconut source)
    return reserve(name, settings.settingOutputFd, mode)  #435 (line in Coconut source)



__all__ = [  #438 (line in Coconut source)
    "detectColorMode",  #439 (line in Coconut source)
    "buildOutput"]  #440 (line in Coconut source)
