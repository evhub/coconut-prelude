#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x97e568e2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../../prelude-source/Graphics/Vty/Platform/Unix/Input/Terminfo.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Platform.Unix.Input.Terminfo: what a terminal sends for each
key: what terminfo says, and what most send in any case.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-5])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import ClassifyMap  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import EvKey  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Key  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBS  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBackTab  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBegin  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KCenter  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDel  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDown  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDownLeft  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KDownRight  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEnd  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEnter  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KEsc  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KFun  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KHome  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KIns  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KLeft  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageDown  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageUp  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPause  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KRight  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUp  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUpLeft  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KUpRight  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MCtrl  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MMeta  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import MShift  #9 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Modifier  #9 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import Terminal  #41 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import getCapability  #41 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import tiGetOutput1  #41 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    _Modifiers = _coconut.TypeAliasType("_Modifiers", 'T.Tuple[Modifier, ...]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _Modifiers = _coconut_type_alias('_Modifiers', 'T.Tuple[Modifier, ...]', _coconut.globals())  #43 (line in Coconut source)



def _key(sent: str, key: Key, *modifiers: Modifier) -> (_coconut.typing.Tuple[bytes, EvKey]):  #46 (line in Coconut source)
    return (sent.encode("latin-1"), EvKey(key, modifiers))  #47 (line in Coconut source)


#: keysFromCapsTable :: ClassifyMap -- the names that terminfo has for keys
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #46 (line in Coconut source)


keysFromCapsTable: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, EvKey])] = [  #52 (line in Coconut source)
    *((name, EvKey(key, ())) for name, key in (  #53 (line in Coconut source)
        ("ka1", KUpLeft()),  #54 (line in Coconut source)
        ("ka3", KUpRight()),  #55 (line in Coconut source)
        ("kb2", KCenter()),  #56 (line in Coconut source)
        ("kbs", KBS()),  #57 (line in Coconut source)
        ("kbeg", KBegin()),  #58 (line in Coconut source)
        ("kcbt", KBackTab()),  #59 (line in Coconut source)
        ("kc1", KDownLeft()),  #60 (line in Coconut source)
        ("kc3", KDownRight()),  #61 (line in Coconut source)
        ("kdch1", KDel()),  #62 (line in Coconut source)
        ("kcud1", KDown()),  #63 (line in Coconut source)
        ("kend", KEnd()),  #64 (line in Coconut source)
        ("kent", KEnter()),  #65 (line in Coconut source)
        ("khome", KHome()),  #66 (line in Coconut source)
        ("kich1", KIns()),  #67 (line in Coconut source)
        ("kcub1", KLeft()),  #68 (line in Coconut source)
        ("knp", KPageDown()),  #69 (line in Coconut source)
        ("kpp", KPageUp()),  #70 (line in Coconut source)
        ("kcuf1", KRight()),  #71 (line in Coconut source)
        ("kcuu1", KUp()))),  #72 (line in Coconut source)
    *((name, EvKey(key, (MShift(),))) for name, key in (  #74 (line in Coconut source)
        ("kDC", KDel()),  #75 (line in Coconut source)
        ("kEND", KEnd()),  #76 (line in Coconut source)
        ("kHOM", KHome()),  #77 (line in Coconut source)
        ("kIC", KIns()),  #78 (line in Coconut source)
        ("kLFT", KLeft()),  #79 (line in Coconut source)
        ("kRIT", KRight()))),  #80 (line in Coconut source)
    *((f"kf{n}", EvKey(KFun(n), ())) for n in range(64))]  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


def capsClassifyMap(terminal: Terminal, table: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, EvKey])]) -> ClassifyMap:  #86 (line in Coconut source)
    """capsClassifyMap :: Terminal -> [(String, Event)] -> ClassifyMap"""  #87 (line in Coconut source)
    return [  #88 (line in Coconut source)
        (sent.x.encode("latin-1"), event)  #89 (line in Coconut source)
        for name, event in table  #90 (line in Coconut source)
        for sent in [getCapability(terminal, tiGetOutput1(name)),] if  #91 (line in Coconut source)
        (isinstance)(sent, Just) and sent.x]  #92 (line in Coconut source)


#: visibleChars :: ClassifyMap
if not TYPE_CHECKING: _coconut_lazy_annotate_def(capsClassifyMap)  #86 (line in Coconut source)


visibleChars: ClassifyMap = [_key(chr(n), KChar(chr(n))) for n in range(0x20, 0x7F)]  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)

# (without control-I and control-H, which are the tab and backspace keys)
_control = [  #100 (line in Coconut source)
    (chr(n), KChar(c))  #101 (line in Coconut source)
    for n, c in enumerate("@abcdefghijklmnopqrstuvwxyz[\\]^_")  #102 (line in Coconut source)
    if c not in "ih"]  #103 (line in Coconut source)

