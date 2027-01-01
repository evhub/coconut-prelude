#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5caff09e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Happy/Grammar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Happy.Grammar: reads the productions of a grammar, fills in the
parameters of those that have any, and finds the priorities of all of them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import error  #9 (line in Coconut source)


#: The tokens that a parser makes up: the end, and the ones for errors.
EOF = "%eof"  #13 (line in Coconut source)
ERROR = "error"  #14 (line in Coconut source)
CATCH = "catch"  #15 (line in Coconut source)


class _coconut_union_Priority(_coconut.union_base):  #18 (line in Coconut source)
    """
    data Priority = No | Prio Assoc Int | PrioLowest
    -- whether it goes before others, as those of higher levels do. The
    --  lowest is %shift's, which goes after everything
    """  #23 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[No], _coconut.typing.Type[Prio], _coconut.typing.Type[PrioLowest]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Priority]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('No', 'Prio', 'PrioLowest')  #18 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Priority = _coconut.class_named(_coconut_py_str('Priority'))(_coconut_union_Priority)  #18 (line in Coconut source)
class No(_coconut_union_Priority, _coconut.collections.namedtuple("No", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class Prio(_coconut_union_Priority, _coconut.NamedTuple("Prio", [("assoc", 'str'), ("level", 'int')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('assoc', 'level')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        assoc: str  #25 (line in Coconut source)
        level: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (assoc, level,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('assoc', 'level'))  #25 (line in Coconut source)
class PrioLowest(_coconut_union_Priority, _coconut.collections.namedtuple("PrioLowest", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)



if TYPE_CHECKING:  #18 (line in Coconut source)
    Priority: _coconut.typing.TypeAlias = No | Prio | PrioLowest  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_Priority.__union_variants__ = (No, Prio, PrioLowest)  #18 (line in Coconut source)
    _coconut_union_Priority.__union__ = _coconut_union_Priority  #18 (line in Coconut source)
    Priority = _coconut_union_Priority  #18 (line in Coconut source)

class Precedence(_coconut.NamedTuple("Precedence", [("assoc", 'str'), ("names", '_coconut.typing.Sequence[str]')])):  #29 (line in Coconut source)
    """
    %left, %right, or %nonassoc, with the names of tokens, or of what comes
    after %prec
    """  #33 (line in Coconut source)


    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('assoc', 'names')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        assoc: str  #29 (line in Coconut source)
        names: _coconut.typing.Sequence[str]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (assoc, names,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('assoc', 'names'))  #29 (line in Coconut source)

def left(*names: str) -> Precedence:  #36 (line in Coconut source)
    """
    %left
    -- operators that a - b - c is (a - b) - c for
    """  #40 (line in Coconut source)
    return Precedence("left", names)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(left)  #36 (line in Coconut source)


def right(*names: str) -> Precedence:  #44 (line in Coconut source)
    """
    %right
    -- operators that a ^ b ^ c is a ^ (b ^ c) for
    """  #48 (line in Coconut source)
    return Precedence("right", names)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #44 (line in Coconut source)


def nonassoc(*names: str) -> Precedence:  #52 (line in Coconut source)
    """
    %nonassoc
    -- operators that a < b < c is an error for
    """  #56 (line in Coconut source)
    return Precedence("none", names)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonassoc)  #52 (line in Coconut source)


class Production(_coconut.NamedTuple("Production", [("name", 'str'), ("symbols", '_coconut.typing.Sequence[str]'), ("given", '_coconut.typing.Sequence[int]'), ("action", 'T.Any'), ("priority", 'Priority')])):  #60 (line in Coconut source)
    """
    data Production e = Production Name [Name] (e, [Int]) Priority
    -- what a symbol can be, and which of the symbols in it its action is
    --  given. Those of tokens have quotes around them
    """  #71 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('name', 'symbols', 'given', 'action', 'priority')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        name: str  #60 (line in Coconut source)
        symbols: _coconut.typing.Sequence[str]  #60 (line in Coconut source)
        given: _coconut.typing.Sequence[int]  #60 (line in Coconut source)
        action: T.Any  #60 (line in Coconut source)
        priority: Priority  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, symbols, given, action, priority,) = _coconut.data_field_getters(5)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    def __repr__(self) -> str:  #73 (line in Coconut source)
        return f"{self.name} -> {' '.join(self.symbols)}"  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'symbols', 'given', 'action', 'priority'))  #73 (line in Coconut source)

class Grammar(_coconut.NamedTuple("Grammar", [("productions", '_coconut.typing.Sequence[Production]'), ("starts", '_coconut.typing.Sequence[str]'), ("tokens", '_coconut.typing.Sequence[str]'), ("partial", 'bool'), ("priorities", 'T.Mapping[str, Priority]')])):  #76 (line in Coconut source)
    """
    data Grammar e = Grammar {productions, lookupProdNo, token_specs, terminals, non_terminals, starts, priorities, ...}
    -- its first productions are for the starts, with names of their own
    """  #86 (line in Coconut source)

    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('productions', 'starts', 'tokens', 'partial', 'priorities')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        productions: _coconut.typing.Sequence[Production]  #76 (line in Coconut source)
        starts: _coconut.typing.Sequence[str]  #76 (line in Coconut source)
        tokens: _coconut.typing.Sequence[str]  #76 (line in Coconut source)
        partial: bool  #76 (line in Coconut source)
        priorities: T.Mapping[str, Priority]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (productions, starts, tokens, partial, priorities,) = _coconut.data_field_getters(5)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

    def nonterminals(self) -> T.List[str]:  #88 (line in Coconut source)
        """The symbols that productions are for."""  #89 (line in Coconut source)
        return list(dict.fromkeys(map(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), self.productions)))  #90 (line in Coconut source)


    def terminals(self) -> T.List[str]:  #92 (line in Coconut source)
        """All of the tokens."""  #93 (line in Coconut source)
        return [ERROR, CATCH, *self.tokens, EOF]  #94 (line in Coconut source)


    # What's in a rule:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('productions', 'starts', 'tokens', 'partial', 'priorities'))  #94 (line in Coconut source)

class _Term(_coconut.NamedTuple("_Term", [("name", 'str'), ("args", '_coconut.typing.Sequence[_Term]'), ("quoted", 'bool')])):  #100 (line in Coconut source)
    """
    data Term = App RuleName [Term]
    """  #103 (line in Coconut source)


    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('name', 'args', 'quoted')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        name: str  #100 (line in Coconut source)
        args: _coconut.typing.Sequence[_Term]  #100 (line in Coconut source)
        quoted: bool  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, args, quoted,) = _coconut.data_field_getters(3)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'args', 'quoted'))  #100 (line in Coconut source)

