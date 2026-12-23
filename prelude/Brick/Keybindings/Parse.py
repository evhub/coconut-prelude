#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb0c4884d

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Brick/Keybindings/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Keybindings.Parse: reading keys from an INI file.

    [keybindings]
    save = C-s, f2
    quit = unbound
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.foldable import mapM  #11 (line in Coconut source)
from prelude.base.foldable import traverse  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import Binding  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import BindingList  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import BindingState  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import Unbound  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import binding  #14 (line in Coconut source)
from prelude.Brick.Keybindings.KeyEvents import KeyEvents  #15 (line in Coconut source)
from prelude.Brick.Keybindings.KeyEvents import keyEventsList  #15 (line in Coconut source)
from prelude.Brick.Keybindings.Normalize import normalizeKey  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Ini.Config import IniParser  #17 (line in Coconut source)
from prelude.Data.Ini.Config import fieldMbOf  #17 (line in Coconut source)
from prelude.Data.Ini.Config import parseIniFile  #17 (line in Coconut source)
from prelude.Data.Ini.Config import sectionMb  #17 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #18 (line in Coconut source)
from prelude.Data.Text.IO import readFile  #19 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBackTab  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBegin  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBS  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KCenter  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDel  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDown  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDownLeft  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDownRight  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEnd  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEnter  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEsc  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KFun  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KHome  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KIns  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KLeft  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KMenu  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageDown  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageUp  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPause  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPrtScr  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KRight  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUp  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUpLeft  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUpRight  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Key  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MAlt  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MCtrl  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MMeta  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Modifier  #20 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MShift  #20 (line in Coconut source)

_MODIFIERS: T.Any = frozendict({  #26 (line in Coconut source)
    "s": MShift(), "shift": MShift(),  #27 (line in Coconut source)
    "m": MMeta(), "meta": MMeta(),  #28 (line in Coconut source)
    "a": MAlt(), "alt": MAlt(),  #29 (line in Coconut source)
    "c": MCtrl(), "ctrl": MCtrl(), "control": MCtrl()})  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)

_KEYS: T.Any = frozendict({  #33 (line in Coconut source)
    "esc": KEsc(), "backspace": KBS(), "enter": KEnter(), "left": KLeft(), "right": KRight(), "up": KUp(),  #34 (line in Coconut source)
    "down": KDown(), "upleft": KUpLeft(), "upright": KUpRight(), "downleft": KDownLeft(), "downright": KDownRight(),  #35 (line in Coconut source)
    "center": KCenter(), "backtab": KBackTab(), "printscreen": KPrtScr(), "pause": KPause(), "insert": KIns(),  #36 (line in Coconut source)
    "home": KHome(), "pgup": KPageUp(), "del": KDel(), "end": KEnd(), "pgdown": KPageDown(), "begin": KBegin(),  #37 (line in Coconut source)
    "menu": KMenu(), "space": KChar(" "), "tab": KChar("\t")})  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def parseBindingList(text: str) -> Either[str, BindingState]:  #42 (line in Coconut source)
    """parseBindingList :: Text -> Either String BindingState -- with commas between them, or unbound"""  #43 (line in Coconut source)
    if text.strip().lower() == "unbound":  #44 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Unbound())  #44 (line in Coconut source)
    return _coconut_tail_call_of(_all_bindings(text).__fmap__)(BindingList)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBindingList)  #42 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _all_bindings(text: str) -> Either[str, T.List[Binding]]:  #47 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(lambda key: parseBinding(key.strip()), text.strip().split(","))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_bindings)  #47 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def parseBinding(text: str) -> Either[str, Binding]:  #51 (line in Coconut source)
    """parseBinding :: Text -> Either String Binding -- "C-x", "meta-pgup", "f5", …"""  #52 (line in Coconut source)
