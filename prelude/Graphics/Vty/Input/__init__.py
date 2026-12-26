#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x768dbc5f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Graphics/Vty/Input/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Input: where events come from.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.base.io import IO  #5 (line in Coconut source)
from prelude.base.types import Unit  #6 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import TChan  #7 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Key  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Modifier  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Button  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Event  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import InternalEvent  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import ClassifyMap  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEsc  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBS  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEnter  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KLeft  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KRight  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUp  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDown  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUpLeft  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUpRight  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDownLeft  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDownRight  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KCenter  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KFun  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBackTab  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPrtScr  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPause  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KIns  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KHome  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageUp  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDel  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEnd  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageDown  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBegin  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KMenu  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MShift  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MCtrl  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MMeta  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MAlt  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BLeft  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BMiddle  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BRight  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BScrollUp  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BScrollDown  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BScrollLeft  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import BScrollRight  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvKey  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvMouseDown  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvMouseUp  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvResize  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvPaste  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvLostFocus  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvGainedFocus  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import ResumeAfterInterrupt  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import InputEvent  # NOQA (re-exported)  #8 (line in Coconut source)


class Input(_coconut.NamedTuple("Input", [("eventChannel", 'TChan[InternalEvent]'), ("shutdownInput", 'IO[Unit]'), ("restoreInputState", 'IO[Unit]'), ("inputLogMsg", '_coconut.typing.Callable[[str], IO[Unit]]')])):  #63 (line in Coconut source)
    """
    data Input = Input {eventChannel :: TChan InternalEvent, shutdownInput, restoreInputState :: IO (),
        inputLogMsg :: String -> IO ()}
    """  #72 (line in Coconut source)


    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('eventChannel', 'shutdownInput', 'restoreInputState', 'inputLogMsg')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        eventChannel: TChan[InternalEvent]  #63 (line in Coconut source)
        shutdownInput: IO[Unit]  #63 (line in Coconut source)
        restoreInputState: IO[Unit]  #63 (line in Coconut source)
        inputLogMsg: _coconut.typing.Callable[[str], IO[Unit]]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventChannel, shutdownInput, restoreInputState, inputLogMsg,) = _coconut.data_field_getters(4)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventChannel', 'shutdownInput', 'restoreInputState', 'inputLogMsg'))  #63 (line in Coconut source)

__all__ = [  #75 (line in Coconut source)
    "Input",  #76 (line in Coconut source)
    "Key",  #77 (line in Coconut source)
    "Modifier",  #78 (line in Coconut source)
    "Button",  #79 (line in Coconut source)
    "Event",  #80 (line in Coconut source)
    "InternalEvent",  #81 (line in Coconut source)
    "ClassifyMap",  #82 (line in Coconut source)
    "KEsc",  #83 (line in Coconut source)
    "KChar",  #84 (line in Coconut source)
    "KBS",  #85 (line in Coconut source)
    "KEnter",  #86 (line in Coconut source)
    "KLeft",  #87 (line in Coconut source)
    "KRight",  #88 (line in Coconut source)
    "KUp",  #89 (line in Coconut source)
    "KDown",  #90 (line in Coconut source)
    "KUpLeft",  #91 (line in Coconut source)
    "KUpRight",  #92 (line in Coconut source)
    "KDownLeft",  #93 (line in Coconut source)
    "KDownRight",  #94 (line in Coconut source)
    "KCenter",  #95 (line in Coconut source)
    "KFun",  #96 (line in Coconut source)
    "KBackTab",  #97 (line in Coconut source)
    "KPrtScr",  #98 (line in Coconut source)
    "KPause",  #99 (line in Coconut source)
    "KIns",  #100 (line in Coconut source)
    "KHome",  #101 (line in Coconut source)
    "KPageUp",  #102 (line in Coconut source)
    "KDel",  #103 (line in Coconut source)
    "KEnd",  #104 (line in Coconut source)
    "KPageDown",  #105 (line in Coconut source)
    "KBegin",  #106 (line in Coconut source)
    "KMenu",  #107 (line in Coconut source)
    "MShift",  #108 (line in Coconut source)
    "MCtrl",  #109 (line in Coconut source)
    "MMeta",  #110 (line in Coconut source)
    "MAlt",  #111 (line in Coconut source)
    "BLeft",  #112 (line in Coconut source)
    "BMiddle",  #113 (line in Coconut source)
    "BRight",  #114 (line in Coconut source)
    "BScrollUp",  #115 (line in Coconut source)
    "BScrollDown",  #116 (line in Coconut source)
    "BScrollLeft",  #117 (line in Coconut source)
    "BScrollRight",  #118 (line in Coconut source)
    "EvKey",  #119 (line in Coconut source)
    "EvMouseDown",  #120 (line in Coconut source)
    "EvMouseUp",  #121 (line in Coconut source)
    "EvResize",  #122 (line in Coconut source)
    "EvPaste",  #123 (line in Coconut source)
    "EvLostFocus",  #124 (line in Coconut source)
    "EvGainedFocus",  #125 (line in Coconut source)
    "ResumeAfterInterrupt",  #126 (line in Coconut source)
    "InputEvent"]  #127 (line in Coconut source)