class _Right(_coconut.NamedTuple("_Right", [("terms", '_coconut.typing.Sequence[_Term]'), ("prec", '_coconut.typing.Optional[str]'), ("shift", 'bool')])):  #106 (line in Coconut source)
    """The right side of a production."""  #107 (line in Coconut source)


    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('terms', 'prec', 'shift')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        terms: _coconut.typing.Sequence[_Term]  #106 (line in Coconut source)
        prec: _coconut.typing.Optional[str]  #106 (line in Coconut source)
        shift: bool  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (terms, prec, shift,) = _coconut.data_field_getters(3)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('terms', 'prec', 'shift'))  #106 (line in Coconut source)

_WORDS = re.compile(r"""\s*('[^']+'|"[^"]+"|%?[^\W\d]\w*|[(),])""")  #110 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _words(text: str) -> T.List[str]:  #113 (line in Coconut source)
    _coconut_where_found_0 = _WORDS.findall(text)  #117 (line in Coconut source)


    if "".join(_coconut_where_found_0) == "".join(re.sub(r"\s+", "", text)) or _spaced(_coconut_where_found_0, text):  #114 (line in Coconut source)
        return _coconut_where_found_0  #114 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #114 (line in Coconut source)
        f"happy: can't read the rule {text!r}")  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #113 (line in Coconut source)


def _spaced(found: _coconut.typing.Sequence[str], text: str) -> bool:  #120 (line in Coconut source)
    """Is there nothing else? Spaces inside of quotes are part of a token's name."""  #121 (line in Coconut source)
    return not _WORDS.sub("", text).strip() and bool(found)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spaced)  #120 (line in Coconut source)


