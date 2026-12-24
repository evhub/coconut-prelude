#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x452e502d

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Brick/Keybindings/Pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Keybindings.Pretty: help about which keys do what, as a widget, as text,
or as Markdown.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.Brick.AttrMap import attrName  #9 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import Binding  #10 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import KeyConfig  #10 (line in Coconut source)
from prelude.Brick.Keybindings.KeyConfig import allActiveBindings  #10 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import ByEvent  #11 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import ByKey  #11 (line in Coconut source)
from prelude.Brick.Keybindings.KeyDispatcher import KeyEventHandler  #11 (line in Coconut source)
from prelude.Brick.Keybindings.KeyEvents import keyEventName  #12 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import hBox  #14 (line in Coconut source)
from prelude.Brick.Widgets.Core import str_  #14 (line in Coconut source)
from prelude.Brick.Widgets.Core import txt  #14 (line in Coconut source)
from prelude.Brick.Widgets.Core import vBox  #14 (line in Coconut source)
from prelude.Brick.Widgets.Core import withDefAttr  #14 (line in Coconut source)
from prelude.Data.List import intersperse  #15 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KBS  #16 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KChar  #16 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KFun  #16 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KIns  #16 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageDown  #16 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPageUp  #16 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import KPrtScr  #16 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Key  #16 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Modifier  #16 (line in Coconut source)

#: keybindingHelpBaseAttr, eventNameAttr, eventDescriptionAttr, keybindingAttr :: AttrName
keybindingHelpBaseAttr = attrName("keybindingHelp")  #21 (line in Coconut source)
eventNameAttr = keybindingHelpBaseAttr + attrName("eventName")  #22 (line in Coconut source)
eventDescriptionAttr = keybindingHelpBaseAttr + attrName("eventDescription")  #23 (line in Coconut source)
keybindingAttr = keybindingHelpBaseAttr + attrName("keybinding")  #24 (line in Coconut source)


class _coconut_union__Hunk(_coconut.union_base):  #27 (line in Coconut source)
    """What's in a table: something as it is, or a comment about it."""  #28 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Verbatim], _coconut.typing.Type[_Comment]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Hunk]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('_Verbatim', '_Comment')  #27 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Hunk'))(_coconut_union__Hunk)  #27 (line in Coconut source)
