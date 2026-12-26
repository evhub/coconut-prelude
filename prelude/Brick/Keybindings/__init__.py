#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x74871db8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Brick/Keybindings/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Keybindings: keys that whoever uses an application can change.

    union Action:
        data Save()
        data Quit()

    events = keyEvents([("save", Save()), ("quit", Quit())])
    defaults = [(Save(), [ctrl("s")]), (Quit(), [ctrl("q"), toBinding(KEsc())])]

Read the changes with keybindingsFromFile, make a KeyConfig from all of them
with newKeyConfig, and a KeyDispatcher from that and what each does; then
handleKey does what a key should.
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



from prelude.Brick.Keybindings.KeyEvents import KeyEvents  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Brick.Keybindings.KeyEvents import keyEvents  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Brick.Keybindings.KeyEvents import keyEventsList  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Brick.Keybindings.KeyEvents import lookupKeyEvent  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Brick.Keybindings.KeyEvents import keyEventName  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import Binding  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import binding  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import toBinding  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import meta  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import ctrl  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import shift  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import fn  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import BindingState  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import KeyConfig  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import newKeyConfig  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import keyEventMappings  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import lookupKeyConfigBindings  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import allDefaultBindings  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import firstDefaultBinding  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import allActiveBindings  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import firstActiveBinding  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import ToBinding  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import BindingList  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import Unbound  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import EventTrigger  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import Handler  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import KeyEventHandler  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import KeyHandler  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import KeyDispatcher  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import onEvent  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import onKey  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import keyDispatcher  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import handleKey  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import lookupVtyEvent  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import lookupEvent  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import bindingsForEvent  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import keyDispatcherToList  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import ByKey  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import ByEvent  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import keybindingHelpBaseAttr  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import eventNameAttr  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import eventDescriptionAttr  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import keybindingAttr  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import keybindingTextTable  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import keybindingMarkdownTable  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import keybindingHelpWidget  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import ppBinding  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import ppMaybeBinding  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import ppKey  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Pretty import ppModifier  # NOQA (re-exported)  #61 (line in Coconut source)
from prelude.Brick.Keybindings.Parse import parseBindingList  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Brick.Keybindings.Parse import parseBinding  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Brick.Keybindings.Parse import keybindingIniParser  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Brick.Keybindings.Parse import keybindingsFromIni  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Brick.Keybindings.Parse import keybindingsFromFile  # NOQA (re-exported)  #74 (line in Coconut source)
from prelude.Brick.Keybindings.Normalize import normalizeKey  # NOQA (re-exported)  #81 (line in Coconut source)


__all__ = [  #86 (line in Coconut source)
    "KeyEvents",  #87 (line in Coconut source)
    "keyEvents",  #88 (line in Coconut source)
    "keyEventsList",  #89 (line in Coconut source)
    "lookupKeyEvent",  #90 (line in Coconut source)
    "keyEventName",  #91 (line in Coconut source)
    "Binding",  #92 (line in Coconut source)
    "binding",  #93 (line in Coconut source)
    "toBinding",  #94 (line in Coconut source)
    "meta",  #95 (line in Coconut source)
    "ctrl",  #96 (line in Coconut source)
    "shift",  #97 (line in Coconut source)
    "fn",  #98 (line in Coconut source)
    "BindingState",  #99 (line in Coconut source)
    "KeyConfig",  #100 (line in Coconut source)
    "newKeyConfig",  #101 (line in Coconut source)
    "keyEventMappings",  #102 (line in Coconut source)
    "lookupKeyConfigBindings",  #103 (line in Coconut source)
    "allDefaultBindings",  #104 (line in Coconut source)
    "firstDefaultBinding",  #105 (line in Coconut source)
    "allActiveBindings",  #106 (line in Coconut source)
    "firstActiveBinding",  #107 (line in Coconut source)
    "ToBinding",  #108 (line in Coconut source)
    "BindingList",  #109 (line in Coconut source)
    "Unbound",  #110 (line in Coconut source)
    "EventTrigger",  #111 (line in Coconut source)
    "Handler",  #112 (line in Coconut source)
    "KeyEventHandler",  #113 (line in Coconut source)
    "KeyHandler",  #114 (line in Coconut source)
    "KeyDispatcher",  #115 (line in Coconut source)
    "onEvent",  #116 (line in Coconut source)
    "onKey",  #117 (line in Coconut source)
    "keyDispatcher",  #118 (line in Coconut source)
    "handleKey",  #119 (line in Coconut source)
    "lookupVtyEvent",  #120 (line in Coconut source)
    "lookupEvent",  #121 (line in Coconut source)
    "bindingsForEvent",  #122 (line in Coconut source)
    "keyDispatcherToList",  #123 (line in Coconut source)
    "ByKey",  #124 (line in Coconut source)
    "ByEvent",  #125 (line in Coconut source)
    "keybindingHelpBaseAttr",  #126 (line in Coconut source)
    "eventNameAttr",  #127 (line in Coconut source)
    "eventDescriptionAttr",  #128 (line in Coconut source)
    "keybindingAttr",  #129 (line in Coconut source)
    "keybindingTextTable",  #130 (line in Coconut source)
    "keybindingMarkdownTable",  #131 (line in Coconut source)
    "keybindingHelpWidget",  #132 (line in Coconut source)
    "ppBinding",  #133 (line in Coconut source)
    "ppMaybeBinding",  #134 (line in Coconut source)
    "ppKey",  #135 (line in Coconut source)
    "ppModifier",  #136 (line in Coconut source)
    "parseBindingList",  #137 (line in Coconut source)
    "parseBinding",  #138 (line in Coconut source)
    "keybindingIniParser",  #139 (line in Coconut source)
    "keybindingsFromIni",  #140 (line in Coconut source)
    "keybindingsFromFile",  #141 (line in Coconut source)
    "normalizeKey"]  #142 (line in Coconut source)