if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _terms(words: _coconut.typing.Sequence[str], done: _coconut.typing.Sequence[_Term]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_Term], _coconut.typing.Sequence[str]]):  #125 (line in Coconut source)
        """The terms at the start of some words, until a comma or a closing parenthesis, and the rest."""  #125 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #128 (line in Coconut source)
        if (_coconut.isinstance(words, _coconut.abc.Sequence) and not _coconut.isinstance(words, (_coconut.str, _coconut.bytes)) and _coconut.len(words) == 0 or _coconut.isinstance(words, _coconut.abc.Sequence) and not _coconut.isinstance(words, (_coconut.str, _coconut.bytes)) and _coconut.len(words) >= 1) and _coconut.bool():  #128 (line in Coconut source)
            _coconut_case_rest_0 = words  #128 (line in Coconut source)
            return done, _coconut_case_rest_0  #128 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #129 (line in Coconut source)
        if _coconut.isinstance(words, _coconut.abc.Sequence) and not _coconut.isinstance(words, (_coconut.str, _coconut.bytes)) and _coconut.len(words) >= 2 and _coconut.bool():  #129 (line in Coconut source)
            _coconut_case_item_0 = words[1]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            assert _coconut_case_item_0 == "("  #129 (line in Coconut source)
            _coconut_case_name_0 = words[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(words)[2:]  #129 (line in Coconut source)
            _coconut_where_args_0, _coconut_where_after_0 = _arguments(_coconut_case_rest_1, [])  #132 (line in Coconut source)
            return _terms(  #129 (line in Coconut source)
                _coconut_where_after_0, [*done, _Term(_coconut_case_name_0, _coconut_where_args_0, False)])  #130 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #133 (line in Coconut source)
        if _coconut.isinstance(words, _coconut.abc.Sequence) and not _coconut.isinstance(words, (_coconut.str, _coconut.bytes)) and _coconut.len(words) >= 1:  #133 (line in Coconut source)
            _coconut_case_name_1 = words[0]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(words)[1:]  #133 (line in Coconut source)
            return _terms(_coconut_case_rest_2, [*done, _Term(_coconut_case_name_1, [], _coconut_case_name_1[0] in "'\"")])  #133 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('1 words, done', {"words": '_coconut.typing.Sequence[str]', "done": '_coconut.typing.Sequence[_Term]', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[_Term], _coconut.typing.Sequence[str]])'})  #125 (line in Coconut source)
    def _terms(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """The terms at the start of some words, until a comma or a closing parenthesis, and the rest."""  #125 (line in Coconut source)
        while True:  #125 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
            if not _coconut_match_check_0:  #128 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("rest" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("rest")  #128 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #128 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_0  #128 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_1  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_0 = True  #128 (line in Coconut source)
                _coconut_match_temp_2 = False  #128 (line in Coconut source)
                _coconut_match_temp_3 = False  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    _coconut_match_check_0 = False  #128 (line in Coconut source)
                    if not _coconut_match_check_0:  #128 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #128 (line in Coconut source)
                            _coconut_match_temp_2 = True  #128 (line in Coconut source)

                    if not _coconut_match_check_0:  #128 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_0  #128 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) >= 1):  #128 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                        if _coconut_match_check_0:  #128 (line in Coconut source)
                            _coconut_match_check_0 = False  #128 (line in Coconut source)
                            if not _coconut_match_check_0:  #128 (line in Coconut source)
                                if _coconut_match_temp_5 == ",":  #128 (line in Coconut source)
                                    _coconut_match_check_0 = True  #128 (line in Coconut source)

                            if not _coconut_match_check_0:  #128 (line in Coconut source)
                                if _coconut_match_temp_5 == ")":  #128 (line in Coconut source)
                                    _coconut_match_check_0 = True  #128 (line in Coconut source)

                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #128 (line in Coconut source)
                            _coconut_match_temp_3 = True  #128 (line in Coconut source)

                if _coconut_match_check_0:  #128 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #128 (line in Coconut source)
                    done = _coconut_match_set_name_done  #128 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (_coconut_match_temp_2 or _coconut_match_temp_3):  #128 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([] | (["," | ")"] + _) as rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #128 (line in Coconut source)

                    return done, rest  #128 (line in Coconut source)

            if not _coconut_match_check_0:  #129 (line in Coconut source)
                if not TYPE_CHECKING:  #129 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #129 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 2:  #129 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[0]  #129 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #129 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) >= 2) and (_coconut_match_temp_6[1] == "("):  #129 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_6[0]  #129 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_7  #129 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.list(_coconut_match_temp_6)[2:]  #129 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_8  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_0 = True  #129 (line in Coconut source)
                    if _coconut_match_check_0:  #129 (line in Coconut source)
                        name = _coconut_match_set_name_name  #129 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #129 (line in Coconut source)
                        done = _coconut_match_set_name_done  #129 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #129 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([name, "("] + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                        _coconut_where_args_0, _coconut_where_after_0 = _arguments(rest, [])  #132 (line in Coconut source)
                        try:  #129 (line in Coconut source)
                            _coconut_tre_check_0 = _terms is _coconut_recursive_func_0  #129 (line in Coconut source)
                        except _coconut.NameError:  #129 (line in Coconut source)
                            _coconut_tre_check_0 = False  #129 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #129 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #129 (line in Coconut source)
                                _coconut_where_after_0, [*done, _Term(name, _coconut_where_args_0, False)],), {}  #130 (line in Coconut source)
                            continue  #129 (line in Coconut source)
                        else:  #129 (line in Coconut source)
                            return _coconut_tail_call_of(_terms)(  #129 (line in Coconut source)
                                _coconut_where_after_0, [*done, _Term(name, _coconut_where_args_0, False)])  #130 (line in Coconut source)



            if not _coconut_match_check_0:  #133 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #133 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #133 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #133 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) >= 1):  #133 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_9[0]  #133 (line in Coconut source)
                            _coconut_match_set_name_done = _coconut_match_temp_10  #133 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut.list(_coconut_match_temp_9)[1:]  #133 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_11  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_0 = True  #133 (line in Coconut source)
                    if _coconut_match_check_0:  #133 (line in Coconut source)
                        name = _coconut_match_set_name_name  #133 (line in Coconut source)
                        rest = _coconut_match_set_name_rest  #133 (line in Coconut source)
                        done = _coconut_match_set_name_done  #133 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #133 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([name] + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)

                        try:  #133 (line in Coconut source)
                            _coconut_tre_check_0 = _terms is _coconut_recursive_func_0  #133 (line in Coconut source)
                        except _coconut.NameError:  #133 (line in Coconut source)
                            _coconut_tre_check_0 = False  #133 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #133 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (rest, [*done, _Term(name, [], name[0] in "'\"")],), {}  #133 (line in Coconut source)
                            continue  #133 (line in Coconut source)
                        else:  #133 (line in Coconut source)
                            return _coconut_tail_call_of(_terms)(rest, [*done, _Term(name, [], name[0] in "'\"")])  #133 (line in Coconut source)




            if _coconut_match_check_0 is False:  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _terms', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            return None  #125 (line in Coconut source)

    _coconut_recursive_func_0 = _terms  #125 (line in Coconut source)



if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _arguments(words: _coconut.typing.Sequence[str], done: _coconut.typing.Sequence[_Term]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_Term], _coconut.typing.Sequence[str]]):  #136 (line in Coconut source)

        _coconut_case_match_to_0 = _terms(words, [])  #137 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
        if not TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #140 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #140 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #140 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut.unmatched  #140 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #140 (line in Coconut source)
                arg = _coconut.unmatched  #140 (line in Coconut source)
                rest = _coconut.unmatched  #140 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #140 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_case_match_to_0[0]  #140 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_0[1]  #140 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 1) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) >= 1) and (_coconut_match_temp_13[0] == ","):  #140 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut_match_temp_12[0]  #140 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_13)[1:]  #140 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_14  #140 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_case_match_check_0:  #140 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #140 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #140 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #140 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ([arg], [","] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
            return _arguments(rest, [*done, arg])  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #141 (line in Coconut source)
                    _coconut_match_set_name_arg = _coconut.unmatched  #141 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #141 (line in Coconut source)
                    arg = _coconut.unmatched  #141 (line in Coconut source)
                    rest = _coconut.unmatched  #141 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #141 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_case_match_to_0[0]  #141 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_case_match_to_0[1]  #141 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 1) and ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) >= 1) and (_coconut_match_temp_16[0] == ")"):  #141 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_15[0]  #141 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut.list(_coconut_match_temp_16)[1:]  #141 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17  #141 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_case_match_check_0:  #141 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #141 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #141 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #141 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ([arg], [")"] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
                return ([*done, arg], rest)  #141 (line in Coconut source)
        return error(f"happy: can't read {' '.join(words)}")  #142 (line in Coconut source)


