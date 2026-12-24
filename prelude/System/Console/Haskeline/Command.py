#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc80d9d1e

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/Command.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Haskeline.Command: what a key does. A command is a function
from the state of the line (see LineState) to a CmdM: a description, which
the terminal's loop interprets, of what to show, which key to wait for, and
what to do with it. Commands are put together with >=>, and a KeyMap says
which command each key is for.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from functools import partial  #10 (line in Coconut source)

from prelude.base.classes import Monadic  #12 (line in Coconut source)
from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3e_U3d_U3e  # NOQA (used)  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Nothing  #14 (line in Coconut source)
from prelude.base.types import Ordering  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import Completion  #15 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Backspace  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import DownKey  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Key  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import KeyChar  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlChar  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import metaChar  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import noModifier  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleChar  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleKey  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import ArgMode  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Graphemes  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import InsertMode  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import LineChars  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import LineState  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Message  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Prefix  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import applyArg  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import emptyIM  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import graphemeWidth  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import graphemesToString  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertChar  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertString  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import lineChars  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import listRestore  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import listSave  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import stringToGraphemes  #27 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import MenuCompletion  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Prefs  #46 (line in Coconut source)


# Commands:


class _coconut_union_Effect(_coconut.union_base):  #52 (line in Coconut source)
    """
    data Effect = LineChange (Prefix -> LineChars) | PrintLines [String] | ClearScreen | RingBell
    """  #55 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LineChange], _coconut.typing.Type[PrintLines], _coconut.typing.Type[ClearScreen], _coconut.typing.Type[RingBell]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Effect]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('LineChange', 'PrintLines', 'ClearScreen', 'RingBell')  #52 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Effect'))(_coconut_union_Effect)  #52 (line in Coconut source)
