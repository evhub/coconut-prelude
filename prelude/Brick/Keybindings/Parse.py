#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x32927ef

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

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
from prelude.Brick.Keybindings.KeyEvents import KeyEvents  #21 (line in Coconut source)
from prelude.Brick.Keybindings.KeyEvents import keyEventsList  #21 (line in Coconut source)
from prelude.Brick.Keybindings.Normalize import normalizeKey  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.Data.Ini.Config import IniParser  #23 (line in Coconut source)
from prelude.Data.Ini.Config import fieldMbOf  #23 (line in Coconut source)
from prelude.Data.Ini.Config import parseIniFile  #23 (line in Coconut source)
from prelude.Data.Ini.Config import sectionMb  #23 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #24 (line in Coconut source)
from prelude.Data.Text.IO import readFile  #25 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBackTab  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBegin  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBS  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KCenter  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDel  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDown  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDownLeft  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDownRight  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEnd  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEnter  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEsc  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KFun  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KHome  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KIns  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KLeft  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KMenu  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageDown  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageUp  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPause  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPrtScr  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KRight  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUp  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUpLeft  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUpRight  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Key  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MAlt  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MCtrl  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MMeta  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Modifier  #26 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MShift  #26 (line in Coconut source)

_MODIFIERS: T.Any = frozendict({  #59 (line in Coconut source)
    "s": MShift(), "shift": MShift(),  #60 (line in Coconut source)
    "m": MMeta(), "meta": MMeta(),  #61 (line in Coconut source)
    "a": MAlt(), "alt": MAlt(),  #62 (line in Coconut source)
    "c": MCtrl(), "ctrl": MCtrl(), "control": MCtrl()})  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)