else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('0 words, done', {"words": '_coconut.typing.Sequence[str]', "done": '_coconut.typing.Sequence[_Term]', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[_Term], _coconut.typing.Sequence[str]])'})  #136 (line in Coconut source)
    def _arguments(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)

        while True:  #136 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
            if not _coconut_match_check_1:  #138 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("words" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("words")  #138 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #138 (line in Coconut source)
                    _coconut_match_set_name_words = _coconut_match_temp_18  #138 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_19  #138 (line in Coconut source)
                    if not _coconut_match_kwargs:  #138 (line in Coconut source)
                        _coconut_match_check_1 = True  #138 (line in Coconut source)
                if _coconut_match_check_1:  #138 (line in Coconut source)
                    words = _coconut_match_set_name_words  #138 (line in Coconut source)
                    done = _coconut_match_set_name_done  #138 (line in Coconut source)

                    _coconut_case_match_to_0 = _terms(words, [])  #139 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
                    if not TYPE_CHECKING:  #140 (line in Coconut source)
                        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #140 (line in Coconut source)
                    if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #140 (line in Coconut source)
                        if TYPE_CHECKING:  #140 (line in Coconut source)
                            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #140 (line in Coconut source)
                            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #140 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut.unmatched  #140 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut.unmatched  #140 (line in Coconut source)
                            arg = _coconut.unmatched  #140 (line in Coconut source)
                            rest = _coconut.unmatched  #140 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #140 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_case_match_to_0[0]  #140 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_case_match_to_0[1]  #140 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 1) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) >= 1) and (_coconut_match_temp_13[0] == ","):  #140 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_match_temp_12[0]  #140 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut.list(_coconut_match_temp_13)[1:]  #140 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_14  #140 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #140 (line in Coconut source)
                        if _coconut_case_match_check_0:  #140 (line in Coconut source)
                            arg = _coconut_match_set_name_arg  #140 (line in Coconut source)
                            rest = _coconut_match_set_name_rest  #140 (line in Coconut source)
                        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #140 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ([arg], [","] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
                        try:  #140 (line in Coconut source)
                            _coconut_tre_check_0 = _arguments is _coconut_recursive_func_1  #140 (line in Coconut source)
                        except _coconut.NameError:  #140 (line in Coconut source)
                            _coconut_tre_check_0 = False  #140 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #140 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (rest, [*done, arg],), {}  #140 (line in Coconut source)
                            continue  #140 (line in Coconut source)
                        else:  #140 (line in Coconut source)
                            return _coconut_tail_call_of(_arguments)(rest, [*done, arg])  #140 (line in Coconut source)

                    if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
                        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #141 (line in Coconut source)
                            if TYPE_CHECKING:  #141 (line in Coconut source)
                                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
                                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #141 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut.unmatched  #141 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut.unmatched  #141 (line in Coconut source)
                                arg = _coconut.unmatched  #141 (line in Coconut source)
                                rest = _coconut.unmatched  #141 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #141 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_case_match_to_0[0]  #141 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_case_match_to_0[1]  #141 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 1) and ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) >= 1) and (_coconut_match_temp_16[0] == ")"):  #141 (line in Coconut source)
                                    _coconut_match_set_name_arg = _coconut_match_temp_15[0]  #141 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut.list(_coconut_match_temp_16)[1:]  #141 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_17  #141 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                            if _coconut_case_match_check_0:  #141 (line in Coconut source)
                                arg = _coconut_match_set_name_arg  #141 (line in Coconut source)
                                rest = _coconut_match_set_name_rest  #141 (line in Coconut source)
                            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #141 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ([arg], [")"] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
                            return ([*done, arg], rest)  #141 (line in Coconut source)
                    return _coconut_tail_call_of(error)(f"happy: can't read {' '.join(words)}")  #142 (line in Coconut source)



            if _coconut_match_check_1 is False:  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _arguments', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            return None  #136 (line in Coconut source)

    _coconut_recursive_func_1 = _arguments  #136 (line in Coconut source)



