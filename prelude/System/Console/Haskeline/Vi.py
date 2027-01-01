#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3ec10a13

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/Vi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""System.Console.Haskeline.Vi: the keys that vi users expect (with the preference editMode: Vi)."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from functools import partial  #4 (line in Coconut source)

from prelude.base.operators import _coconut_op_U3e_U3d_U3e  # NOQA (used)  #6 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Nothing  #7 (line in Coconut source)
from prelude.base.types import maybe  #7 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import CmdM  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import GenericKill  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import KeyMap  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import KillHelper  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Result  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import RingBell  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import SearchMode  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import SimpleMove  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import applyArgHelper  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import change  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import changeFromChar  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import choiceCmd  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import clearScreenCmd  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import commandRedo  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import commandUndo  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import completionCmd  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import doAfter  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import doBefore  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import effect  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import finish  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import gets  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import historyBack  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import historyForward  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import keyChoiceCmd  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import keyCommand  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import keyMap  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import killAll  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import killFromHelper  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import modify  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import pasteCommand  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import push  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import saveForUndo  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import searchForPrefix  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import searchHistories  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import searchHistory  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import setState  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import try_  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import useChar  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import withoutConsuming  #8 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Backspace  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Delete  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import DownKey  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import End  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Home  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Key  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import KillLine  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import LeftKey  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import RightKey  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import SearchForward  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import SearchReverse  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import UpKey  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlChar  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleChar  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleKey  #49 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import ArgMode  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import CommandMode  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Graphemes  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import InsertMode  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Prefix  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import addNum  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import afterChar  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import appendFromCommandMode  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import applyArg  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import applyCmdArg  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import atEnd  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import atStart  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import baseChar  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import beforeChar  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import deleteChar  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import deleteNext  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import deletePrev  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import emptyIM  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import enterCommandMode  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import enterCommandModeRight  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import goLeft  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import goLeftUntil  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import goRight  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import goRightUntil  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertChar  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertFromCommandMode  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertString  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import mapBaseChars  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import moveToEnd  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import moveToStart  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import overChar  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import pasteGraphemesAfter  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import pasteGraphemesBefore  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import replaceChar  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import replaceCharIM  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import skipRight  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import startArg  #66 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import withCommandMode  #66 (line in Coconut source)

if TYPE_CHECKING:  #107 (line in Coconut source)
    EitherMode = _coconut.TypeAliasType("EitherMode", '_coconut.typing.Union[CommandMode, InsertMode]')  # type: _coconut.typing.TypeAlias  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    EitherMode = _coconut_type_alias('EitherMode', '_coconut.typing.Union[CommandMode, InsertMode]', _coconut.globals())  #107 (line in Coconut source)

if TYPE_CHECKING:  #108 (line in Coconut source)
    Counted = _coconut.TypeAliasType("Counted", 'ArgMode[CommandMode]')  # type: _coconut.typing.TypeAlias  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    Counted = _coconut_type_alias('Counted', 'ArgMode[CommandMode]', _coconut.globals())  #108 (line in Coconut source)



@_coconut_tco  #111 (line in Coconut source)
def _nothing_yet(state: Counted) -> CmdM[EitherMode]:  #111 (line in Coconut source)
    return _coconut_tail_call_of(Result)(state.argState)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_yet)  #111 (line in Coconut source)


class InlineSearch(_coconut.NamedTuple("InlineSearch", [("char", 'str'), ("till", 'bool'), ("forward", 'bool')])):  #114 (line in Coconut source)
    """What f, F, t, or T looked for: a character, or the place next to it."""  #115 (line in Coconut source)


    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('char', 'till', 'forward')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        char: str  #114 (line in Coconut source)
        till: bool  #114 (line in Coconut source)
        forward: bool  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (char, till, forward,) = _coconut.data_field_getters(3)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('char', 'till', 'forward'))  #114 (line in Coconut source)

class ViState(_coconut.NamedTuple("ViState", [("lastCommand", '_coconut.typing.Callable[[Counted], CmdM[EitherMode]]'), ("lastSearch", 'Graphemes'), ("lastInlineSearch", 'Maybe[InlineSearch]')])):  #118 (line in Coconut source)
    """
    data ViState m
    -- what ., n, and ; repeat
    """  #126 (line in Coconut source)


    #: emptyViState :: Monad m => ViState m
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('lastCommand', 'lastSearch', 'lastInlineSearch')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        lastCommand: _coconut.typing.Callable[[Counted], CmdM[EitherMode]]  #118 (line in Coconut source)
        lastSearch: Graphemes  #118 (line in Coconut source)
        lastInlineSearch: Maybe[InlineSearch]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lastCommand, lastSearch, lastInlineSearch,) = _coconut.data_field_getters(3)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    def __new__(cls,  #118 (line in Coconut source)
        lastCommand: _coconut.typing.Callable[[Counted], CmdM[EitherMode]]=_nothing_yet,  #119 (line in Coconut source)
        lastSearch: Graphemes=(),  #120 (line in Coconut source)
        lastInlineSearch: Maybe[InlineSearch]=Nothing()):  #121 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (lastCommand, lastSearch, lastInlineSearch))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #118 (line in Coconut source)
        _field_defaults = {"lastCommand": __new__.__defaults__[0], "lastSearch": __new__.__defaults__[1], "lastInlineSearch": __new__.__defaults__[2]}  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lastCommand', 'lastSearch', 'lastInlineSearch'))  #118 (line in Coconut source)

emptyViState = ViState()  #130 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _remember(**fields: T.Any) -> CmdM[None]:  #133 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda editor: editor._replace(vi=editor.vi._replace(**fields)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remember)  #133 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", bound='EitherMode', infer_variance=True)  #137 (line in Coconut source)

def _stored(command: _coconut.typing.Callable[[Counted], CmdM[_coconut_typevar_S_0]]) -> (_coconut.typing.Callable[[Counted], CmdM[_coconut_typevar_S_0]]):  #137 (line in Coconut source)
    """command, which . then repeats."""  #138 (line in Coconut source)
    return lambda state: _remember(lastCommand=command).__bind__(lambda _: command(state))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stored)  #137 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #142 (line in Coconut source)
def _no_arg(state: _coconut_typevar_S_1) -> CmdM[ArgMode[_coconut_typevar_S_1]]:  #142 (line in Coconut source)
    return _coconut_tail_call_of(Result)(startArg(1, state))  #142 (line in Coconut source)


# Movements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_arg)  #142 (line in Coconut source)


def _is_big_word(c: str) -> bool:  #148 (line in Coconut source)
    return not c.isspace()  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_big_word)  #148 (line in Coconut source)


def _is_word(c: str) -> bool:  #151 (line in Coconut source)
    return c.isalnum() or c == "_"  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_word)  #151 (line in Coconut source)


def _is_other(c: str) -> bool:  #154 (line in Coconut source)
    return not c.isspace() and not _is_word(c)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_other)  #154 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _isnt_big_word(c: str) -> bool:  #157 (line in Coconut source)
    return _coconut_tail_call_of(c.isspace)()  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isnt_big_word)  #157 (line in Coconut source)


