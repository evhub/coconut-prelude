#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x447bd110

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_Effect = _coconut.class_named(_coconut_py_str('Effect'))(_coconut_union_Effect)  #52 (line in Coconut source)
class LineChange(_coconut_union_Effect, _coconut.NamedTuple("LineChange", [("change", '_coconut.typing.Callable[[Prefix], LineChars]')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('change',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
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
class PrintLines(_coconut_union_Effect, _coconut.NamedTuple("PrintLines", [("lines", 'T.List[str]')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('lines',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)



if TYPE_CHECKING:  #52 (line in Coconut source)
    Effect: _coconut.typing.TypeAlias = LineChange | PrintLines | ClearScreen | RingBell  #52 (line in Coconut source)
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
    class _coconut_data_fields_KeyMap(_coconut.NamedTuple("KeyMap", [("lookupKM", '_coconut.typing.Callable[[Key], Maybe[(_coconut.typing.Tuple[bool, _coconut_typevar_A_0])]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        lookupKM: _coconut.typing.Callable[[Key], Maybe[(_coconut.typing.Tuple[bool, _coconut_typevar_A_0])]]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lookupKM,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> KeyMap[_coconut_typevar_B_0]:  #69 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_refs_0):  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                key = _coconut.typing.cast(_coconut.typing.Any, None)  #71 (line in Coconut source)
            else:  #70 (line in Coconut source)
                try: key = _coconut_lambda_refs_0()[0]()  #70 (line in Coconut source)
                except _coconut.NameError: pass  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((consumed, func(x))) for [consumed, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #72 (line in Coconut source)
            else:  #70 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #70 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
                    if TYPE_CHECKING:  #70 (line in Coconut source)
                        _coconut_match_set_name_consumed = _coconut.unmatched  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #70 (line in Coconut source)
                        consumed = _coconut.unmatched  #72 (line in Coconut source)
                        x = _coconut.unmatched  #72 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #70 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #70 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #70 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((consumed, x))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #70 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #70 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((consumed, x))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                    _coconut_match_set_name_consumed = _coconut_match_temp_0[0]  #70 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #70 (line in Coconut source)
                    if _coconut_match_kwargs:  #70 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((consumed, x))', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)
                    consumed = _coconut_match_set_name_consumed  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #70 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((consumed, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)
                    return (consumed, func(x))  #72 (line in Coconut source)

            return _coconut_lambda_0  #70 (line in Coconut source)
        return KeyMap(  #70 (line in Coconut source)
            lambda key: self.lookupKM(key).__fmap__(  #71 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([((consumed, func(x))) for [consumed, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(TYPE_CHECKING or  #72 (line in Coconut source)
            (lambda: (lambda: key, )))))))  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lookupKM',))  #70 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #97 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_CmdM: 'CmdM[_coconut.typing.Any]'  #77 (line in Coconut source)
class _coconut_union_CmdM(_coconut.union_base, Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #77 (line in Coconut source)
    """
    data CmdM m a = GetKey (KeyMap (CmdM m a)) | DoEffect Effect (CmdM m a) | CmdM (m (CmdM m a)) | Result a
    -- (in place of CmdM's m, there's Edit, for what depends on the Editor,
    --  and Complete, which runs the user's completion function)
    """  #82 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    if TYPE_CHECKING:  #77 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_CmdM[_coconut.typing.Any]], ...]]'  #77 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CmdM[_coconut.typing.Any]]]'  #77 (line in Coconut source)
    else:  #77 (line in Coconut source)
        _coconut_union_variants = ('Result', 'GetKey', 'DoEffect', 'Edit', 'Complete')  #77 (line in Coconut source)

    @staticmethod  #90 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> CmdM[_coconut_typevar_B_1]:  #91 (line in Coconut source)
        return Result(x)  #91 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Result[_coconut_typevar_A_1], GetKey[_coconut_typevar_A_1], DoEffect[_coconut_typevar_A_1], Edit[_coconut_typevar_A_1], Complete[_coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2]) -> CmdM[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #93 (line in Coconut source)
            lambda x: Result(func(x)))  #94 (line in Coconut source)


    if TYPE_CHECKING:  #97 (line in Coconut source)
        @_coconut_tco  #97 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Result[_coconut_typevar_A_1], GetKey[_coconut_typevar_A_1], DoEffect[_coconut_typevar_A_1], Edit[_coconut_typevar_A_1], Complete[_coconut_typevar_A_1]], func: _coconut.typing.Callable[[_coconut_typevar_A_1], CmdM[_coconut_typevar_B_3]]) -> CmdM[_coconut_typevar_B_3]:  # pyright: ignore[reportGeneralTypeIssues]  #97 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #97 (line in Coconut source)
                if _coconut.isinstance(self, Result) or _coconut.isinstance(self, GetKey) or _coconut.isinstance(self, DoEffect) or _coconut.isinstance(self, Edit) or _coconut.isinstance(self, Complete):  #97 (line in Coconut source)
                    pass  #97 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #97 (line in Coconut source)
            if _coconut.isinstance(self, Result):  #99 (line in Coconut source)
                x = self.value  #99 (line in Coconut source)
                return func(x)  #99 (line in Coconut source)
            if _coconut.isinstance(self, GetKey):  #100 (line in Coconut source)
                keys = self.keys  #100 (line in Coconut source)
                return GetKey(  #100 (line in Coconut source)
                    keys.__fmap__(lambda next_: next_.__bind__(func)))  #101 (line in Coconut source)
            if _coconut.isinstance(self, DoEffect):  #103 (line in Coconut source)
                effect = self.effect  #103 (line in Coconut source)
                _coconut_case_next__0 = self.next  #103 (line in Coconut source)
                return DoEffect(effect, _coconut_case_next__0.__bind__(func))  #103 (line in Coconut source)
            if _coconut.isinstance(self, Edit):  #104 (line in Coconut source)
                edit = self.func  #104 (line in Coconut source)
                def edited(editor: Editor) -> (_coconut.typing.Tuple[T.Any, Editor]):  #105 (line in Coconut source)
                    next_, new = edit(editor)  #106 (line in Coconut source)
                    return (next_.__bind__(func), new)  #107 (line in Coconut source)

                if not TYPE_CHECKING: _coconut_lazy_annotate_def(edited, None, lambda: {"Editor": lambda: Editor, "_coconut": lambda: _coconut, "T": lambda: T})  #105 (line in Coconut source)


                return Edit(edited)  #109 (line in Coconut source)
            if _coconut.isinstance(self, Complete):  #110 (line in Coconut source)
                line = self.line  #110 (line in Coconut source)
                _coconut_case_next__1 = self.next  #110 (line in Coconut source)
                return Complete(line,  #110 (line in Coconut source)
                    lambda found: _coconut_case_next__1(found).__bind__(func))  #111 (line in Coconut source)


            raise _coconut.NotImplementedError  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        @_coconut_tco  #97 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #97 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #97 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #97 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #97 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #97 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #97 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #97 (line in Coconut source)
            if not _coconut_match_check_0:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #99 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #99 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Result):  #99 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_1, Result, 'Result', 1)  #99 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_2  #99 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #99 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #99 (line in Coconut source)
                            if not _coconut_match_kwargs:  #99 (line in Coconut source)
                                _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    x = _coconut_match_set_name_x  #99 (line in Coconut source)
                    func = _coconut_match_set_name_func  #99 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #99 (line in Coconut source)

            if not _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #100 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, GetKey):  #100 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, GetKey, 'GetKey', 1)  #100 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_5  #100 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_keys = _coconut_match_temp_6[0]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    keys = _coconut_match_set_name_keys  #100 (line in Coconut source)
                    func = _coconut_match_set_name_func  #100 (line in Coconut source)

                    return GetKey(  #100 (line in Coconut source)
                        keys.__fmap__(lambda next_: next_.__bind__(func)))  #101 (line in Coconut source)

            if not _coconut_match_check_0:  #103 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #103 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #103 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, DoEffect):  #103 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, DoEffect, 'DoEffect', 2)  #103 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8  #103 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #103 (line in Coconut source)
                            _coconut_match_set_name_effect = _coconut_match_temp_9[0]  #103 (line in Coconut source)
                            _coconut_match_set_name_next_ = _coconut_match_temp_9[1]  #103 (line in Coconut source)
                            if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                _coconut_match_check_0 = True  #103 (line in Coconut source)
                if _coconut_match_check_0:  #103 (line in Coconut source)
                    effect = _coconut_match_set_name_effect  #103 (line in Coconut source)
                    next_ = _coconut_match_set_name_next_  #103 (line in Coconut source)
                    func = _coconut_match_set_name_func  #103 (line in Coconut source)

                    return DoEffect(effect, next_.__bind__(func))  #103 (line in Coconut source)

            if not _coconut_match_check_0:  #104 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #104 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #104 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Edit):  #104 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, Edit, 'Edit', 1)  #104 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11  #104 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #104 (line in Coconut source)
                            _coconut_match_set_name_edit = _coconut_match_temp_12[0]  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_0 = True  #104 (line in Coconut source)
                if _coconut_match_check_0:  #104 (line in Coconut source)
                    edit = _coconut_match_set_name_edit  #104 (line in Coconut source)
                    func = _coconut_match_set_name_func  #104 (line in Coconut source)

                    def edited(editor: Editor) -> (_coconut.typing.Tuple[T.Any, Editor]):  #105 (line in Coconut source)
                        next_, new = edit(editor)  #106 (line in Coconut source)
                        return (next_.__bind__(func), new)  #107 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(edited, None, lambda: {"Editor": lambda: Editor, "_coconut": lambda: _coconut, "T": lambda: T})  #105 (line in Coconut source)


                    return Edit(edited)  #109 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #110 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Complete):  #110 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Complete, 'Complete', 2)  #110 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14  #110 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #110 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_15[0]  #110 (line in Coconut source)
                            _coconut_match_set_name_next_ = _coconut_match_temp_15[1]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    line = _coconut_match_set_name_line  #110 (line in Coconut source)
                    next_ = _coconut_match_set_name_next_  #110 (line in Coconut source)
                    func = _coconut_match_set_name_func  #110 (line in Coconut source)

                    return Complete(  #110 (line in Coconut source)
                        line, lambda found: next_(found).__bind__(func))  #111 (line in Coconut source)



            if _coconut_match_check_0 is False:  #97 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #97 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #77 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CmdM = _coconut.class_named(_coconut_py_str('CmdM'))(_coconut_union_CmdM)  #77 (line in Coconut source)
if TYPE_CHECKING:  #83 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #83 (line in Coconut source)
        __match_args__ = ('value',)  #83 (line in Coconut source)
        def __new__(cls, value: 'T.Any') -> 'Result[_coconut.typing.Any]':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
        @_coconut.property  #83 (line in Coconut source)
        def value(self) -> 'T.Any':  #83 (line in Coconut source)
            raise _coconut.NotImplementedError()  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.NamedTuple("Result", [("value", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #83 (line in Coconut source)
        __slots__ = ()  #83 (line in Coconut source)
class Result(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_Result[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('value',)  #83 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        value: T.Any  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #83 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #83 (line in Coconut source)
        __iter_getitem__ = None  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #83 (line in Coconut source)
if TYPE_CHECKING:  #84 (line in Coconut source)
    class _coconut_data_fields_GetKey(_coconut.typing.Tuple['KeyMap[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #84 (line in Coconut source)
        __match_args__ = ('keys',)  #84 (line in Coconut source)
        def __new__(cls, keys: 'KeyMap[T.Any]') -> 'GetKey[_coconut.typing.Any]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def keys(self) -> 'KeyMap[T.Any]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    class _coconut_data_fields_GetKey(_coconut.NamedTuple("GetKey", [("keys", 'KeyMap[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #84 (line in Coconut source)
        __slots__ = ()  #84 (line in Coconut source)
class GetKey(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_GetKey[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('keys',)  #84 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        keys: KeyMap[T.Any]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (keys,) = _coconut.data_field_getters(1)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #84 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #84 (line in Coconut source)
        __iter_getitem__ = None  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('keys',))  #84 (line in Coconut source)
if TYPE_CHECKING:  #85 (line in Coconut source)
    class _coconut_data_fields_DoEffect(_coconut.typing.Tuple['Effect', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #85 (line in Coconut source)
        __match_args__ = ('effect', 'next')  #85 (line in Coconut source)
        def __new__(cls, effect: 'Effect', next: 'T.Any') -> 'DoEffect[_coconut.typing.Any]':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def effect(self) -> 'Effect':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def next(self) -> 'T.Any':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    class _coconut_data_fields_DoEffect(_coconut.NamedTuple("DoEffect", [("effect", 'Effect'), ("next", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #85 (line in Coconut source)
        __slots__ = ()  #85 (line in Coconut source)
class DoEffect(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_DoEffect[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('effect', 'next')  #85 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        effect: Effect  #85 (line in Coconut source)
        next: T.Any  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (effect, next,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #85 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #85 (line in Coconut source)
        __iter_getitem__ = None  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('effect', 'next'))  #85 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    class _coconut_data_fields_Edit(_coconut.typing.Tuple['_coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
        __match_args__ = ('func',)  #86 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]') -> 'Edit[_coconut.typing.Any]':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    class _coconut_data_fields_Edit(_coconut.NamedTuple("Edit", [("func", '_coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
        __slots__ = ()  #86 (line in Coconut source)
class Edit(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_Edit[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('func',)  #86 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        func: _coconut.typing.Callable[[Editor], (_coconut.typing.Tuple[T.Any, Editor])]  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #86 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #86 (line in Coconut source)
        __iter_getitem__ = None  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #86 (line in Coconut source)
if TYPE_CHECKING:  #87 (line in Coconut source)
    class _coconut_data_fields_Complete(_coconut.typing.Tuple['(_coconut.typing.Tuple[str, str])', '_coconut.typing.Callable[[T.Any], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
        __match_args__ = ('line', 'next')  #87 (line in Coconut source)
        def __new__(cls, line: '(_coconut.typing.Tuple[str, str])', next: '_coconut.typing.Callable[[T.Any], T.Any]') -> 'Complete[_coconut.typing.Any]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def line(self) -> '(_coconut.typing.Tuple[str, str])':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def next(self) -> '_coconut.typing.Callable[[T.Any], T.Any]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    class _coconut_data_fields_Complete(_coconut.NamedTuple("Complete", [("line", '(_coconut.typing.Tuple[str, str])'), ("next", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
        __slots__ = ()  #87 (line in Coconut source)
class Complete(_coconut_union_CmdM[_coconut_typevar_A_1], _coconut_data_fields_Complete[_coconut_typevar_A_1], _coconut.union_variant, Monadic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('line', 'next')  #87 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        line: (_coconut.typing.Tuple[str, str])  #87 (line in Coconut source)
        next: _coconut.typing.Callable[[T.Any], T.Any]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, next,) = _coconut.data_field_getters(2)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #87 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #87 (line in Coconut source)
        __iter_getitem__ = None  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'next'))  #87 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    CmdM: _coconut.typing.TypeAlias = _coconut.typing.Union[Result[_coconut_typevar_A_1], GetKey[_coconut_typevar_A_1], DoEffect[_coconut_typevar_A_1], Edit[_coconut_typevar_A_1], Complete[_coconut_typevar_A_1]]  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _coconut_union_CmdM.__union_variants__ = (Result, GetKey, DoEffect, Edit, Complete)  #77 (line in Coconut source)
    _coconut_union_CmdM.__union__ = _coconut_union_CmdM  #77 (line in Coconut source)
    CmdM = _coconut_union_CmdM  #77 (line in Coconut source)

_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #115 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    Command = _coconut.TypeAliasType("Command", '_coconut.typing.Callable[[_coconut_typevar_S_0], CmdM[_coconut_typevar_B_4]]', type_params=(_coconut_typevar_S_0, _coconut_typevar_B_4,))  # type: _coconut.typing.TypeAlias  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    Command = _coconut_type_alias('Command', '_coconut.typing.Callable[[_coconut_typevar_S_0], CmdM[_coconut_typevar_B_4]]', _coconut.globals(), None, None, (_coconut_typevar_S_0, _coconut_typevar_B_4,))  #115 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #116 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    KeyCommand = _coconut.TypeAliasType("KeyCommand", 'KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_1], CmdM[_coconut_typevar_B_5]]]', type_params=(_coconut_typevar_S_1, _coconut_typevar_B_5,))  # type: _coconut.typing.TypeAlias  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    KeyCommand = _coconut_type_alias('KeyCommand', 'KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_1], CmdM[_coconut_typevar_B_5]]]', _coconut.globals(), None, None, (_coconut_typevar_S_1, _coconut_typevar_B_5,))  #116 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #119 (line in Coconut source)

def keyMap(actions: T.Mapping[Key, _coconut_typevar_A_2]) -> KeyMap[_coconut_typevar_A_2]:  #119 (line in Coconut source)
    """
    keyMap :: [(Key, a)] -> KeyMap a
    -- the keys that do something, each of which is used up by it
    """  #123 (line in Coconut source)
    return KeyMap(lambda key: Just((True, actions[key])) if key in actions else Nothing())  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyMap)  #119 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def _is_printable(key: Key) -> bool:  #127 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Key, 'Key', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, KeyChar, 'KeyChar', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        if _coconut.isinstance(key, Key) and _coconut.bool():  #129 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Key)(key))[1]  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, KeyChar)  #129 (line in Coconut source)
            modifier = _coconut.data_fields_tuple(_coconut.fields_of(Key)(key))[0]  #129 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(KeyChar)(_coconut_case_item_0))[0]  #129 (line in Coconut source)
            return modifier == noModifier and c.isprintable()  #129 (line in Coconut source)
        return False  #130 (line in Coconut source)


else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('1 key', {"key": 'Key', "return": 'bool'})  #127 (line in Coconut source)
    def _is_printable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_1:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Key if TYPE_CHECKING or _coconut_type(Key) is _coconut_type else _coconut_checkable(Key)):  #129 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Key, 'Key', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_modifier = _coconut_match_temp_17[0]  #129 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[1]  #129 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, KeyChar if TYPE_CHECKING or _coconut_type(KeyChar) is _coconut_type else _coconut_checkable(KeyChar)):  #129 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, KeyChar, 'KeyChar', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #129 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_19[0]  #129 (line in Coconut source)
                                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                    _coconut_match_check_1 = True  #129 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #129 (line in Coconut source)
                                _coconut_match_check_1 = None  #129 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_18, KeyChar, 'KeyChar', 1, ())  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #129 (line in Coconut source)
                        _coconut_match_check_1 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, Key, 'Key', 2, ())  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                modifier = _coconut_match_set_name_modifier  #129 (line in Coconut source)
                c = _coconut_match_set_name_c  #129 (line in Coconut source)

                if TYPE_CHECKING:  #129 (line in Coconut source)
                    return modifier == noModifier and c.isprintable()  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_tail_operand_0 = modifier == noModifier  #129 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #129 (line in Coconut source)
                        return _coconut_tail_operand_0  #129 (line in Coconut source)
                    return _coconut_tail_call_of(c.isprintable)()  #129 (line in Coconut source)


        if not _coconut_match_check_1:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_1 = True  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)

                return False  #130 (line in Coconut source)



        if not _coconut_match_check_1:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_printable', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #127 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #133 (line in Coconut source)

def useChar(func: _coconut.typing.Callable[[str], _coconut_typevar_A_3]) -> KeyMap[_coconut_typevar_A_3]:  #133 (line in Coconut source)
    """
    useChar :: (Char -> Command m s t) -> KeyCommand m s t
    -- any printable character
    """  #137 (line in Coconut source)
    return KeyMap(  #138 (line in Coconut source)
        lambda key: Just((True, func(T.cast(KeyChar, key.base).char))) if _is_printable(  #139 (line in Coconut source)
            key  #140 (line in Coconut source)
        ) else Nothing())  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useChar)  #133 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #145 (line in Coconut source)

def withoutConsuming(action: _coconut_typevar_A_4) -> KeyMap[_coconut_typevar_A_4]:  #145 (line in Coconut source)
    """
    withoutConsuming :: Command m s t -> KeyCommand m s t
    -- any key at all, which is left to what's next
    """  #149 (line in Coconut source)
    return KeyMap(lambda _: Just((False, action)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutConsuming)  #145 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #153 (line in Coconut source)

def choiceCmd(choices: _coconut.typing.Sequence[KeyMap[_coconut_typevar_A_5]]) -> KeyMap[_coconut_typevar_A_5]:  #153 (line in Coconut source)
    """
    choiceCmd :: [KeyMap a] -> KeyMap a
    -- the first of them that has something for the key
    """  #157 (line in Coconut source)
    return KeyMap(lambda key: next(  #158 (line in Coconut source)
        (found for found in map(_coconut.operator.methodcaller("lookupKM", key), choices) if (isinstance)(found, Just)),  #159 (line in Coconut source)
        T.cast(Maybe[T.Any], Nothing())))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choiceCmd)  #153 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #164 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #164 (line in Coconut source)

def keyCommand(keys: KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_2], CmdM[_coconut_typevar_B_6]]]) -> (_coconut.typing.Callable[[_coconut_typevar_S_2], CmdM[_coconut_typevar_B_6]]):  #164 (line in Coconut source)
    """
    keyCommand :: KeyCommand m s t -> Command m s t
    -- wait for a key
    """  #168 (line in Coconut source)
    return lambda state: GetKey(keys.__fmap__(lambda command: command(state)))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyCommand)  #164 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def keyChoiceCmd(choices: _coconut.typing.Sequence[KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_3], CmdM[_coconut_typevar_B_7]]]]) -> (_coconut.typing.Callable[[_coconut_typevar_S_3], CmdM[_coconut_typevar_B_7]]):  #172 (line in Coconut source)
    """
    keyChoiceCmd :: [KeyCommand m s t] -> Command m s t
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(keyCommand)(choiceCmd(choices))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyChoiceCmd)  #172 (line in Coconut source)


_coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #179 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #179 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def doAfter(  #179 (line in Coconut source)
    keys: KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_4], CmdM[_coconut_typevar_B_8]]],  #180 (line in Coconut source)
    after: _coconut.typing.Callable[[_coconut_typevar_B_8], CmdM[_coconut_typevar_C_0]]  #181 (line in Coconut source)
    ) -> KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_4], CmdM[_coconut_typevar_C_0]]]:  #182 (line in Coconut source)
    """
    (>+>) :: Monad m => KeyCommand m s t -> Command m t u -> KeyCommand m s u
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(keys.__fmap__)(lambda command: (lambda state: command(state).__bind__(after)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doAfter)  #179 (line in Coconut source)


_coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def doBefore(  #189 (line in Coconut source)
    before: _coconut.typing.Callable[[_coconut_typevar_S_5], CmdM[_coconut_typevar_B_9]],  #190 (line in Coconut source)
    keys: KeyMap[_coconut.typing.Callable[[_coconut_typevar_B_9], CmdM[_coconut_typevar_C_1]]]  #191 (line in Coconut source)
    ) -> KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_5], CmdM[_coconut_typevar_C_1]]]:  #192 (line in Coconut source)
    """
    doBefore :: Monad m => Command m s t -> KeyCommand m t u -> KeyCommand m s u
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(keys.__fmap__)(lambda command: (lambda state: before(state).__bind__(command)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doBefore)  #189 (line in Coconut source)


_coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def try_(keys: KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_6], CmdM[_coconut_typevar_S_6]]]) -> (_coconut.typing.Callable[[_coconut_typevar_S_6], CmdM[_coconut_typevar_S_6]]):  #199 (line in Coconut source)
    """
    try :: Monad m => KeyCommand m s s -> Command m s s
    -- if the next key is one of these, do what it does
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd)([keys, withoutConsuming(Result)])  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #199 (line in Coconut source)


def effect(what: Effect) -> CmdM[None]:  #207 (line in Coconut source)
    """
    effect :: Effect -> CmdM m ()
    """  #210 (line in Coconut source)
    return DoEffect(what, Result(None))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(effect)  #207 (line in Coconut source)


_coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #214 (line in Coconut source)

def setState(state: _coconut_typevar_S_7) -> CmdM[_coconut_typevar_S_7]:  #214 (line in Coconut source)
    """
    setState :: (Monad m, LineState s) => Command m s s
    -- show the line
    """  #218 (line in Coconut source)
    return DoEffect(LineChange(_coconut_complex_partial(lineChars, {1: T.cast(LineState, state)}, 2, ())), Result(state))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setState)  #214 (line in Coconut source)


_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", infer_variance=True)  #222 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #222 (line in Coconut source)

def change(func: _coconut.typing.Callable[[_coconut_typevar_S_8], _coconut_typevar_B_10]) -> (_coconut.typing.Callable[[_coconut_typevar_S_8], CmdM[_coconut_typevar_B_10]]):  #222 (line in Coconut source)
    """
    change :: (LineState t, Monad m) => (s -> t) -> Command m s t
    """  #225 (line in Coconut source)
    return lambda state: setState(func(state))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(change)  #222 (line in Coconut source)


_coconut_typevar_S_9 = _coconut.typing.TypeVar("_coconut_typevar_S_9", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def changeFromChar(func: _coconut.typing.Callable[[str, _coconut_typevar_S_9], _coconut_typevar_B_11]) -> KeyMap[_coconut.typing.Callable[[_coconut_typevar_S_9], CmdM[_coconut_typevar_B_11]]]:  #229 (line in Coconut source)
    """
    changeFromChar :: (LineState t, Monad m) => (Char -> s -> t) -> KeyCommand m s t
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(useChar)(lambda c: change(partial(func, c)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changeFromChar)  #229 (line in Coconut source)


_coconut_typevar_S_10 = _coconut.typing.TypeVar("_coconut_typevar_S_10", infer_variance=True)  #236 (line in Coconut source)

def clearScreenCmd(state: _coconut_typevar_S_10) -> CmdM[_coconut_typevar_S_10]:  #236 (line in Coconut source)
    """
    clearScreenCmd :: Command m s s
    """  #239 (line in Coconut source)
    return DoEffect(ClearScreen(), Result(state))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clearScreenCmd)  #236 (line in Coconut source)


def finish(state: T.Any) -> CmdM[Maybe[str]]:  #243 (line in Coconut source)
    """
    finish :: (Monad m, Result s) => Command m s (Maybe String)
    """  #246 (line in Coconut source)
    return Result(Just(state.toResult()))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finish)  #243 (line in Coconut source)


def failCmd(state: T.Any) -> CmdM[Maybe[T.Any]]:  #250 (line in Coconut source)
    """
    failCmd :: Monad m => Command m s (Maybe a)
    """  #253 (line in Coconut source)
    return Result(Nothing())  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failCmd)  #250 (line in Coconut source)


_coconut_typevar_S_11 = _coconut.typing.TypeVar("_coconut_typevar_S_11", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def _shown_or_bell(state: _coconut_typevar_S_11, result: Maybe[_coconut_typevar_S_11]) -> CmdM[_coconut_typevar_S_11]:  #257 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(DoEffect(RingBell(), Result(state)), setState, result)  #258 (line in Coconut source)


# The editor's state, apart from the line:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_or_bell)  #257 (line in Coconut source)


class HistLog(_coconut.NamedTuple("HistLog", [("past", 'T.Tuple[Graphemes, ...]'), ("future", 'T.Tuple[Graphemes, ...]')])):  #264 (line in Coconut source)
    """
    data HistLog = HistLog {pastHistory, futureHistory :: [[Grapheme]]}
    -- the lines before the one that's shown (latest first), and after it
    """  #268 (line in Coconut source)


    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('past', 'future')  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        past: T.Tuple[Graphemes, ...]  #264 (line in Coconut source)
        future: T.Tuple[Graphemes, ...]  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (past, future,) = _coconut.data_field_getters(2)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    def __new__(cls, past: T.Tuple[Graphemes, ...]=(), future: T.Tuple[Graphemes, ...]=()):  #264 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (past, future))  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #264 (line in Coconut source)
        _field_defaults = {"past": __new__.__defaults__[0], "future": __new__.__defaults__[1]}  #264 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('past', 'future'))  #264 (line in Coconut source)

class Undo(_coconut.NamedTuple("Undo", [("past", 'T.Tuple[InsertMode, ...]'), ("future", 'T.Tuple[InsertMode, ...]')])):  #271 (line in Coconut source)
    """
    data Undo = Undo {pastUndo, futureRedo :: [InsertMode]}
    """  #277 (line in Coconut source)


    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('past', 'future')  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        past: T.Tuple[InsertMode, ...]  #271 (line in Coconut source)
        future: T.Tuple[InsertMode, ...]  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (past, future,) = _coconut.data_field_getters(2)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    def __new__(cls,  #271 (line in Coconut source)
        past: T.Tuple[InsertMode, ...]=(emptyIM,),  #272 (line in Coconut source)
        future: T.Tuple[InsertMode, ...]=()):  #273 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (past, future))  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #271 (line in Coconut source)
        _field_defaults = {"past": __new__.__defaults__[0], "future": __new__.__defaults__[1]}  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('past', 'future'))  #271 (line in Coconut source)

class Editor(_coconut.NamedTuple("Editor", [("prefs", 'Prefs'), ("size", '(_coconut.typing.Tuple[int, int])'), ("history", 'HistLog'), ("undo", 'Undo'), ("killRing", 'T.Tuple[Graphemes, ...]'), ("vi", 'T.Any')])):  #280 (line in Coconut source)
    """
    data Editor
    -- the state that commands can use: the size of the terminal is its
    --  width and height, and vi is what vi's commands remember
    """  #292 (line in Coconut source)


    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ('prefs', 'size', 'history', 'undo', 'killRing', 'vi')  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        prefs: Prefs  #280 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int])  #280 (line in Coconut source)
        history: HistLog  #280 (line in Coconut source)
        undo: Undo  #280 (line in Coconut source)
        killRing: T.Tuple[Graphemes, ...]  #280 (line in Coconut source)
        vi: T.Any  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefs, size, history, undo, killRing, vi,) = _coconut.data_field_getters(6)  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)
    def __new__(cls,  #280 (line in Coconut source)
        prefs: Prefs,  #281 (line in Coconut source)
        size: (_coconut.typing.Tuple[int, int]),  #282 (line in Coconut source)
        history: HistLog=HistLog(),  #283 (line in Coconut source)
        undo: Undo=Undo(),  #284 (line in Coconut source)
        killRing: T.Tuple[Graphemes, ...]=(),  #285 (line in Coconut source)
        vi: T.Any=None):  #286 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (prefs, size, history, undo, killRing, vi))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3]}  #280 (line in Coconut source)
        _field_defaults = {"history": __new__.__defaults__[0], "undo": __new__.__defaults__[1], "killRing": __new__.__defaults__[2], "vi": __new__.__defaults__[3]}  #280 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefs', 'size', 'history', 'undo', 'killRing', 'vi'))  #280 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #295 (line in Coconut source)

def gets(func: _coconut.typing.Callable[[Editor], _coconut_typevar_A_6]) -> CmdM[_coconut_typevar_A_6]:  #295 (line in Coconut source)
    """
    gets :: (Editor -> a) -> CmdM a
    """  #298 (line in Coconut source)
    return Edit(lambda editor: (Result(func(editor)), editor))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #295 (line in Coconut source)


def modify(func: _coconut.typing.Callable[[Editor], Editor]) -> CmdM[None]:  #302 (line in Coconut source)
    """
    modify :: (Editor -> Editor) -> CmdM ()
    """  #305 (line in Coconut source)
    return Edit(lambda editor: (Result(None), func(editor)))  #306 (line in Coconut source)


# Undoing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #302 (line in Coconut source)


def _saved(im: InsertMode, undo: Undo) -> Undo:  #312 (line in Coconut source)
    return (undo if undo.past[:1] == (im,) else Undo((im, *undo.past), ()))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_saved)  #312 (line in Coconut source)


_coconut_typevar_S_12 = _coconut.typing.TypeVar("_coconut_typevar_S_12", infer_variance=True)  #317 (line in Coconut source)

def saveForUndo(state: _coconut_typevar_S_12) -> CmdM[_coconut_typevar_S_12]:  #317 (line in Coconut source)
    """
    saveForUndo :: (Save s, MonadState Undo m) => Command m s s
    """  #320 (line in Coconut source)
    return Edit(lambda editor: (  #321 (line in Coconut source)
        Result(state),  #322 (line in Coconut source)
        editor._replace(undo=_saved(T.cast(T.Any, state).save(), editor.undo))))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saveForUndo)  #317 (line in Coconut source)


if TYPE_CHECKING:  #327 (line in Coconut source)
    def _undone(state: T.Any, editor: Editor) -> (_coconut.typing.Tuple[CmdM[T.Any], Editor]):  #327 (line in Coconut source)

        if _coconut.isinstance(editor, Editor) and _coconut.isinstance(editor.undo, Undo) and _coconut.isinstance(editor.undo.past, _coconut.abc.Sequence) and not _coconut.isinstance(editor.undo.past, (_coconut.str, _coconut.bytes)) and _coconut.len(editor.undo.past) >= 1 and _coconut.bool():  #329 (line in Coconut source)
            last = editor.undo.past[0]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            past = _coconut.list(editor.undo.  #329 (line in Coconut source)
                past)[1:]  #331 (line in Coconut source)
            future = editor.undo.future  #329 (line in Coconut source)
            _coconut_case_editor_0 = editor  #330 (line in Coconut source)
            return (setState(state.restore(last)),  #330 (line in Coconut source)
                _coconut_case_editor_0._replace(undo=Undo(tuple(past), (state.save(), *future))))  #331 (line in Coconut source)
        return (setState(state), editor)  #333 (line in Coconut source)


else:  #327 (line in Coconut source)
    @_coconut_match_params('0 state, editor', {"state": 'T.Any', "editor": 'Editor', "return": '(_coconut.typing.Tuple[CmdM[T.Any], Editor])'})  #327 (line in Coconut source)
    def _undone(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #327 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #327 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #327 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #327 (line in Coconut source)
        if not _coconut_match_check_2:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("editor" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #329 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("editor")  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Editor):  #329 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_20  #329 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_21  #329 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, Editor, 'Editor', 0, ('undo',), dubstar=True)  #329 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #329 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_21, 'undo', _coconut_sentinel)  #329 (line in Coconut source)
                        if (_coconut_match_temp_23 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_23, Undo)):  #329 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Undo and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, Undo, 'Undo', 2)  #329 (line in Coconut source)
                            if _coconut_match_temp_24 is not None:  #329 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_temp_24[0]  #329 (line in Coconut source)
                                _coconut_match_set_name_future = _coconut_match_temp_24[1]  #329 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_25) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0)):  #329 (line in Coconut source)
                                    _coconut_match_temp_26 = _coconut.list(_coconut_match_temp_25) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_25) is not _coconut.list else _coconut_match_temp_25  #329 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_26) >= 1:  #329 (line in Coconut source)
                                        _coconut_match_set_name_last = _coconut_match_temp_26[0]  #329 (line in Coconut source)
                                        _coconut_match_temp_27 = _coconut_match_temp_26[1:]  #329 (line in Coconut source)
                                        _coconut_match_set_name_past = _coconut_match_temp_27  #329 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                                            _coconut_match_check_2 = True  #329 (line in Coconut source)
            if _coconut_match_check_2:  #329 (line in Coconut source)
                state = _coconut_match_set_name_state  #329 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #329 (line in Coconut source)
                last = _coconut_match_set_name_last  #329 (line in Coconut source)
                past = _coconut_match_set_name_past  #329 (line in Coconut source)
                future = _coconut_match_set_name_future  #329 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types))):  #329 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(state, Editor(undo=Undo((last, *past), future), **_) as editor)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)

                return (setState(state.restore(last)),  #330 (line in Coconut source)
                    editor._replace(undo=Undo(tuple(past), (state.save(), *future))))  #331 (line in Coconut source)

        if not _coconut_match_check_2:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("editor" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #333 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("editor")  #333 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_28  #333 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_match_temp_29  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_2 = True  #333 (line in Coconut source)
            if _coconut_match_check_2:  #333 (line in Coconut source)
                state = _coconut_match_set_name_state  #333 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #333 (line in Coconut source)

                return (setState(state), editor)  #333 (line in Coconut source)



        if _coconut_match_check_2 is False:  #327 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _undone', _coconut_match_args, _coconut_match_kwargs)  #327 (line in Coconut source)




if TYPE_CHECKING:  #336 (line in Coconut source)
    def _redone(state: T.Any, editor: Editor) -> (_coconut.typing.Tuple[CmdM[T.Any], Editor]):  #336 (line in Coconut source)

        if _coconut.isinstance(editor, Editor) and _coconut.isinstance(editor.undo, Undo) and _coconut.isinstance(editor.undo.future, _coconut.abc.Sequence) and not _coconut.isinstance(editor.undo.future, (_coconut.str, _coconut.bytes)) and _coconut.len(editor.undo.future) >= 1 and _coconut.bool():  #338 (line in Coconut source)
            past = editor.undo.past  #338 (line in Coconut source)
            following = editor.undo.future[0]  # pyright: ignore[reportGeneralTypeIssues]  #338 (line in Coconut source)
            future = _coconut.list(editor.undo.  #338 (line in Coconut source)
                future)[1:]  #340 (line in Coconut source)
            _coconut_case_editor_1 = editor  #339 (line in Coconut source)
            return (setState(state.restore(following)),  #339 (line in Coconut source)
                _coconut_case_editor_1._replace(undo=Undo((state.save(), *past), tuple(future))))  #340 (line in Coconut source)
        return (setState(state), editor)  #342 (line in Coconut source)


else:  #336 (line in Coconut source)
    @_coconut_match_params('0 state, editor', {"state": 'T.Any', "editor": 'Editor', "return": '(_coconut.typing.Tuple[CmdM[T.Any], Editor])'})  #336 (line in Coconut source)
    def _redone(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #336 (line in Coconut source)
        if not _coconut_match_check_3:  #338 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #338 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("editor" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #338 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("editor")  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Editor):  #338 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_30  #338 (line in Coconut source)
                    _coconut_match_set_name_editor = _coconut_match_temp_31  #338 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, Editor, 'Editor', 0, ('undo',), dubstar=True)  #338 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #338 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut.getattr(_coconut_match_temp_31, 'undo', _coconut_sentinel)  #338 (line in Coconut source)
                        if (_coconut_match_temp_33 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_33, Undo)):  #338 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Undo and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, Undo, 'Undo', 2)  #338 (line in Coconut source)
                            if _coconut_match_temp_34 is not None:  #338 (line in Coconut source)
                                _coconut_match_set_name_past = _coconut_match_temp_34[0]  #338 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_temp_34[1]  #338 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_35) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0)):  #338 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut.list(_coconut_match_temp_35) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_35) is not _coconut.list else _coconut_match_temp_35  #338 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_36) >= 1:  #338 (line in Coconut source)
                                        _coconut_match_set_name_following = _coconut_match_temp_36[0]  #338 (line in Coconut source)
                                        _coconut_match_temp_37 = _coconut_match_temp_36[1:]  #338 (line in Coconut source)
                                        _coconut_match_set_name_future = _coconut_match_temp_37  #338 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                                            _coconut_match_check_3 = True  #338 (line in Coconut source)
            if _coconut_match_check_3:  #338 (line in Coconut source)
                state = _coconut_match_set_name_state  #338 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #338 (line in Coconut source)
                past = _coconut_match_set_name_past  #338 (line in Coconut source)
                following = _coconut_match_set_name_following  #338 (line in Coconut source)
                future = _coconut_match_set_name_future  #338 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types))):  #338 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(state, Editor(undo=Undo(past, (following, *future)), **_) as editor)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #338 (line in Coconut source)

                return (setState(state.restore(following)),  #339 (line in Coconut source)
                    editor._replace(undo=Undo((state.save(), *past), tuple(future))))  #340 (line in Coconut source)

        if not _coconut_match_check_3:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("editor" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("state")  #342 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("editor")  #342 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_38  #342 (line in Coconut source)
                _coconut_match_set_name_editor = _coconut_match_temp_39  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_3 = True  #342 (line in Coconut source)
            if _coconut_match_check_3:  #342 (line in Coconut source)
                state = _coconut_match_set_name_state  #342 (line in Coconut source)
                editor = _coconut_match_set_name_editor  #342 (line in Coconut source)

                return (setState(state), editor)  #342 (line in Coconut source)



        if _coconut_match_check_3 is False:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _redone', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)




_coconut_typevar_S_13 = _coconut.typing.TypeVar("_coconut_typevar_S_13", infer_variance=True)  #345 (line in Coconut source)

def commandUndo(state: _coconut_typevar_S_13) -> CmdM[_coconut_typevar_S_13]:  #345 (line in Coconut source)
    """
    commandUndo :: (MonadState Undo m, Save s) => Command m s s
    """  #348 (line in Coconut source)
    return Edit(_coconut_partial(_undone, T.cast(T.Any, state)))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandUndo)  #345 (line in Coconut source)


_coconut_typevar_S_14 = _coconut.typing.TypeVar("_coconut_typevar_S_14", infer_variance=True)  #352 (line in Coconut source)

def commandRedo(state: _coconut_typevar_S_14) -> CmdM[_coconut_typevar_S_14]:  #352 (line in Coconut source)
    """
    commandRedo :: (MonadState Undo m, Save s) => Command m s s
    """  #355 (line in Coconut source)
    return Edit(_coconut_partial(_redone, T.cast(T.Any, state)))  #356 (line in Coconut source)


# Killing (cutting) and pasting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandRedo)  #352 (line in Coconut source)


def _between(im: InsertMode, moved: InsertMode) -> (_coconut.typing.Tuple[Graphemes, InsertMode]):  #362 (line in Coconut source)
    n, m = len(im.before), len(moved.before)  #363 (line in Coconut source)
    return (im.after[:m - n], InsertMode(im.before, moved.after)) if m >= n else (  #364 (line in Coconut source)
        moved.after[:n - m], InsertMode(moved.before, im.after))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #362 (line in Coconut source)


class _coconut_union_KillHelper(_coconut.union_base):  #369 (line in Coconut source)
    """
    data KillHelper = SimpleMove (InsertMode -> InsertMode) | GenericKill (InsertMode -> ([Grapheme], InsertMode))
    -- kill what's between the cursor and where a function moves it (as many
    --  times as a command's argument says), or what a function removes
    """  #374 (line in Coconut source)
    __slots__ = ()  #369 (line in Coconut source)
    if TYPE_CHECKING:  #369 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SimpleMove], _coconut.typing.Type[GenericKill]], ...]]'  #369 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_KillHelper]]'  #369 (line in Coconut source)
    else:  #369 (line in Coconut source)
        _coconut_union_variants = ('SimpleMove', 'GenericKill')  #369 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_KillHelper = _coconut.class_named(_coconut_py_str('KillHelper'))(_coconut_union_KillHelper)  #369 (line in Coconut source)
class SimpleMove(_coconut_union_KillHelper, _coconut.NamedTuple("SimpleMove", [("move", '_coconut.typing.Callable[[InsertMode], InsertMode]')]), _coconut.union_variant):  #375 (line in Coconut source)
    __slots__ = ()  #375 (line in Coconut source)
    _coconut_is_data = True  #375 (line in Coconut source)
    __match_args__ = ('move',)  #375 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #375 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #375 (line in Coconut source)
    def __eq__(self, other):  #375 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #375 (line in Coconut source)
    def __hash__(self):  #375 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #375 (line in Coconut source)
    if not TYPE_CHECKING:  #375 (line in Coconut source)
        move: _coconut.typing.Callable[[InsertMode], InsertMode]  #375 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #375 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #375 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #375 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #375 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #375 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (move,) = _coconut.data_field_getters(1)  #375 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #375 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('move',))  #375 (line in Coconut source)
class GenericKill(_coconut_union_KillHelper, _coconut.NamedTuple("GenericKill", [("kill", '_coconut.typing.Callable[[InsertMode], (_coconut.typing.Tuple[Graphemes, InsertMode])]')]), _coconut.union_variant):  #376 (line in Coconut source)
    __slots__ = ()  #376 (line in Coconut source)
    _coconut_is_data = True  #376 (line in Coconut source)
    __match_args__ = ('kill',)  #376 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #376 (line in Coconut source)
    def __eq__(self, other):  #376 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #376 (line in Coconut source)
    def __hash__(self):  #376 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #376 (line in Coconut source)
    if not TYPE_CHECKING:  #376 (line in Coconut source)
        kill: _coconut.typing.Callable[[InsertMode], (_coconut.typing.Tuple[Graphemes, InsertMode])]  #376 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #376 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #376 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #376 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #376 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #376 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kill,) = _coconut.data_field_getters(1)  #376 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #376 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kill',))  #376 (line in Coconut source)


if TYPE_CHECKING:  #369 (line in Coconut source)
    KillHelper: _coconut.typing.TypeAlias = SimpleMove | GenericKill  #369 (line in Coconut source)
else:  #369 (line in Coconut source)
    _coconut_union_KillHelper.__union_variants__ = (SimpleMove, GenericKill)  #369 (line in Coconut source)
    _coconut_union_KillHelper.__union__ = _coconut_union_KillHelper  #369 (line in Coconut source)
    KillHelper = _coconut_union_KillHelper  #369 (line in Coconut source)

if TYPE_CHECKING:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def applyArgHelper(helper: KillHelper, state: ArgMode[InsertMode]) -> (_coconut.typing.Tuple[Graphemes, InsertMode]):  #379 (line in Coconut source)
        """
    applyArgHelper :: KillHelper -> ArgMode InsertMode -> ([Grapheme], InsertMode)
    """  #379 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #379 (line in Coconut source)
            if _coconut.isinstance(helper, SimpleMove) or _coconut.isinstance(helper, GenericKill):  #379 (line in Coconut source)
                pass  #379 (line in Coconut source)
            else:  #379 (line in Coconut source)
                _coconut.match_must_be_total(helper)  #379 (line in Coconut source)
        if _coconut.isinstance(helper, SimpleMove):  #384 (line in Coconut source)
            move = helper.move  #384 (line in Coconut source)
            return _between(state.argState, applyArg(move, state))  #384 (line in Coconut source)
        if _coconut.isinstance(helper, GenericKill):  #385 (line in Coconut source)
            kill = helper.kill  #385 (line in Coconut source)
            return kill(state.argState)  #385 (line in Coconut source)


        #: killAll :: KillHelper
        raise _coconut.NotImplementedError  #379 (line in Coconut source)
else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('1 helper, state', {"helper": 'KillHelper', "state": 'ArgMode[InsertMode]', "return": '(_coconut.typing.Tuple[Graphemes, InsertMode])'})  #379 (line in Coconut source)
    def applyArgHelper(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)
        """
    applyArgHelper :: KillHelper -> ArgMode InsertMode -> ([Grapheme], InsertMode)
    """  #379 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #379 (line in Coconut source)
        if not _coconut_match_check_4:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #384 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #384 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, SimpleMove):  #384 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is SimpleMove and _coconut.len(_coconut_match_temp_40) == 1 else _coconut_match_data_fields(_coconut_match_temp_40, SimpleMove, 'SimpleMove', 1)  #384 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_41  #384 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #384 (line in Coconut source)
                        _coconut_match_set_name_move = _coconut_match_temp_42[0]  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_4 = True  #384 (line in Coconut source)
            if _coconut_match_check_4:  #384 (line in Coconut source)
                move = _coconut_match_set_name_move  #384 (line in Coconut source)
                state = _coconut_match_set_name_state  #384 (line in Coconut source)

                return _coconut_tail_call_of(_between)(state.argState, applyArg(move, state))  #384 (line in Coconut source)

        if not _coconut_match_check_4:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #385 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #385 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #385 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, GenericKill):  #385 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is GenericKill and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, GenericKill, 'GenericKill', 1)  #385 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_44  #385 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #385 (line in Coconut source)
                        _coconut_match_set_name_kill = _coconut_match_temp_45[0]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_4 = True  #385 (line in Coconut source)
            if _coconut_match_check_4:  #385 (line in Coconut source)
                kill = _coconut_match_set_name_kill  #385 (line in Coconut source)
                state = _coconut_match_set_name_state  #385 (line in Coconut source)

                return _coconut_tail_call_of(kill)(state.argState)  #385 (line in Coconut source)




        if _coconut_match_check_4 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyArgHelper', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)




killAll = GenericKill(lambda im: (im.before + im.after, emptyIM))  #389 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def push(killed: Graphemes) -> CmdM[None]:  #392 (line in Coconut source)
    """
    push :: [Grapheme] -> CmdM ()
    -- puts it in the kill ring
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(modify)(lambda editor: editor._replace(killRing=(killed, *editor.killRing)))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #392 (line in Coconut source)


_coconut_typevar_S_15 = _coconut.typing.TypeVar("_coconut_typevar_S_15", infer_variance=True)  #400 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def _kill(helper: KillHelper, state: _coconut_typevar_S_15) -> CmdM[_coconut_typevar_S_15]:  #400 (line in Coconut source)
    saver = T.cast(T.Any, state)  #401 (line in Coconut source)
    killed, im = applyArgHelper(helper, ArgMode(1, saver.save()))  #402 (line in Coconut source)
    return _coconut_tail_call_of(push(killed).__bind__)(lambda _: setState(saver.restore(im)))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kill)  #400 (line in Coconut source)


_coconut_typevar_S_16 = _coconut.typing.TypeVar("_coconut_typevar_S_16", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def killFromHelper(helper: KillHelper) -> (_coconut.typing.Callable[[_coconut_typevar_S_16], CmdM[_coconut_typevar_S_16]]):  #406 (line in Coconut source)
    """
    killFromHelper :: (MonadState KillRing m, MonadState Undo m, Save s) => KillHelper -> Command m s s
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3e_U3d_U3e))(saveForUndo, _coconut_partial(_kill, helper))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(killFromHelper)  #406 (line in Coconut source)


_coconut_typevar_S_17 = _coconut.typing.TypeVar("_coconut_typevar_S_17", infer_variance=True)  #413 (line in Coconut source)

def pasteCommand(paste: _coconut.typing.Callable[[Graphemes, _coconut_typevar_S_17], _coconut_typevar_S_17]) -> (_coconut.typing.Callable[[ArgMode[_coconut_typevar_S_17]], CmdM[_coconut_typevar_S_17]]):  #413 (line in Coconut source)
    """
    pasteCommand :: (Save s, MonadState KillRing m, MonadState Undo m)
        => ([Grapheme] -> s -> s) -> Command m (ArgMode s) s
    """  #417 (line in Coconut source)

    @_coconut_tco  #419 (line in Coconut source)
    def pasted(state: ArgMode[_coconut_typevar_S_17], ring: T.Tuple[Graphemes, ...]) -> CmdM[_coconut_typevar_S_17]:  #419 (line in Coconut source)
        if ring:  #422 (line in Coconut source)
            return _coconut_tail_call_of(saveForUndo(state.argState).__bind__)(  #420 (line in Coconut source)
                lambda _: setState(applyArg(partial(paste, ring[0]), state)))  #421 (line in Coconut source)
        return Result(state.argState)  #422 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasted, None, lambda: {"ArgMode": lambda: ArgMode, "_coconut_typevar_S_17": lambda: _coconut_typevar_S_17, "T": lambda: T, "Graphemes": lambda: Graphemes, "CmdM": lambda: CmdM})  #419 (line in Coconut source)


    return lambda state: gets(((lambda _coconut_obj: _coconut_obj.killRing) if TYPE_CHECKING else _coconut.operator.attrgetter("killRing"))).__bind__(lambda ring: pasted(state, ring))  #424 (line in Coconut source)


# History:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteCommand)  #413 (line in Coconut source)


if TYPE_CHECKING:  #430 (line in Coconut source)
    Direction = _coconut.TypeAliasType("Direction", 'Ordering')  # type: _coconut.typing.TypeAlias  #430 (line in Coconut source)
else:  #430 (line in Coconut source)
    Direction = _coconut_type_alias('Direction', 'Ordering', _coconut.globals())  #430 (line in Coconut source)



def histLog(lines: _coconut.typing.Iterable[str]) -> HistLog:  #433 (line in Coconut source)
    """
    histLog :: History -> HistLog
    """  #436 (line in Coconut source)
    return HistLog(tuple(map(stringToGraphemes, lines)))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histLog)  #433 (line in Coconut source)


def _reversed(log: HistLog) -> HistLog:  #440 (line in Coconut source)
    return HistLog(log.future, log.past)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #440 (line in Coconut source)


if TYPE_CHECKING:  #443 (line in Coconut source)
    @_coconut_tco  #443 (line in Coconut source)
    def _previous(state: (_coconut.typing.Tuple[Graphemes, HistLog])) -> Maybe[(_coconut.typing.Tuple[Graphemes, HistLog])]:  #443 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #445 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and _coconut.len(state) == 2 and _coconut.bool():  #445 (line in Coconut source)
            _coconut_case_item_1 = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #445 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, HistLog)  #445 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1.past, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1.past, (_coconut.str, _coconut.bytes))  #445 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1.past) == 0  #445 (line in Coconut source)
            return Nothing()  #445 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #446 (line in Coconut source)
        _coconut_case_item_2 = state  #446 (line in Coconut source)
        if _coconut.bool():  #446 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #446 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #446 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #446 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, HistLog)  #446 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3.past, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3.past, (_coconut.str, _coconut.bytes))  #446 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3.past) >= 1  #446 (line in Coconut source)
            line = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #446 (line in Coconut source)
            last = _coconut_case_item_3.past[0]  # pyright: ignore[reportGeneralTypeIssues]  #446 (line in Coconut source)
            past = _coconut.list(_coconut_case_item_3.past)[1:]  #446 (line in Coconut source)
            future = _coconut_case_item_3.future  #446 (line in Coconut source)
            return Just(  #446 (line in Coconut source)
                (last, HistLog(tuple(past), (line, *future))))  #447 (line in Coconut source)


        raise _coconut.NotImplementedError  #443 (line in Coconut source)
else:  #443 (line in Coconut source)
    @_coconut_tco  #443 (line in Coconut source)
    @_coconut_match_params('1 state', {"state": '(_coconut.typing.Tuple[Graphemes, HistLog])', "return": 'Maybe[(_coconut.typing.Tuple[Graphemes, HistLog])]'})  #443 (line in Coconut source)
    def _previous(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #443 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #443 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #443 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #443 (line in Coconut source)
        if not _coconut_match_check_5:  #445 (line in Coconut source)
            if not TYPE_CHECKING:  #445 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #445 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #445 (line in Coconut source)
                if _coconut_match_args_len == 1:  #445 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0]  #445 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_46, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_46) == 2):  #445 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_46[1]  #445 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_47, HistLog):  #445 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is HistLog and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, HistLog, 'HistLog', 2)  #445 (line in Coconut source)
                            if _coconut_match_temp_48 is not None:  #445 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_temp_48[0]  #445 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 0):  #445 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #445 (line in Coconut source)
                                        _coconut_match_check_5 = True  #445 (line in Coconut source)
                if _coconut_match_check_5:  #445 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #445 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, HistLog((), _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #445 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #445 (line in Coconut source)

        if not _coconut_match_check_5:  #446 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #446 (line in Coconut source)
                if _coconut_match_args_len == 1:  #446 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #446 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_50, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_50) == 2):  #446 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_50[0]  #446 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_50[1]  #446 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_51, HistLog):  #446 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is HistLog and _coconut.len(_coconut_match_temp_51) == 2 else _coconut_match_data_fields(_coconut_match_temp_51, HistLog, 'HistLog', 2)  #446 (line in Coconut source)
                            if _coconut_match_temp_52 is not None:  #446 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_match_temp_52[0]  #446 (line in Coconut source)
                                _coconut_match_set_name_future = _coconut_match_temp_52[1]  #446 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_53) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0)):  #446 (line in Coconut source)
                                    _coconut_match_temp_54 = _coconut.list(_coconut_match_temp_53) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_53) is not _coconut.list else _coconut_match_temp_53  #446 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_54) >= 1:  #446 (line in Coconut source)
                                        _coconut_match_set_name_last = _coconut_match_temp_54[0]  #446 (line in Coconut source)
                                        _coconut_match_temp_55 = _coconut_match_temp_54[1:]  #446 (line in Coconut source)
                                        _coconut_match_set_name_past = _coconut_match_temp_55  #446 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #446 (line in Coconut source)
                                            _coconut_match_check_5 = True  #446 (line in Coconut source)
                if _coconut_match_check_5:  #446 (line in Coconut source)
                    line = _coconut_match_set_name_line  #446 (line in Coconut source)
                    last = _coconut_match_set_name_last  #446 (line in Coconut source)
                    past = _coconut_match_set_name_past  #446 (line in Coconut source)
                    future = _coconut_match_set_name_future  #446 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types))):  #446 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((line, HistLog((last, *past), future)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #446 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(  #446 (line in Coconut source)
                        (last, HistLog(tuple(past), (line, *future))))  #447 (line in Coconut source)



        if _coconut_match_check_5 is False:  #443 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _previous', _coconut_match_args, _coconut_match_kwargs)  #443 (line in Coconut source)




def _all_previous(line: Graphemes, log: HistLog) -> T.Iterator[(_coconut.typing.Tuple[Graphemes, HistLog])]:  #451 (line in Coconut source)
    """The lines before one, each with the log for when it's shown."""  #452 (line in Coconut source)
    _coconut_match_to_0 = _previous((line, log))  #453 (line in Coconut source)
    _coconut_match_check_6 = False  #453 (line in Coconut source)
    if TYPE_CHECKING:  #453 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #453 (line in Coconut source)
        found = _coconut.unmatched  #453 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #453 (line in Coconut source)
        _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #453 (line in Coconut source)
        if _coconut_match_temp_56 is not None:  #453 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_56[0]  #453 (line in Coconut source)
            _coconut_match_check_6 = True  #453 (line in Coconut source)
    if _coconut_match_check_6:  #453 (line in Coconut source)
        found = _coconut_match_set_name_found  #453 (line in Coconut source)
    if _coconut_match_check_6:  #453 (line in Coconut source)
        yield found  #454 (line in Coconut source)
        yield from _all_previous(*found)  #455 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_previous)  #451 (line in Coconut source)


_coconut_typevar_S_18 = _coconut.typing.TypeVar("_coconut_typevar_S_18", infer_variance=True)  #458 (line in Coconut source)

def _in_history(  #458 (line in Coconut source)
    forward: bool,  #459 (line in Coconut source)
    state: _coconut_typevar_S_18,  #460 (line in Coconut source)
    find: _coconut.typing.Callable[[Graphemes, HistLog], Maybe[(_coconut.typing.Tuple[_coconut_typevar_S_18, HistLog])]]  #461 (line in Coconut source)
    ) -> CmdM[Maybe[_coconut_typevar_S_18]]:  #462 (line in Coconut source)
    """Look through the history, backwards or forwards, from the line that's shown."""  #463 (line in Coconut source)

    def look(editor: Editor) -> (_coconut.typing.Tuple[CmdM[Maybe[_coconut_typevar_S_18]], Editor]):  #465 (line in Coconut source)
        turn = _reversed if forward else ident  #466 (line in Coconut source)
        _coconut_case_match_to_0 = find(listSave(state), turn(editor.history))  #467 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #468 (line in Coconut source)
        if TYPE_CHECKING:  #468 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #468 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #468 (line in Coconut source)
            _coconut_match_set_name_log = _coconut.unmatched  #468 (line in Coconut source)
            found = _coconut.unmatched  #468 (line in Coconut source)
            log = _coconut.unmatched  #468 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #468 (line in Coconut source)
            _coconut_match_temp_57 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #468 (line in Coconut source)
            if _coconut_match_temp_57 is not None:  #468 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_temp_57[0]  #468 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_58) == 2):  #468 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_58[0]  #468 (line in Coconut source)
                    _coconut_match_set_name_log = _coconut_match_temp_58[1]  #468 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #468 (line in Coconut source)
        if _coconut_case_match_check_0:  #468 (line in Coconut source)
            found = _coconut_match_set_name_found  #468 (line in Coconut source)
            log = _coconut_match_set_name_log  #468 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #468 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((found, log))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #468 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #468 (line in Coconut source)
            return (Result(Just(found)), editor._replace(history=turn(log)))  #469 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #471 (line in Coconut source)
            if TYPE_CHECKING:  #471 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #471 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #471 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #471 (line in Coconut source)
                if _coconut_match_temp_59 is not None:  #471 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #471 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #471 (line in Coconut source)
                return (Result(Nothing()), editor)  #471 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #467 (line in Coconut source)
            if TYPE_CHECKING:  #467 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #467 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #467 (line in Coconut source)
                    _coconut.match_already_handled()  #467 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #467 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #467 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #467 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #467 (line in Coconut source)
                        _coconut.match_already_handled()  #467 (line in Coconut source)
                    else:  #467 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #467 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #467 (line in Coconut source)
                else:  #467 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #467 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #467 (line in Coconut source)

        raise _coconut_MatchError('match find(listSave(state), turn(editor.history)):', _coconut_case_match_to_0)  #467 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(look, None, lambda: {"Editor": lambda: Editor, "_coconut": lambda: _coconut, "CmdM": lambda: CmdM, "Maybe": lambda: Maybe, "_coconut_typevar_S_18": lambda: _coconut_typevar_S_18})  #465 (line in Coconut source)


    return Edit(look)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_history)  #458 (line in Coconut source)


_coconut_typevar_S_19 = _coconut.typing.TypeVar("_coconut_typevar_S_19", infer_variance=True)  #476 (line in Coconut source)

@_coconut_tco  #477 (line in Coconut source)
def _step(forward: bool, all_the_way: bool, state: _coconut_typevar_S_19) -> CmdM[_coconut_typevar_S_19]:  #476 (line in Coconut source)
    @_coconut_tco  #477 (line in Coconut source)
    def find(line: Graphemes, log: HistLog) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_S_19, HistLog])]:  #477 (line in Coconut source)
        *_, (found, new) = [  #478 (line in Coconut source)
            (line, log), *_coconut_iter_getitem(_all_previous(line, log), _coconut.slice(None, None if all_the_way else 1))]  #479 (line in Coconut source)
        return _coconut_tail_call_of(Just)((listRestore(state, found), new))  #481 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(find, None, lambda: {"Graphemes": lambda: Graphemes, "HistLog": lambda: HistLog, "Maybe": lambda: Maybe, "_coconut": lambda: _coconut, "_coconut_typevar_S_19": lambda: _coconut_typevar_S_19})  #477 (line in Coconut source)


    return _coconut_tail_call_of(_in_history(forward, state, find).__bind__)(  #483 (line in Coconut source)
        lambda found: maybe(Result(state), setState, found))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #476 (line in Coconut source)


_coconut_typevar_S_20 = _coconut.typing.TypeVar("_coconut_typevar_S_20", infer_variance=True)  #488 (line in Coconut source)

@_coconut_tco  #491 (line in Coconut source)
def historyBack(state: _coconut_typevar_S_20) -> CmdM[_coconut_typevar_S_20]:  #488 (line in Coconut source)
    """
    historyBack :: (Save s, MonadState HistLog m) => Command m s s
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(_step)(False, False, state)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyBack)  #488 (line in Coconut source)


_coconut_typevar_S_21 = _coconut.typing.TypeVar("_coconut_typevar_S_21", infer_variance=True)  #495 (line in Coconut source)

@_coconut_tco  #498 (line in Coconut source)
def historyForward(state: _coconut_typevar_S_21) -> CmdM[_coconut_typevar_S_21]:  #495 (line in Coconut source)
    """
    historyForward :: (Save s, MonadState HistLog m) => Command m s s
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(_step)(True, False, state)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyForward)  #495 (line in Coconut source)


_coconut_typevar_S_22 = _coconut.typing.TypeVar("_coconut_typevar_S_22", infer_variance=True)  #502 (line in Coconut source)

@_coconut_tco  #505 (line in Coconut source)
def historyStart(state: _coconut_typevar_S_22) -> CmdM[_coconut_typevar_S_22]:  #502 (line in Coconut source)
    """
    historyStart :: (Save s, MonadState HistLog m) => Command m s s
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(_step)(False, True, state)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyStart)  #502 (line in Coconut source)


_coconut_typevar_S_23 = _coconut.typing.TypeVar("_coconut_typevar_S_23", infer_variance=True)  #509 (line in Coconut source)

@_coconut_tco  #512 (line in Coconut source)
def historyEnd(state: _coconut_typevar_S_23) -> CmdM[_coconut_typevar_S_23]:  #509 (line in Coconut source)
    """
    historyEnd :: (Save s, MonadState HistLog m) => Command m s s
    """  #512 (line in Coconut source)
    return _coconut_tail_call_of(_step)(True, True, state)  #513 (line in Coconut source)


# Searching it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyEnd)  #509 (line in Coconut source)


class SearchMode(_coconut.NamedTuple("SearchMode", [("searchTerm", 'Graphemes'), ("foundHistory", 'InsertMode'), ("forward", 'bool')])):  #519 (line in Coconut source)
    """
    data SearchMode = SearchMode {searchTerm :: [Grapheme], foundHistory :: InsertMode, direction :: Direction}
    """  #522 (line in Coconut source)

    __slots__ = ()  #519 (line in Coconut source)
    _coconut_is_data = True  #519 (line in Coconut source)
    __match_args__ = ('searchTerm', 'foundHistory', 'forward')  #519 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #519 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #519 (line in Coconut source)
    def __eq__(self, other):  #519 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #519 (line in Coconut source)
    def __hash__(self):  #519 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #519 (line in Coconut source)
    if not TYPE_CHECKING:  #519 (line in Coconut source)
        searchTerm: Graphemes  #519 (line in Coconut source)
        foundHistory: InsertMode  #519 (line in Coconut source)
        forward: bool  #519 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #519 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #519 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #519 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #519 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #519 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (searchTerm, foundHistory, forward,) = _coconut.data_field_getters(3)  #519 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #519 (line in Coconut source)

    @_coconut_tco  #524 (line in Coconut source)
    def beforeCursor(  #524 (line in Coconut source)
        self,  #525 (line in Coconut source)
        prefix: Prefix  #526 (line in Coconut source)
        ) -> Graphemes:  #527 (line in Coconut source)
        return _coconut_tail_call_of(self.foundHistory.beforeCursor)((  #527 (line in Coconut source)
            *("(i-search)`" if self.forward else "(reverse-i-search)`"),  #528 (line in Coconut source)
            *self.searchTerm,  #529 (line in Coconut source)
            *"': "))  #530 (line in Coconut source)


    @_coconut_tco  #533 (line in Coconut source)
    def afterCursor(self) -> Graphemes:  #533 (line in Coconut source)
        return _coconut_tail_call_of(self.foundHistory.afterCursor)()  #533 (line in Coconut source)


    def save(self) -> InsertMode:  #535 (line in Coconut source)
        return self.foundHistory  #535 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('searchTerm', 'foundHistory', 'forward'))  #535 (line in Coconut source)

def _find_in_line(term: Graphemes, line: Graphemes) -> Maybe[InsertMode]:  #538 (line in Coconut source)
    return next((  #538 (line in Coconut source)
            Just(InsertMode(line[:i], line[i:]))  #540 (line in Coconut source)
            for i in range(len(line))  #541 (line in Coconut source)
            if line[i:i + len(term)] == term),  #542 (line in Coconut source)
        Nothing())  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find_in_line)  #538 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def searchHistories(use_current: bool, search: SearchMode) -> CmdM[Maybe[SearchMode]]:  #548 (line in Coconut source)
    """
    doSearch :: MonadState HistLog m => Bool -> SearchMode -> m (Either Effect SearchMode)
    -- the first line that has the term in it, after (or, if use_current,
    --  including) the one that's shown
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(_in_history)(search.forward, search, lambda line, log: next((  #554 (line in Coconut source)
            Just((search._replace(foundHistory=found.x), new))  #556 (line in Coconut source)
            for before, new in (_coconut.itertools.chain.from_iterable(_coconut_func() for _coconut_func in (lambda: [(line, log),] * use_current, lambda: _all_previous(line, log))))  #557 (line in Coconut source)
            for found in [_find_in_line(search.searchTerm, before),] if  #558 (line in Coconut source)
            (isinstance)(found, Just)),  #559 (line in Coconut source)
        Nothing()))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(searchHistories)  #548 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def _searching(  #565 (line in Coconut source)
    use_current: bool,  #566 (line in Coconut source)
    search: SearchMode,  #567 (line in Coconut source)
    was: SearchMode  #568 (line in Coconut source)
    ) -> CmdM[SearchMode]:  #569 (line in Coconut source)
    return _coconut_tail_call_of(searchHistories(use_current, search).__bind__)(partial(_shown_or_bell, was))  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_searching)  #565 (line in Coconut source)


@_coconut_tco  #573 (line in Coconut source)
def _keep_searching(search: SearchMode) -> CmdM[InsertMode]:  #573 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_refs_1):  #574 (line in Coconut source)
        if TYPE_CHECKING:  #574 (line in Coconut source)
            c = _coconut.typing.cast(_coconut.typing.Any, None)  #574 (line in Coconut source)
        else:  #574 (line in Coconut source)
            try: c = _coconut_lambda_refs_1()[0]()  #574 (line in Coconut source)
            except _coconut.NameError: pass  #574 (line in Coconut source)
        @_coconut_tco  #574 (line in Coconut source)
        def _coconut_lambda_1(s: SearchMode):  #576 (line in Coconut source)
            return _coconut_tail_call_of(_searching)(  #576 (line in Coconut source)
                        True,  #577 (line in Coconut source)
                        s._replace(searchTerm=listSave(insertChar(c, InsertMode(s.searchTerm)))),  #578 (line in Coconut source)
                        s)  #579 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"SearchMode": lambda: SearchMode})  #574 (line in Coconut source)




        return _coconut_lambda_1  #574 (line in Coconut source)
    @_coconut_tco  #574 (line in Coconut source)
    def _coconut_lambda_2(s: SearchMode):  #583 (line in Coconut source)
        return _coconut_tail_call_of(_searching)(  #583 (line in Coconut source)
                            False, s._replace(forward=False), s)  #584 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"SearchMode": lambda: SearchMode})  #574 (line in Coconut source)



    @_coconut_tco  #574 (line in Coconut source)
    def _coconut_lambda_3(s: SearchMode):  #588 (line in Coconut source)
        return _coconut_tail_call_of(_searching)(False, s._replace(forward=True), s)  #588 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"SearchMode": lambda: SearchMode})  #574 (line in Coconut source)



    @_coconut_tco  #574 (line in Coconut source)
    def _coconut_lambda_4(s: SearchMode):  #591 (line in Coconut source)
        return _coconut_tail_call_of(s._replace)(searchTerm=s.searchTerm[:-1])  #591 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"SearchMode": lambda: SearchMode})  #574 (line in Coconut source)



    def _coconut_lambda_5(s: SearchMode):  #595 (line in Coconut source)
        return s.foundHistory  #595 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"SearchMode": lambda: SearchMode})  #574 (line in Coconut source)



    return _coconut_tail_call_of(keyChoiceCmd([  #574 (line in Coconut source)
        doAfter(choiceCmd([  #575 (line in Coconut source)
            useChar(lambda c: (_coconut_lambda_builder_1(TYPE_CHECKING or  #576 (line in Coconut source)
                (lambda: (lambda: c, ))))),  #578 (line in Coconut source)
            keyMap({  #581 (line in Coconut source)
                ctrlChar("r"): (_coconut_lambda_2),  #582 (line in Coconut source)
                ctrlChar("s"): (_coconut_lambda_3),  #587 (line in Coconut source)
                simpleKey(Backspace()): change(_coconut_lambda_4)})])  #590 (line in Coconut source)
        , _keep_searching),  #594 (line in Coconut source)
        withoutConsuming(change(_coconut_lambda_5))])  #595 (line in Coconut source)
        )(search)  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keep_searching)  #573 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def searchForPrefix(forward: bool, im: InsertMode) -> CmdM[InsertMode]:  #599 (line in Coconut source)
    """
    searchForPrefix :: MonadState HistLog m => Direction -> Command m InsertMode InsertMode
    -- the next line that starts with what's before the cursor
    """  #603 (line in Coconut source)
    return _coconut_tail_call_of(_in_history(forward, im, lambda line, log: next((  #604 (line in Coconut source)
            Just((InsertMode(im.before, found[len(im.before):]), new))  #606 (line in Coconut source)
            for found, new in _all_previous(line, log)  #607 (line in Coconut source)
            if found[:len(im.before)] == im.before),  #608 (line in Coconut source)
        Nothing()  #610 (line in Coconut source)
        )).__bind__)(lambda found: maybe(Result(im), setState, found))  #611 (line in Coconut source)


#: searchHistory :: MonadState HistLog m => KeyCommand m InsertMode InsertMode
if not TYPE_CHECKING: _coconut_lazy_annotate_def(searchForPrefix)  #599 (line in Coconut source)


def _coconut_lambda_6(im: InsertMode):  #619 (line in Coconut source)
    return SearchMode((), im, False)  #619 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6)  #615 (line in Coconut source)




def _coconut_lambda_7(im: InsertMode):  #622 (line in Coconut source)
    return SearchMode((), im, True)  #622 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7)  #615 (line in Coconut source)




searchHistory: KeyMap[_coconut.typing.Callable[[InsertMode], CmdM[InsertMode]]] = keyMap({  #615 (line in Coconut source)
    metaChar("j"): _coconut_partial(searchForPrefix, True),  #616 (line in Coconut source)
    metaChar("k"): _coconut_partial(searchForPrefix, False),  #617 (line in Coconut source)
    ctrlChar("r"): (_coconut_op_U3e_U3d_U3e)(change(_coconut_lambda_6),  #618 (line in Coconut source)
    _keep_searching),  #620 (line in Coconut source)
    ctrlChar("s"): (_coconut_op_U3e_U3d_U3e)(change(_coconut_lambda_7),  #621 (line in Coconut source)
    _keep_searching)})  #623 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #615 (line in Coconut source)


# Completion:


@_coconut_tco  #630 (line in Coconut source)
def _with(im: InsertMode, completion: Completion) -> InsertMode:  #630 (line in Coconut source)
    return _coconut_tail_call_of(insertString)(completion.replacement + " " * completion.isFinished, im)  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #630 (line in Coconut source)


if TYPE_CHECKING:  #634 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    def _common_prefix(a: str, b: str) -> str:  #634 (line in Coconut source)

        if b.startswith(a):  #636 (line in Coconut source)
            return a  #636 (line in Coconut source)
        return _common_prefix(a[:-1], b)  #637 (line in Coconut source)


else:  #634 (line in Coconut source)
    @_coconut_tco  #634 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'str', "b": 'str', "return": 'str'})  #634 (line in Coconut source)
    def _common_prefix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #634 (line in Coconut source)

        while True:  #634 (line in Coconut source)
            _coconut_match_check_7 = False  # type: _coconut.bool  #634 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #634 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #634 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #634 (line in Coconut source)
            if not _coconut_match_check_7:  #636 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #636 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #636 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #636 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #636 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_60  #636 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_61  #636 (line in Coconut source)
                    if not _coconut_match_kwargs:  #636 (line in Coconut source)
                        _coconut_match_check_7 = True  #636 (line in Coconut source)
                if _coconut_match_check_7:  #636 (line in Coconut source)
                    a = _coconut_match_set_name_a  #636 (line in Coconut source)
                    b = _coconut_match_set_name_b  #636 (line in Coconut source)
                    if b.startswith(a):  #636 (line in Coconut source)

                        return a  #636 (line in Coconut source)
                    else:  #636 (line in Coconut source)
                        _coconut_match_check_7 = False  #636 (line in Coconut source)

            if not _coconut_match_check_7:  #637 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #637 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #637 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #637 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #637 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_62  #637 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_63  #637 (line in Coconut source)
                    if not _coconut_match_kwargs:  #637 (line in Coconut source)
                        _coconut_match_check_7 = True  #637 (line in Coconut source)
                if _coconut_match_check_7:  #637 (line in Coconut source)
                    a = _coconut_match_set_name_a  #637 (line in Coconut source)
                    b = _coconut_match_set_name_b  #637 (line in Coconut source)

                    try:  #637 (line in Coconut source)
                        _coconut_tre_check_0 = _common_prefix is _coconut_recursive_func_0  #637 (line in Coconut source)
                    except _coconut.NameError:  #637 (line in Coconut source)
                        _coconut_tre_check_0 = False  #637 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #637 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (a[:-1], b,), {}  #637 (line in Coconut source)
                        continue  #637 (line in Coconut source)
                    else:  #637 (line in Coconut source)
                        return _coconut_tail_call_of(_common_prefix)(a[:-1], b)  #637 (line in Coconut source)




            if _coconut_match_check_7 is False:  #634 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _common_prefix', _coconut_match_args, _coconut_match_kwargs)  #634 (line in Coconut source)
            return None  #634 (line in Coconut source)

    _coconut_recursive_func_0 = _common_prefix  #634 (line in Coconut source)



@_coconut_tco  #640 (line in Coconut source)
def completionCmd(key: Key) -> KeyMap[_coconut.typing.Callable[[InsertMode], CmdM[InsertMode]]]:  #640 (line in Coconut source)
    """
    completionCmd :: (MonadState Undo m, CommandMonad m) => Key -> KeyCommand m InsertMode InsertMode
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of(keyMap)({key: (_coconut_op_U3e_U3d_U3e)(saveForUndo, partial(_complete, key))})  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(completionCmd)  #640 (line in Coconut source)


def _complete(key: Key, im: InsertMode) -> CmdM[InsertMode]:  #647 (line in Coconut source)
    @_coconut_tco  #648 (line in Coconut source)
    def found(result: (_coconut.typing.Tuple[str, _coconut.typing.Sequence[Completion]])) -> CmdM[InsertMode]:  #648 (line in Coconut source)
        left, completions = result  #649 (line in Coconut source)
        rest = InsertMode(stringToGraphemes(left[::-1]), im.after)  #650 (line in Coconut source)
        _coconut_case_match_to_1 = list(completions)  #651 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #652 (line in Coconut source)
        if not TYPE_CHECKING:  #652 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #652 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #652 (line in Coconut source)
            if TYPE_CHECKING:  #652 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #652 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #652 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #652 (line in Coconut source)
                _coconut_case_match_check_1 = True  #652 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #652 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #652 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #652 (line in Coconut source)
            return _coconut_tail_call_of(_shown_or_bell)(im, Nothing())  #653 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #654 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #654 (line in Coconut source)
                if TYPE_CHECKING:  #654 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #654 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #654 (line in Coconut source)
                    _coconut_match_set_name_completion = _coconut.unmatched  #654 (line in Coconut source)
                    completion = _coconut.unmatched  #654 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #654 (line in Coconut source)
                    _coconut_match_set_name_completion = _coconut_case_match_to_1[0]  #654 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #654 (line in Coconut source)
                if _coconut_case_match_check_1:  #654 (line in Coconut source)
                    completion = _coconut_match_set_name_completion  #654 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #654 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [completion]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #654 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #654 (line in Coconut source)
                return _coconut_tail_call_of(setState)(_with(rest, completion))  #655 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #656 (line in Coconut source)
            if TYPE_CHECKING:  #656 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #656 (line in Coconut source)
            several = _coconut_case_match_to_1  #656 (line in Coconut source)
            return _coconut_tail_call_of(gets(((lambda _coconut_obj: _coconut_obj.prefs) if TYPE_CHECKING else _coconut.operator.attrgetter("prefs"))).__bind__)(  #657 (line in Coconut source)
                lambda prefs: _choose(key, prefs, im, rest, several))  #658 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "Completion": lambda: Completion, "CmdM": lambda: CmdM, "InsertMode": lambda: InsertMode})  #648 (line in Coconut source)


    return Complete(  #661 (line in Coconut source)
        (graphemesToString(im.before)[::-1], graphemesToString(im.after)), found)  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_complete)  #647 (line in Coconut source)


@_coconut_tco  #666 (line in Coconut source)
def _choose(  #666 (line in Coconut source)
    key: Key,  #667 (line in Coconut source)
    prefs: Prefs,  #668 (line in Coconut source)
    im: InsertMode,  #669 (line in Coconut source)
    rest: InsertMode,  #670 (line in Coconut source)
    completions: _coconut.typing.Sequence[Completion]  #671 (line in Coconut source)
    ) -> CmdM[InsertMode]:  #672 (line in Coconut source)
    if prefs.completionType == MenuCompletion():  #673 (line in Coconut source)
        return _coconut_tail_call_of(_menu)(key, [_with(rest, x) for x in completions], im)  #674 (line in Coconut source)
    partly = insertString(reduce(_common_prefix, map(((lambda _coconut_obj: _coconut_obj.replacement) if TYPE_CHECKING else _coconut.operator.attrgetter("replacement")), completions)), rest)  #675 (line in Coconut source)
    return _coconut_tail_call_of(setState(partly).__bind__)(  #676 (line in Coconut source)
        lambda shown: Result(shown) if shown != im else _list_completions(  #677 (line in Coconut source)
            key, prefs, completions, shown))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #666 (line in Coconut source)


if TYPE_CHECKING:  #683 (line in Coconut source)
    @_coconut_tco  #683 (line in Coconut source)
    def _menu(key: Key, choices: _coconut.typing.Sequence[InsertMode], im: InsertMode) -> CmdM[InsertMode]:  #683 (line in Coconut source)
        """Go through the choices, each time that the key is pressed, and back to how it was."""  #683 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((choices,)))  #686 (line in Coconut source)
        if _coconut.isinstance(choices, _coconut.abc.Sequence) and not _coconut.isinstance(choices, (_coconut.str, _coconut.bytes)) and _coconut.len(choices) == 0:  #686 (line in Coconut source)
            return setState(im)  #686 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((choices,)))  #687 (line in Coconut source)
        if _coconut.isinstance(choices, _coconut.abc.Sequence) and not _coconut.isinstance(choices, (_coconut.str, _coconut.bytes)) and _coconut.len(choices) >= 1:  #687 (line in Coconut source)
            choice = choices[0]  # pyright: ignore[reportGeneralTypeIssues]  #687 (line in Coconut source)
            rest = _coconut.list(choices)[1:]  #687 (line in Coconut source)
            return setState(choice).__bind__(  #687 (line in Coconut source)
                try_(keyMap({key: lambda _: _menu(key, rest, im)})))  #688 (line in Coconut source)


        raise _coconut.NotImplementedError  #683 (line in Coconut source)
else:  #683 (line in Coconut source)
    @_coconut_tco  #683 (line in Coconut source)
    @_coconut_match_params('2 key, choices, im', {"key": 'Key', "choices": '_coconut.typing.Sequence[InsertMode]', "im": 'InsertMode', "return": 'CmdM[InsertMode]'})  #683 (line in Coconut source)
    def _menu(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #683 (line in Coconut source)
        """Go through the choices, each time that the key is pressed, and back to how it was."""  #683 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #683 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #683 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #683 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #683 (line in Coconut source)
        if not _coconut_match_check_8:  #686 (line in Coconut source)
            if not TYPE_CHECKING:  #686 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if 2 <= _coconut_match_args_len <= 3 else -1  #686 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 0:  #686 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #686 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("im" in _coconut_match_kwargs)):  #686 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1]  #686 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("im")  #686 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_64, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_64) == 0):  #686 (line in Coconut source)
                        _coconut_match_set_name_im = _coconut_match_temp_65  #686 (line in Coconut source)
                        if not _coconut_match_kwargs:  #686 (line in Coconut source)
                            _coconut_match_check_8 = True  #686 (line in Coconut source)
                if _coconut_match_check_8:  #686 (line in Coconut source)
                    im = _coconut_match_set_name_im  #686 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #686 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [], im)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #686 (line in Coconut source)

                    return _coconut_tail_call_of(setState)(im)  #686 (line in Coconut source)

        if not _coconut_match_check_8:  #687 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 >= 1:  #687 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #687 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("key" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("im" in _coconut_match_kwargs)):  #687 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_args[0]  #687 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[1]  #687 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("im")  #687 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_66, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_66) >= 1):  #687 (line in Coconut source)
                        _coconut_match_set_name_choice = _coconut_match_temp_66[0]  #687 (line in Coconut source)
                        _coconut_match_set_name_im = _coconut_match_temp_67  #687 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut.list(_coconut_match_temp_66)[1:]  #687 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_68  #687 (line in Coconut source)
                        if not _coconut_match_kwargs:  #687 (line in Coconut source)
                            _coconut_match_check_8 = True  #687 (line in Coconut source)
                if _coconut_match_check_8:  #687 (line in Coconut source)
                    key = _coconut_match_set_name_key  #687 (line in Coconut source)
                    choice = _coconut_match_set_name_choice  #687 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #687 (line in Coconut source)
                    im = _coconut_match_set_name_im  #687 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types)):  #687 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(key, [choice] + rest, im)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #687 (line in Coconut source)

                    return _coconut_tail_call_of(setState(choice).__bind__)(  #687 (line in Coconut source)
                        try_(keyMap({key: lambda _: _menu(key, rest, im)})))  #688 (line in Coconut source)



        if _coconut_match_check_8 is False:  #683 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _menu', _coconut_match_args, _coconut_match_kwargs)  #683 (line in Coconut source)




@_coconut_tco  #692 (line in Coconut source)
def _list_completions(  #692 (line in Coconut source)
    key: Key,  #693 (line in Coconut source)
    prefs: Prefs,  #694 (line in Coconut source)
    completions: _coconut.typing.Sequence[Completion],  #695 (line in Coconut source)
    im: InsertMode  #696 (line in Coconut source)
    ) -> CmdM[InsertMode]:  #697 (line in Coconut source)
    @_coconut_tco  #698 (line in Coconut source)
    def show_all(size: (_coconut.typing.Tuple[int, int])) -> CmdM[InsertMode]:  #698 (line in Coconut source)
        lines = _columns([x.display for x in completions], size[0])  #699 (line in Coconut source)
        listing = (  #700 (line in Coconut source)
            _print_page(lines, size[1])  #701 (line in Coconut source)
            if prefs.completionPaging  #702 (line in Coconut source)
            else effect(PrintLines(lines)))  #703 (line in Coconut source)
        return _coconut_tail_call_of(_ask_first(prefs, len(completions), listing).__bind__)(lambda _: setState(im))  #705 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_all, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "CmdM": lambda: CmdM, "InsertMode": lambda: InsertMode})  #698 (line in Coconut source)


    shown = gets(((lambda _coconut_obj: _coconut_obj.size) if TYPE_CHECKING else _coconut.operator.attrgetter("size"))).__bind__(show_all)  #707 (line in Coconut source)
    if prefs.listCompletionsImmediately:  #708 (line in Coconut source)
        return shown  #708 (line in Coconut source)
    return _coconut_tail_call_of(DoEffect(RingBell(), Result(im)).__bind__)(try_(keyMap({key: lambda _: shown})))  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_completions)  #692 (line in Coconut source)


@_coconut_tco  #713 (line in Coconut source)
def _ask_first(prefs: Prefs, n: int, listing: CmdM[None]) -> CmdM[None]:  #713 (line in Coconut source)
    def _coconut_lambda_8(_: Message):  #714 (line in Coconut source)
        return listing  #714 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None, lambda: {"Message": lambda: Message})  #714 (line in Coconut source)



    def _coconut_lambda_9(_: Message):  #716 (line in Coconut source)
        return Result(None)  #716 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None, lambda: {"Message": lambda: Message})  #714 (line in Coconut source)



    if maybe(False, (_coconut_complex_partial(_coconut.operator.lt, {1: n}, 2, ())), prefs.completionPromptLimit):  #717 (line in Coconut source)
        return _coconut_tail_call_of((bind))(setState(Message(f"Display all {n} possibilities? (y or n)")), keyChoiceCmd([keyMap({  #714 (line in Coconut source)
            simpleChar("y"): (_coconut_lambda_8),  #715 (line in Coconut source)
            simpleChar("n"): (_coconut_lambda_9)}),]))  #716 (line in Coconut source)
    return listing  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ask_first)  #713 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def _print_page(lines: _coconut.typing.Sequence[str], height: int) -> CmdM[None]:  #720 (line in Coconut source)
    return _coconut_tail_call_of((bind))(effect(PrintLines([*lines[:height - 1],])),  #721 (line in Coconut source)
        (lambda _: _more(lines[height - 1:], height)))  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_print_page)  #720 (line in Coconut source)


@_coconut_tco  #726 (line in Coconut source)
def _more(lines: _coconut.typing.Sequence[str], height: int) -> CmdM[None]:  #726 (line in Coconut source)
    if not lines:  #727 (line in Coconut source)
        return Result(None)  #728 (line in Coconut source)
    cleared = effect(LineChange(lambda _: ((), ())))  #729 (line in Coconut source)
    @_coconut_tco  #730 (line in Coconut source)
    def _coconut_lambda_10(_: Message):  #730 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(cleared, (lambda _: effect(PrintLines([lines[0],])))),  #730 (line in Coconut source)
            (lambda _: _more(lines[1:], height)))  #731 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None, lambda: {"Message": lambda: Message})  #730 (line in Coconut source)



    one_line = _coconut_lambda_10  #730 (line in Coconut source)
    def _coconut_lambda_11(_: Message):  #736 (line in Coconut source)
        return Result(None)  #736 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11, None, lambda: {"Message": lambda: Message})  #733 (line in Coconut source)



    @_coconut_tco  #733 (line in Coconut source)
    def _coconut_lambda_12(_: Message):  #738 (line in Coconut source)
        return _coconut_tail_call_of((bind))(cleared, (lambda _: _print_page(lines, height)))  #738 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12, None, lambda: {"Message": lambda: Message})  #733 (line in Coconut source)



    return _coconut_tail_call_of((bind))(setState(Message("----More----")), keyChoiceCmd([keyMap({  #733 (line in Coconut source)
        simpleChar("\n"): one_line,  #734 (line in Coconut source)
        simpleKey(DownKey()): one_line,  #735 (line in Coconut source)
        simpleChar("q"): (_coconut_lambda_11),  #736 (line in Coconut source)
        simpleChar(" "): (_coconut_lambda_12)}),]))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_more)  #726 (line in Coconut source)


def _width(text: str) -> int:  #743 (line in Coconut source)
    return ((sum)(  #747 (line in Coconut source)
        (map)(graphemeWidth,  #746 (line in Coconut source)
        (stringToGraphemes)(text))))  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #743 (line in Coconut source)


def _columns(words: _coconut.typing.Sequence[str], width: int) -> T.List[str]:  #751 (line in Coconut source)
    """The words in as many columns as fit, in order down each one."""  #752 (line in Coconut source)
    column = min(width, max(map(_width, words)) + 2)  #753 (line in Coconut source)
    if column >= width:  #754 (line in Coconut source)
        return [*words,]  #755 (line in Coconut source)
    height = -(-len(words) // (width // column))  #756 (line in Coconut source)
    return [  #757 (line in Coconut source)
        "".join([word + " " * (column - _width(word)) for word in row[:-1]]) + row[-1]  #758 (line in Coconut source)
        for i in range(height)  #759 (line in Coconut source)
        for row in [words[i::height],]]  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #751 (line in Coconut source)


__all__ = [  #764 (line in Coconut source)
    "Effect",  #765 (line in Coconut source)
    "KeyMap",  #766 (line in Coconut source)
    "CmdM",  #767 (line in Coconut source)
    "keyMap",  #768 (line in Coconut source)
    "useChar",  #769 (line in Coconut source)
    "withoutConsuming",  #770 (line in Coconut source)
    "choiceCmd",  #771 (line in Coconut source)
    "keyCommand",  #772 (line in Coconut source)
    "keyChoiceCmd",  #773 (line in Coconut source)
    "doAfter",  #774 (line in Coconut source)
    "doBefore",  #775 (line in Coconut source)
    "try_",  #776 (line in Coconut source)
    "effect",  #777 (line in Coconut source)
    "setState",  #778 (line in Coconut source)
    "change",  #779 (line in Coconut source)
    "changeFromChar",  #780 (line in Coconut source)
    "clearScreenCmd",  #781 (line in Coconut source)
    "finish",  #782 (line in Coconut source)
    "failCmd",  #783 (line in Coconut source)
    "HistLog",  #784 (line in Coconut source)
    "Undo",  #785 (line in Coconut source)
    "Editor",  #786 (line in Coconut source)
    "gets",  #787 (line in Coconut source)
    "modify",  #788 (line in Coconut source)
    "saveForUndo",  #789 (line in Coconut source)
    "commandUndo",  #790 (line in Coconut source)
    "commandRedo",  #791 (line in Coconut source)
    "KillHelper",  #792 (line in Coconut source)
    "applyArgHelper",  #793 (line in Coconut source)
    "killAll",  #794 (line in Coconut source)
    "push",  #795 (line in Coconut source)
    "killFromHelper",  #796 (line in Coconut source)
    "pasteCommand",  #797 (line in Coconut source)
    "histLog",  #798 (line in Coconut source)
    "historyBack",  #799 (line in Coconut source)
    "historyForward",  #800 (line in Coconut source)
    "historyStart",  #801 (line in Coconut source)
    "historyEnd",  #802 (line in Coconut source)
    "SearchMode",  #803 (line in Coconut source)
    "searchHistories",  #804 (line in Coconut source)
    "searchForPrefix",  #805 (line in Coconut source)
    "searchHistory",  #806 (line in Coconut source)
    "completionCmd",  #807 (line in Coconut source)
    "Command",  #808 (line in Coconut source)
    "KeyCommand",  #809 (line in Coconut source)
    "Direction",  #810 (line in Coconut source)
    "LineChange",  #811 (line in Coconut source)
    "PrintLines",  #812 (line in Coconut source)
    "ClearScreen",  #813 (line in Coconut source)
    "RingBell",  #814 (line in Coconut source)
    "Result",  #815 (line in Coconut source)
    "GetKey",  #816 (line in Coconut source)
    "DoEffect",  #817 (line in Coconut source)
    "Edit",  #818 (line in Coconut source)
    "Complete",  #819 (line in Coconut source)
    "SimpleMove",  #820 (line in Coconut source)
    "GenericKill"]  #821 (line in Coconut source)