def _quoted(name: str) -> str:  #145 (line in Coconut source)
    return f"'{name}'"  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _right(text: str) -> _Right:  #148 (line in Coconut source)
    _coconut_where_words_0 = _words(text) if text.strip() else []  #152 (line in Coconut source)
    _coconut_where_at_0 = _coconut_where_words_0.index("%prec") if "%prec" in _coconut_where_words_0 else len(_coconut_where_words_0)  #153 (line in Coconut source)
    _coconut_where_prec_0 = _coconut_where_words_0[_coconut_where_at_0 + 1:_coconut_where_at_0 + 2]  #154 (line in Coconut source)
    _coconut_where_plain_0 = [w for w in _coconut_where_words_0[:_coconut_where_at_0] + _coconut_where_words_0[_coconut_where_at_0 + 2:] if w != "%shift"]  #155 (line in Coconut source)
    _coconut_where_terms_0, _coconut_where_rest_0 = _terms(_coconut_where_plain_0, [])  #156 (line in Coconut source)


    # Parameters:


    if not _coconut_where_rest_0:  #149 (line in Coconut source)
        return _Right(_coconut_where_terms_0, _coconut_where_prec_0[0] if _coconut_where_prec_0 else None, "%shift" in _coconut_where_words_0)  #149 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #149 (line in Coconut source)
        f"happy: can't read the rule {text!r}")  #150 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_right)  #148 (line in Coconut source)


if TYPE_CHECKING:  #162 (line in Coconut source)
    _Inst = _coconut.TypeAliasType("_Inst", '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[str]])')  # type: _coconut.typing.TypeAlias  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    _Inst = _coconut_type_alias('_Inst', '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[str]])', _coconut.globals())  #162 (line in Coconut source)



class _Rule(_coconut.NamedTuple("_Rule", [("name", 'str'), ("params", '_coconut.typing.Sequence[str]'), ("rights", '_coconut.typing.Sequence[((_coconut.typing.Tuple[_Right, T.Any]))]')])):  #165 (line in Coconut source)
    """
    data Rule e = Rule RuleName [RuleName] [Prod e] (Maybe String)
    """  #168 (line in Coconut source)


    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('name', 'params', 'rights')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        name: str  #165 (line in Coconut source)
        params: _coconut.typing.Sequence[str]  #165 (line in Coconut source)
        rights: _coconut.typing.Sequence[((_coconut.typing.Tuple[_Right, T.Any]))]  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, params, rights,) = _coconut.data_field_getters(3)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'params', 'rights'))  #165 (line in Coconut source)