def _isnt_word(c: str) -> bool:  #160 (line in Coconut source)
    return not _is_word(c)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isnt_word)  #160 (line in Coconut source)


def _isnt_other(c: str) -> bool:  #163 (line in Coconut source)
    return not _is_other(c)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_isnt_other)  #163 (line in Coconut source)


def _either(  #166 (line in Coconut source)
    edge: _coconut.typing.Callable[[_coconut.typing.Callable[[str], bool], InsertMode], bool],  #167 (line in Coconut source)
    first: _coconut.typing.Callable[[str], bool],  #168 (line in Coconut source)
    second: _coconut.typing.Callable[[str], bool]) -> (  #169 (line in Coconut source)
    _coconut.typing.Callable[[InsertMode], bool]):  #170 (line in Coconut source)
    return lambda im: edge(first, im) or edge(second, im)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either)  #166 (line in Coconut source)


goToWordDelEnd = _coconut_partial(goRightUntil, _either(atStart, _isnt_word, _isnt_other))  #174 (line in Coconut source)
goToBigWordDelEnd = _coconut_partial(goRightUntil, _coconut_partial(atStart, _isnt_big_word))  #175 (line in Coconut source)
wordErase = SimpleMove(_coconut_partial(goLeftUntil, _coconut_partial(atStart, _is_big_word)))  #176 (line in Coconut source)

_closing = {"(": ")", "[": "]", "{": "}"}  #178 (line in Coconut source)
_opening = {closing: opening for opening, closing in _closing.items()}  #179 (line in Coconut source)


def _distance(brace: str, other: str, graphemes: Graphemes) -> Maybe[int]:  #182 (line in Coconut source)
    """How many graphemes there are up to, and including, the brace that matches one."""  #183 (line in Coconut source)
    depths = scan(  #184 (line in Coconut source)
        (_coconut.operator.add), ((baseChar(x) == brace) - (baseChar(x) == other) for x in graphemes), 1)  #185 (line in Coconut source)
    return next((Just(i) for i, depth in enumerate(depths) if not depth), Nothing())  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distance)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _matching_brace(im: InsertMode) -> Maybe[int]:  #190 (line in Coconut source)
    """Where the brace is that matches the one that the cursor is on."""  #191 (line in Coconut source)
    brace, n = "".join(map(baseChar, im.after[:1])), len(im.before)  #192 (line in Coconut source)
    if brace in _closing:  #193 (line in Coconut source)
        return _coconut_tail_call_of(_distance(brace, _closing[brace], im.after[1:]).__fmap__)(_coconut_left_section(_coconut.operator.add, n))  #194 (line in Coconut source)
    if brace in _opening:  #195 (line in Coconut source)
        return _coconut_tail_call_of(_distance(brace, _opening[brace], im.before[::-1]).__fmap__)(_coconut_left_section(_coconut_minus, n))  #196 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matching_brace)  #190 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def findMatchingBrace(im: InsertMode) -> InsertMode:  #200 (line in Coconut source)
    """
    findMatchingBrace :: InsertMode -> InsertMode
    -- if the cursor is on a brace, move it to the one that matches
    """  #204 (line in Coconut source)
    _coconut_where_line_0 = im.before + im.after  #206 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(im, lambda i: InsertMode(_coconut_where_line_0[:i], _coconut_where_line_0[i:]), _matching_brace(im))  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMatchingBrace)  #200 (line in Coconut source)