_ctrl_chars: ClassifyMap = [_key(sent, key, MCtrl()) for sent, key in _control]  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
_ctrl_meta_chars: ClassifyMap = [  #107 (line in Coconut source)
    _key("\x1b" + sent, key, MMeta(), MCtrl()) for sent, key in _control]  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

#: specialSupportKeys :: ClassifyMap
specialSupportKeys: ClassifyMap = [  #112 (line in Coconut source)
    _key("\x1b\x1b[5~", KPageUp(), MMeta()),  #113 (line in Coconut source)
    _key("\x1b\x1b[6~", KPageDown(), MMeta()),  #114 (line in Coconut source)
    _key("\x1b", KEsc()),  #115 (line in Coconut source)
    _key("\x1b\x1b", KEsc(), MMeta()),  #116 (line in Coconut source)
    _key("\x7f", KBS()),  #117 (line in Coconut source)
    _key("\x1b\x7f", KBS(), MMeta()),  #118 (line in Coconut source)
    _key("\b", KBS()),  #119 (line in Coconut source)
    _key("\x1b\n", KEnter(), MMeta()),  #120 (line in Coconut source)
    _key("\n", KEnter()),  #121 (line in Coconut source)
    _key("\t", KChar("\t"))]  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)

#: universalTable :: ClassifyMap
universalTable: ClassifyMap = [  #126 (line in Coconut source)
    *visibleChars, *_ctrl_chars, *_ctrl_meta_chars, *specialSupportKeys]  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)

_arrows: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Key])] = (  #130 (line in Coconut source)
    ("A", KUp()),  #131 (line in Coconut source)
    ("B", KDown()),  #132 (line in Coconut source)
    ("C", KRight()),  #133 (line in Coconut source)
    ("D", KLeft()),  #134 (line in Coconut source)
    ("H", KHome()),  #135 (line in Coconut source)
    ("F", KEnd()))  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)

_numbered: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, Key])] = (  #139 (line in Coconut source)
    (2, KIns()), (3, KDel()), (5, KPageUp()), (6, KPageDown()), (1, KHome()), (4, KEnd()))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)

_with_modifiers: _coconut.typing.Sequence[(_coconut.typing.Tuple[_Modifiers, int])] = (  #143 (line in Coconut source)
    ((MShift(),), 2),  #144 (line in Coconut source)
    ((MCtrl(),), 5),  #145 (line in Coconut source)
    ((MMeta(),), 3),  #146 (line in Coconut source)
    ((MShift(), MCtrl()), 6),  #147 (line in Coconut source)
    ((MShift(), MMeta()), 4))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)

#: classifyTable :: [ClassifyMap] -- what nearly every terminal sends
_ansi: ClassifyMap = [*(  #152 (line in Coconut source)
        _key("\x1b[" + c, key)  #154 (line in Coconut source)
        for c, key in (*_arrows, ("G", KCenter()), ("P", KPause()), ("E", KBegin()))), *(  #155 (line in Coconut source)
        _key(f"\x1b[{prefix}{code}{c}", key, *modifiers)  #158 (line in Coconut source)
        for prefix in ("1;", "")  #159 (line in Coconut source)
        for modifiers, code in _with_modifiers  #160 (line in Coconut source)
        for c, key in _arrows),  #161 (line in Coconut source)
    *(_key(f"\x1b[{n}~", key) for n, key in _numbered),  #163 (line in Coconut source)
    *(_key(f"\x1b[{n};5~", key, MCtrl()) for n, key in _numbered), *(  #164 (line in Coconut source)
        _key(f"\x1b[{n}~", KFun(first + n - codes[0]), MShift())  #166 (line in Coconut source)
        for first, codes in ((1, (25, 26)), (3, (28, 29)), (5, (31, 32, 33, 34)))  #167 (line in Coconut source)
        for n in codes), *(  #168 (line in Coconut source)
        _key("\x1b" + c, KChar(c), MMeta())  #171 (line in Coconut source)
        for c in ["\t", *map(chr, range(0x20, 0x7F))]  #172 (line in Coconut source)
        if c != "[")]  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)


def classifyMapForTerm(name: str, terminal: Terminal) -> ClassifyMap:  #178 (line in Coconut source)
    """classifyMapForTerm :: String -> Terminal -> ClassifyMap"""  #179 (line in Coconut source)
    return [*capsClassifyMap(terminal, keysFromCapsTable), *universalTable, *_ansi]  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classifyMapForTerm)  #178 (line in Coconut source)


__all__ = [  #183 (line in Coconut source)
    "keysFromCapsTable",  #184 (line in Coconut source)
    "capsClassifyMap",  #185 (line in Coconut source)
    "visibleChars",  #186 (line in Coconut source)
    "specialSupportKeys",  #187 (line in Coconut source)
    "universalTable",  #188 (line in Coconut source)
    "classifyMapForTerm"]  #189 (line in Coconut source)