class _Made(_coconut.NamedTuple("_Made", [("name", 'str'), ("rights", '_coconut.typing.Sequence[((_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[int], T.Any, _Right]))]'), ("used", 'frozenset[_Inst]')])):  #171 (line in Coconut source)
    """
    data Rule1 e = Rule1 RuleName [Prod1 e] (Maybe (String, Subst))
    -- a rule without parameters, and those with them that it uses
    """  #175 (line in Coconut source)


    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('name', 'rights', 'used')  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        name: str  #171 (line in Coconut source)
        rights: _coconut.typing.Sequence[((_coconut.typing.Tuple[_coconut.typing.Sequence[str], _coconut.typing.Sequence[int], T.Any, _Right]))]  #171 (line in Coconut source)
        used: frozenset[_Inst]  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, rights, used,) = _coconut.data_field_getters(3)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'rights', 'used'))  #171 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def _read_rule(name: str, alternatives: T.Any) -> _Rule:  #178 (line in Coconut source)
    _coconut_case_match_to_1 = _terms(_words(name), [])  #179 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #180 (line in Coconut source)
    if TYPE_CHECKING:  #180 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #180 (line in Coconut source)
        _coconut_match_set_name_plain = _coconut.unmatched  #180 (line in Coconut source)
        _coconut_match_set_name_params = _coconut.unmatched  #180 (line in Coconut source)
        plain = _coconut.unmatched  #180 (line in Coconut source)
        params = _coconut.unmatched  #180 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #180 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_case_match_to_1[0]  #180 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_case_match_to_1[1]  #180 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 1) and ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 0):  #180 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_temp_20[0]  #180 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_22, _Term):  #180 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Term and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, _Term, '_Term', 3)  #180 (line in Coconut source)
                if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_23[2] is False):  #180 (line in Coconut source)
                    _coconut_match_set_name_plain = _coconut_match_temp_23[0]  #180 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_23[1]  #180 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #180 (line in Coconut source)
    if _coconut_case_match_check_1:  #180 (line in Coconut source)
        plain = _coconut_match_set_name_plain  #180 (line in Coconut source)
        params = _coconut_match_set_name_params  #180 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #180 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ([_Term(plain, params, False)], [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #180 (line in Coconut source)
        return _Rule(  #180 (line in Coconut source)
            plain,  #181 (line in Coconut source)
            [*map(((lambda _coconut_obj: _coconut_obj.name) if TYPE_CHECKING else _coconut.operator.attrgetter("name")), params),],  #182 (line in Coconut source)
            [(_right(text), action) for text, action in alternatives])  #183 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"happy: {name!r} isn't a name for a rule")  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_rule)  #178 (line in Coconut source)


def _inst_name(name: str, args: _coconut.typing.Sequence[str]) -> str:  #188 (line in Coconut source)
    return (name if not args else f"{name}({', '.join(args)})")  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inst_name)  #188 (line in Coconut source)