class LineChange(_coconut_union_Effect, _coconut.typing.NamedTuple("LineChange", [("change", '_coconut.typing.Callable[[Prefix], LineChars]')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('change',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        change: _coconut.typing.Callable[[Prefix], LineChars]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change',))  #56 (line in Coconut source)
class PrintLines(_coconut_union_Effect, _coconut.typing.NamedTuple("PrintLines", [("lines", 'T.List[str]')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('lines',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        lines: T.List[str]  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lines,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lines',))  #57 (line in Coconut source)
class ClearScreen(_coconut_union_Effect, _coconut.collections.namedtuple("ClearScreen", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class RingBell(_coconut_union_Effect, _coconut.collections.namedtuple("RingBell", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)



if TYPE_CHECKING:  #52 (line in Coconut source)
    Effect = LineChange | PrintLines | ClearScreen | RingBell  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_Effect.__union_variants__ = (LineChange, PrintLines, ClearScreen, RingBell)  #52 (line in Coconut source)
    _coconut_union_Effect.__union__ = _coconut_union_Effect  #52 (line in Coconut source)
    Effect = _coconut_union_Effect  #52 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields_KeyMap(_coconut.typing.Tuple['_coconut.typing.Callable[[Key], Maybe[(_coconut.typing.Tuple[bool, _coconut_typevar_A_0])]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __match_args__ = ('lookupKM',)  #62 (line in Coconut source)
        def __new__(cls, lookupKM: '_coconut.typing.Callable[[Key], Maybe[(_coconut.typing.Tuple[bool, _coconut_typevar_A_0])]]'):  #62 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def lookupKM(self) -> '_coconut.typing.Callable[[Key], Maybe[(_coconut.typing.Tuple[bool, _coconut_typevar_A_0])]]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields_KeyMap(_coconut.typing.NamedTuple("KeyMap", [("lookupKM", '_coconut.typing.Callable[[Key], Maybe[(_coconut.typing.Tuple[bool, _coconut_typevar_A_0])]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class KeyMap(_coconut_data_fields_KeyMap[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
    """
    newtype KeyMap a = KeyMap {lookupKM :: Key -> Maybe (KeyConsumed a)}
    -- what each key does, and whether that uses it up, rather than leaving
    --  it to what's next
    """  #67 (line in Coconut source)

    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('lookupKM',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        lookupKM: _coconut.typing.Callable[[Key], Maybe[(_coconut.typing.Tuple[bool, _coconut_typevar_A_0])]]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lookupKM,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> KeyMap[_coconut_typevar_B_0]:  #69 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                key = _coconut.typing.cast(_coconut.typing.Any, None)  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                try: key = _coconut_lambda_locals_0['key'] if 'key' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #70 (line in Coconut source)
                except _coconut.NameError: pass  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((consumed, func(x))) for [consumed, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #70 (line in Coconut source)
            else:  #70 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #70 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
                    _coconut_match_check_0 = False  #70 (line in Coconut source)
                    if TYPE_CHECKING:  #70 (line in Coconut source)
                        _coconut_match_set_name_consumed = _coconut_sentinel  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #70 (line in Coconut source)
                        consumed = _coconut_sentinel  #70 (line in Coconut source)
                        x = _coconut_sentinel  #70 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #70 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #70 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #70 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #70 (line in Coconut source)
                            _coconut_match_set_name_consumed = _coconut_match_temp_0[0]  #70 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_0 = True  #70 (line in Coconut source)
                    if _coconut_match_check_0:  #70 (line in Coconut source)
                        consumed = _coconut_match_set_name_consumed  #70 (line in Coconut source)
                        x = _coconut_match_set_name_x  #70 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #70 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'KeyMap(key => self.lookupKM(key).__fmap__((def ((consumed, x)) => (consumed, func(x)))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #70 (line in Coconut source)
                        raise _coconut_FunctionMatchError('KeyMap(key => self.lookupKM(key).__fmap__((def ((consumed, x)) => (consumed, func(x)))))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                    return (consumed, func(x))  #70 (line in Coconut source)

            return _coconut_lambda_0  #70 (line in Coconut source)
        return KeyMap(lambda key: self.lookupKM(key).__fmap__((((lambda _coconut_lambda_arg_0: ([((consumed, func(x))) for [consumed, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: key, )))))))  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lookupKM',))  #70 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #93 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_CmdM: 'CmdM[_coconut.typing.Any]'  #73 (line in Coconut source)
class _coconut_union_CmdM(_coconut.union_base, Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #73 (line in Coconut source)
    """
    data CmdM m a = GetKey (KeyMap (CmdM m a)) | DoEffect Effect (CmdM m a) | CmdM (m (CmdM m a)) | Result a
    -- (in place of CmdM's m, there's Edit, for what depends on the Editor,
    --  and Complete, which runs the user's completion function)
    """  #78 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_CmdM[_coconut.typing.Any]], ...]]'  #73 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CmdM[_coconut.typing.Any]]]'  #73 (line in Coconut source)
    else:  #73 (line in Coconut source)
        _coconut_union_variants = ('Result', 'GetKey', 'DoEffect', 'Edit', 'Complete')  #73 (line in Coconut source)

    @staticmethod  #86 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> CmdM[_coconut_typevar_B_1]:  #87 (line in Coconut source)
        return Result(x)  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Result[_coconut_typevar_A_1], GetKey[_coconut_typevar_A_1], DoEffect[_coconut_typevar_A_1], Edit[_coconut_typevar_A_1], Complete[_coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2]) -> CmdM[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #89 (line in Coconut source)
            lambda x: Result(func(x)))  #90 (line in Coconut source)


    if TYPE_CHECKING:  #93 (line in Coconut source)
        @_coconut_tco  #93 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Result[_coconut_typevar_A_1], GetKey[_coconut_typevar_A_1], DoEffect[_coconut_typevar_A_1], Edit[_coconut_typevar_A_1], Complete[_coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], CmdM[_coconut_typevar_B_3]]) -> CmdM[_coconut_typevar_B_3]:  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #93 (line in Coconut source)
                if _coconut.isinstance(self, Result) or _coconut.isinstance(self, GetKey) or _coconut.isinstance(self, DoEffect) or _coconut.isinstance(self, Edit) or _coconut.isinstance(self, Complete):  #93 (line in Coconut source)
                    pass  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #93 (line in Coconut source)
            if _coconut.isinstance(self, Result):  #95 (line in Coconut source)
                x = self.value  #95 (line in Coconut source)
                return func(x)  #95 (line in Coconut source)
            if _coconut.isinstance(self, GetKey):  #96 (line in Coconut source)
                keys = self.keys  #96 (line in Coconut source)
                return GetKey(  #96 (line in Coconut source)
                    keys.__fmap__(lambda next_: next_.__bind__(func)))  #97 (line in Coconut source)
            if _coconut.isinstance(self, DoEffect):  #99 (line in Coconut source)
                effect = self.effect  #99 (line in Coconut source)
                _coconut_case_next__0 = self.next  #99 (line in Coconut source)
                return DoEffect(effect, _coconut_case_next__0.__bind__(func))  #99 (line in Coconut source)
            if _coconut.isinstance(self, Edit):  #100 (line in Coconut source)
                edit = self.func  #100 (line in Coconut source)
                def edited(editor: Editor) -> (_coconut.typing.Tuple[T.Any, Editor]):  #101 (line in Coconut source)
                    next_, new = edit(editor)  #102 (line in Coconut source)
                    return (next_.__bind__(func), new)  #103 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(edited, None, lambda: {"Editor": lambda: Editor, "_coconut": lambda: _coconut, "T": lambda: T})  #101 (line in Coconut source)


                return Edit(edited)  #105 (line in Coconut source)
            if _coconut.isinstance(self, Complete):  #106 (line in Coconut source)
                line = self.line  #106 (line in Coconut source)
                _coconut_case_next__1 = self.next  #106 (line in Coconut source)
                return Complete(line,  #106 (line in Coconut source)
                    lambda found: _coconut_case_next__1(found).__bind__(func))  #107 (line in Coconut source)


            raise _coconut.NotImplementedError  #93 (line in Coconut source)
    else:  #93 (line in Coconut source)
        @_coconut_tco  #93 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #94 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #93 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #93 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #93 (line in Coconut source)
            if not _coconut_match_check_1:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #95 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Result):  #95 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_1, Result, 'Result', 1)  #95 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_2  #95 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #95 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_1 = True  #95 (line in Coconut source)
                if _coconut_match_check_1:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)
                    func = _coconut_match_set_name_func  #95 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #95 (line in Coconut source)

            if not _coconut_match_check_1:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #96 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, GetKey):  #96 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, GetKey, 'GetKey', 1)  #96 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #96 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #96 (line in Coconut source)
                            _coconut_match_set_name_keys = _coconut_match_temp_6[0]  #96 (line in Coconut source)
                            if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                _coconut_match_check_1 = True  #96 (line in Coconut source)
                if _coconut_match_check_1:  #96 (line in Coconut source)
                    keys = _coconut_match_set_name_keys  #96 (line in Coconut source)
                    func = _coconut_match_set_name_func  #96 (line in Coconut source)

                    return GetKey(  #96 (line in Coconut source)
                        keys.__fmap__(lambda next_: next_.__bind__(func)))  #97 (line in Coconut source)

            if not _coconut_match_check_1:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #99 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #99 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, DoEffect):  #99 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, DoEffect, 'DoEffect', 2)  #99 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8  #99 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #99 (line in Coconut source)
                            _coconut_match_set_name_effect = _coconut_match_temp_9[0]  #99 (line in Coconut source)
                            _coconut_match_set_name_next_ = _coconut_match_temp_9[1]  #99 (line in Coconut source)
                            if not _coconut_match_kwargs:  #99 (line in Coconut source)
                                _coconut_match_check_1 = True  #99 (line in Coconut source)
                if _coconut_match_check_1:  #99 (line in Coconut source)
                    effect = _coconut_match_set_name_effect  #99 (line in Coconut source)
                    next_ = _coconut_match_set_name_next_  #99 (line in Coconut source)
                    func = _coconut_match_set_name_func  #99 (line in Coconut source)

                    return DoEffect(effect, next_.__bind__(func))  #99 (line in Coconut source)

            if not _coconut_match_check_1:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #100 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Edit):  #100 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, Edit, 'Edit', 1)  #100 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11  #100 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_edit = _coconut_match_temp_12[0]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_1 = True  #100 (line in Coconut source)
                if _coconut_match_check_1:  #100 (line in Coconut source)
                    edit = _coconut_match_set_name_edit  #100 (line in Coconut source)
                    func = _coconut_match_set_name_func  #100 (line in Coconut source)

                    def edited(editor: Editor) -> (_coconut.typing.Tuple[T.Any, Editor]):  #101 (line in Coconut source)
                        next_, new = edit(editor)  #102 (line in Coconut source)
                        return (next_.__bind__(func), new)  #103 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(edited, None, lambda: {"Editor": lambda: Editor, "_coconut": lambda: _coconut, "T": lambda: T})  #101 (line in Coconut source)


                    return Edit(edited)  #105 (line in Coconut source)

            if not _coconut_match_check_1:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #106 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Complete):  #106 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Complete, 'Complete', 2)  #106 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14  #106 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_15[0]  #106 (line in Coconut source)
                            _coconut_match_set_name_next_ = _coconut_match_temp_15[1]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_1 = True  #106 (line in Coconut source)
                if _coconut_match_check_1:  #106 (line in Coconut source)
                    line = _coconut_match_set_name_line  #106 (line in Coconut source)
                    next_ = _coconut_match_set_name_next_  #106 (line in Coconut source)
                    func = _coconut_match_set_name_func  #106 (line in Coconut source)

                    return Complete(  #106 (line in Coconut source)
                        line, lambda found: next_(found).__bind__(func))  #107 (line in Coconut source)



            if _coconut_match_check_1 is False:  #93 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]:', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #73 (line in Coconut source)
_coconut.class_named(_coconut_py_str('CmdM'))(_coconut_union_CmdM)  #73 (line in Coconut source)
if TYPE_CHECKING:  #79 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
        __match_args__ = ('value',)  #79 (line in Coconut source)
        def __new__(cls, value: 'T.Any') -> 'Result[_coconut.typing.Any]':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
        @_coconut.property  #79 (line in Coconut source)
        def value(self) -> 'T.Any':  #79 (line in Coconut source)
            raise _coconut.NotImplementedError()  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.typing.NamedTuple("Result", [("value", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
        __slots__ = ()  #79 (line in Coconut source)
class Result(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_Result[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('value',)  #79 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #79 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #79 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        value: T.Any  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #79 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_GetKey(_coconut.typing.Tuple['KeyMap[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
        __match_args__ = ('keys',)  #80 (line in Coconut source)
        def __new__(cls, keys: 'KeyMap[T.Any]') -> 'GetKey[_coconut.typing.Any]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def keys(self) -> 'KeyMap[T.Any]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_GetKey(_coconut.typing.NamedTuple("GetKey", [("keys", 'KeyMap[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
class GetKey(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_GetKey[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('keys',)  #80 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        keys: KeyMap[T.Any]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #80 (line in Coconut source)
if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_DoEffect(_coconut.typing.Tuple['Effect', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #81 (line in Coconut source)
        __match_args__ = ('effect', 'next')  #81 (line in Coconut source)
        def __new__(cls, effect: 'Effect', next: 'T.Any') -> 'DoEffect[_coconut.typing.Any]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def effect(self) -> 'Effect':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def next(self) -> 'T.Any':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_DoEffect(_coconut.typing.NamedTuple("DoEffect", [("effect", 'Effect'), ("next", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class DoEffect(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_DoEffect[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('effect', 'next')  #81 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        effect: Effect  #81 (line in Coconut source)
        next: T.Any  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (effect, next,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('effect', 'next'))  #81 (line in Coconut source)
if TYPE_CHECKING:  #82 (line in Coconut source)
    class _coconut_data_fields_Edit(_coconut.typing.Tuple['_coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #82 (line in Coconut source)
        __match_args__ = ('func',)  #82 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]') -> 'Edit[_coconut.typing.Any]':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    class _coconut_data_fields_Edit(_coconut.typing.NamedTuple("Edit", [("func", '_coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #82 (line in Coconut source)
        __slots__ = ()  #82 (line in Coconut source)
class Edit(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_Edit[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('func',)  #82 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #82 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #82 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        func: _coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #82 (line in Coconut source)
if TYPE_CHECKING:  #83 (line in Coconut source)
    class _coconut_data_fields_Complete(_coconut.typing.Tuple['(_coconut.typing.Tuple[str, str])', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #83 (line in Coconut source)
        __match_args__ = ('line', 'next')  #83 (line in Coconut source)
        def __new__(cls, line: '(_coconut.typing.Tuple[str, str])', next: '_coconut.typing.Callable[[T.Any], T.Any]') -> 'Complete[_coconut.typing.Any]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def line(self) -> '(_coconut.typing.Tuple[str, str])':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def next(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    class _coconut_data_fields_Complete(_coconut.typing.NamedTuple("Complete", [("line", '(_coconut.typing.Tuple[str, str])'), ("next", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #83 (line in Coconut source)
        __slots__ = ()  #83 (line in Coconut source)
class Complete(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_Complete[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('line', 'next')  #83 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        line: (_coconut.typing.Tuple[str, str])  #83 (line in Coconut source)
        next: _coconut.typing.Callable[[T.Any], T.Any]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, next,) = _coconut.data_field_getters(2)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'next'))  #83 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    CmdM = _coconut.typing.Union[Result[_coconut_typevar_A_1], GetKey[_coconut_typevar_A_1], DoEffect[_coconut_typevar_A_1], Edit[_coconut_typevar_A_1], Complete[_coconut_typevar_A_1]]  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _coconut_union_CmdM.__union_variants__ = (Result, GetKey, DoEffect, Edit, Complete)  #73 (line in Coconut source)
    _coconut_union_CmdM.__union__ = _coconut_union_CmdM  #73 (line in Coconut source)
    CmdM = _coconut_union_CmdM  #73 (line in Coconut source)

_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #111 (line in Coconut source)
if TYPE_CHECKING:  #111 (line in Coconut source)
    Command = _coconut.TypeAliasType("Command", '_coconut.typing.Callable[[_coconut_typevar_S_0], CmdM[_coconut_typevar_B_4]]', type_params=(_coconut_typevar_S_0, _coconut_typevar_B_4,))  # type: _coconut.typing.TypeAlias  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    Command = _coconut_type_alias('Command', '_coconut.typing.Callable[[_coconut_typevar_S_0], CmdM[_coconut_typevar_B_4]]', _coconut.globals(), None, None, (_coconut_typevar_S_0, _coconut_typevar_B_4,))  #111 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #112 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #112 (line in Coconut source)
if TYPE_CHECKING:  #112 (line in Coconut source)
    KeyCommand = _coconut.TypeAliasType("KeyCommand", 'KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_1], CmdM[_coconut_typevar_B_5]]]', type_params=(_coconut_typevar_S_1, _coconut_typevar_B_5,))  # type: _coconut.typing.TypeAlias  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    KeyCommand = _coconut_type_alias('KeyCommand', 'KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_1], CmdM[_coconut_typevar_B_5]]]', _coconut.globals(), None, None, (_coconut_typevar_S_1, _coconut_typevar_B_5,))  #112 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #115 (line in Coconut source)

def keyMap(actions: T.Mapping[Key, _coconut_typevar_A_2]) -> KeyMap[_coconut_typevar_A_2]:  #115 (line in Coconut source)
    """
    keyMap :: [(Key, a)] -> KeyMap a
    -- the keys that do something, each of which is used up by it
    """  #119 (line in Coconut source)
    return KeyMap(lambda key: Just((True, actions[key])) if key in actions else Nothing())  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyMap)  #115 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _is_printable(key: Key) -> bool:  #123 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Key, 'Key', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, KeyChar, 'KeyChar', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        if _coconut.isinstance(key, Key) and _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Key)(key)[1]  #125 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, KeyChar)  #125 (line in Coconut source)
            modifier = _coconut.fields_of(Key)(key)[0]  #125 (line in Coconut source)
            c = _coconut.fields_of(KeyChar)(_coconut_case_item_0)[0]  #125 (line in Coconut source)
            return modifier == noModifier and c.isprintable()  #125 (line in Coconut source)
        return False  #126 (line in Coconut source)


else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 key', {"key": 'Key', "return": 'bool'})  #124 (line in Coconut source)
    def _is_printable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_2:  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Key):  #125 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Key, 'Key', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_modifier = _coconut_match_temp_17[0]  #125 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[1]  #125 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, KeyChar):  #125 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, KeyChar, 'KeyChar', 1)  # type: _coconut_matched_fields  #125 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #125 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_19[0]  #125 (line in Coconut source)
                                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                                    _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                modifier = _coconut_match_set_name_modifier  #125 (line in Coconut source)
                c = _coconut_match_set_name_c  #125 (line in Coconut source)

                if TYPE_CHECKING:  #125 (line in Coconut source)
                    return modifier == noModifier and c.isprintable()  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut_tail_operand_0 = modifier == noModifier  #125 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #125 (line in Coconut source)
                        return _coconut_tail_operand_0  #125 (line in Coconut source)
                    return _coconut_tail_call_of(c.isprintable)()  #125 (line in Coconut source)


        if not _coconut_match_check_2:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_2 = True  #126 (line in Coconut source)
            if _coconut_match_check_2:  #126 (line in Coconut source)

                return False  #126 (line in Coconut source)



        if _coconut_match_check_2 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_printable:', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #129 (line in Coconut source)

def useChar(func: _coconut.typing.Callable[[str], _coconut_typevar_A_3]) -> KeyMap[_coconut_typevar_A_3]:  #129 (line in Coconut source)
    """
    useChar :: (Char -> Command m s t) -> KeyCommand m s t
    -- any printable character
    """  #133 (line in Coconut source)
    return KeyMap(  #134 (line in Coconut source)
        lambda key: Just((True, func(T.cast(KeyChar, key.base).char))) if _is_printable(  #135 (line in Coconut source)
            key  #136 (line in Coconut source)
        ) else Nothing())  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useChar)  #129 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #141 (line in Coconut source)

def withoutConsuming(action: _coconut_typevar_A_4) -> KeyMap[_coconut_typevar_A_4]:  #141 (line in Coconut source)
    """
    withoutConsuming :: Command m s t -> KeyCommand m s t
    -- any key at all, which is left to what's next
    """  #145 (line in Coconut source)
    return KeyMap(lambda _: Just((False, action)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutConsuming)  #141 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #149 (line in Coconut source)

def choiceCmd(choices: _coconut.typing.Sequence[KeyMap[_coconut_typevar_A_5]]) -> KeyMap[_coconut_typevar_A_5]:  #149 (line in Coconut source)
    """
    choiceCmd :: [KeyMap a] -> KeyMap a
    -- the first of them that has something for the key
    """  #153 (line in Coconut source)
    return KeyMap(lambda key: next(  #154 (line in Coconut source)
        (found for found in map(_coconut.operator.methodcaller("lookupKM", key), choices) if (isinstance)(found, Just)),  #155 (line in Coconut source)
        T.cast(Maybe[T.Any], Nothing())))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choiceCmd)  #149 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #160 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #160 (line in Coconut source)

def keyCommand(keys: KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_2], CmdM[_coconut_typevar_B_6]]]) -> (_coconut.typing.Callable[[_coconut_typevar_S_2], CmdM[_coconut_typevar_B_6]]):  #160 (line in Coconut source)
    """
    keyCommand :: KeyCommand m s t -> Command m s t
    -- wait for a key
    """  #164 (line in Coconut source)
    return lambda state: GetKey(keys.__fmap__(lambda command: command(state)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyCommand)  #160 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #168 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #168 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def keyChoiceCmd(choices: _coconut.typing.Sequence[KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_3], CmdM[_coconut_typevar_B_7]]]]) -> (_coconut.typing.Callable[[_coconut_typevar_S_3], CmdM[_coconut_typevar_B_7]]):  #168 (line in Coconut source)
    """
    keyChoiceCmd :: [KeyCommand m s t] -> Command m s t
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(keyCommand)(choiceCmd(choices))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyChoiceCmd)  #168 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #175 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #175 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def doAfter(  #175 (line in Coconut source)
    keys: KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_4], CmdM[_coconut_typevar_B_8]]],  #176 (line in Coconut source)
    after: _coconut.typing.Callable[[_coconut_typevar_B_8], CmdM[_coconut_typevar_C_0]]  #177 (line in Coconut source)
    ) -> KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_4], CmdM[_coconut_typevar_C_0]]]:  #178 (line in Coconut source)
    """
    (>+>) :: Monad m => KeyCommand m s t -> Command m t u -> KeyCommand m s u
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(keys.__fmap__)(lambda command: (lambda state: command(state).__bind__(after)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doAfter)  #175 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #185 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #185 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def doBefore(  #185 (line in Coconut source)
    before: _coconut.typing.Callable[[_coconut_typevar_S_5], CmdM[_coconut_typevar_B_9]],  #186 (line in Coconut source)
    keys: KeyMap[_coconut.typing.Callable[[_coconut_typevar_B_9], CmdM[_coconut_typevar_C_1]]]  #187 (line in Coconut source)
    ) -> KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_5], CmdM[_coconut_typevar_C_1]]]:  #188 (line in Coconut source)
    """
    doBefore :: Monad m => Command m s t -> KeyCommand m t u -> KeyCommand m s u
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(keys.__fmap__)(lambda command: (lambda state: before(state).__bind__(command)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doBefore)  #185 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def try_(keys: KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_6], CmdM[_coconut_typevar_S_6]]]) -> (_coconut.typing.Callable[[_coconut_typevar_S_6], CmdM[_coconut_typevar_S_6]]):  #195 (line in Coconut source)
    """
    try :: Monad m => KeyCommand m s s -> Command m s s
    -- if the next key is one of these, do what it does
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd)([keys, withoutConsuming(Result)])  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #195 (line in Coconut source)


def effect(what: Effect) -> CmdM[None]:  #203 (line in Coconut source)
    """
    effect :: Effect -> CmdM m ()
    """  #206 (line in Coconut source)
    return DoEffect(what, Result(None))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(effect)  #203 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #210 (line in Coconut source)

def setState(state: _coconut_typevar_S_7) -> CmdM[_coconut_typevar_S_7]:  #210 (line in Coconut source)
    """
    setState :: (Monad m, LineState s) => Command m s s
    -- show the line
    """  #214 (line in Coconut source)
    return DoEffect(LineChange(_coconut_complex_partial(lineChars, {1: T.cast(LineState, state)}, 2, ())), Result(state))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setState)  #210 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #218 (line in Coconut source)

def change(func: _coconut.typing.Callable[[_coconut_typevar_S_8], _coconut_typevar_B_10]) -> (_coconut.typing.Callable[[_coconut_typevar_S_8], CmdM[_coconut_typevar_B_10]]):  #218 (line in Coconut source)
    """
    change :: (LineState t, Monad m) => (s -> t) -> Command m s t
    """  #221 (line in Coconut source)
    return lambda state: setState(func(state))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(change)  #218 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #225 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def changeFromChar(func: _coconut.typing.Callable[[str, _coconut_typevar_S_9], _coconut_typevar_B_11]) -> KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_9], CmdM[_coconut_typevar_B_11]]]:  #225 (line in Coconut source)
    """
    changeFromChar :: (LineState t, Monad m) => (Char -> s -> t) -> KeyCommand m s t
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(useChar)(lambda c: change(partial(func, c)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeFromChar)  #225 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #232 (line in Coconut source)

def clearScreenCmd(state: _coconut_typevar_S_10) -> CmdM[_coconut_typevar_S_10]:  #232 (line in Coconut source)
    """
    clearScreenCmd :: Command m s s
    """  #235 (line in Coconut source)
    return DoEffect(ClearScreen(), Result(state))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearScreenCmd)  #232 (line in Coconut source)


def finish(state: T.Any) -> CmdM[Maybe[str]]:  #239 (line in Coconut source)
    """
    finish :: (Monad m, Result s) => Command m s (Maybe String)
    """  #242 (line in Coconut source)
    return Result(Just(state.toResult()))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finish)  #239 (line in Coconut source)


def failCmd(state: T.Any) -> CmdM[Maybe[T.Any]]:  #246 (line in Coconut source)
    """
    failCmd :: Monad m => Command m s (Maybe a)
    """  #249 (line in Coconut source)
    return Result(Nothing())  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failCmd)  #246 (line in Coconut source)


_coconut_typevar_S_11 = _coconut.typing.TypeVar("_coconut_typevar_S_11", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def _shown_or_bell(state: _coconut_typevar_S_11, result: Maybe[_coconut_typevar_S_11]) -> CmdM[_coconut_typevar_S_11]:  #253 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(DoEffect(RingBell(), Result(state)), setState, result)  #254 (line in Coconut source)


# The editor's state, apart from the line:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_or_bell)  #253 (line in Coconut source)


class HistLog(_coconut.typing.NamedTuple("HistLog", [("past", 'T.Tuple[Graphemes, ...]'), ("future", 'T.Tuple[Graphemes, ...]')])):  #260 (line in Coconut source)
    """
    data HistLog = HistLog {pastHistory, futureHistory :: [[Grapheme]]}
    -- the lines before the one that's shown (latest first), and after it
    """  #264 (line in Coconut source)


    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('past', 'future')  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        past: T.Tuple[Graphemes, ...]  #260 (line in Coconut source)
        future: T.Tuple[Graphemes, ...]  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (past, future,) = _coconut.data_field_getters(2)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    def __new__(cls, past: T.Tuple[Graphemes, ...]=(), future: T.Tuple[Graphemes, ...]=()):  #260 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (past, future))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #260 (line in Coconut source)
        _field_defaults = {"past": __new__.__defaults__[0], "future": __new__.__defaults__[1]}  #260 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('past', 'future'))  #260 (line in Coconut source)

class Undo(_coconut.typing.NamedTuple("Undo", [("past", 'T.Tuple[InsertMode, ...]'), ("future", 'T.Tuple[InsertMode, ...]')])):  #267 (line in Coconut source)
    """
    data Undo = Undo {pastUndo, futureRedo :: [InsertMode]}
    """  #273 (line in Coconut source)


    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ('past', 'future')  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        past: T.Tuple[InsertMode, ...]  #267 (line in Coconut source)
        future: T.Tuple[InsertMode, ...]  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (past, future,) = _coconut.data_field_getters(2)  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)
    def __new__(cls,  #267 (line in Coconut source)
        past: T.Tuple[InsertMode, ...]=(emptyIM,),  #268 (line in Coconut source)
        future: T.Tuple[InsertMode, ...]=()):  #269 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (past, future))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #267 (line in Coconut source)
        _field_defaults = {"past": __new__.__defaults__[0], "future": __new__.__defaults__[1]}  #267 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('past', 'future'))  #267 (line in Coconut source)

class Editor(_coconut.typing.NamedTuple("Editor", [("prefs", 'Prefs'), ("size", '(_coconut.typing.Tuple[int, int])'), ("history", 'HistLog'), ("undo", 'Undo'), ("killRing", 'T.Tuple[Graphemes, ...]'), ("vi", 'T.Any')])):  #276 (line in Coconut source)
    """
    data Editor
    -- the state that commands can use: the size of the terminal is its
    --  width and height, and vi is what vi's commands remember
    """  #288 (line in Coconut source)


    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ('prefs', 'size', 'history', 'undo', 'killRing', 'vi')  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        prefs: Prefs  #276 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #276 (line in Coconut source)
        history: HistLog  #276 (line in Coconut source)
        undo: Undo  #276 (line in Coconut source)
        killRing: T.Tuple[Graphemes, ...]  #276 (line in Coconut source)
        vi: T.Any  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefs, size, history, undo, killRing, vi,) = _coconut.data_field_getters(6)  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)
    def __new__(cls,  #276 (line in Coconut source)
        prefs: Prefs,  #277 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int]),  #278 (line in Coconut source)
        history: HistLog=HistLog(),  #279 (line in Coconut source)
        undo: Undo=Undo(),  #280 (line in Coconut source)
        killRing: T.Tuple[Graphemes, ...]=(),  #281 (line in Coconut source)
        vi: T.Any=None):  #282 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prefs, size, history, undo, killRing, vi))  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3]}  #276 (line in Coconut source)
        _field_defaults = {"history": __new__.__defaults__[0], "undo": __new__.__defaults__[1], "killRing": __new__.__defaults__[2], "vi": __new__.__defaults__[3]}  #276 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefs', 'size', 'history', 'undo', 'killRing', 'vi'))  #276 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #291 (line in Coconut source)

def gets(func: _coconut.typing.Callable[[Editor], _coconut_typevar_A_6]) -> CmdM[_coconut_typevar_A_6]:  #291 (line in Coconut source)
    """
    gets :: (Editor -> a) -> CmdM a
    """  #294 (line in Coconut source)
    return Edit(lambda editor: (Result(func(editor)), editor))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #291 (line in Coconut source)


def modify(func: _coconut.typing.Callable[[Editor], Editor]) -> CmdM[None]:  #298 (line in Coconut source)
    """
    modify :: (Editor -> Editor) -> CmdM ()
    """  #301 (line in Coconut source)
    return Edit(lambda editor: (Result(None), func(editor)))  #302 (line in Coconut source)


# Undoing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #298 (line in Coconut source)


def _saved(im: InsertMode, undo: Undo) -> Undo:  #308 (line in Coconut source)
    return (undo if undo.past[:1] == (im,) else Undo((im, *undo.past), ()))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_saved)  #308 (line in Coconut source)


_coconut_typevar_S_12 = _coconut.typing.TypeVar("_coconut_typevar_S_12", infer_variance=True)  #313 (line in Coconut source)

def saveForUndo(state: _coconut_typevar_S_12) -> CmdM[_coconut_typevar_S_12]:  #313 (line in Coconut source)
    """
    saveForUndo :: (Save s, MonadState Undo m) => Command m s s
    """  #316 (line in Coconut source)
    return Edit(lambda editor: (  #317 (line in Coconut source)
        Result(state),  #318 (line in Coconut source)
        editor._replace(undo=_saved(T.cast(T.Any, state).save(), editor.undo))))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveForUndo)  #313 (line in Coconut source)


if TYPE_CHECKING:  #323 (line in Coconut source)
    def _undone(state: T.Any, editor: Editor) -> (_coconut.typing.Tuple[CmdM[T.Any], Editor]):  #323 (line in Coconut source)

        if _coconut.isinstance(editor, Editor) and _coconut.isinstance(editor.undo, Undo) and _coconut.isinstance(editor.undo.past, _coconut.abc.Sequence) and not _coconut.isinstance(editor.undo.past, (_coconut.str, _coconut.bytes)) and _coconut.len(editor.undo.past) >= 1 and _coconut.bool():  #325 (line in Coconut source)
            last = editor.undo.past[0]  # pyright: ignore[reportGeneralTypeIssues]  #325 (line in Coconut source)
            past = _coconut.list(editor.undo.  #325 (line in Coconut source)
                past)[1:]  #327 (line in Coconut source)
            future = editor.undo.future  #325 (line in Coconut source)
            _coconut_case_editor_0 = editor  #326 (line in Coconut source)
            return (setState(state.restore(last)),  #326 (line in Coconut source)
                _coconut_case_editor_0._replace(undo=Undo(tuple(past), (state.save(), *future))))  #327 (line in Coconut source)
        return (setState(state), editor)  #329 (line in Coconut source)


else:  #323 (line in Coconut source)
    @_coconut_match_params('0 state, editor', {"state": 'T.Any', "editor": 'Editor', "return": '(_coconut.typing.Tuple[CmdM[T.Any], Editor])'})  #323 (line in Coconut source)
    def _undone(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #323 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #323 (line in Coconut source)
        if not _coconut_match_check_3:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #325 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("editor" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #325 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("editor")  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Editor):  #325 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_20  #325 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_21  #325 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, Editor, 'Editor', 0, ('undo',), dubstar=True)  #325 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #325 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_21, 'undo', _coconut_sentinel)  #325 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut.dict((_coconut_match_temp_25, _coconut.getattr(obj, _coconut_match_temp_25)) for obj, obj_args in ((_coconut_match_temp_21, _coconut.getattr(_coconut_match_temp_21 if _coconut_is_data_type(Editor) else Editor, '__match_args__', ())),) for _coconut_match_temp_25 in obj_args[0:] if _coconut_match_temp_25 not in ('undo',))  #325 (line in Coconut source)
                        if (_coconut_match_temp_23 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_23, Undo)):  #325 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Undo and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, Undo, 'Undo', 2)  #325 (line in Coconut source)
                            if (_coconut_match_temp_26 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_26[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_26[0], _coconut.abc.Iterable))):  #325 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut.list(_coconut_match_temp_26[0])  #325 (line in Coconut source)
                                _coconut_match_set_name_future = _coconut_match_temp_26[1]  #325 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_27) >= 1:  #325 (line in Coconut source)
                                    _coconut_match_set_name_last = _coconut_match_temp_27[0]  #325 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_match_temp_27[1:]  #325 (line in Coconut source)
                                    _coconut_match_set_name_past = _coconut_match_temp_28  #325 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                                        _coconut_match_check_3 = True  #325 (line in Coconut source)
            if _coconut_match_check_3:  #325 (line in Coconut source)
                state = _coconut_match_set_name_state  #325 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #325 (line in Coconut source)
                last = _coconut_match_set_name_last  #325 (line in Coconut source)
                past = _coconut_match_set_name_past  #325 (line in Coconut source)
                future = _coconut_match_set_name_future  #325 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_26[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_26[0], _coconut.str_like_types))):  #325 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _undone:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #325 (line in Coconut source)

                return (setState(state.restore(last)),  #326 (line in Coconut source)
                    editor._replace(undo=Undo(tuple(past), (state.save(), *future))))  #327 (line in Coconut source)

        if not _coconut_match_check_3:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("editor" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #329 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("editor")  #329 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_29  #329 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_match_temp_30  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_3 = True  #329 (line in Coconut source)
            if _coconut_match_check_3:  #329 (line in Coconut source)
                state = _coconut_match_set_name_state  #329 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #329 (line in Coconut source)

                return (setState(state), editor)  #329 (line in Coconut source)



        if _coconut_match_check_3 is False:  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _undone:', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)




if TYPE_CHECKING:  #332 (line in Coconut source)
    def _redone(state: T.Any, editor: Editor) -> (_coconut.typing.Tuple[CmdM[T.Any], Editor]):  #332 (line in Coconut source)

        if _coconut.isinstance(editor, Editor) and _coconut.isinstance(editor.undo, Undo) and _coconut.isinstance(editor.undo.future, _coconut.abc.Sequence) and not _coconut.isinstance(editor.undo.future, (_coconut.str, _coconut.bytes)) and _coconut.len(editor.undo.future) >= 1 and _coconut.bool():  #334 (line in Coconut source)
            past = editor.undo.past  #334 (line in Coconut source)
            following = editor.undo.future[0]  # pyright: ignore[reportGeneralTypeIssues]  #334 (line in Coconut source)
            future = _coconut.list(editor.undo.  #334 (line in Coconut source)
                future)[1:]  #336 (line in Coconut source)
            _coconut_case_editor_1 = editor  #335 (line in Coconut source)
            return (setState(state.restore(following)),  #335 (line in Coconut source)
                _coconut_case_editor_1._replace(undo=Undo((state.save(), *past), tuple(future))))  #336 (line in Coconut source)
        return (setState(state), editor)  #338 (line in Coconut source)


else:  #332 (line in Coconut source)
    @_coconut_match_params('0 state, editor', {"state": 'T.Any', "editor": 'Editor', "return": '(_coconut.typing.Tuple[CmdM[T.Any], Editor])'})  #332 (line in Coconut source)
    def _redone(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #332 (line in Coconut source)
        if not _coconut_match_check_4:  #334 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("editor" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #334 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("editor")  #334 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Editor):  #334 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_31  #334 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_32  #334 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, Editor, 'Editor', 0, ('undo',), dubstar=True)  #334 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #334 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_32, 'undo', _coconut_sentinel)  #334 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut.dict((_coconut_match_temp_36, _coconut.getattr(obj, _coconut_match_temp_36)) for obj, obj_args in ((_coconut_match_temp_32, _coconut.getattr(_coconut_match_temp_32 if _coconut_is_data_type(Editor) else Editor, '__match_args__', ())),) for _coconut_match_temp_36 in obj_args[0:] if _coconut_match_temp_36 not in ('undo',))  #334 (line in Coconut source)
                        if (_coconut_match_temp_34 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_34, Undo)):  #334 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is Undo and _coconut.len(_coconut_match_temp_34) == 2 else _coconut_match_data_fields(_coconut_match_temp_34, Undo, 'Undo', 2)  #334 (line in Coconut source)
                            if (_coconut_match_temp_37 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_37[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37[1], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_37[1], _coconut.abc.Iterable))):  #334 (line in Coconut source)
                                _coconut_match_set_name_past = _coconut_match_temp_37[0]  #334 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut.list(_coconut_match_temp_37[1])  #334 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_38) >= 1:  #334 (line in Coconut source)
                                    _coconut_match_set_name_following = _coconut_match_temp_38[0]  #334 (line in Coconut source)
                                    _coconut_match_temp_39 = _coconut_match_temp_38[1:]  #334 (line in Coconut source)
                                    _coconut_match_set_name_future = _coconut_match_temp_39  #334 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                                        _coconut_match_check_4 = True  #334 (line in Coconut source)
            if _coconut_match_check_4:  #334 (line in Coconut source)
                state = _coconut_match_set_name_state  #334 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #334 (line in Coconut source)
                past = _coconut_match_set_name_past  #334 (line in Coconut source)
                following = _coconut_match_set_name_following  #334 (line in Coconut source)
                future = _coconut_match_set_name_future  #334 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_37[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_37[1], _coconut.str_like_types))):  #334 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _redone:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #334 (line in Coconut source)

                return (setState(state.restore(following)),  #335 (line in Coconut source)
                    editor._replace(undo=Undo((state.save(), *past), tuple(future))))  #336 (line in Coconut source)

        if not _coconut_match_check_4:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("editor" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #338 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("editor")  #338 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_40  #338 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_match_temp_41  #338 (line in Coconut source)
                if not _coconut_match_kwargs:  #338 (line in Coconut source)
                    _coconut_match_check_4 = True  #338 (line in Coconut source)
            if _coconut_match_check_4:  #338 (line in Coconut source)
                state = _coconut_match_set_name_state  #338 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #338 (line in Coconut source)

                return (setState(state), editor)  #338 (line in Coconut source)



        if _coconut_match_check_4 is False:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _redone:', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)




_coconut_typevar_S_13 = _coconut.typing.TypeVar("_coconut_typevar_S_13", infer_variance=True)  #341 (line in Coconut source)

def commandUndo(state: _coconut_typevar_S_13) -> CmdM[_coconut_typevar_S_13]:  #341 (line in Coconut source)
    """
    commandUndo :: (MonadState Undo m, Save s) => Command m s s
    """  #344 (line in Coconut source)
    return Edit(_coconut_partial(_undone, T.cast(T.Any, state)))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandUndo)  #341 (line in Coconut source)


_coconut_typevar_S_14 = _coconut.typing.TypeVar("_coconut_typevar_S_14", infer_variance=True)  #348 (line in Coconut source)

def commandRedo(state: _coconut_typevar_S_14) -> CmdM[_coconut_typevar_S_14]:  #348 (line in Coconut source)
    """
    commandRedo :: (MonadState Undo m, Save s) => Command m s s
    """  #351 (line in Coconut source)
    return Edit(_coconut_partial(_redone, T.cast(T.Any, state)))  #352 (line in Coconut source)


# Killing (cutting) and pasting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandRedo)  #348 (line in Coconut source)


def _between(im: InsertMode, moved: InsertMode) -> (_coconut.typing.Tuple[Graphemes, InsertMode]):  #358 (line in Coconut source)
    n, m = len(im.before), len(moved.before)  #359 (line in Coconut source)
    return (im.after[:m - n], InsertMode(im.before, moved.after)) if m >= n else (  #360 (line in Coconut source)
        moved.after[:n - m], InsertMode(moved.before, im.after))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #358 (line in Coconut source)


class _coconut_union_KillHelper(_coconut.union_base):  #365 (line in Coconut source)
    """
    data KillHelper = SimpleMove (InsertMode -> InsertMode) | GenericKill (InsertMode -> ([Grapheme], InsertMode))
    -- kill what's between the cursor and where a function moves it (as many
    --  times as a command's argument says), or what a function removes
    """  #370 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    if TYPE_CHECKING:  #365 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SimpleMove], _coconut.typing.Type[GenericKill]], ...]]'  #365 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KillHelper]]'  #365 (line in Coconut source)
    else:  #365 (line in Coconut source)
        _coconut_union_variants = ('SimpleMove', 'GenericKill')  #365 (line in Coconut source)
_coconut.class_named(_coconut_py_str('KillHelper'))(_coconut_union_KillHelper)  #365 (line in Coconut source)
class SimpleMove(_coconut_union_KillHelper, _coconut.typing.NamedTuple("SimpleMove", [("move", '_coconut.typing.Callable[[InsertMode], InsertMode]')]), _coconut.union_variant):  #371 (line in Coconut source)
    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ('move',)  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        move: _coconut.typing.Callable[[InsertMode], InsertMode]  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (move,) = _coconut.data_field_getters(1)  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('move',))  #371 (line in Coconut source)
class GenericKill(_coconut_union_KillHelper, _coconut.typing.NamedTuple("GenericKill", [("kill", '_coconut.typing.Callable[[InsertMode], (_coconut.typing.Tuple[Graphemes, InsertMode])]')]), _coconut.union_variant):  #372 (line in Coconut source)
    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('kill',)  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        kill: _coconut.typing.Callable[[InsertMode], (_coconut.typing.Tuple[Graphemes, InsertMode])]  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kill,) = _coconut.data_field_getters(1)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kill',))  #372 (line in Coconut source)


if TYPE_CHECKING:  #365 (line in Coconut source)
    KillHelper = SimpleMove | GenericKill  #365 (line in Coconut source)
else:  #365 (line in Coconut source)
    _coconut_union_KillHelper.__union_variants__ = (SimpleMove, GenericKill)  #365 (line in Coconut source)
    _coconut_union_KillHelper.__union__ = _coconut_union_KillHelper  #365 (line in Coconut source)
    KillHelper = _coconut_union_KillHelper  #365 (line in Coconut source)

if TYPE_CHECKING:  #375 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    def applyArgHelper(helper: KillHelper, state: ArgMode[InsertMode]) -> (_coconut.typing.Tuple[Graphemes, InsertMode]):  #375 (line in Coconut source)
        """
    applyArgHelper :: KillHelper -> ArgMode InsertMode -> ([Grapheme], InsertMode)
    """  #375 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #375 (line in Coconut source)
            if _coconut.isinstance(helper, SimpleMove) or _coconut.isinstance(helper, GenericKill):  #375 (line in Coconut source)
                pass  #375 (line in Coconut source)
            else:  #375 (line in Coconut source)
                _coconut.match_must_be_total(helper)  #375 (line in Coconut source)
        if _coconut.isinstance(helper, SimpleMove):  #380 (line in Coconut source)
            move = helper.move  #380 (line in Coconut source)
            return _between(state.argState, applyArg(move, state))  #380 (line in Coconut source)
        if _coconut.isinstance(helper, GenericKill):  #381 (line in Coconut source)
            kill = helper.kill  #381 (line in Coconut source)
            return kill(state.argState)  #381 (line in Coconut source)


#: killAll :: KillHelper
        raise _coconut.NotImplementedError  #375 (line in Coconut source)
else:  #375 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    @_coconut_match_params('1 helper, state', {"helper": 'KillHelper', "state": 'ArgMode[InsertMode]', "return": '(_coconut.typing.Tuple[Graphemes, InsertMode])'})  #378 (line in Coconut source)
    def applyArgHelper(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #375 (line in Coconut source)
        """
    applyArgHelper :: KillHelper -> ArgMode InsertMode -> ([Grapheme], InsertMode)
    """  #375 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #375 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #375 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #375 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #375 (line in Coconut source)
        if not _coconut_match_check_5:  #380 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #380 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #380 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, SimpleMove):  #380 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is SimpleMove and _coconut.len(_coconut_match_temp_42) == 1 else _coconut_match_data_fields(_coconut_match_temp_42, SimpleMove, 'SimpleMove', 1)  #380 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_43  #380 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #380 (line in Coconut source)
                        _coconut_match_set_name_move = _coconut_match_temp_44[0]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_5 = True  #380 (line in Coconut source)
            if _coconut_match_check_5:  #380 (line in Coconut source)
                move = _coconut_match_set_name_move  #380 (line in Coconut source)
                state = _coconut_match_set_name_state  #380 (line in Coconut source)

                return _coconut_tail_call_of(_between)(state.argState, applyArg(move, state))  #380 (line in Coconut source)

        if not _coconut_match_check_5:  #381 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #381 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #381 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, GenericKill):  #381 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is GenericKill and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, GenericKill, 'GenericKill', 1)  #381 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_46  #381 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #381 (line in Coconut source)
                        _coconut_match_set_name_kill = _coconut_match_temp_47[0]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_5 = True  #381 (line in Coconut source)
            if _coconut_match_check_5:  #381 (line in Coconut source)
                kill = _coconut_match_set_name_kill  #381 (line in Coconut source)
                state = _coconut_match_set_name_state  #381 (line in Coconut source)

                return _coconut_tail_call_of(kill)(state.argState)  #381 (line in Coconut source)




        if _coconut_match_check_5 is False:  #375 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyArgHelper:', _coconut_match_args, _coconut_match_kwargs)  #375 (line in Coconut source)




killAll = GenericKill(lambda im: (im.before + im.after, emptyIM))  #385 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def push(killed: Graphemes) -> CmdM[None]:  #388 (line in Coconut source)
    """
    push :: [Grapheme] -> CmdM ()
    -- puts it in the kill ring
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda editor: editor._replace(killRing=(killed, *editor.killRing)))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #388 (line in Coconut source)


_coconut_typevar_S_15 = _coconut.typing.TypeVar("_coconut_typevar_S_15", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def _kill(helper: KillHelper, state: _coconut_typevar_S_15) -> CmdM[_coconut_typevar_S_15]:  #396 (line in Coconut source)
    saver = T.cast(T.Any, state)  #397 (line in Coconut source)
    killed, im = applyArgHelper(helper, ArgMode(1, saver.save()))  #398 (line in Coconut source)
    return _coconut_tail_call_of(push(killed).__bind__)(lambda _: setState(saver.restore(im)))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kill)  #396 (line in Coconut source)


_coconut_typevar_S_16 = _coconut.typing.TypeVar("_coconut_typevar_S_16", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #402 (line in Coconut source)
def killFromHelper(helper: KillHelper) -> (_coconut.typing.Callable[[_coconut_typevar_S_16], CmdM[_coconut_typevar_S_16]]):  #402 (line in Coconut source)
    """
    killFromHelper :: (MonadState KillRing m, MonadState Undo m, Save s) => KillHelper -> Command m s s
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3d_U3e))(saveForUndo, _coconut_partial(_kill, helper))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killFromHelper)  #402 (line in Coconut source)


_coconut_typevar_S_17 = _coconut.typing.TypeVar("_coconut_typevar_S_17", infer_variance=True)  #409 (line in Coconut source)

def pasteCommand(paste: _coconut.typing.Callable[[Graphemes, _coconut_typevar_S_17], _coconut_typevar_S_17]) -> (_coconut.typing.Callable[[ArgMode[_coconut_typevar_S_17]], CmdM[_coconut_typevar_S_17]]):  #409 (line in Coconut source)
    """
    pasteCommand :: (Save s, MonadState KillRing m, MonadState Undo m)
        => ([Grapheme] -> s -> s) -> Command m (ArgMode s) s
    """  #413 (line in Coconut source)

    @_coconut_tco  #415 (line in Coconut source)
    def pasted(state: ArgMode[_coconut_typevar_S_17], ring: T.Tuple[Graphemes, ...]) -> CmdM[_coconut_typevar_S_17]:  #415 (line in Coconut source)
        if ring:  #418 (line in Coconut source)
            return _coconut_tail_call_of(saveForUndo(state.argState).__bind__)(  #416 (line in Coconut source)
                lambda _: setState(applyArg(partial(paste, ring[0]), state)))  #417 (line in Coconut source)
        return Result(state.argState)  #418 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasted, None, lambda: {"ArgMode": lambda: ArgMode, "_coconut_typevar_S_17": lambda: _coconut_typevar_S_17, "T": lambda: T, "Graphemes": lambda: Graphemes, "CmdM": lambda: CmdM})  #415 (line in Coconut source)


    return lambda state: gets(((lambda _coconut_obj: _coconut_obj.killRing) if TYPE_CHECKING else _coconut.operator.attrgetter("killRing"))).__bind__(lambda ring: pasted(state, ring))  #420 (line in Coconut source)


# History:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteCommand)  #409 (line in Coconut source)


if TYPE_CHECKING:  #426 (line in Coconut source)
    Direction = _coconut.TypeAliasType("Direction", 'Ordering')  # type: _coconut.typing.TypeAlias  #426 (line in Coconut source)
else:  #426 (line in Coconut source)
    Direction = _coconut_type_alias('Direction', 'Ordering', _coconut.globals())  #426 (line in Coconut source)



def histLog(lines: _coconut.typing.Iterable[str]) -> HistLog:  #429 (line in Coconut source)
    """
    histLog :: History -> HistLog
    """  #432 (line in Coconut source)
    return HistLog(tuple(map(stringToGraphemes, lines)))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histLog)  #429 (line in Coconut source)


def _reversed(log: HistLog) -> HistLog:  #436 (line in Coconut source)
    return HistLog(log.future, log.past)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #436 (line in Coconut source)


if TYPE_CHECKING:  #439 (line in Coconut source)
    @_coconut_tco  #439 (line in Coconut source)
    def _previous(state: (_coconut.typing.Tuple[Graphemes, HistLog])) -> Maybe[(_coconut.typing.Tuple[Graphemes, HistLog])]:  #439 (line in Coconut source)

        if _coconut.isinstance(state, _coconut.abc.Sequence) and _coconut.len(state) == 2 and _coconut.bool():  #441 (line in Coconut source)
            _coconut_case_item_1 = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #441 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, HistLog)  #441 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1.past, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1.past, (_coconut.str, _coconut.bytes))  #441 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1.past) == 0  #441 (line in Coconut source)
            return Nothing()  #441 (line in Coconut source)
        _coconut_case_item_2 = state  #442 (line in Coconut source)
        if _coconut.bool():  #442 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #442 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #442 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #442 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, HistLog)  #442 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3.past, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3.past, (_coconut.str, _coconut.bytes))  #442 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3.past) >= 1  #442 (line in Coconut source)
            line = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #442 (line in Coconut source)
            last = _coconut_case_item_3.past[0]  # pyright: ignore[reportGeneralTypeIssues]  #442 (line in Coconut source)
            past = _coconut.list(_coconut_case_item_3.past)[1:]  #442 (line in Coconut source)
            future = _coconut_case_item_3.future  #442 (line in Coconut source)
            return Just(  #442 (line in Coconut source)
                (last, HistLog(tuple(past), (line, *future))))  #443 (line in Coconut source)


        raise _coconut.NotImplementedError  #439 (line in Coconut source)
else:  #439 (line in Coconut source)
    @_coconut_tco  #439 (line in Coconut source)
    @_coconut_match_params('1 state', {"state": '(_coconut.typing.Tuple[Graphemes, HistLog])', "return": 'Maybe[(_coconut.typing.Tuple[Graphemes, HistLog])]'})  #440 (line in Coconut source)
    def _previous(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #439 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #439 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #439 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #439 (line in Coconut source)
        if not _coconut_match_check_6:  #441 (line in Coconut source)
            if _coconut_match_args_len == 1:  #441 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #441 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_48) == 2):  #441 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_48[1]  #441 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, HistLog):  #441 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is HistLog and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, HistLog, 'HistLog', 2)  #441 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #441 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_50[0]  #441 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list) or _coconut.isinstance(_coconut_match_temp_51, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_51) == 0):  #441 (line in Coconut source)
                                if not _coconut_match_kwargs:  #441 (line in Coconut source)
                                    _coconut_match_check_6 = True  #441 (line in Coconut source)
            if _coconut_match_check_6:  #441 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_51, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_51, _coconut.str_like_types)):  #441 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _previous:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #441 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #441 (line in Coconut source)

        if not _coconut_match_check_6:  #442 (line in Coconut source)
            if _coconut_match_args_len == 1:  #442 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #442 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2):  #442 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_52[0]  #442 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_52[1]  #442 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, HistLog):  #442 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is HistLog and _coconut.len(_coconut_match_temp_53) == 2 else _coconut_match_data_fields(_coconut_match_temp_53, HistLog, 'HistLog', 2)  #442 (line in Coconut source)
                        if (_coconut_match_temp_54 is not None) and ((not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_temp_54[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54[0], _coconut.list)) or _coconut.isinstance(_coconut_match_temp_54[0], _coconut.abc.Iterable))):  #442 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut.list(_coconut_match_temp_54[0])  #442 (line in Coconut source)
                            _coconut_match_set_name_future = _coconut_match_temp_54[1]  #442 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_55) >= 1:  #442 (line in Coconut source)
                                _coconut_match_set_name_last = _coconut_match_temp_55[0]  #442 (line in Coconut source)
                                _coconut_match_temp_56 = _coconut_match_temp_55[1:]  #442 (line in Coconut source)
                                _coconut_match_set_name_past = _coconut_match_temp_56  #442 (line in Coconut source)
                                if not _coconut_match_kwargs:  #442 (line in Coconut source)
                                    _coconut_match_check_6 = True  #442 (line in Coconut source)
            if _coconut_match_check_6:  #442 (line in Coconut source)
                line = _coconut_match_set_name_line  #442 (line in Coconut source)
                last = _coconut_match_set_name_last  #442 (line in Coconut source)
                past = _coconut_match_set_name_past  #442 (line in Coconut source)
                future = _coconut_match_set_name_future  #442 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_54[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_54[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_54[0], _coconut.str_like_types))):  #442 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _previous:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #442 (line in Coconut source)
                    (last, HistLog(tuple(past), (line, *future))))  #443 (line in Coconut source)



        if _coconut_match_check_6 is False:  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _previous:', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)




def _all_previous(line: Graphemes, log: HistLog) -> T.Iterator[(_coconut.typing.Tuple[Graphemes, HistLog])]:  #447 (line in Coconut source)
    """The lines before one, each with the log for when it's shown."""  #448 (line in Coconut source)
    _coconut_match_to_0 = _previous((line, log))  #449 (line in Coconut source)
    _coconut_match_check_7 = False  #449 (line in Coconut source)
    if TYPE_CHECKING:  #449 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #449 (line in Coconut source)
        found = _coconut_sentinel  #449 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #449 (line in Coconut source)
        _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #449 (line in Coconut source)
        if _coconut_match_temp_57 is not None:  #449 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_57[0]  #449 (line in Coconut source)
            _coconut_match_check_7 = True  #449 (line in Coconut source)
    if _coconut_match_check_7:  #449 (line in Coconut source)
        found = _coconut_match_set_name_found  #449 (line in Coconut source)
    if _coconut_match_check_7:  #449 (line in Coconut source)
        yield found  #450 (line in Coconut source)
        yield from _all_previous(*found)  #451 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_previous)  #447 (line in Coconut source)


_coconut_typevar_S_18 = _coconut.typing.TypeVar("_coconut_typevar_S_18", infer_variance=True)  #454 (line in Coconut source)

def _in_history(forward: bool, state: _coconut_typevar_S_18, find: _coconut.typing.Callable[[Graphemes, HistLog], Maybe[(_coconut.typing.Tuple[_coconut_typevar_S_18, HistLog])]]) -> CmdM[Maybe[_coconut_typevar_S_18]]:  #454 (line in Coconut source)
    """Look through the history, backwards or forwards, from the line that's shown."""  #455 (line in Coconut source)

    def look(editor: Editor) -> (_coconut.typing.Tuple[CmdM[Maybe[_coconut_typevar_S_18]], Editor]):  #457 (line in Coconut source)
        turn = _reversed if forward else ident  #458 (line in Coconut source)
        _coconut_case_match_to_0 = find(listSave(state), turn(editor.history))  #459 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #460 (line in Coconut source)
        if TYPE_CHECKING:  #460 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #460 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_sentinel  #460 (line in Coconut source)
            _coconut_match_set_name_log = _coconut_sentinel  #460 (line in Coconut source)
            found = _coconut_sentinel  #460 (line in Coconut source)
            log = _coconut_sentinel  #460 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #460 (line in Coconut source)
            _coconut_match_temp_58 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #460 (line in Coconut source)
            if _coconut_match_temp_58 is not None:  #460 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_temp_58[0]  #460 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_59) == 2):  #460 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_59[0]  #460 (line in Coconut source)
                    _coconut_match_set_name_log = _coconut_match_temp_59[1]  #460 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #460 (line in Coconut source)
        if _coconut_case_match_check_0:  #460 (line in Coconut source)
            found = _coconut_match_set_name_found  #460 (line in Coconut source)
            log = _coconut_match_set_name_log  #460 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types)):  #460 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((found, log)) = (Result(Just(found)), editor._replace(history=turn(log)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #460 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #460 (line in Coconut source)
            return (Result(Just(found)), editor._replace(history=turn(log)))  #460 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #461 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #461 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #461 (line in Coconut source)
                if _coconut_match_temp_60 is not None:  #461 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #461 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #461 (line in Coconut source)
                return (Result(Nothing()), editor)  #461 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #459 (line in Coconut source)
            if TYPE_CHECKING:  #459 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #459 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #459 (line in Coconut source)
                    _coconut.match_already_handled()  #459 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #459 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #459 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(_coconut_case_match_to_0)[0]  #459 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #459 (line in Coconut source)
                        _coconut.match_already_handled()  #459 (line in Coconut source)
                    else:  #459 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #459 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #459 (line in Coconut source)
                else:  #459 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #459 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #459 (line in Coconut source)

        raise _coconut_MatchError('match find(listSave(state), turn(editor.history)):', _coconut_case_match_to_0)  #459 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"Editor": lambda: Editor, "_coconut": lambda: _coconut, "CmdM": lambda: CmdM, "Maybe": lambda: Maybe, "_coconut_typevar_S_18": lambda: _coconut_typevar_S_18})  #457 (line in Coconut source)


    return Edit(look)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_history)  #454 (line in Coconut source)


_coconut_typevar_S_19 = _coconut.typing.TypeVar("_coconut_typevar_S_19", infer_variance=True)  #466 (line in Coconut source)

@_coconut_tco  #466 (line in Coconut source)
def _step(forward: bool, all_the_way: bool, state: _coconut_typevar_S_19) -> CmdM[_coconut_typevar_S_19]:  #466 (line in Coconut source)
    @_coconut_tco  #467 (line in Coconut source)
    def find(line: Graphemes, log: HistLog) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_S_19, HistLog])]:  #467 (line in Coconut source)
        *_, (found, new) = [  #468 (line in Coconut source)
            (line, log), *_coconut_iter_getitem(_all_previous(line, log), _coconut.slice(None, None if all_the_way else 1))]  #469 (line in Coconut source)
        return _coconut_tail_call_of(Just)((listRestore(state, found), new))  #471 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(find, None, lambda: {"Graphemes": lambda: Graphemes, "HistLog": lambda: HistLog, "Maybe": lambda: Maybe, "_coconut": lambda: _coconut, "_coconut_typevar_S_19": lambda: _coconut_typevar_S_19})  #467 (line in Coconut source)


    return _coconut_tail_call_of(_in_history(forward, state, find).__bind__)(  #473 (line in Coconut source)
        lambda found: maybe(Result(state), setState, found))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #466 (line in Coconut source)


_coconut_typevar_S_20 = _coconut.typing.TypeVar("_coconut_typevar_S_20", infer_variance=True)  #478 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def historyBack(state: _coconut_typevar_S_20) -> CmdM[_coconut_typevar_S_20]:  #478 (line in Coconut source)
    """
    historyBack :: (Save s, MonadState HistLog m) => Command m s s
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(_step)(False, False, state)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyBack)  #478 (line in Coconut source)


_coconut_typevar_S_21 = _coconut.typing.TypeVar("_coconut_typevar_S_21", infer_variance=True)  #485 (line in Coconut source)

@_coconut_tco  #485 (line in Coconut source)
def historyForward(state: _coconut_typevar_S_21) -> CmdM[_coconut_typevar_S_21]:  #485 (line in Coconut source)
    """
    historyForward :: (Save s, MonadState HistLog m) => Command m s s
    """  #488 (line in Coconut source)
    return _coconut_tail_call_of(_step)(True, False, state)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyForward)  #485 (line in Coconut source)


_coconut_typevar_S_22 = _coconut.typing.TypeVar("_coconut_typevar_S_22", infer_variance=True)  #492 (line in Coconut source)

@_coconut_tco  #492 (line in Coconut source)
def historyStart(state: _coconut_typevar_S_22) -> CmdM[_coconut_typevar_S_22]:  #492 (line in Coconut source)
    """
    historyStart :: (Save s, MonadState HistLog m) => Command m s s
    """  #495 (line in Coconut source)
    return _coconut_tail_call_of(_step)(False, True, state)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyStart)  #492 (line in Coconut source)


_coconut_typevar_S_23 = _coconut.typing.TypeVar("_coconut_typevar_S_23", infer_variance=True)  #499 (line in Coconut source)

@_coconut_tco  #499 (line in Coconut source)
def historyEnd(state: _coconut_typevar_S_23) -> CmdM[_coconut_typevar_S_23]:  #499 (line in Coconut source)
    """
    historyEnd :: (Save s, MonadState HistLog m) => Command m s s
    """  #502 (line in Coconut source)
    return _coconut_tail_call_of(_step)(True, True, state)  #503 (line in Coconut source)


# Searching it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyEnd)  #499 (line in Coconut source)


class SearchMode(_coconut.typing.NamedTuple("SearchMode", [("searchTerm", 'Graphemes'), ("foundHistory", 'InsertMode'), ("forward", 'bool')])):  #509 (line in Coconut source)
    """
    data SearchMode = SearchMode {searchTerm :: [Grapheme], foundHistory :: InsertMode, direction :: Direction}
    """  #512 (line in Coconut source)
    __slots__ = ()  #509 (line in Coconut source)
    _coconut_is_data = True  #509 (line in Coconut source)
    __match_args__ = ('searchTerm', 'foundHistory', 'forward')  #509 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #509 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #509 (line in Coconut source)
    def __eq__(self, other):  #509 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #509 (line in Coconut source)
    def __hash__(self):  #509 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #509 (line in Coconut source)
    if not TYPE_CHECKING:  #509 (line in Coconut source)
        searchTerm: Graphemes  #509 (line in Coconut source)
        foundHistory: InsertMode  #509 (line in Coconut source)
        forward: bool  #509 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #509 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #509 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #509 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #509 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #509 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (searchTerm, foundHistory, forward,) = _coconut.data_field_getters(3)  #509 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #509 (line in Coconut source)

    @_coconut_tco  #513 (line in Coconut source)
    def beforeCursor(self, prefix: Prefix) -> Graphemes:  #513 (line in Coconut source)
        return _coconut_tail_call_of(self.foundHistory.beforeCursor)((  #513 (line in Coconut source)
            *("(i-search)`" if self.forward else "(reverse-i-search)`"),  #514 (line in Coconut source)
            *self.searchTerm,  #515 (line in Coconut source)
            *"': "))  #516 (line in Coconut source)


    @_coconut_tco  #519 (line in Coconut source)
    def afterCursor(self) -> Graphemes:  #519 (line in Coconut source)
        return _coconut_tail_call_of(self.foundHistory.afterCursor)()  #519 (line in Coconut source)


    def save(self) -> InsertMode:  #521 (line in Coconut source)
        return self.foundHistory  #521 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('searchTerm', 'foundHistory', 'forward'))  #521 (line in Coconut source)

def _find_in_line(term: Graphemes, line: Graphemes) -> Maybe[InsertMode]:  #524 (line in Coconut source)
    return next((  #524 (line in Coconut source)
            Just(InsertMode(line[:i], line[i:]))  #526 (line in Coconut source)
            for i in range(len(line))  #527 (line in Coconut source)
            if line[i:i + len(term)] == term),  #528 (line in Coconut source)
        Nothing())  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_in_line)  #524 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def searchHistories(use_current: bool, search: SearchMode) -> CmdM[Maybe[SearchMode]]:  #534 (line in Coconut source)
    """
    doSearch :: MonadState HistLog m => Bool -> SearchMode -> m (Either Effect SearchMode)
    -- the first line that has the term in it, after (or, if use_current,
    --  including) the one that's shown
    """  #539 (line in Coconut source)
    return _coconut_tail_call_of(_in_history)(search.forward, search, lambda line, log: next((  #540 (line in Coconut source)
            Just((search._replace(foundHistory=found.x), new))  #542 (line in Coconut source)
            for before, new in (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [(line, log),] * use_current, lambda: _all_previous(line, log)))))  #543 (line in Coconut source)
            for found in [_find_in_line(search.searchTerm, before),] if  #544 (line in Coconut source)
            (isinstance)(found, Just)),  #545 (line in Coconut source)
        Nothing()))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(searchHistories)  #534 (line in Coconut source)


@_coconut_tco  #551 (line in Coconut source)
def _searching(  #551 (line in Coconut source)
    use_current: bool,  #552 (line in Coconut source)
    search: SearchMode,  #553 (line in Coconut source)
    was: SearchMode  #554 (line in Coconut source)
    ) -> CmdM[SearchMode]:  #555 (line in Coconut source)
    return _coconut_tail_call_of(searchHistories(use_current, search).__bind__)(partial(_shown_or_bell, was))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_searching)  #551 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def _keep_searching(search: SearchMode) -> CmdM[InsertMode]:  #559 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #560 (line in Coconut source)
        if TYPE_CHECKING:  #560 (line in Coconut source)
            c = _coconut.typing.cast(_coconut.typing.Any, None)  #560 (line in Coconut source)
        else:  #560 (line in Coconut source)
            try: c = _coconut_lambda_locals_1['c'] if 'c' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #560 (line in Coconut source)
            except _coconut.NameError: pass  #560 (line in Coconut source)
        @_coconut_tco  #560 (line in Coconut source)
        def _coconut_lambda_1(s: SearchMode):  #562 (line in Coconut source)
            return _coconut_tail_call_of(_searching)(  #562 (line in Coconut source)
                        True,  #563 (line in Coconut source)
                        s._replace(searchTerm=listSave(insertChar(c, InsertMode(s.searchTerm)))),  #564 (line in Coconut source)
                        s)  #565 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"SearchMode": lambda: SearchMode})  #560 (line in Coconut source)



        return _coconut_lambda_1  #583 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    def _coconut_lambda_2(s: SearchMode):  #583 (line in Coconut source)
        return _coconut_tail_call_of(_searching)(False, s._replace(forward=False), s)  #583 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"SearchMode": lambda: SearchMode})  #560 (line in Coconut source)



    @_coconut_tco  #583 (line in Coconut source)
    def _coconut_lambda_3(s: SearchMode):  #583 (line in Coconut source)
        return _coconut_tail_call_of(_searching)(False, s._replace(forward=True), s)  #583 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"SearchMode": lambda: SearchMode})  #560 (line in Coconut source)



    @_coconut_tco  #583 (line in Coconut source)
    def _coconut_lambda_4(s: SearchMode):  #583 (line in Coconut source)
        return _coconut_tail_call_of(s._replace)(searchTerm=s.searchTerm[:-1])  #583 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"SearchMode": lambda: SearchMode})  #560 (line in Coconut source)



    def _coconut_lambda_5(s: SearchMode):  #583 (line in Coconut source)
        return s.foundHistory  #583 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"SearchMode": lambda: SearchMode})  #560 (line in Coconut source)



    return _coconut_tail_call_of(keyChoiceCmd([  #560 (line in Coconut source)
        doAfter(choiceCmd([  #561 (line in Coconut source)
            useChar(lambda c: (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #562 (line in Coconut source)
                (lambda: (lambda: c, ))))),  #564 (line in Coconut source)
            keyMap({  #567 (line in Coconut source)
                ctrlChar("r"): (_coconut_lambda_2),  #568 (line in Coconut source)
                ctrlChar("s"): (_coconut_lambda_3),  #573 (line in Coconut source)
                simpleKey(Backspace()): change(_coconut_lambda_4)})])  #576 (line in Coconut source)
        , _keep_searching),  #580 (line in Coconut source)
        withoutConsuming(change(_coconut_lambda_5))])  #581 (line in Coconut source)
        )(search)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_searching)  #559 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def searchForPrefix(forward: bool, im: InsertMode) -> CmdM[InsertMode]:  #585 (line in Coconut source)
    """
    searchForPrefix :: MonadState HistLog m => Direction -> Command m InsertMode InsertMode
    -- the next line that starts with what's before the cursor
    """  #589 (line in Coconut source)
    return _coconut_tail_call_of(_in_history(forward, im, lambda line, log: next((  #590 (line in Coconut source)
            Just((InsertMode(im.before, found[len(im.before):]), new))  #592 (line in Coconut source)
            for found, new in _all_previous(line, log)  #593 (line in Coconut source)
            if found[:len(im.before)] == im.before),  #594 (line in Coconut source)
        Nothing()  #596 (line in Coconut source)
        )).__bind__)(lambda found: maybe(Result(im), setState, found))  #597 (line in Coconut source)


#: searchHistory :: MonadState HistLog m => KeyCommand m InsertMode InsertMode
if not TYPE_CHECKING: _coconut_lazy_annotate_def(searchForPrefix)  #585 (line in Coconut source)


def _coconut_lambda_6(im: InsertMode):  #605 (line in Coconut source)
    return SearchMode((), im, False)  #605 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6)  #601 (line in Coconut source)



def _coconut_lambda_7(im: InsertMode):  #611 (line in Coconut source)
    return SearchMode((), im, True)  #611 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7)  #601 (line in Coconut source)



searchHistory: KeyMap[_coconut.typing.Callable[[InsertMode], CmdM[InsertMode]]] = keyMap({metaChar("j"): _coconut_partial(searchForPrefix, True), metaChar("k"): _coconut_partial(searchForPrefix, False), ctrlChar("r"): (_coconut_op_U3e_U3d_U3e)(change(_coconut_lambda_6), _keep_searching), ctrlChar("s"): (_coconut_op_U3e_U3d_U3e)(change(_coconut_lambda_7), _keep_searching)})  #611 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #601 (line in Coconut source)


# Completion:


@_coconut_tco  #616 (line in Coconut source)
def _with(im: InsertMode, completion: Completion) -> InsertMode:  #616 (line in Coconut source)
    return _coconut_tail_call_of(insertString)(completion.replacement + " " * completion.isFinished, im)  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #616 (line in Coconut source)


if TYPE_CHECKING:  #620 (line in Coconut source)
    @_coconut_tco  #620 (line in Coconut source)
    def _common_prefix(a: str, b: str) -> str:  #620 (line in Coconut source)

        if b.startswith(a):  #622 (line in Coconut source)
            return a  #622 (line in Coconut source)
        return _common_prefix(a[:-1], b)  #623 (line in Coconut source)


else:  #620 (line in Coconut source)
    @_coconut_tco  #620 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'str', "b": 'str', "return": 'str'})  #621 (line in Coconut source)
    def _common_prefix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #620 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #620 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #620 (line in Coconut source)
        while True:  #620 (line in Coconut source)
            _coconut_match_check_8 = False  # type: _coconut.bool  #620 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #620 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #620 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #620 (line in Coconut source)
            if not _coconut_match_check_8:  #622 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #622 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #622 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #622 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #622 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_61  #622 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_62  #622 (line in Coconut source)
                    if not _coconut_match_kwargs:  #622 (line in Coconut source)
                        _coconut_match_check_8 = True  #622 (line in Coconut source)
                if _coconut_match_check_8:  #622 (line in Coconut source)
                    a = _coconut_match_set_name_a  #622 (line in Coconut source)
                    b = _coconut_match_set_name_b  #622 (line in Coconut source)
                    if b.startswith(a):  #622 (line in Coconut source)

                        return a  #622 (line in Coconut source)
                    else:  #622 (line in Coconut source)
                        _coconut_match_check_8 = False  #622 (line in Coconut source)

            if not _coconut_match_check_8:  #623 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #623 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #623 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #623 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #623 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_63  #623 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_64  #623 (line in Coconut source)
                    if not _coconut_match_kwargs:  #623 (line in Coconut source)
                        _coconut_match_check_8 = True  #623 (line in Coconut source)
                if _coconut_match_check_8:  #623 (line in Coconut source)
                    a = _coconut_match_set_name_a  #623 (line in Coconut source)
                    b = _coconut_match_set_name_b  #623 (line in Coconut source)

                    try:  #623 (line in Coconut source)
                        _coconut_tre_check_0 = _common_prefix is _coconut_recursive_func_0  #623 (line in Coconut source)
                    except _coconut.NameError:  #623 (line in Coconut source)
                        _coconut_tre_check_0 = False  #623 (line in Coconut source)
                    if _coconut_tre_check_0:  #623 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(a[:-1], b)  #623 (line in Coconut source)
                        continue  #623 (line in Coconut source)
                    else:  #623 (line in Coconut source)
                        return _coconut_tail_call_of(_common_prefix)(a[:-1], b)  #623 (line in Coconut source)




            if _coconut_match_check_8 is False:  #620 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _common_prefix:', _coconut_match_args, _coconut_match_kwargs)  #620 (line in Coconut source)
            return None  #620 (line in Coconut source)

    _coconut_recursive_func_0 = _common_prefix  #620 (line in Coconut source)



@_coconut_tco  #626 (line in Coconut source)
def completionCmd(key: Key) -> KeyMap[_coconut.typing.Callable[[InsertMode], CmdM[InsertMode]]]:  #626 (line in Coconut source)
    """
    completionCmd :: (MonadState Undo m, CommandMonad m) => Key -> KeyCommand m InsertMode InsertMode
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(keyMap)({key: (_coconut_op_U3e_U3d_U3e)(saveForUndo, partial(_complete, key))})  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completionCmd)  #626 (line in Coconut source)


def _complete(key: Key, im: InsertMode) -> CmdM[InsertMode]:  #633 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    def found(result: (_coconut.typing.Tuple[str, _coconut.typing.Sequence[Completion]])) -> CmdM[InsertMode]:  #634 (line in Coconut source)
        left, completions = result  #635 (line in Coconut source)
        rest = InsertMode(stringToGraphemes(left[::-1]), im.after)  #636 (line in Coconut source)
        _coconut_case_match_to_1 = list(completions)  #637 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #638 (line in Coconut source)
        if TYPE_CHECKING:  #638 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #638 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #638 (line in Coconut source)
            _coconut_case_match_check_1 = True  #638 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #638 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #638 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #638 (line in Coconut source)
            return _coconut_tail_call_of(_shown_or_bell)(im, Nothing())  #639 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #640 (line in Coconut source)
            if TYPE_CHECKING:  #640 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #640 (line in Coconut source)
                _coconut_match_set_name_completion = _coconut_sentinel  #640 (line in Coconut source)
                completion = _coconut_sentinel  #640 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #640 (line in Coconut source)
                _coconut_match_set_name_completion = _coconut_case_match_to_1[0]  #640 (line in Coconut source)
                _coconut_case_match_check_1 = True  #640 (line in Coconut source)
            if _coconut_case_match_check_1:  #640 (line in Coconut source)
                completion = _coconut_match_set_name_completion  #640 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #640 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [completion]:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #640 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #640 (line in Coconut source)
                return _coconut_tail_call_of(setState)(_with(rest, completion))  #641 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #642 (line in Coconut source)
            several = _coconut_case_match_to_1  #642 (line in Coconut source)
            return _coconut_tail_call_of(gets(((lambda _coconut_obj: _coconut_obj.prefs) if TYPE_CHECKING else _coconut.operator.attrgetter("prefs"))).__bind__)(  #643 (line in Coconut source)
                lambda prefs: _choose(key, prefs, im, rest, several))  #644 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "Completion": lambda: Completion, "CmdM": lambda: CmdM, "InsertMode": lambda: InsertMode})  #634 (line in Coconut source)


    return Complete(  #647 (line in Coconut source)
        (graphemesToString(im.before)[::-1], graphemesToString(im.after)), found)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_complete)  #633 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def _choose(  #652 (line in Coconut source)
    key: Key,  #653 (line in Coconut source)
    prefs: Prefs,  #654 (line in Coconut source)
    im: InsertMode,  #655 (line in Coconut source)
    rest: InsertMode,  #656 (line in Coconut source)
    completions: _coconut.typing.Sequence[Completion]  #657 (line in Coconut source)
    ) -> CmdM[InsertMode]:  #658 (line in Coconut source)
    if prefs.completionType == MenuCompletion():  #659 (line in Coconut source)
        return _coconut_tail_call_of(_menu)(key, [_with(rest, x) for x in completions], im)  #660 (line in Coconut source)
    partly = insertString(reduce(_common_prefix, map(((lambda _coconut_obj: _coconut_obj.replacement) if TYPE_CHECKING else _coconut.operator.attrgetter("replacement")), completions)), rest)  #661 (line in Coconut source)
    return _coconut_tail_call_of(setState(partly).__bind__)(  #662 (line in Coconut source)
        lambda shown: Result(shown) if shown != im else _list_completions(  #663 (line in Coconut source)
            key, prefs, completions, shown))  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #652 (line in Coconut source)


if TYPE_CHECKING:  #669 (line in Coconut source)
    @_coconut_tco  #669 (line in Coconut source)
    def _menu(key: Key, choices: _coconut.typing.Sequence[InsertMode], im: InsertMode) -> CmdM[InsertMode]:  #669 (line in Coconut source)
        """Go through the choices, each time that the key is pressed, and back to how it was."""  #669 (line in Coconut source)

        if _coconut.isinstance(choices, _coconut.abc.Sequence) and not _coconut.isinstance(choices, (_coconut.str, _coconut.bytes)) and _coconut.len(choices) == 0:  #672 (line in Coconut source)
            return setState(im)  #672 (line in Coconut source)
        if _coconut.isinstance(choices, _coconut.abc.Sequence) and not _coconut.isinstance(choices, (_coconut.str, _coconut.bytes)) and _coconut.len(choices) >= 1:  #673 (line in Coconut source)
            choice = choices[0]  # pyright: ignore[reportGeneralTypeIssues]  #673 (line in Coconut source)
            rest = _coconut.list(choices)[1:]  #673 (line in Coconut source)
            return setState(choice).__bind__(  #673 (line in Coconut source)
                try_(keyMap({key: lambda _: _menu(key, rest, im)})))  #674 (line in Coconut source)


        raise _coconut.NotImplementedError  #669 (line in Coconut source)
else:  #669 (line in Coconut source)
    @_coconut_tco  #669 (line in Coconut source)
    @_coconut_match_params('2 key, choices, im', {"key": 'Key', "choices": '_coconut.typing.Sequence[InsertMode]', "im": 'InsertMode', "return": 'CmdM[InsertMode]'})  #670 (line in Coconut source)
    def _menu(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #669 (line in Coconut source)
        """Go through the choices, each time that the key is pressed, and back to how it was."""  #669 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #669 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #669 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #669 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #669 (line in Coconut source)
        if not _coconut_match_check_9:  #672 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #672 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("im" in _coconut_match_kwargs)):  #672 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1]  #672 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("im")  #672 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 0):  #672 (line in Coconut source)
                    _coconut_match_set_name_im = _coconut_match_temp_66  #672 (line in Coconut source)
                    if not _coconut_match_kwargs:  #672 (line in Coconut source)
                        _coconut_match_check_9 = True  #672 (line in Coconut source)
            if _coconut_match_check_9:  #672 (line in Coconut source)
                im = _coconut_match_set_name_im  #672 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #672 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _menu:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #672 (line in Coconut source)

                return _coconut_tail_call_of(setState)(im)  #672 (line in Coconut source)

        if not _coconut_match_check_9:  #673 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #673 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("key" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("im" in _coconut_match_kwargs)):  #673 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #673 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #673 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("im")  #673 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) >= 1):  #673 (line in Coconut source)
                    _coconut_match_set_name_choice = _coconut_match_temp_67[0]  #673 (line in Coconut source)
                    _coconut_match_set_name_im = _coconut_match_temp_68  #673 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut.list(_coconut_match_temp_67)[1:]  #673 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_69  #673 (line in Coconut source)
                    if not _coconut_match_kwargs:  #673 (line in Coconut source)
                        _coconut_match_check_9 = True  #673 (line in Coconut source)
            if _coconut_match_check_9:  #673 (line in Coconut source)
                key = _coconut_match_set_name_key  #673 (line in Coconut source)
                choice = _coconut_match_set_name_choice  #673 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #673 (line in Coconut source)
                im = _coconut_match_set_name_im  #673 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #673 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _menu:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #673 (line in Coconut source)

                return _coconut_tail_call_of(setState(choice).__bind__)(  #673 (line in Coconut source)
                    try_(keyMap({key: lambda _: _menu(key, rest, im)})))  #674 (line in Coconut source)



        if _coconut_match_check_9 is False:  #669 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _menu:', _coconut_match_args, _coconut_match_kwargs)  #669 (line in Coconut source)




@_coconut_tco  #678 (line in Coconut source)
def _list_completions(  #678 (line in Coconut source)
    key: Key,  #679 (line in Coconut source)
    prefs: Prefs,  #680 (line in Coconut source)
    completions: _coconut.typing.Sequence[Completion],  #681 (line in Coconut source)
    im: InsertMode  #682 (line in Coconut source)
    ) -> CmdM[InsertMode]:  #683 (line in Coconut source)
    @_coconut_tco  #684 (line in Coconut source)
    def show_all(size: (_coconut.typing.Tuple[int, int])) -> CmdM[InsertMode]:  #684 (line in Coconut source)
        lines = _columns([x.display for x in completions], size[0])  #685 (line in Coconut source)
        listing = (  #686 (line in Coconut source)
            _print_page(lines, size[1])  #687 (line in Coconut source)
            if prefs.completionPaging  #688 (line in Coconut source)
            else effect(PrintLines(lines)))  #689 (line in Coconut source)
        return _coconut_tail_call_of(_ask_first(prefs, len(completions), listing).__bind__)(lambda _: setState(im))  #691 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_all, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "CmdM": lambda: CmdM, "InsertMode": lambda: InsertMode})  #684 (line in Coconut source)


    shown = gets(((lambda _coconut_obj: _coconut_obj.size) if TYPE_CHECKING else _coconut.operator.attrgetter("size"))).__bind__(show_all)  #693 (line in Coconut source)
    if prefs.listCompletionsImmediately:  #694 (line in Coconut source)
        return shown  #694 (line in Coconut source)
    return _coconut_tail_call_of(DoEffect(RingBell(), Result(im)).__bind__)(try_(keyMap({key: lambda _: shown})))  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_completions)  #678 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def _ask_first(prefs: Prefs, n: int, listing: CmdM[None]) -> CmdM[None]:  #699 (line in Coconut source)
    def _coconut_lambda_8(_: Message):  #700 (line in Coconut source)
        return listing  #700 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None, lambda: {"Message": lambda: Message})  #700 (line in Coconut source)



    def _coconut_lambda_9(_: Message):  #704 (line in Coconut source)
        return Result(None)  #704 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None, lambda: {"Message": lambda: Message})  #700 (line in Coconut source)



    if maybe(False, (_coconut_complex_partial(_coconut.operator.lt, {1: n}, 2, ())), prefs.completionPromptLimit):  #703 (line in Coconut source)
        return _coconut_tail_call_of((bind))(setState(Message(f"Display all {n} possibilities? (y or n)")), keyChoiceCmd([keyMap({  #700 (line in Coconut source)
            simpleChar("y"): (_coconut_lambda_8),  #701 (line in Coconut source)
            simpleChar("n"): (_coconut_lambda_9)}),]))  #702 (line in Coconut source)
    return listing  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask_first)  #699 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def _print_page(lines: _coconut.typing.Sequence[str], height: int) -> CmdM[None]:  #706 (line in Coconut source)
    return _coconut_tail_call_of((bind))(effect(PrintLines([*lines[:height - 1],])),  #707 (line in Coconut source)
        (lambda _: _more(lines[height - 1:], height)))  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_print_page)  #706 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def _more(lines: _coconut.typing.Sequence[str], height: int) -> CmdM[None]:  #712 (line in Coconut source)
    if not lines:  #713 (line in Coconut source)
        return Result(None)  #714 (line in Coconut source)
    cleared = effect(LineChange(lambda _: ((), ())))  #715 (line in Coconut source)
    @_coconut_tco  #716 (line in Coconut source)
    def _coconut_lambda_10(_: Message):  #716 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(cleared, (lambda _: effect(PrintLines([lines[0],])))),  #716 (line in Coconut source)
            (lambda _: _more(lines[1:], height)))  #717 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None, lambda: {"Message": lambda: Message})  #716 (line in Coconut source)



    one_line = _coconut_lambda_10  #716 (line in Coconut source)
    def _coconut_lambda_11(_: Message):  #722 (line in Coconut source)
        return Result(None)  #722 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11, None, lambda: {"Message": lambda: Message})  #719 (line in Coconut source)



    @_coconut_tco  #727 (line in Coconut source)
    def _coconut_lambda_12(_: Message):  #727 (line in Coconut source)
        return _coconut_tail_call_of((bind))(cleared, (lambda _: _print_page(lines, height)))  #727 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12, None, lambda: {"Message": lambda: Message})  #719 (line in Coconut source)



    return _coconut_tail_call_of((bind))(setState(Message("----More----")), keyChoiceCmd([keyMap({  #719 (line in Coconut source)
        simpleChar("\n"): one_line,  #720 (line in Coconut source)
        simpleKey(DownKey()): one_line,  #721 (line in Coconut source)
        simpleChar("q"): (_coconut_lambda_11),  #722 (line in Coconut source)
        simpleChar(" "): (_coconut_lambda_12)}),]))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_more)  #712 (line in Coconut source)


def _width(text: str) -> int:  #729 (line in Coconut source)
    return sum(map(graphemeWidth, stringToGraphemes(text)))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #729 (line in Coconut source)


def _columns(words: _coconut.typing.Sequence[str], width: int) -> T.List[str]:  #732 (line in Coconut source)
    """The words in as many columns as fit, in order down each one."""  #733 (line in Coconut source)
    column = min(width, max(map(_width, words)) + 2)  #734 (line in Coconut source)
    if column >= width:  #735 (line in Coconut source)
        return [*words,]  #736 (line in Coconut source)
    height = -(-len(words) // (width // column))  #737 (line in Coconut source)
    return [  #738 (line in Coconut source)
        "".join((word + " " * (column - _width(word)) for word in row[:-1])) + row[-1]  #739 (line in Coconut source)
        for i in range(height)  #740 (line in Coconut source)
        for row in [words[i::height],]]  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #732 (line in Coconut source)


__all__ = [  #745 (line in Coconut source)
    "Effect",  #746 (line in Coconut source)
    "KeyMap",  #747 (line in Coconut source)
    "CmdM",  #748 (line in Coconut source)
    "keyMap",  #749 (line in Coconut source)
    "useChar",  #750 (line in Coconut source)
    "withoutConsuming",  #751 (line in Coconut source)
    "choiceCmd",  #752 (line in Coconut source)
    "keyCommand",  #753 (line in Coconut source)
    "keyChoiceCmd",  #754 (line in Coconut source)
    "doAfter",  #755 (line in Coconut source)
    "doBefore",  #756 (line in Coconut source)
    "try_",  #757 (line in Coconut source)
    "effect",  #758 (line in Coconut source)
    "setState",  #759 (line in Coconut source)
    "change",  #760 (line in Coconut source)
    "changeFromChar",  #761 (line in Coconut source)
    "clearScreenCmd",  #762 (line in Coconut source)
    "finish",  #763 (line in Coconut source)
    "failCmd",  #764 (line in Coconut source)
    "HistLog",  #765 (line in Coconut source)
    "Undo",  #766 (line in Coconut source)
    "Editor",  #767 (line in Coconut source)
    "gets",  #768 (line in Coconut source)
    "modify",  #769 (line in Coconut source)
    "saveForUndo",  #770 (line in Coconut source)
    "commandUndo",  #771 (line in Coconut source)
    "commandRedo",  #772 (line in Coconut source)
    "KillHelper",  #773 (line in Coconut source)
    "applyArgHelper",  #774 (line in Coconut source)
    "killAll",  #775 (line in Coconut source)
    "push",  #776 (line in Coconut source)
    "killFromHelper",  #777 (line in Coconut source)
    "pasteCommand",  #778 (line in Coconut source)
    "histLog",  #779 (line in Coconut source)
    "historyBack",  #780 (line in Coconut source)
    "historyForward",  #781 (line in Coconut source)
    "historyStart",  #782 (line in Coconut source)
    "historyEnd",  #783 (line in Coconut source)
    "SearchMode",  #784 (line in Coconut source)
    "searchHistories",  #785 (line in Coconut source)
    "searchForPrefix",  #786 (line in Coconut source)
    "searchHistory",  #787 (line in Coconut source)
    "completionCmd",  #788 (line in Coconut source)
    "Command",  #789 (line in Coconut source)
    "KeyCommand",  #790 (line in Coconut source)
    "Direction",  #791 (line in Coconut source)
    "LineChange",  #792 (line in Coconut source)
    "PrintLines",  #793 (line in Coconut source)
    "ClearScreen",  #794 (line in Coconut source)
    "RingBell",  #795 (line in Coconut source)
    "Result",  #796 (line in Coconut source)
    "GetKey",  #797 (line in Coconut source)
    "DoEffect",  #798 (line in Coconut source)
    "Edit",  #799 (line in Coconut source)
    "Complete",  #800 (line in Coconut source)
    "SimpleMove",  #801 (line in Coconut source)
    "GenericKill"]  #802 (line in Coconut source)