class _Verbatim(_coconut_union__Hunk, _coconut.typing.NamedTuple("_Verbatim", [("text", 'str')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('text',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        text: str  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #29 (line in Coconut source)
class _Comment(_coconut_union__Hunk, _coconut.typing.NamedTuple("_Comment", [("text", 'str')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('text',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        text: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #30 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    _Hunk = _Verbatim | _Comment  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union__Hunk.__union_variants__ = (_Verbatim, _Comment)  #27 (line in Coconut source)
    _coconut_union__Hunk.__union__ = _coconut_union__Hunk  #27 (line in Coconut source)
    _Hunk = _coconut_union__Hunk  #27 (line in Coconut source)

if TYPE_CHECKING:  #33 (line in Coconut source)
    _Help = _coconut.TypeAliasType("_Help", '(_coconut.typing.Tuple[_Hunk, str, T.List[_Hunk]])')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _Help = _coconut_type_alias('_Help', '(_coconut.typing.Tuple[_Hunk, str, T.List[_Hunk]])', _coconut.globals())  #33 (line in Coconut source)



def _help_for(config: KeyConfig[T.Any], handler: KeyEventHandler[T.Any]) -> _Help:  #36 (line in Coconut source)
    """The event's name, what it does, and its keys."""  #37 (line in Coconut source)
    description = handler.kehHandler.handlerDescription  #38 (line in Coconut source)
    _coconut_case_match_to_0 = handler.kehEventTrigger  #39 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #40 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_sentinel  #40 (line in Coconut source)
        key = _coconut_sentinel  #40 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, ByKey):  #40 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, ByKey, 'ByKey', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #40 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_match_temp_0[0]  #40 (line in Coconut source)
            _coconut_case_match_check_0 = True  #40 (line in Coconut source)
    if _coconut_case_match_check_0:  #40 (line in Coconut source)
        key = _coconut_match_set_name_key  #40 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #40 (line in Coconut source)
        return _Comment("(non-customizable key)"), description, [_Verbatim(ppBinding(key)),]  #41 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #42 (line in Coconut source)
        if TYPE_CHECKING:  #42 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #42 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #42 (line in Coconut source)
            event = _coconut_sentinel  #42 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ByEvent):  #42 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, ByEvent, 'ByEvent', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #42 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_match_temp_1[0]  #42 (line in Coconut source)
                _coconut_case_match_check_0 = True  #42 (line in Coconut source)
        if _coconut_case_match_check_0:  #42 (line in Coconut source)
            event = _coconut_match_set_name_event  #42 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #42 (line in Coconut source)
            name = (maybe)(_Comment("(unnamed)"), _Verbatim, keyEventName(config.keyConfigEvents, event))  #43 (line in Coconut source)
            keys: T.List[_Hunk] = [_Verbatim(ppBinding(key)) for key in allActiveBindings(config, event)]  #44 (line in Coconut source)
            return name, description, keys or [_Comment("(unbound)"),]  #45 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #39 (line in Coconut source)
        if TYPE_CHECKING:  #39 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #39 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(ByKey, 1)[0] or ByKey) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(ByEvent, 1)[0] or ByEvent):  #39 (line in Coconut source)
                _coconut.match_already_handled()  #39 (line in Coconut source)
            else:  #39 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #39 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #39 (line in Coconut source)
            try: assert not _coconut.isinstance(handler.kehEventTrigger, (_coconut.unhandled_data_type(ByKey, 1)[0] or ByKey, _coconut.unhandled_data_type(ByEvent, 1)[0] or ByEvent))  #39 (line in Coconut source)
            finally: pass  #39 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_help_for)  #36 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    _Sections = _coconut.TypeAliasType("_Sections", '_coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[KeyEventHandler[_coconut_typevar_K_0]]])]', type_params=(_coconut_typevar_K_0,))  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _Sections = _coconut_type_alias('_Sections', '_coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[KeyEventHandler[_coconut_typevar_K_0]]])]', _coconut.globals(), None, None, (_coconut_typevar_K_0,))  #48 (line in Coconut source)



_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #51 (line in Coconut source)

def keybindingTextTable(config: KeyConfig[_coconut_typevar_K_1], sections: _Sections[_coconut_typevar_K_1]) -> str:  #51 (line in Coconut source)
    """keybindingTextTable :: Ord k => KeyConfig k -> [(Text, [KeyEventHandler k m])] -> Text"""  #52 (line in Coconut source)
    return "Keybindings\n===========\n" + "".join(  #53 (line in Coconut source)
        (f"\n{heading}\n{'=' * len(heading)}\n" + "".join((_text_row(_help_for(config, h)) for h in handlers))  #54 (line in Coconut source)
        for heading, handlers in sections))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keybindingTextTable)  #51 (line in Coconut source)


def _text_row(help_: _Help) -> str:  #59 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_description_0, _coconut_where_keys_0 = help_  #61 (line in Coconut source)


    return f"{', '.join((key.text for key in _coconut_where_keys_0)):<15} {_coconut_where_name_0.text:<30} {_coconut_where_description_0}\n"  #60 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_row)  #59 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #64 (line in Coconut source)

def keybindingMarkdownTable(config: KeyConfig[_coconut_typevar_K_2], sections: _Sections[_coconut_typevar_K_2]) -> str:  #64 (line in Coconut source)
    """keybindingMarkdownTable :: Ord k => KeyConfig k -> [(Text, [KeyEventHandler k m])] -> Text"""  #65 (line in Coconut source)
    return "# Keybindings\n" + "".join(  #66 (line in Coconut source)
        (f"\n# {heading}\n| Keybinding | Event Name | Description |\n| ---------- | ---------- | ----------- |\n"  #67 (line in Coconut source)
        + "".join((_markdown_row(_help_for(config, h)) for h in handlers))  #68 (line in Coconut source)
        for heading, handlers in sections))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keybindingMarkdownTable)  #64 (line in Coconut source)


def _markdown_row(help_: _Help) -> str:  #73 (line in Coconut source)
    _coconut_where_name_1, _coconut_where_description_1, _coconut_where_keys_1 = help_  #75 (line in Coconut source)


    return f"| {', '.join(map(_markdown, _coconut_where_keys_1))} | {_markdown(_coconut_where_name_1)} | {_coconut_where_description_1} |\n"  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_markdown_row)  #73 (line in Coconut source)


def _markdown(hunk: _Hunk) -> str:  #78 (line in Coconut source)
    _coconut_case_match_to_1 = hunk  #79 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #80 (line in Coconut source)
        _coconut_match_set_name_text = _coconut_sentinel  #80 (line in Coconut source)
        text = _coconut_sentinel  #80 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Comment):  #80 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Comment and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Comment, '_Comment', 1)  #80 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #80 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_2[0]  #80 (line in Coconut source)
            _coconut_case_match_check_1 = True  #80 (line in Coconut source)
    if _coconut_case_match_check_1:  #80 (line in Coconut source)
        text = _coconut_match_set_name_text  #80 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #80 (line in Coconut source)
        return text  #80 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #81 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #81 (line in Coconut source)
            text = _coconut_sentinel  #81 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Verbatim):  #81 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Verbatim and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Verbatim, '_Verbatim', 1)  #81 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #81 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_3[0]  #81 (line in Coconut source)
                _coconut_case_match_check_1 = True  #81 (line in Coconut source)
        if _coconut_case_match_check_1:  #81 (line in Coconut source)
            text = _coconut_match_set_name_text  #81 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #81 (line in Coconut source)
            return f"`{text}`"  #81 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #79 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Comment) or _coconut.isinstance(_coconut_case_match_to_1, _Verbatim):  #79 (line in Coconut source)
                _coconut.match_already_handled()  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #79 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #79 (line in Coconut source)

    raise _coconut_MatchError('match hunk:', _coconut_case_match_to_1)  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_markdown)  #78 (line in Coconut source)


_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def keybindingHelpWidget(config: KeyConfig[_coconut_typevar_K_3], handlers: _coconut.typing.Iterable[KeyEventHandler[_coconut_typevar_K_3]]) -> Widget[T.Any]:  #84 (line in Coconut source)
    """keybindingHelpWidget :: Ord k => KeyConfig k -> [KeyEventHandler k m] -> Widget n"""  #85 (line in Coconut source)
    return _coconut_tail_call_of(withDefAttr)(keybindingHelpBaseAttr, vBox(intersperse(str_(" "), [  #86 (line in Coconut source)
        _help_widget(_help_for(config, handler)) for handler in handlers])))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keybindingHelpWidget)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _help_widget(help_: _Help) -> Widget[T.Any]:  #91 (line in Coconut source)
    _coconut_where_name_2, _coconut_where_description_2, _coconut_where_keys_2 = help_  #100 (line in Coconut source)


    return _coconut_tail_call_of(vBox)([  #92 (line in Coconut source)
        withDefAttr(eventDescriptionAttr, txt(_coconut_where_description_2)),  #93 (line in Coconut source)
        hBox([  #94 (line in Coconut source)
            withDefAttr(eventNameAttr, txt(_coconut_where_name_2.text)),  #95 (line in Coconut source)
            txt(" = "),  #96 (line in Coconut source)
            withDefAttr(keybindingAttr, txt(", ".join((key.text for key in _coconut_where_keys_2))))])])  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_help_widget)  #91 (line in Coconut source)


def ppBinding(key: Binding) -> str:  #103 (line in Coconut source)
    """ppBinding :: Binding -> Text -- as parseBinding reads it"""  #104 (line in Coconut source)
    return "-".join([ppModifier(modifier) for modifier in sorted(key.kbMods)] + [ppKey(key.kbKey),])  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppBinding)  #103 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def ppMaybeBinding(key: Maybe[Binding]) -> str:  #108 (line in Coconut source)
    """ppMaybeBinding :: Maybe Binding -> Text"""  #109 (line in Coconut source)
    _coconut_case_match_to_2 = key  #110 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #111 (line in Coconut source)
        _coconut_match_set_name_bound = _coconut_sentinel  #111 (line in Coconut source)
        bound = _coconut_sentinel  #111 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #111 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #111 (line in Coconut source)
            _coconut_match_set_name_bound = _coconut_match_temp_4[0]  #111 (line in Coconut source)
            _coconut_case_match_check_2 = True  #111 (line in Coconut source)
    if _coconut_case_match_check_2:  #111 (line in Coconut source)
        bound = _coconut_match_set_name_bound  #111 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #111 (line in Coconut source)
        return _coconut_tail_call_of(ppBinding)(bound)  #111 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #112 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #112 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #112 (line in Coconut source)
                _coconut_case_match_check_2 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #112 (line in Coconut source)
            return "(no binding)"  #112 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #110 (line in Coconut source)
        if TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #110 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #110 (line in Coconut source)
                _coconut.match_already_handled()  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #110 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #110 (line in Coconut source)

    raise _coconut_MatchError('match key:', _coconut_case_match_to_2)  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppMaybeBinding)  #108 (line in Coconut source)