def _cut(line: Graphemes, start: int, end: int) -> (_coconut.typing.Tuple[Graphemes, InsertMode]):  #209 (line in Coconut source)
    return (line[start:end], InsertMode(line[:start], line[end:]))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #209 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def deleteMatchingBrace(im: InsertMode) -> (_coconut.typing.Tuple[Graphemes, InsertMode]):  #213 (line in Coconut source)
    """
    deleteMatchingBrace :: InsertMode -> ([Grapheme], InsertMode)
    -- both of them, and what's between them
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #218 (line in Coconut source)
        ((), im),  #219 (line in Coconut source)
        lambda i: _cut(  #220 (line in Coconut source)
            im.before + im.after, min(i, len(im.before)), max(i, len(im.before)) + 1),  #221 (line in Coconut source)
        _matching_brace(im))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMatchingBrace)  #213 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _coconut_lambda_0(im: InsertMode):  #235 (line in Coconut source)
    return _coconut_tail_call_of(skipRight)(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")), moveToStart(im))  #235 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #227 (line in Coconut source)




movements: T.Dict[Key, _coconut.typing.Callable[[InsertMode], InsertMode]] = {  #227 (line in Coconut source)
    simpleChar("h"): goLeft,  #228 (line in Coconut source)
    simpleChar("l"): goRight,  #229 (line in Coconut source)
    simpleChar(" "): goRight,  #230 (line in Coconut source)
    simpleKey(LeftKey()): goLeft,  #231 (line in Coconut source)
    simpleKey(RightKey()): goRight,  #232 (line in Coconut source)
    simpleChar("0"): moveToStart,  #233 (line in Coconut source)
    simpleChar("$"): moveToEnd,  #234 (line in Coconut source)
    simpleChar("^"): (_coconut_lambda_0),  #235 (line in Coconut source)
    simpleChar("%"): findMatchingBrace,  #236 (line in Coconut source)
    simpleChar("w"): _coconut_partial(goRightUntil, _either(atStart, _is_word, _is_other)),  #237 (line in Coconut source)
    simpleChar("W"): _coconut_partial(goRightUntil, _coconut_partial(atStart, _is_big_word)),  #238 (line in Coconut source)
    simpleChar("b"): _coconut_partial(goLeftUntil, _either(atStart, _is_word, _is_other)),  #239 (line in Coconut source)
    simpleChar("B"): _coconut_partial(goLeftUntil, _coconut_partial(atStart, _is_big_word)),  #240 (line in Coconut source)
    simpleChar("e"): _coconut_partial(goRightUntil, _either(atEnd, _is_word, _is_other)),  #241 (line in Coconut source)
    simpleChar("E"): _coconut_partial(goRightUntil, _coconut_partial(atEnd, _is_big_word))}  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #227 (line in Coconut source)

pureMovements: KeyMap[_coconut.typing.Callable[[Counted], CmdM[CommandMode]]] = keyMap({  #245 (line in Coconut source)
    key: change(_coconut_partial(applyCmdArg, move)) for key, move in movements.items()})  #246 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)


# Searching the line:


def _is_char(c: str) -> (_coconut.typing.Callable[[str], bool]):  #253 (line in Coconut source)
    return lambda x: x == c  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_char)  #253 (line in Coconut source)


if TYPE_CHECKING:  #256 (line in Coconut source)
    def _to_char(search: InlineSearch) -> (_coconut.typing.Callable[[InsertMode], InsertMode]):  #256 (line in Coconut source)
        """The movement to where a search ends."""  #256 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #256 (line in Coconut source)
            if _coconut.isinstance(search, InlineSearch):  #256 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = search[1]  #256 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = search[2]  #256 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is False:  #256 (line in Coconut source)
                    if _coconut_exhaustiveness_field_1 is True or _coconut_exhaustiveness_field_1 is False:  #256 (line in Coconut source)
                        pass  #256 (line in Coconut source)
                    else:  #256 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #256 (line in Coconut source)
                elif _coconut_exhaustiveness_field_0 is True:  #256 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #256 (line in Coconut source)
                    if _coconut_exhaustiveness_field_1 is True or _coconut_exhaustiveness_field_1 is False:  #256 (line in Coconut source)
                        pass  #256 (line in Coconut source)
                    else:  #256 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #256 (line in Coconut source)
                else:  #256 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #256 (line in Coconut source)
            else:  #256 (line in Coconut source)
                _coconut.match_must_be_total(search)  #256 (line in Coconut source)
        if _coconut.isinstance(search, InlineSearch) and _coconut.isinstance(search.till, _coconut.bool) and search.till is False and _coconut.isinstance(search.forward, _coconut.bool) and search.forward is True:  #259 (line in Coconut source)
            _coconut_case_c_0 = search.char  #259 (line in Coconut source)
            return _coconut_partial(goRightUntil, _coconut_partial(overChar, _is_char(_coconut_case_c_0)))  #259 (line in Coconut source)
        if _coconut.isinstance(search, InlineSearch) and _coconut.isinstance(search.till, _coconut.bool) and search.till is False and _coconut.isinstance(search.forward, _coconut.bool) and search.forward is False:  #260 (line in Coconut source)
            _coconut_case_c_1 = search.char  #260 (line in Coconut source)
            return _coconut_partial(goLeftUntil, _coconut_partial(overChar, _is_char(_coconut_case_c_1)))  #260 (line in Coconut source)
        if _coconut.isinstance(search, InlineSearch) and _coconut.isinstance(search.till, _coconut.bool) and search.till is True and _coconut.isinstance(search.forward, _coconut.bool) and search.forward is True:  #261 (line in Coconut source)
            _coconut_case_c_2 = search.char  #261 (line in Coconut source)
            return _coconut_partial(goRightUntil, _coconut_partial(beforeChar, _is_char(_coconut_case_c_2)))  #261 (line in Coconut source)
        if _coconut.isinstance(search, InlineSearch) and _coconut.isinstance(search.till, _coconut.bool) and search.till is True and _coconut.isinstance(search.forward, _coconut.bool) and search.forward is False:  #262 (line in Coconut source)
            _coconut_case_c_3 = search.char  #262 (line in Coconut source)
            return _coconut_partial(goLeftUntil, _coconut_partial(afterChar, _is_char(_coconut_case_c_3)))  #262 (line in Coconut source)


        raise _coconut.NotImplementedError  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    @_coconut_match_params('1 search', {"search": 'InlineSearch', "return": '(_coconut.typing.Callable[[InsertMode], InsertMode])'})  #256 (line in Coconut source)
    def _to_char(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)
        """The movement to where a search ends."""  #256 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #256 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
        if not _coconut_match_check_0:  #259 (line in Coconut source)
            if not TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], InlineSearch)) if _coconut_match_args_len == 1 else False  #259 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #259 (line in Coconut source)
                if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #259 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, InlineSearch)):  #259 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is InlineSearch and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, InlineSearch, 'InlineSearch', 3)  #259 (line in Coconut source)
                        if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[1] is False) and (_coconut_match_temp_1[2] is True):  #259 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_1[0]  #259 (line in Coconut source)
                            if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                _coconut_match_check_0 = True  #259 (line in Coconut source)
                if _coconut_match_check_0:  #259 (line in Coconut source)
                    c = _coconut_match_set_name_c  #259 (line in Coconut source)

                    return _coconut_partial(goRightUntil, _coconut_partial(overChar, _is_char(c)))  #259 (line in Coconut source)

        if not _coconut_match_check_0:  #260 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #260 (line in Coconut source)
                if _coconut_match_args_len == 1:  #260 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #260 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, InlineSearch)):  #260 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is InlineSearch and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, InlineSearch, 'InlineSearch', 3)  #260 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[1] is False) and (_coconut_match_temp_3[2] is False):  #260 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_3[0]  #260 (line in Coconut source)
                            if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                _coconut_match_check_0 = True  #260 (line in Coconut source)
                if _coconut_match_check_0:  #260 (line in Coconut source)
                    c = _coconut_match_set_name_c  #260 (line in Coconut source)

                    return _coconut_partial(goLeftUntil, _coconut_partial(overChar, _is_char(c)))  #260 (line in Coconut source)

        if not _coconut_match_check_0:  #261 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #261 (line in Coconut source)
                if _coconut_match_args_len == 1:  #261 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #261 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, InlineSearch)):  #261 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is InlineSearch and _coconut.len(_coconut_match_temp_4) == 3 else _coconut_match_data_fields(_coconut_match_temp_4, InlineSearch, 'InlineSearch', 3)  #261 (line in Coconut source)
                        if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[1] is True) and (_coconut_match_temp_5[2] is True):  #261 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_5[0]  #261 (line in Coconut source)
                            if not _coconut_match_kwargs:  #261 (line in Coconut source)
                                _coconut_match_check_0 = True  #261 (line in Coconut source)
                if _coconut_match_check_0:  #261 (line in Coconut source)
                    c = _coconut_match_set_name_c  #261 (line in Coconut source)

                    return _coconut_partial(goRightUntil, _coconut_partial(beforeChar, _is_char(c)))  #261 (line in Coconut source)

        if not _coconut_match_check_0:  #262 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #262 (line in Coconut source)
                if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #262 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, InlineSearch)):  #262 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is InlineSearch and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, InlineSearch, 'InlineSearch', 3)  #262 (line in Coconut source)
                        if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[1] is True) and (_coconut_match_temp_7[2] is False):  #262 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_7[0]  #262 (line in Coconut source)
                            if not _coconut_match_kwargs:  #262 (line in Coconut source)
                                _coconut_match_check_0 = True  #262 (line in Coconut source)
                if _coconut_match_check_0:  #262 (line in Coconut source)
                    c = _coconut_match_set_name_c  #262 (line in Coconut source)

                    return _coconut_partial(goLeftUntil, _coconut_partial(afterChar, _is_char(c)))  #262 (line in Coconut source)



        if _coconut_match_check_0 is False:  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_char', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)




if TYPE_CHECKING:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def _past_char(search: InlineSearch) -> (_coconut.typing.Callable[[InsertMode], InsertMode]):  #265 (line in Coconut source)
        """The movement to the end of what a search is for deleting."""  #265 (line in Coconut source)

        if _coconut.isinstance(search, InlineSearch) and _coconut.isinstance(search.till, _coconut.bool) and search.till is False and _coconut.isinstance(search.forward, _coconut.bool) and search.forward is True:  #268 (line in Coconut source)
            _coconut_case_c_4 = search.char  #268 (line in Coconut source)
            return _coconut_partial(goRightUntil, _coconut_partial(afterChar, _is_char(_coconut_case_c_4)))  #268 (line in Coconut source)
        if _coconut.isinstance(search, InlineSearch) and _coconut.isinstance(search.till, _coconut.bool) and search.till is True and _coconut.isinstance(search.forward, _coconut.bool) and search.forward is True:  #269 (line in Coconut source)
            _coconut_case_c_5 = search.char  #269 (line in Coconut source)
            return _coconut_partial(goRightUntil, _coconut_partial(overChar, _is_char(_coconut_case_c_5)))  #269 (line in Coconut source)
        return _to_char(search)  #270 (line in Coconut source)


else:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params('0 search', {"search": 'InlineSearch', "return": '(_coconut.typing.Callable[[InsertMode], InsertMode])'})  #265 (line in Coconut source)
    def _past_char(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
        """The movement to the end of what a search is for deleting."""  #265 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        if not _coconut_match_check_1:  #268 (line in Coconut source)
            if not TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], InlineSearch)) if _coconut_match_args_len == 1 else False  #268 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #268 (line in Coconut source)
                if _coconut_match_args_len == 1:  #268 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #268 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, InlineSearch)):  #268 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is InlineSearch and _coconut.len(_coconut_match_temp_8) == 3 else _coconut_match_data_fields(_coconut_match_temp_8, InlineSearch, 'InlineSearch', 3)  #268 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[1] is False) and (_coconut_match_temp_9[2] is True):  #268 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_9[0]  #268 (line in Coconut source)
                            if not _coconut_match_kwargs:  #268 (line in Coconut source)
                                _coconut_match_check_1 = True  #268 (line in Coconut source)
                if _coconut_match_check_1:  #268 (line in Coconut source)
                    c = _coconut_match_set_name_c  #268 (line in Coconut source)

                    return _coconut_partial(goRightUntil, _coconut_partial(afterChar, _is_char(c)))  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #269 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #269 (line in Coconut source)
                if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #269 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, InlineSearch)):  #269 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is InlineSearch and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, InlineSearch, 'InlineSearch', 3)  #269 (line in Coconut source)
                        if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[1] is True) and (_coconut_match_temp_11[2] is True):  #269 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_11[0]  #269 (line in Coconut source)
                            if not _coconut_match_kwargs:  #269 (line in Coconut source)
                                _coconut_match_check_1 = True  #269 (line in Coconut source)
                if _coconut_match_check_1:  #269 (line in Coconut source)
                    c = _coconut_match_set_name_c  #269 (line in Coconut source)

                    return _coconut_partial(goRightUntil, _coconut_partial(overChar, _is_char(c)))  #269 (line in Coconut source)

        if not _coconut_match_check_1:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("search" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("search")  #270 (line in Coconut source)
                _coconut_match_set_name_search = _coconut_match_temp_12  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_1 = True  #270 (line in Coconut source)
            if _coconut_match_check_1:  #270 (line in Coconut source)
                search = _coconut_match_set_name_search  #270 (line in Coconut source)

                return _coconut_tail_call_of(_to_char)(search)  #270 (line in Coconut source)



        if _coconut_match_check_1 is False:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _past_char', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)




@_coconut_tco  #273 (line in Coconut source)
def _flipped(search: InlineSearch) -> InlineSearch:  #273 (line in Coconut source)
    return _coconut_tail_call_of(search._replace)(  #273 (line in Coconut source)
        forward=not search.forward)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flipped)  #273 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def _inline_searches(  #278 (line in Coconut source)
    use: _coconut.typing.Callable[[InlineSearch, Counted], CmdM[_coconut_typevar_S_2]],  #279 (line in Coconut source)
    otherwise: _coconut.typing.Callable[[Counted], CmdM[_coconut_typevar_S_2]]  #280 (line in Coconut source)
    ) -> KeyMap[_coconut.typing.Callable[[Counted], CmdM[_coconut_typevar_S_2]]]:  #281 (line in Coconut source)
    """f, F, t, and T, and ; and ,, which repeat the last one of those."""  #282 (line in Coconut source)

    @_coconut_tco  #284 (line in Coconut source)
    def found(search: InlineSearch, state: Counted) -> CmdM[_coconut_typevar_S_2]:  #284 (line in Coconut source)
        return _coconut_tail_call_of(_remember(lastInlineSearch=Just(search)).__bind__)(lambda _: use(search, state))  #285 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"InlineSearch": lambda: InlineSearch, "Counted": lambda: Counted, "CmdM": lambda: CmdM, "_coconut_typevar_S_2": lambda: _coconut_typevar_S_2})  #284 (line in Coconut source)


    @_coconut_tco  #287 (line in Coconut source)
    def new(till: bool, forward: bool) -> (_coconut.typing.Callable[[Counted], CmdM[_coconut_typevar_S_2]]):  #287 (line in Coconut source)
        return _coconut_tail_call_of(keyCommand)(useChar(lambda c: _coconut_partial(found, InlineSearch(c, till, forward))))  #288 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(new, None, lambda: {"bool": lambda: bool, "_coconut": lambda: _coconut, "Counted": lambda: Counted, "CmdM": lambda: CmdM, "_coconut_typevar_S_2": lambda: _coconut_typevar_S_2})  #287 (line in Coconut source)


    def last(turn: _coconut.typing.Callable[[InlineSearch], InlineSearch]) -> (_coconut.typing.Callable[[Counted], CmdM[_coconut_typevar_S_2]]):  #290 (line in Coconut source)
        return lambda state: gets(((lambda _coconut_obj: _coconut_obj.vi.lastInlineSearch) if TYPE_CHECKING else _coconut.operator.attrgetter("vi.lastInlineSearch"))).__bind__(  #291 (line in Coconut source)
            lambda latest: maybe(otherwise(state), lambda search: use(turn(search), state), latest))  #292 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(last, None, lambda: {"_coconut": lambda: _coconut, "InlineSearch": lambda: InlineSearch, "Counted": lambda: Counted, "CmdM": lambda: CmdM, "_coconut_typevar_S_2": lambda: _coconut_typevar_S_2})  #290 (line in Coconut source)


    return _coconut_tail_call_of(keyMap)({  #295 (line in Coconut source)
        simpleChar("f"): new(False, True),  #296 (line in Coconut source)
        simpleChar("F"): new(False, False),  #297 (line in Coconut source)
        simpleChar("t"): new(True, True),  #298 (line in Coconut source)
        simpleChar("T"): new(True, False),  #299 (line in Coconut source)
        simpleChar(";"): last(ident),  #300 (line in Coconut source)
        simpleChar(","): last(_flipped)})  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inline_searches)  #278 (line in Coconut source)


inlineSearchActions: KeyMap[_coconut.typing.Callable[[Counted], CmdM[CommandMode]]] = _inline_searches(  #305 (line in Coconut source)
    lambda search, state: setState(applyCmdArg(_to_char(search), state)),  #306 (line in Coconut source)
    lambda state: Result(state.argState))  #307 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #305 (line in Coconut source)


# Counts:


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #315 (line in Coconut source)
def _digits(func: _coconut.typing.Callable[[int, _coconut_typevar_S_3], T.Any], digits: str) -> KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_3], CmdM[T.Any]]]:  #314 (line in Coconut source)
    return _coconut_tail_call_of(keyMap)({simpleChar(digit): change(partial(func, int(digit))) for digit in digits})  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digits)  #314 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def _more_digits(state: Counted) -> CmdM[Counted]:  #318 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd([  #318 (line in Coconut source)
        doAfter(_digits(addNum, "0123456789"), _more_digits),  #319 (line in Coconut source)
        withoutConsuming(Result)])  #320 (line in Coconut source)
        )(state)  #321 (line in Coconut source)


#: reinputArg :: LineState s => InputKeyCmd (ArgMode s) (ArgMode s)
#: -- a count between a command and its movement, as in d3w
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_more_digits)  #318 (line in Coconut source)


reinputArg: KeyMap[_coconut.typing.Callable[[Counted], CmdM[Counted]]] = doAfter(  #326 (line in Coconut source)
    _digits(lambda n, state: startArg(n, state.argState), "123456789"), _more_digits)  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #326 (line in Coconut source)


# Deleting, changing, and copying:


@_coconut_tco  #334 (line in Coconut source)
def _killed(helper: KillHelper, state: Counted) -> CmdM[InsertMode]:  #334 (line in Coconut source)
    _coconut_where_killed_0, _coconut_where_im_0 = applyArgHelper(helper, ArgMode(state.arg, state.save()))  #336 (line in Coconut source)


    return _coconut_tail_call_of(saveForUndo(state).__bind__)(lambda _: push(_coconut_where_killed_0).__bind__(lambda _: Result(_coconut_where_im_0)))  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_killed)  #334 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def killAndStoreC(helper: KillHelper) -> (_coconut.typing.Callable[[Counted], CmdM[CommandMode]]):  #339 (line in Coconut source)
    """
    killAndStoreC :: MonadIO m => KillHelper -> Command (ViT m) (ArgMode CommandMode) CommandMode
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(_stored)((_coconut_op_U3e_U3d_U3e)(_coconut_partial(_killed, helper), change(enterCommandModeRight)))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killAndStoreC)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def killAndStoreI(helper: KillHelper) -> (_coconut.typing.Callable[[Counted], CmdM[InsertMode]]):  #346 (line in Coconut source)
    """
    killAndStoreI :: MonadIO m => KillHelper -> Command (ViT m) (ArgMode CommandMode) InsertMode
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(_stored)((_coconut_op_U3e_U3d_U3e)(_coconut_partial(_killed, helper), setState))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killAndStoreI)  #346 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def _copied(helper: KillHelper, state: Counted) -> CmdM[CommandMode]:  #353 (line in Coconut source)
    _coconut_where_copied_0, _coconut_where___0 = applyArgHelper(helper, ArgMode(state.arg, state.save()))  #355 (line in Coconut source)


    return _coconut_tail_call_of(push(_coconut_where_copied_0).__bind__)(lambda _: setState(state.argState))  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copied)  #353 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def copyAndStore(helper: KillHelper) -> (_coconut.typing.Callable[[Counted], CmdM[CommandMode]]):  #358 (line in Coconut source)
    """
    copyAndStore :: MonadIO m => KillHelper -> Command (ViT m) (ArgMode CommandMode) CommandMode
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(_stored)(_coconut_partial(_copied, helper))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copyAndStore)  #358 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #365 (line in Coconut source)