def _from_term(known: T.Mapping[str, str], term: _Term) -> (_coconut.typing.Tuple[str, frozenset[_Inst]]):  #193 (line in Coconut source)
    """
    from_term :: Subst -> Term -> M1 RuleName
    -- its name, and the rules with parameters that are used for it
    """  #197 (line in Coconut source)
    _coconut_where_found_1 = [_from_term(known, t) for t in term.args]  #202 (line in Coconut source)
    _coconut_where_args_1 = tuple([_coconut_obj[0] for _coconut_obj in _coconut_where_found_1])  #203 (line in Coconut source)


    return ((term.name if (__coconut_none_coalesce_0__ := known.get(term.name)) is None else __coconut_none_coalesce_0__), _coconut.frozenset()) if not term.args else (  #198 (line in Coconut source)
        _inst_name(term.name, _coconut_where_args_1),  #199 (line in Coconut source)
        frozenset([(term.name, _coconut_where_args_1),]).union(*map(_coconut.operator.itemgetter((1)), _coconut_where_found_1)))  #200 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_term)  #193 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _instance(rule: _Rule, args: _coconut.typing.Sequence[str]) -> _Made:  #206 (line in Coconut source)
    """
    inst_rule :: Rule e -> [RuleName] -> M2 (Rule1 e)
    """  #209 (line in Coconut source)
    _coconut_where_known_0 = dict(zip(rule.params, args))  #229 (line in Coconut source)
    _coconut_where_made_0 = [[_from_term(_coconut_where_known_0, t) for t in r.terms] for r, _ in rule.rights]  #230 (line in Coconut source)


    if len(args) == len(rule.params):  #226 (line in Coconut source)
        return _Made(  #210 (line in Coconut source)
            _inst_name(rule.name, args), [(  #211 (line in Coconut source)
                    tuple([_coconut_obj[0] for _coconut_obj in terms]),  #214 (line in Coconut source)
                    tuple(  #215 (line in Coconut source)
                        (i  #216 (line in Coconut source)
                        for i, t in enumerate(r.terms)  #217 (line in Coconut source)
                        if not t.quoted and t.name not in (ERROR, CATCH))),  #218 (line in Coconut source)
                    action,  #220 (line in Coconut source)
                    r)  #221 (line in Coconut source)
                for (r, action), terms in zip(rule.rights, _coconut_where_made_0)], _coconut.frozenset()  #223 (line in Coconut source)
            .union(*(used for terms in _coconut_where_made_0 for _, used in terms)))  #225 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #226 (line in Coconut source)
        f"happy: {rule.name} needs {len(rule.params)} arguments, not {len(args)}")  #227 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_instance)  #206 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _expanded(  #233 (line in Coconut source)
    rules: T.Mapping[str, _Rule],  #234 (line in Coconut source)
    made: T.Mapping[_Inst, _Made],  #235 (line in Coconut source)
    new: _coconut.typing.Sequence[_Made]  #236 (line in Coconut source)
    ) -> T.Mapping[_Inst, _Made]:  #237 (line in Coconut source)
    """
    make_insts :: Funs e -> [Inst] -> Set Inst -> Either String [Rule1 e]
    """  #240 (line in Coconut source)
    while True:  #233 (line in Coconut source)
        _coconut_where_missing_0 = {  #246 (line in Coconut source)
            inst: _instance(  #247 (line in Coconut source)
                (error(f"happy: there isn't a rule {inst[0]}") if (__coconut_none_coalesce_1__ := rules.get(inst[0])) is None else __coconut_none_coalesce_1__),  #248 (line in Coconut source)
                inst[1])  #249 (line in Coconut source)
            for m in new for inst in sorted(m.used) if inst not in made}  #251 (line in Coconut source)


        # Grammars:


        if not _coconut_where_missing_0:  #244 (line in Coconut source)
            return made  #244 (line in Coconut source)
        try:  #244 (line in Coconut source)
            _coconut_tre_check_0 = _expanded is _coconut_recursive_func_2  #244 (line in Coconut source)
        except _coconut.NameError:  #244 (line in Coconut source)
            _coconut_tre_check_0 = False  #244 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #244 (line in Coconut source)
            (rules, made, new,) = (rules, {**made, **_coconut_where_missing_0}, list(_coconut_where_missing_0.values()),)  #244 (line in Coconut source)
            continue  #244 (line in Coconut source)
        else:  #244 (line in Coconut source)
            return _coconut_tail_call_of(_expanded)(rules, {**made, **_coconut_where_missing_0}, list(_coconut_where_missing_0.values()))  #244 (line in Coconut source)
        return None  #233 (line in Coconut source)

_coconut_recursive_func_2 = _expanded  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expanded)  #233 (line in Coconut source)


def start_name(name: str) -> str:  #258 (line in Coconut source)
    """The name of the production for a start."""  #259 (line in Coconut source)
    return f"%start_{name}"  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(start_name)  #258 (line in Coconut source)