_KEYS: T.Any = frozendict({  #66 (line in Coconut source)
    "esc": KEsc(),  #67 (line in Coconut source)
    "backspace": KBS(),  #68 (line in Coconut source)
    "enter": KEnter(),  #69 (line in Coconut source)
    "left": KLeft(),  #70 (line in Coconut source)
    "right": KRight(),  #71 (line in Coconut source)
    "up": KUp(),  #72 (line in Coconut source)
    "down": KDown(),  #73 (line in Coconut source)
    "upleft": KUpLeft(),  #74 (line in Coconut source)
    "upright": KUpRight(),  #75 (line in Coconut source)
    "downleft": KDownLeft(),  #76 (line in Coconut source)
    "downright": KDownRight(),  #77 (line in Coconut source)
    "center": KCenter(),  #78 (line in Coconut source)
    "backtab": KBackTab(),  #79 (line in Coconut source)
    "printscreen": KPrtScr(),  #80 (line in Coconut source)
    "pause": KPause(),  #81 (line in Coconut source)
    "insert": KIns(),  #82 (line in Coconut source)
    "home": KHome(),  #83 (line in Coconut source)
    "pgup": KPageUp(),  #84 (line in Coconut source)
    "del": KDel(),  #85 (line in Coconut source)
    "end": KEnd(),  #86 (line in Coconut source)
    "pgdown": KPageDown(),  #87 (line in Coconut source)
    "begin": KBegin(),  #88 (line in Coconut source)
    "menu": KMenu(), "space": KChar(" "), "tab": KChar("\t")})  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def parseBindingList(text: str) -> Either[str, BindingState]:  #93 (line in Coconut source)
    """parseBindingList :: Text -> Either String BindingState -- with commas between them, or unbound"""  #94 (line in Coconut source)
    if text.strip().lower() == "unbound":  #97 (line in Coconut source)
        return _coconut_tail_call_of(Right)(Unbound())  #96 (line in Coconut source)
    return _coconut_tail_call_of(_all_bindings(text).__fmap__)(BindingList)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBindingList)  #93 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _all_bindings(text: str) -> Either[str, T.List[Binding]]:  #102 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(lambda key: parseBinding(key.strip()), text.strip().split(","))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_bindings)  #102 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def parseBinding(text: str) -> Either[str, Binding]:  #106 (line in Coconut source)
    """parseBinding :: Text -> Either String Binding -- "C-x", "meta-pgup", "f5", …"""  #107 (line in Coconut source)
    # (the last one can be the key itself, which Haskell's doesn't read)
    parts = (  #109 (line in Coconut source)
        [*text[:-1].lower().split("-")[:-1], "-"]  #110 (line in Coconut source)
        if text.endswith("-")  #111 (line in Coconut source)
        else text.lower().split("-"))  #112 (line in Coconut source)
    modifiers: Either[str, T.List[Modifier]] = traverse(_parse_modifier, parts[:-1])  #114 (line in Coconut source)
    return _coconut_tail_call_of(modifiers.__bind__)(  #115 (line in Coconut source)
        lambda mods: _parse_key(text, parts[-1]).__fmap__(lambda key: binding(key, mods)))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBinding)  #106 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _parse_modifier(name: str) -> Either[str, Modifier]:  #120 (line in Coconut source)
    if name in _MODIFIERS:  #123 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_MODIFIERS[name])  #122 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'Unknown modifier prefix: "{name}"')  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_modifier)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def _parse_key(whole: str, name: str) -> Either[str, Key]:  #128 (line in Coconut source)
    _coconut_case_match_to_0 = name  #129 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #130 (line in Coconut source)
    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
    if _coconut_case_match_check_0 and not (name in _KEYS):  #130 (line in Coconut source)
        _coconut_case_match_check_0 = False  #130 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
        if TYPE_CHECKING:  #130 (line in Coconut source)
            assert name in _KEYS  #130 (line in Coconut source)
        return _coconut_tail_call_of(Right)(_KEYS[name])  #130 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
        _coconut_case_match_check_0 = True  #131 (line in Coconut source)
        if _coconut_case_match_check_0 and not (len(name) == 1):  #131 (line in Coconut source)
            _coconut_case_match_check_0 = False  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                assert len(name) == 1  #131 (line in Coconut source)
            return _coconut_tail_call_of(Right)(KChar(whole[-1]))  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
            _coconut_match_set_name_number = _coconut_sentinel  #132 (line in Coconut source)
            number = _coconut_sentinel  #132 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.str)) and (_coconut.len(_coconut_case_match_to_0) >= 1) and (_coconut_case_match_to_0.startswith("f")):  #132 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0[1:]  #132 (line in Coconut source)
            _coconut_match_set_name_number = _coconut_match_temp_0  #132 (line in Coconut source)
            _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0:  #132 (line in Coconut source)
            number = _coconut_match_set_name_number  #132 (line in Coconut source)
        if _coconut_case_match_check_0 and not (number.isdecimal()):  #132 (line in Coconut source)
            _coconut_case_match_check_0 = False  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                assert number.isdecimal()  #132 (line in Coconut source)
            return _coconut_tail_call_of(Right)(KFun(int(number)))  #132 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'Unknown keybinding: "{name}"')  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_key)  #128 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def keybindingIniParser(  #136 (line in Coconut source)
    events: KeyEvents[_coconut_typevar_K_0],  #137 (line in Coconut source)
    section: str  #138 (line in Coconut source)
    ) -> IniParser[Maybe[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_0, BindingState])]]]:  #139 (line in Coconut source)
    """keybindingIniParser :: KeyEvents k -> Text -> IniParser (Maybe [(k, BindingState)])"""  #140 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fieldMbOf(name, parseBindingList).__fmap__(  #142 (line in Coconut source)
                lambda state: state.__fmap__(lambda keys: (event, keys)))) for  #143 (line in Coconut source)
            [name, event] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #142 (line in Coconut source)
    else:  #141 (line in Coconut source)
        @_coconut_tco  #141 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #141 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #141 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_sentinel  #141 (line in Coconut source)
                name = _coconut_sentinel  #141 (line in Coconut source)
                event = _coconut_sentinel  #141 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, event))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #141 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, event))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_1[0]  #141 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_match_temp_1[1]  #141 (line in Coconut source)
            if _coconut_match_kwargs:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, event))', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            name = _coconut_match_set_name_name  #141 (line in Coconut source)
            event = _coconut_match_set_name_event  #141 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #141 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, event))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
            return _coconut_tail_call_of(fieldMbOf(name, parseBindingList).__fmap__)(  #142 (line in Coconut source)
                    lambda state: state.__fmap__(lambda keys: (event, keys)))  #143 (line in Coconut source)

    return _coconut_tail_call_of(sectionMb)(section, mapM(  #141 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(fieldMbOf(name, parseBindingList).__fmap__(  #142 (line in Coconut source)
            lambda state: state.__fmap__(lambda keys: (event, keys)))) for  #143 (line in Coconut source)
        [name, event] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #142 (line in Coconut source)
        keyEventsList(events)  #145 (line in Coconut source)
        ).__fmap__(_coconut_base_compose(catMaybes, (list, 0, False))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keybindingIniParser)  #136 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def keybindingsFromIni(  #149 (line in Coconut source)
    events: KeyEvents[_coconut_typevar_K_1],  #150 (line in Coconut source)
    section: str,  #151 (line in Coconut source)
    contents: str  #152 (line in Coconut source)
    ) -> Either[str, Maybe[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_1, BindingState])]]]:  #153 (line in Coconut source)
    """
    keybindingsFromIni :: KeyEvents k -> Text -> Text -> Either String (Maybe [(k, BindingState)])
    -- Nothing if there's no such section
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(parseIniFile)(contents, keybindingIniParser(events, section))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keybindingsFromIni)  #149 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def keybindingsFromFile(  #161 (line in Coconut source)
    events: KeyEvents[_coconut_typevar_K_2],  #162 (line in Coconut source)
    section: str,  #163 (line in Coconut source)
    path: str  #164 (line in Coconut source)
    ) -> IO[Either[str, Maybe[T.List[(_coconut.typing.Tuple[_coconut_typevar_K_2, BindingState])]]]]:  #165 (line in Coconut source)
    """
    keybindingsFromFile :: KeyEvents k -> Text -> FilePath -> IO (Either String (Maybe [(k, BindingState)]))
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(_coconut_partial(keybindingsFromIni, events, section))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keybindingsFromFile)  #161 (line in Coconut source)


__all__ = [  #172 (line in Coconut source)
    "parseBindingList",  #173 (line in Coconut source)
    "parseBinding",  #174 (line in Coconut source)
    "keybindingIniParser",  #175 (line in Coconut source)
    "keybindingsFromIni",  #176 (line in Coconut source)
    "keybindingsFromFile"]  #177 (line in Coconut source)