def _with_movement(  #365 (line in Coconut source)
    key: str,  #366 (line in Coconut source)
    use: _coconut.typing.Callable[[KillHelper], (_coconut.typing.Callable[[Counted], CmdM[_coconut_typevar_S_4]])],  #367 (line in Coconut source)
    otherwise: _coconut.typing.Callable[[Counted], CmdM[_coconut_typevar_S_4]],  #368 (line in Coconut source)
    special: T.Dict[Key, KillHelper]) -> (  #369 (line in Coconut source)
    _coconut.typing.Callable[[Counted], CmdM[_coconut_typevar_S_4]]):  #370 (line in Coconut source)
    """What follows d, c, or y: that key again, for the whole line, or a movement."""  #371 (line in Coconut source)
    helpers: T.Dict[Key, KillHelper] = {  #372 (line in Coconut source)
        **{movement: SimpleMove(move) for movement, move in movements.items()},  #373 (line in Coconut source)
        simpleChar("e"): SimpleMove(goToWordDelEnd),  #374 (line in Coconut source)
        simpleChar("E"): SimpleMove(goToBigWordDelEnd),  #375 (line in Coconut source)
        simpleChar("%"): GenericKill(deleteMatchingBrace),  #376 (line in Coconut source)
        simpleChar(key): killAll,  #377 (line in Coconut source)
        **special}  #378 (line in Coconut source)

    @_coconut_tco  #381 (line in Coconut source)
    def command(state: Counted) -> CmdM[_coconut_typevar_S_4]:  #381 (line in Coconut source)
        return _coconut_tail_call_of(keyChoiceCmd([  #381 (line in Coconut source)
            doAfter(reinputArg, command),  #382 (line in Coconut source)
            keyMap({movement: use(helper) for movement, helper in helpers.items()}),  #383 (line in Coconut source)
            _inline_searches(  #384 (line in Coconut source)
                lambda search, state_: use(SimpleMove(_past_char(search)))(state_), otherwise),  #385 (line in Coconut source)
            withoutConsuming(otherwise)])  #387 (line in Coconut source)
            )(state)  #388 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(command, None, lambda: {"Counted": lambda: Counted, "CmdM": lambda: CmdM, "_coconut_typevar_S_4": lambda: _coconut_typevar_S_4})  #381 (line in Coconut source)


    return command  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_movement)  #365 (line in Coconut source)