# (the last one can be the key itself, which Haskell's doesn't read)
    parts = [*text[:-1].lower().split("-")[:-1], "-"] if text.endswith("-") else text.lower().split("-")  #54 (line in Coconut source)
    modifiers: Either[str, T.List[Modifier]] = traverse(_parse_modifier, parts[:-1])  #55 (line in Coconut source)
    return _coconut_tail_call_of(modifiers.__bind__)(lambda mods: _parse_key(text, parts[-1]).__fmap__(lambda key: binding(key, mods)))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBinding)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def _parse_modifier(name: str) -> Either[str, Modifier]:  #59 (line in Coconut source)
    if name in _MODIFIERS:  #60 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_MODIFIERS[name])  #60 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'Unknown modifier prefix: "{name}"')  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_modifier)  #59 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _parse_key(whole: str, name: str) -> Either[str, Key]:  #63 (line in Coconut source)
    _coconut_case_match_to_0 = name  #64 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #65 (line in Coconut source)
    _coconut_case_match_check_0 = True  #65 (line in Coconut source)
    if _coconut_case_match_check_0 and not (name in _KEYS):  #65 (line in Coconut source)
        _coconut_case_match_check_0 = False  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
        if TYPE_CHECKING:  #65 (line in Coconut source)
            assert name in _KEYS  #65 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_KEYS[name])  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
        _coconut_case_match_check_0 = True  #66 (line in Coconut source)
        if _coconut_case_match_check_0 and not (len(name) == 1):  #66 (line in Coconut source)
            _coconut_case_match_check_0 = False  #66 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                assert len(name) == 1  #66 (line in Coconut source)
            return _coconut_tail_call_of(Right)(KChar(whole[-1]))  #66 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #67 (line in Coconut source)
        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #67 (line in Coconut source)
            _coconut_match_set_name_number = _coconut_sentinel  #67 (line in Coconut source)
            number = _coconut_sentinel  #67 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.str)) and (_coconut.len(_coconut_case_match_to_0) >= 1) and (_coconut_case_match_to_0.startswith("f")):  #67 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[1:]  #67 (line in Coconut source)
            _coconut_match_set_name_number = _coconut_match_temp_0  #67 (line in Coconut source)
            _coconut_case_match_check_0 = True  #67 (line in Coconut source)
        if _coconut_case_match_check_0:  #67 (line in Coconut source)
            number = _coconut_match_set_name_number  #67 (line in Coconut source)
        if _coconut_case_match_check_0 and not (number.isdecimal()):  #67 (line in Coconut source)
            _coconut_case_match_check_0 = False  #67 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                assert number.isdecimal()  #67 (line in Coconut source)
            return _coconut_tail_call_of(Right)(KFun(int(number)))  #67 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'Unknown keybinding: "{name}"')  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_key)  #63 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #71 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def keybindingIniParser(events: KeyEvents[_coconut_typevar_K_0], section: str) -> IniParser[Maybe[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_0, BindingState])]]]:  #71 (line in Coconut source)
    """keybindingIniParser :: KeyEvents k -> Text -> IniParser (Maybe [(k, BindingState)])"""  #72 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fieldMbOf(name, parseBindingList).__fmap__(  #74 (line in Coconut source)
                lambda state: state.__fmap__(lambda keys: (event, keys)))) for  #75 (line in Coconut source)
            [name, event] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
    else:  #73 (line in Coconut source)
        @_coconut_tco  #73 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #73 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
            _coconut_match_check_0 = False  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #73 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #73 (line in Coconut source)
                name = _coconut_sentinel  #73 (line in Coconut source)
                event = _coconut_sentinel  #73 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
            if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #73 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #73 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_1[0]  #73 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_1[1]  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                name = _coconut_match_set_name_name  #73 (line in Coconut source)
                event = _coconut_match_set_name_event  #73 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #73 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((name, event)) => fieldMbOf(name, parseBindingList).__fmap__(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
            if _coconut_match_check_0 is False:  #73 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((name, event)) => fieldMbOf(name, parseBindingList).__fmap__(', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)
            return _coconut_tail_call_of(fieldMbOf(name, parseBindingList).__fmap__)(  #74 (line in Coconut source)
                    lambda state: state.__fmap__(lambda keys: (event, keys)))  #75 (line in Coconut source)

    return _coconut_tail_call_of(sectionMb)(section, mapM(  #73 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(fieldMbOf(name, parseBindingList).__fmap__(  #74 (line in Coconut source)
            lambda state: state.__fmap__(lambda keys: (event, keys)))) for  #75 (line in Coconut source)
        [name, event] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #74 (line in Coconut source)
        keyEventsList(events)  #77 (line in Coconut source)
        ).__fmap__(_coconut_base_compose(catMaybes, (list, 0, False))))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keybindingIniParser)  #71 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def keybindingsFromIni(  #81 (line in Coconut source)
    events: KeyEvents[_coconut_typevar_K_1], section: str, contents: str  #82 (line in Coconut source)
    ) -> Either[str, Maybe[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_1, BindingState])]]]:  #83 (line in Coconut source)
    """
    keybindingsFromIni :: KeyEvents k -> Text -> Text -> Either String (Maybe [(k, BindingState)])
    -- Nothing if there's no such section
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(parseIniFile)(contents, keybindingIniParser(events, section))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keybindingsFromIni)  #81 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def keybindingsFromFile(  #91 (line in Coconut source)
    events: KeyEvents[_coconut_typevar_K_2], section: str, path: str  #92 (line in Coconut source)
    ) -> IO[Either[str, Maybe[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_2, BindingState])]]]]:  #93 (line in Coconut source)
    """
    keybindingsFromFile :: KeyEvents k -> Text -> FilePath -> IO (Either String (Maybe [(k, BindingState)]))
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(_coconut_partial(keybindingsFromIni, events, section))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keybindingsFromFile)  #91 (line in Coconut source)


__all__ = [  #100 (line in Coconut source)
    "parseBindingList",  #101 (line in Coconut source)
    "parseBinding",  #102 (line in Coconut source)
    "keybindingIniParser",  #103 (line in Coconut source)
    "keybindingsFromIni",  #104 (line in Coconut source)
    "keybindingsFromFile"]  #105 (line in Coconut source)