def ppKey(key: Key) -> str:  #115 (line in Coconut source)
    """ppKey :: Key -> Text"""  #116 (line in Coconut source)
    _coconut_case_match_to_3 = key  #117 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #118 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #118 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, KChar):  #118 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[0] == "\t"):  #118 (line in Coconut source)
            _coconut_case_match_check_3 = True  #118 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #118 (line in Coconut source)
        return "Tab"  #118 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #119 (line in Coconut source)
        if not TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_3, KChar)  #119 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #119 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, KChar):  #119 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_3, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == " "):  #119 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #119 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #119 (line in Coconut source)
            return "Space"  #119 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #120 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #120 (line in Coconut source)
                c = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, KChar):  #120 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_3, KChar, 'KChar', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #120 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_8[0]  #120 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #120 (line in Coconut source)
            if _coconut_case_match_check_3:  #120 (line in Coconut source)
                c = _coconut_match_set_name_c  #120 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #120 (line in Coconut source)
            return c  #120 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #121 (line in Coconut source)
        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #121 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #121 (line in Coconut source)
            n = _coconut_sentinel  #121 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, KFun):  #121 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_3, KFun, 'KFun', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #121 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_9[0]  #121 (line in Coconut source)
                _coconut_case_match_check_3 = True  #121 (line in Coconut source)
        if _coconut_case_match_check_3:  #121 (line in Coconut source)
            n = _coconut_match_set_name_n  #121 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #121 (line in Coconut source)
            return f"F{n}"  #121 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #122 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, KBS):  #122 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_3, KBS, 'KBS', 0)  # type: _coconut_matched_fields  #122 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #122 (line in Coconut source)
                _coconut_case_match_check_3 = True  #122 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #122 (line in Coconut source)
            return "Backspace"  #122 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #123 (line in Coconut source)
        if TYPE_CHECKING:  #123 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #123 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, KPageUp):  #123 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_3, KPageUp, 'KPageUp', 0)  # type: _coconut_matched_fields  #123 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #123 (line in Coconut source)
                _coconut_case_match_check_3 = True  #123 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #123 (line in Coconut source)
            return "PgUp"  #123 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #124 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, KPageDown):  #124 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_3, KPageDown, 'KPageDown', 0)  # type: _coconut_matched_fields  #124 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #124 (line in Coconut source)
                _coconut_case_match_check_3 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #124 (line in Coconut source)
            return "PgDown"  #124 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #125 (line in Coconut source)
        if TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #125 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, KPrtScr):  #125 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_3, KPrtScr, 'KPrtScr', 0)  # type: _coconut_matched_fields  #125 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #125 (line in Coconut source)
                _coconut_case_match_check_3 = True  #125 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #125 (line in Coconut source)
            return "PrintScreen"  #125 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #126 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, KIns):  #126 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_3, KIns, 'KIns', 0)  # type: _coconut_matched_fields  #126 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #126 (line in Coconut source)
                _coconut_case_match_check_3 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #126 (line in Coconut source)
            return "Insert"  #126 (line in Coconut source)
    if TYPE_CHECKING:  #127 (line in Coconut source)
        try: assert not _coconut.isinstance(key, (_coconut.unhandled_data_type(KChar, 1)[0] or KChar, _coconut.unhandled_data_type(KFun, 1)[0] or KFun, _coconut.unhandled_data_type(KBS, 0)[0] or KBS, _coconut.unhandled_data_type(KPageUp, 0)[0] or KPageUp, _coconut.unhandled_data_type(KPageDown, 0)[0] or KPageDown, _coconut.unhandled_data_type(KPrtScr, 0)[0] or KPrtScr, _coconut.unhandled_data_type(KIns, 0)[0] or KIns))  #127 (line in Coconut source)
        finally: pass  #127 (line in Coconut source)
    return type(key).__name__[1:]  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppKey)  #115 (line in Coconut source)


def ppModifier(modifier: Modifier) -> str:  #130 (line in Coconut source)
    """ppModifier :: Modifier -> Text"""  #131 (line in Coconut source)
    return type(modifier).__name__[1]  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ppModifier)  #130 (line in Coconut source)


__all__ = [  #135 (line in Coconut source)
    "keybindingHelpBaseAttr",  #136 (line in Coconut source)
    "eventNameAttr",  #137 (line in Coconut source)
    "eventDescriptionAttr",  #138 (line in Coconut source)
    "keybindingAttr",  #139 (line in Coconut source)
    "keybindingTextTable",  #140 (line in Coconut source)
    "keybindingMarkdownTable",  #141 (line in Coconut source)
    "keybindingHelpWidget",  #142 (line in Coconut source)
    "ppBinding",  #143 (line in Coconut source)
    "ppMaybeBinding",  #144 (line in Coconut source)
    "ppKey",  #145 (line in Coconut source)
    "ppModifier"]  #146 (line in Coconut source)