deletionCmd = _with_movement("d", killAndStoreC, change(((lambda _coconut_obj: _coconut_obj.argState) if TYPE_CHECKING else _coconut.operator.attrgetter("argState"))), {})  #393 (line in Coconut source)
yankCommand = _with_movement("y", copyAndStore, change(((lambda _coconut_obj: _coconut_obj.argState) if TYPE_CHECKING else _coconut.operator.attrgetter("argState"))), {})  #394 (line in Coconut source)
deletionToInsertCmd: _coconut.typing.Callable[[Counted], CmdM[EitherMode]] = _with_movement("c", T.cast(T.Any, killAndStoreI), _nothing_yet, {  #395 (line in Coconut source)
    simpleChar("w"): SimpleMove(goToWordDelEnd),  #396 (line in Coconut source)
    simpleChar("W"): SimpleMove(goToBigWordDelEnd)})  #397 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)


# Commands that . repeats, and that take a count:


@_coconut_tco  #404 (line in Coconut source)
def _change_each(func: _coconut.typing.Callable[[CommandMode], CommandMode]) -> (_coconut.typing.Callable[[Counted], CmdM[CommandMode]]):  #404 (line in Coconut source)
    return _coconut_tail_call_of(_stored)((_coconut_op_U3e_U3d_U3e)(saveForUndo, change(_coconut_partial(applyArg, func))))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_each)  #404 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def flipCase(cm: CommandMode) -> CommandMode:  #408 (line in Coconut source)
    """
    flipCase :: CommandMode -> CommandMode
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(CommandMode)(cm.before, mapBaseChars(((lambda _coconut_obj: _coconut_obj.swapcase()) if TYPE_CHECKING else _coconut.operator.methodcaller("swapcase")), cm.after[:1]) + cm.after[1:])  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flipCase)  #408 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _run_last(state: Counted) -> CmdM[EitherMode]:  #415 (line in Coconut source)
    return _coconut_tail_call_of(gets(((lambda _coconut_obj: _coconut_obj.vi.lastCommand) if TYPE_CHECKING else _coconut.operator.attrgetter("vi.lastCommand"))).__bind__)(  #415 (line in Coconut source)
        lambda command: command(state))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_last)  #415 (line in Coconut source)


repeatableCommands: KeyMap[_coconut.typing.Callable[[Counted], CmdM[EitherMode]]] = T.cast(T.Any, choiceCmd([  #420 (line in Coconut source)
    keyMap({  #421 (line in Coconut source)
        simpleChar("c"): T.cast(T.Any, deletionToInsertCmd),  #422 (line in Coconut source)
        simpleChar("x"): _change_each(deleteChar),  #423 (line in Coconut source)
        simpleChar("X"): _change_each(_coconut_partial(withCommandMode, deletePrev)),  #424 (line in Coconut source)
        simpleChar("~"): _change_each(_coconut_base_compose(flipCase, (goRight, 0, False))),  #425 (line in Coconut source)
        simpleChar("p"): _stored(pasteCommand(pasteGraphemesAfter)),  #426 (line in Coconut source)
        simpleChar("P"): _stored(pasteCommand(pasteGraphemesBefore)),  #427 (line in Coconut source)
        simpleChar("d"): deletionCmd,  #428 (line in Coconut source)
        simpleChar("y"): yankCommand,  #429 (line in Coconut source)
        ctrlChar("w"): killAndStoreC(wordErase),  #430 (line in Coconut source)
        simpleChar("."): (_coconut_op_U3e_U3d_U3e)(saveForUndo, _run_last)}),  #431 (line in Coconut source)
    inlineSearchActions,  #433 (line in Coconut source)
    pureMovements]))  #434 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _counting(state: Counted) -> CmdM[EitherMode]:  #438 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd([  #438 (line in Coconut source)
        doAfter(_digits(addNum, "0123456789"), _counting),  #439 (line in Coconut source)
        repeatableCommands,  #440 (line in Coconut source)
        withoutConsuming(change(((lambda _coconut_obj: _coconut_obj.argState) if TYPE_CHECKING else _coconut.operator.attrgetter("argState"))))])  #441 (line in Coconut source)
        )(state)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counting)  #438 (line in Coconut source)


repeatedCommands: KeyMap[_coconut.typing.Callable[[CommandMode], CmdM[EitherMode]]] = choiceCmd([  #445 (line in Coconut source)
    doAfter(_digits(startArg, "123456789"), _counting),  #446 (line in Coconut source)
    doBefore(_no_arg, repeatableCommands)])  #447 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #445 (line in Coconut source)


# Replacing:


@_coconut_tco  #454 (line in Coconut source)
def _replacing(im: InsertMode) -> CmdM[InsertMode]:  #454 (line in Coconut source)
    return _coconut_tail_call_of(try_(doAfter(choiceCmd([  #454 (line in Coconut source)
        keyMap({  #455 (line in Coconut source)
            simpleKey(LeftKey()): change(goLeft),  #456 (line in Coconut source)
            simpleKey(RightKey()): change(goRight)}),  #457 (line in Coconut source)
        changeFromChar(replaceCharIM)]),  #459 (line in Coconut source)
        _replacing)))(im)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replacing)  #454 (line in Coconut source)


replaceLoop: _coconut.typing.Callable[[CommandMode], CmdM[CommandMode]] = ((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)(  #463 (line in Coconut source)
    saveForUndo,  #464 (line in Coconut source)
    change(insertFromCommandMode)),  #465 (line in Coconut source)
    _replacing),  #466 (line in Coconut source)
    change(enterCommandModeRight)))  #467 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #463 (line in Coconut source)


# Searching the history:


class SearchEntry(_coconut.NamedTuple("SearchEntry", [("entryState", 'InsertMode'), ("searchChar", 'str')])):  #474 (line in Coconut source)
    """
    data SearchEntry = SearchEntry {entryState :: InsertMode, searchChar :: Char}
    """  #477 (line in Coconut source)

    __slots__ = ()  #474 (line in Coconut source)
    _coconut_is_data = True  #474 (line in Coconut source)
    __match_args__ = ('entryState', 'searchChar')  #474 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #474 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #474 (line in Coconut source)
    def __eq__(self, other):  #474 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #474 (line in Coconut source)
    def __hash__(self):  #474 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #474 (line in Coconut source)
    if not TYPE_CHECKING:  #474 (line in Coconut source)
        entryState: InsertMode  #474 (line in Coconut source)
        searchChar: str  #474 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #474 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #474 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #474 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #474 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #474 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entryState, searchChar,) = _coconut.data_field_getters(2)  #474 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #474 (line in Coconut source)

    @_coconut_tco  #479 (line in Coconut source)
    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #479 (line in Coconut source)
        return _coconut_tail_call_of(self.entryState.beforeCursor)(  #479 (line in Coconut source)
            (*prefix, self.searchChar))  #480 (line in Coconut source)


    @_coconut_tco  #483 (line in Coconut source)
    def afterCursor(self) -> Graphemes:  #483 (line in Coconut source)
        return _coconut_tail_call_of(self.entryState.afterCursor)()  #483 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entryState', 'searchChar'))  #483 (line in Coconut source)

@_coconut_tco  #486 (line in Coconut source)
def _edit_entry(func: _coconut.typing.Callable[[InsertMode], InsertMode]) -> (_coconut.typing.Callable[[SearchEntry], CmdM[SearchEntry]]):  #486 (line in Coconut source)
    return _coconut_tail_call_of(change)(lambda entry: entry._replace(entryState=func(entry.entryState)))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edit_entry)  #486 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def viEnterSearch(c: str, forward: bool, cm: CommandMode) -> CmdM[CommandMode]:  #490 (line in Coconut source)
    """
    viEnterSearch :: Monad m => Char -> Direction -> Command (ViT m) CommandMode CommandMode
    -- type what to look for in the history
    """  #494 (line in Coconut source)

    @_coconut_tco  #496 (line in Coconut source)
    def loop(entry: SearchEntry) -> CmdM[CommandMode]:  #496 (line in Coconut source)
        @_coconut_tco  #496 (line in Coconut source)
        def _coconut_lambda_1(e: SearchEntry):  #508 (line in Coconut source)
            return _coconut_tail_call_of(viSearchHist)(  #508 (line in Coconut source)
                            forward, e.entryState.before + e.entryState.after, cm)  #509 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"SearchEntry": lambda: SearchEntry})  #496 (line in Coconut source)



        def _coconut_lambda_2(_: SearchEntry):  #513 (line in Coconut source)
            return cm  #513 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"SearchEntry": lambda: SearchEntry})  #496 (line in Coconut source)



        return _coconut_tail_call_of(keyChoiceCmd([  #496 (line in Coconut source)
            doAfter(choiceCmd([  #497 (line in Coconut source)
                useChar(lambda typed: _edit_entry(_coconut_partial(insertChar, typed))),  #498 (line in Coconut source)
                keyMap({  #499 (line in Coconut source)
                    simpleKey(LeftKey()): _edit_entry(goLeft),  #500 (line in Coconut source)
                    simpleKey(RightKey()): _edit_entry(goRight),  #501 (line in Coconut source)
                    simpleKey(Backspace()): _edit_entry(deletePrev),  #502 (line in Coconut source)
                    simpleKey(Delete()): _edit_entry(deleteNext)})]),  #503 (line in Coconut source)
            loop),  #505 (line in Coconut source)
            keyMap({  #506 (line in Coconut source)
                simpleChar("\n"): (_coconut_lambda_1)}),  #507 (line in Coconut source)
            withoutConsuming(change(_coconut_lambda_2))])  #513 (line in Coconut source)
            )(entry)  #514 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(loop, None, lambda: {"SearchEntry": lambda: SearchEntry, "CmdM": lambda: CmdM, "CommandMode": lambda: CommandMode})  #496 (line in Coconut source)


    return _coconut_tail_call_of(setState(SearchEntry(emptyIM, c)).__bind__)(loop)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viEnterSearch)  #490 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def viSearchHist(forward: bool, term: Graphemes, cm: CommandMode) -> CmdM[CommandMode]:  #519 (line in Coconut source)
    """
    viSearchHist :: Monad m => Direction -> [Grapheme] -> Command (ViT m) CommandMode CommandMode
    -- look for a term, or the last one if it's empty
    """  #523 (line in Coconut source)

    @_coconut_tco  #525 (line in Coconut source)
    def look(wanted: Graphemes) -> CmdM[CommandMode]:  #525 (line in Coconut source)
        return _coconut_tail_call_of(searchHistories(False, SearchMode(wanted, cm.save(), forward)).__bind__)(lambda found: maybe(  #526 (line in Coconut source)
            effect(RingBell()).__bind__(lambda _: setState(cm)),  #527 (line in Coconut source)
            lambda result: _remember(lastSearch=wanted).__bind__(  #528 (line in Coconut source)
                lambda _: setState(enterCommandModeRight(result.foundHistory))),  #529 (line in Coconut source)
            found))  #531 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"Graphemes": lambda: Graphemes, "CmdM": lambda: CmdM, "CommandMode": lambda: CommandMode})  #525 (line in Coconut source)


    if term:  #534 (line in Coconut source)
        return _coconut_tail_call_of(look)(term)  #534 (line in Coconut source)
    return _coconut_tail_call_of(gets(((lambda _coconut_obj: _coconut_obj.vi.lastSearch) if TYPE_CHECKING else _coconut.operator.attrgetter("vi.lastSearch"))).__bind__)(look)  #534 (line in Coconut source)


# The two modes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viSearchHist)  #519 (line in Coconut source)


_simple_insertions: KeyMap[_coconut.typing.Callable[[InsertMode], CmdM[InsertMode]]] = choiceCmd([  #540 (line in Coconut source)
    keyMap({  #541 (line in Coconut source)
        simpleKey(LeftKey()): change(goLeft),  #542 (line in Coconut source)
        simpleKey(RightKey()): change(goRight),  #543 (line in Coconut source)
        simpleKey(Backspace()): change(deletePrev),  #544 (line in Coconut source)
        simpleKey(Delete()): change(deleteNext),  #545 (line in Coconut source)
        simpleKey(Home()): change(moveToStart),  #546 (line in Coconut source)
        simpleKey(End()): change(moveToEnd),  #547 (line in Coconut source)
        ctrlChar("l"): clearScreenCmd,  #548 (line in Coconut source)
        simpleKey(UpKey()): historyBack,  #549 (line in Coconut source)
        simpleKey(DownKey()): historyForward,  #550 (line in Coconut source)
        simpleKey(SearchReverse()): _coconut_partial(searchForPrefix, False),  #551 (line in Coconut source)
        simpleKey(SearchForward()): _coconut_partial(searchForPrefix, True),  #552 (line in Coconut source)
        simpleKey(KillLine()): killFromHelper(SimpleMove(moveToStart)),  #553 (line in Coconut source)
        ctrlChar("w"): killFromHelper(wordErase)}),  #554 (line in Coconut source)
    useChar(lambda c: _coconut_partial(_insert_chars, "", c)),  #556 (line in Coconut source)
    searchHistory,  #557 (line in Coconut source)
    completionCmd(simpleChar("\t"))])  #558 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #540 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def _insert_chars(typed: str, c: str, im: InsertMode) -> CmdM[InsertMode]:  #562 (line in Coconut source)
    """Insert characters for as long as they're typed, and have . insert them again."""  #563 (line in Coconut source)
    inserted = typed + c  #564 (line in Coconut source)
    again: _coconut.typing.Callable[[Counted], CmdM[EitherMode]] = change(  #565 (line in Coconut source)
        _coconut_partial(applyArg, _coconut_partial(withCommandMode, _coconut_partial(insertString, inserted))))  #566 (line in Coconut source)
    return _coconut_tail_call_of(change(_coconut_partial(insertChar, c))(im).__bind__)(keyChoiceCmd([  #568 (line in Coconut source)
        useChar(lambda following: _coconut_partial(_insert_chars, inserted, following)),  #569 (line in Coconut source)
        withoutConsuming(  #570 (line in Coconut source)
            lambda state: _remember(lastCommand=again).__bind__(lambda _: Result(state)))]))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert_chars)  #562 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def _end_if_empty(state: _coconut.typing.Union[InsertMode, CommandMode]) -> CmdM[Maybe[str]]:  #576 (line in Coconut source)
    if state.save() == emptyIM:  #577 (line in Coconut source)
        return _coconut_tail_call_of(Result)(Nothing())  #577 (line in Coconut source)
    return _coconut_tail_call_of(finish)(state)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_if_empty)  #576 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def viCommands(im: InsertMode) -> CmdM[Maybe[str]]:  #580 (line in Coconut source)
    """
    viKeyCommands :: InputKeyCmd InsertMode (Maybe String)
    -- insert mode, which is what a line starts in
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd([  #585 (line in Coconut source)
        keyMap({  #586 (line in Coconut source)
            simpleChar("\n"): finish,  #587 (line in Coconut source)
            ctrlChar("d"): _end_if_empty,  #588 (line in Coconut source)
            simpleChar("\x1b"): (_coconut_op_U3e_U3d_U3e)(change(enterCommandMode), viCommandActions)}),  #589 (line in Coconut source)
        doAfter(_simple_insertions, viCommands)])  #591 (line in Coconut source)
        )(im)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viCommands)  #580 (line in Coconut source)


_simple_actions: KeyMap[_coconut.typing.Callable[[CommandMode], CmdM[CommandMode]]] = keyMap({  #595 (line in Coconut source)
    simpleChar("\x1b"): setState,  #596 (line in Coconut source)
    simpleChar("r"): try_(changeFromChar(replaceChar)),  #597 (line in Coconut source)
    simpleChar("R"): replaceLoop,  #598 (line in Coconut source)
    simpleChar("D"): (_coconut_op_U3e_U3d_U3e)(_no_arg, killAndStoreC(SimpleMove(moveToEnd))),  #599 (line in Coconut source)
    ctrlChar("l"): clearScreenCmd,  #600 (line in Coconut source)
    simpleChar("u"): commandUndo,  #601 (line in Coconut source)
    ctrlChar("r"): commandRedo,  #602 (line in Coconut source)
    simpleChar("j"): (_coconut_op_U3e_U3d_U3e)(historyForward, change(moveToStart)),  #603 (line in Coconut source)
    simpleChar("k"): (_coconut_op_U3e_U3d_U3e)(historyBack, change(moveToStart)),  #604 (line in Coconut source)
    simpleKey(DownKey()): (_coconut_op_U3e_U3d_U3e)(historyForward, change(moveToStart)),  #605 (line in Coconut source)
    simpleKey(UpKey()): (_coconut_op_U3e_U3d_U3e)(historyBack, change(moveToStart)),  #606 (line in Coconut source)
    simpleChar("/"): _coconut_partial(viEnterSearch, "/", False),  #607 (line in Coconut source)
    simpleChar("?"): _coconut_partial(viEnterSearch, "?", True),  #608 (line in Coconut source)
    simpleChar("n"): _coconut_partial(viSearchHist, False, ()),  #609 (line in Coconut source)
    simpleChar("N"): _coconut_partial(viSearchHist, True, ()),  #610 (line in Coconut source)
    simpleKey(KillLine()): (_coconut_op_U3e_U3d_U3e)(_no_arg, killAndStoreC(SimpleMove(moveToStart)))})  #611 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #595 (line in Coconut source)

_exiting_commands: KeyMap[_coconut.typing.Callable[[CommandMode], CmdM[InsertMode]]] = keyMap({  #614 (line in Coconut source)
    simpleChar("i"): change(insertFromCommandMode),  #615 (line in Coconut source)
    simpleChar("I"): change(_coconut_base_compose(insertFromCommandMode, (moveToStart, 0, False))),  #616 (line in Coconut source)
    simpleKey(Home()): change(_coconut_base_compose(insertFromCommandMode, (moveToStart, 0, False))),  #617 (line in Coconut source)
    simpleChar("a"): change(appendFromCommandMode),  #618 (line in Coconut source)
    simpleChar("A"): change(_coconut_base_compose(appendFromCommandMode, (moveToEnd, 0, False))),  #619 (line in Coconut source)
    simpleKey(End()): change(_coconut_base_compose(appendFromCommandMode, (moveToEnd, 0, False))),  #620 (line in Coconut source)
    simpleChar("s"): change(_coconut_base_compose(insertFromCommandMode, (deleteNext, 0, False))),  #621 (line in Coconut source)
    simpleChar("S"): (_coconut_op_U3e_U3d_U3e)(_no_arg, killAndStoreI(killAll)),  #622 (line in Coconut source)
    simpleChar("C"): (_coconut_op_U3e_U3d_U3e)(_no_arg, killAndStoreI(SimpleMove(moveToEnd)))})  #623 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #614 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def _go_on(state: EitherMode) -> CmdM[Maybe[str]]:  #627 (line in Coconut source)
    if (isinstance)(state, InsertMode):  #628 (line in Coconut source)
        return _coconut_tail_call_of(viCommands)(state)  #628 (line in Coconut source)
    return _coconut_tail_call_of(viCommandActions)(state)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #627 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def viCommandActions(cm: CommandMode) -> CmdM[Maybe[str]]:  #631 (line in Coconut source)
    """
    viCommandActions :: InputCmd CommandMode (Maybe String)
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd([  #635 (line in Coconut source)
        keyMap({simpleChar("\n"): finish, ctrlChar("d"): _end_if_empty}),  #636 (line in Coconut source)
        doAfter(_simple_actions, viCommandActions),  #637 (line in Coconut source)
        doAfter(_exiting_commands, viCommands),  #638 (line in Coconut source)
        doAfter(repeatedCommands, _go_on)])  #639 (line in Coconut source)
        )(cm)  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viCommandActions)  #631 (line in Coconut source)