def toGrammar(  #263 (line in Coconut source)
    tokens: _coconut.typing.Iterable[str],  #264 (line in Coconut source)
    rules: T.Mapping[str, T.Any],  #265 (line in Coconut source)
    starts: _coconut.typing.Sequence[str],  #266 (line in Coconut source)
    precedence: _coconut.typing.Sequence[Precedence],  #267 (line in Coconut source)
    partial: bool  #268 (line in Coconut source)
    ) -> Grammar:  #269 (line in Coconut source)
    """
    mangler :: FilePath -> AbsSyn String -> Either [String] (Grammar, Directives)
    """  #272 (line in Coconut source)
    _coconut_where_read_0 = [_read_rule(name, alternatives) for name, alternatives in rules.items()]  #292 (line in Coconut source)
    _coconut_where_plain_1 = [_instance(r, ()) for r in _coconut_where_read_0 if not r.params]  #293 (line in Coconut source)
    _coconut_where_made_1 = [  #294 (line in Coconut source)
        *_coconut_where_plain_1,  #295 (line in Coconut source)
        *_expanded({r.name: r for r in _coconut_where_read_0 if r.params}, {}, _coconut_where_plain_1).values()]  #296 (line in Coconut source)
    _coconut_where_nonterminals_0 = [m.name for m in _coconut_where_made_1]  #298 (line in Coconut source)
    _coconut_where_firsts_0 = starts if starts else _coconut_where_nonterminals_0[:1]  #299 (line in Coconut source)
    _coconut_where_known_1 = [t if t[0] in "'\"" and len(t) > 2 else _quoted(t) for t in tokens]  #300 (line in Coconut source)
    _coconut_where_quoted_0 = list(dict.fromkeys(  #301 (line in Coconut source)
        (_plain_quotes(s)  #302 (line in Coconut source)
        for m in _coconut_where_made_1 for symbols, *_ in m.rights for s in symbols if s[0] in "'\"")))  #303 (line in Coconut source)
    _coconut_where_levels_0 = {  #305 (line in Coconut source)
        name: Prio(p.assoc, i)  #306 (line in Coconut source)
        for i, p in enumerate(precedence, 1)  #307 (line in Coconut source)
        for name in p.names}  #308 (line in Coconut source)


    return Grammar([  #273 (line in Coconut source)
            *(Production(start_name(s), (s,), (0,), None, No()) for s in _coconut_where_firsts_0), *(  #275 (line in Coconut source)
                Production(m.name, names, given, action, _priority(_coconut_where_levels_0, names, r))  #277 (line in Coconut source)
                for m in  #278 (line in Coconut source)
                _coconut_where_made_1 for symbols, given, action, r in m.rights  #279 (line in Coconut source)
                for names in [  #280 (line in Coconut source)
                    tuple(  #281 (line in Coconut source)
                        (_resolved(_coconut_where_known_1, set(_coconut_where_nonterminals_0), m.name, s) for s in symbols)),])],  #282 (line in Coconut source)
        _coconut_where_firsts_0, _coconut_where_known_1 + [s for s in _coconut_where_quoted_0 if s not in _coconut_where_known_1],  #288 (line in Coconut source)
        partial, _coconut_where_levels_0)  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toGrammar)  #263 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _plain_quotes(name: str) -> str:  #312 (line in Coconut source)
    """A token that's written in either kind of quotes."""  #313 (line in Coconut source)
    return _coconut_tail_call_of(_quoted)(name[1:-1])  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_quotes)  #312 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def _resolved(known: _coconut.typing.Sequence[str], nonterminals: set[str], rule: str, symbol: str) -> str:  #317 (line in Coconut source)
    if symbol[0] in "'\"":  #318 (line in Coconut source)
        return _coconut_tail_call_of(_plain_quotes)(symbol)  #318 (line in Coconut source)
    if symbol in nonterminals or symbol in (ERROR, CATCH):  #319 (line in Coconut source)
        return symbol  #319 (line in Coconut source)
    if _quoted(symbol) in known:  #320 (line in Coconut source)
        return _coconut_tail_call_of(_quoted)(symbol)  #320 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"happy: {symbol} isn't a token or a rule, in {rule}")  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #317 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def _priority(levels: T.Mapping[str, Priority], symbols: _coconut.typing.Sequence[str], r: _Right) -> Priority:  #325 (line in Coconut source)
    """
    mkPrec :: [Name] -> Prec -> Either String Priority
    -- that of %prec, %shift, or else of the last token
    """  #329 (line in Coconut source)
    _coconut_where_last_0 = [s for s in symbols if s[0] == "'"][-1:]  #333 (line in Coconut source)


    if r.shift:  #330 (line in Coconut source)
        return PrioLowest()  #330 (line in Coconut source)
    if r.prec is not None:  #332 (line in Coconut source)
        if (__coconut_none_coalesce_2__ := levels.get(r.prec)) is None:  #331 (line in Coconut source)
            return _coconut_tail_call_of(error)(f"happy: {r.prec} doesn't have a precedence")  #331 (line in Coconut source)
        return __coconut_none_coalesce_2__  #331 (line in Coconut source)
    if _coconut_where_last_0:  #332 (line in Coconut source)
        return _coconut_tail_call_of(levels.get)(_coconut_where_last_0[0][1:-1], No())  #332 (line in Coconut source)
    return No()  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_priority)  #325 (line in Coconut source)


__all__ = [  #336 (line in Coconut source)
    "CATCH",  #337 (line in Coconut source)
    "EOF",  #338 (line in Coconut source)
    "ERROR",  #339 (line in Coconut source)
    "Grammar",  #340 (line in Coconut source)
    "left",  #341 (line in Coconut source)
    "nonassoc",  #342 (line in Coconut source)
    "Precedence",  #343 (line in Coconut source)
    "Prio",  #344 (line in Coconut source)
    "Priority",  #345 (line in Coconut source)
    "Production",  #346 (line in Coconut source)
    "right",  #347 (line in Coconut source)
    "start_name",  #348 (line in Coconut source)
    "toGrammar"]  #349 (line in Coconut source)