__all__ = [  #643 (line in Coconut source)
    "InlineSearch",  #644 (line in Coconut source)
    "ViState",  #645 (line in Coconut source)
    "emptyViState",  #646 (line in Coconut source)
    "goToWordDelEnd",  #647 (line in Coconut source)
    "goToBigWordDelEnd",  #648 (line in Coconut source)
    "wordErase",  #649 (line in Coconut source)
    "findMatchingBrace",  #650 (line in Coconut source)
    "deleteMatchingBrace",  #651 (line in Coconut source)
    "movements",  #652 (line in Coconut source)
    "pureMovements",  #653 (line in Coconut source)
    "inlineSearchActions",  #654 (line in Coconut source)
    "reinputArg",  #655 (line in Coconut source)
    "killAndStoreC",  #656 (line in Coconut source)
    "killAndStoreI",  #657 (line in Coconut source)
    "copyAndStore",  #658 (line in Coconut source)
    "deletionCmd",  #659 (line in Coconut source)
    "yankCommand",  #660 (line in Coconut source)
    "deletionToInsertCmd",  #661 (line in Coconut source)
    "flipCase",  #662 (line in Coconut source)
    "repeatableCommands",  #663 (line in Coconut source)
    "repeatedCommands",  #664 (line in Coconut source)
    "replaceLoop",  #665 (line in Coconut source)
    "SearchEntry",  #666 (line in Coconut source)
    "viEnterSearch",  #667 (line in Coconut source)
    "viSearchHist",  #668 (line in Coconut source)
    "viCommands",  #669 (line in Coconut source)
    "viCommandActions",  #670 (line in Coconut source)
    "EitherMode",  #671 (line in Coconut source)
    "Counted"]  #672 (line in Coconut source)
