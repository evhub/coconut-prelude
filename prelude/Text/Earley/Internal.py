#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3b7ce5b6

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Text/Earley/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Earley.Internal: Earley's algorithm, for Text.Earley.Parser and
Text.Earley.Generator.

A grammar is put into a table of rules, each of them some lines (one for each
alternative) of steps. A state is how far a line is, and at each position in the
input the states there are worked through, which makes the states of the next
one. Results are only described while parsing: what they are is worked out
when they're asked for, from the first to the last of what they depend on, so
neither takes a deep stack.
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



import itertools as _itertools  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.types import NonTermination  #16 (line in Coconut source)
from prelude.Text.Earley.Grammar import Alts  #17 (line in Coconut source)
from prelude.Text.Earley.Grammar import Named  #17 (line in Coconut source)
from prelude.Text.Earley.Grammar import NonTerminal  #17 (line in Coconut source)
from prelude.Text.Earley.Grammar import Prod  #17 (line in Coconut source)
from prelude.Text.Earley.Grammar import Terminal  #17 (line in Coconut source)
from prelude.Text.Earley.Grammar import _Ap  #17 (line in Coconut source)
from prelude.Text.Earley.Grammar import _Map  #17 (line in Coconut source)
from prelude.Text.Earley.Grammar import _Pure  #17 (line in Coconut source)
from prelude.Text.Earley.Grammar import asProd  #17 (line in Coconut source)


# Grammars, as tables:


class _coconut_union__Step(_coconut.union_base):  #23 (line in Coconut source)
    """What a line goes on with."""  #24 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Match], _coconut.typing.Type[_Use], _coconut.typing.Type[_Say]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Step]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('_Match', '_Use', '_Say')  #23 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Step'))(_coconut_union__Step)  #23 (line in Coconut source)
class _Match(_coconut_union__Step, _coconut.typing.NamedTuple("_Match", [("test", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('test',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        test: _coconut.typing.Callable[[T.Any], T.Any]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (test,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('test',))  #25 (line in Coconut source)
class _Use(_coconut_union__Step, _coconut.typing.NamedTuple("_Use", [("number", 'int')]), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('number',)  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        number: int  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #26 (line in Coconut source)
class _Say(_coconut_union__Step, _coconut.typing.NamedTuple("_Say", [("name", 'T.Any')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('name',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        name: T.Any  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #27 (line in Coconut source)


if TYPE_CHECKING:  #23 (line in Coconut source)
    _Step = _Match | _Use | _Say  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union__Step.__union_variants__ = (_Match, _Use, _Say)  #23 (line in Coconut source)
    _coconut_union__Step.__union__ = _coconut_union__Step  #23 (line in Coconut source)
    _Step = _coconut_union__Step  #23 (line in Coconut source)

class _coconut_union__Op(_coconut.union_base):  #30 (line in Coconut source)
    """How a line's result is made: these work on a stack, and _Take puts the next step's result on it."""  #31 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Take], _coconut.typing.Type[_Value], _coconut.typing.Type[_Func], _coconut.typing.Type[_Call]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Op]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('_Take', '_Value', '_Func', '_Call')  #30 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Op'))(_coconut_union__Op)  #30 (line in Coconut source)
class _Take(_coconut_union__Op, _coconut.collections.namedtuple("_Take", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class _Value(_coconut_union__Op, _coconut.typing.NamedTuple("_Value", [("x", 'T.Any')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('x',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        x: T.Any  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #33 (line in Coconut source)
class _Func(_coconut_union__Op, _coconut.typing.NamedTuple("_Func", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('func',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #34 (line in Coconut source)
class _Call(_coconut_union__Op, _coconut.collections.namedtuple("_Call", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)



if TYPE_CHECKING:  #30 (line in Coconut source)
    _Op = _Take | _Value | _Func | _Call  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union__Op.__union_variants__ = (_Take, _Value, _Func, _Call)  #30 (line in Coconut source)
    _coconut_union__Op.__union__ = _coconut_union__Op  #30 (line in Coconut source)
    _Op = _coconut_union__Op  #30 (line in Coconut source)

class _Line(_coconut.typing.NamedTuple("_Line", [("steps", 'T.Tuple[_Step, ...]'), ("ops", 'T.Tuple[_Op, ...]')])):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('steps', 'ops')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        steps: T.Tuple[_Step, ...]  #38 (line in Coconut source)
        ops: T.Tuple[_Op, ...]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps, ops,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps', 'ops'))  #38 (line in Coconut source)


class _Rule(_coconut.typing.NamedTuple("_Rule", [("options", 'T.List[_Line]'), ("nulls", 'T.List[T.Any]')])):  #41 (line in Coconut source)
    """
    The lines of a rule, and all the results that it has without any input
    (but only some, if there's no end to them).
    """  #45 (line in Coconut source)


    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('options', 'nulls')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        options: T.List[_Line]  #41 (line in Coconut source)
        nulls: T.List[T.Any]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, nulls,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'nulls'))  #41 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    Table = _coconut.TypeAliasType("Table", 'T.List[_Rule]')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    Table = _coconut_type_alias('Table', 'T.List[_Rule]', _coconut.globals())  #48 (line in Coconut source)



if TYPE_CHECKING:  #51 (line in Coconut source)
    def _expanded(p: _coconut.typing.Union[Prod, _Op]) -> (_coconut.typing.Tuple[_coconut.typing.Union[Prod, None], _coconut.typing.Union[_Op, None], T.List[_coconut.typing.Union[Prod, _Op]]]):  #51 (line in Coconut source)
        """What a production's step and op are, and what else there's to do before the ones after it."""  #51 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Terminal, 'Terminal', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NonTerminal, 'NonTerminal', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Alts, 'Alts', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Named, 'Named', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _Pure, '_Pure', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _Map, '_Map', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _Ap, '_Ap', 2)  # type: _coconut_matched_fields  #60 (line in Coconut source)
        if _coconut.isinstance(p, Terminal):  #54 (line in Coconut source)
            _coconut_case_p_0 = p  #54 (line in Coconut source)
            return (_coconut_case_p_0, _Take(), [])  #54 (line in Coconut source)
        if _coconut.isinstance(p, NonTerminal):  #55 (line in Coconut source)
            _coconut_case_p_1 = p  #55 (line in Coconut source)
            return (_coconut_case_p_1, _Take(), [])  #55 (line in Coconut source)
        if _coconut.isinstance(p, Alts):  #56 (line in Coconut source)
            _coconut_case_p_2 = p  #56 (line in Coconut source)
            return (_coconut_case_p_2, _Take(), [])  #56 (line in Coconut source)
        if _coconut.isinstance(p, Named):  #57 (line in Coconut source)
            _coconut_case_p_3 = _coconut.fields_of(Named)(p)[0]  #57 (line in Coconut source)
            named = p  #57 (line in Coconut source)
            return (named, None, [_coconut_case_p_3,])  #57 (line in Coconut source)
        if _coconut.isinstance(p, _Pure):  #58 (line in Coconut source)
            x = _coconut.fields_of(_Pure)(p)[0]  #58 (line in Coconut source)
            return (None, _Value(x), [])  #58 (line in Coconut source)
        if _coconut.isinstance(p, _Map):  #59 (line in Coconut source)
            func = _coconut.fields_of(_Map)(p)[0]  #59 (line in Coconut source)
            _coconut_case_p_4 = _coconut.fields_of(_Map)(p)[1]  #59 (line in Coconut source)
            return (None, None, [_coconut_case_p_4, _Func(func)])  #59 (line in Coconut source)
        if _coconut.isinstance(p, _Ap):  #60 (line in Coconut source)
            funcs = _coconut.fields_of(_Ap)(p)[0]  #60 (line in Coconut source)
            args = _coconut.fields_of(_Ap)(p)[1]  #60 (line in Coconut source)
            return (None, None, [funcs, args, _Call()])  #60 (line in Coconut source)
        op = p  #61 (line in Coconut source)
        return (None, op, [])  #61 (line in Coconut source)


else:  #51 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": '_coconut.typing.Union[Prod, _Op]', "return": '(_coconut.typing.Tuple[_coconut.typing.Union[Prod, None], _coconut.typing.Union[_Op, None], T.List[_coconut.typing.Union[Prod, _Op]]])'})  #51 (line in Coconut source)
    def _expanded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #51 (line in Coconut source)
        """What a production's step and op are, and what else there's to do before the ones after it."""  #51 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #51 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #51 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #51 (line in Coconut source)
        if not _coconut_match_check_0:  #54 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Terminal):  #54 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0  #54 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Terminal, 'Terminal', 1)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                p = _coconut_match_set_name_p  #54 (line in Coconut source)

                return (p, _Take(), [])  #54 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, NonTerminal):  #55 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_2  #55 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, NonTerminal, 'NonTerminal', 1)  # type: _coconut_matched_fields  #55 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                p = _coconut_match_set_name_p  #55 (line in Coconut source)

                return (p, _Take(), [])  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #56 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Alts):  #56 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_4  #56 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Alts, 'Alts', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                p = _coconut_match_set_name_p  #56 (line in Coconut source)

                return (p, _Take(), [])  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("named" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("named")  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Named):  #57 (line in Coconut source)
                    _coconut_match_set_name_named = _coconut_match_temp_6  #57 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Named, 'Named', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #57 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_7[0]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                named = _coconut_match_set_name_named  #57 (line in Coconut source)
                p = _coconut_match_set_name_p  #57 (line in Coconut source)

                return (named, None, [p,])  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Pure):  #58 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, _Pure, '_Pure', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #58 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)

                return (None, _Value(x), [])  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #59 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Map):  #59 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, _Map, '_Map', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #59 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11[0]  #59 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_11[1]  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                func = _coconut_match_set_name_func  #59 (line in Coconut source)
                p = _coconut_match_set_name_p  #59 (line in Coconut source)

                return (None, None, [p, _Func(func)])  #59 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Ap):  #60 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, _Ap, '_Ap', 2)  # type: _coconut_matched_fields  #60 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #60 (line in Coconut source)
                        _coconut_match_set_name_funcs = _coconut_match_temp_13[0]  #60 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_13[1]  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                funcs = _coconut_match_set_name_funcs  #60 (line in Coconut source)
                args = _coconut_match_set_name_args  #60 (line in Coconut source)

                return (None, None, [funcs, args, _Call()])  #60 (line in Coconut source)

        if not _coconut_match_check_0:  #61 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #61 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_14  #61 (line in Coconut source)
                if not _coconut_match_kwargs:  #61 (line in Coconut source)
                    _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                op = _coconut_match_set_name_op  #61 (line in Coconut source)

                return (None, op, [])  #61 (line in Coconut source)



        if _coconut_match_check_0 is False:  #51 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expanded:', _coconut_match_args, _coconut_match_kwargs)  #51 (line in Coconut source)




def _flat(p: Prod) -> (_coconut.typing.Tuple[T.List[Prod], T.Tuple[_Op, ...]]):  #64 (line in Coconut source)
    """The steps of a production, as productions, and how to make its result."""  #65 (line in Coconut source)

    def step(todo: T.Any) -> T.Any:  #67 (line in Coconut source)
        if todo is None:  #68 (line in Coconut source)
            return None  #69 (line in Coconut source)
        here, rest = todo  #70 (line in Coconut source)
        prod, op, more = _expanded(here)  #71 (line in Coconut source)
        return ((prod, op), reduce(lambda after, x: (x, after), reversed(more), rest))  #72 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T})  #67 (line in Coconut source)


    parts = list(unfold(step, (p, None)))  #74 (line in Coconut source)
    return ([prod for prod, _ in parts if prod is not None], tuple((op for _, op in parts if op is not None)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #64 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def _lines_of(p: Prod) -> _coconut.typing.Iterable[Prod]:  #78 (line in Coconut source)
        """The lines of a rule."""  #78 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, NonTerminal, 'NonTerminal', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Alts, 'Alts', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if _coconut.isinstance(p, NonTerminal):  #81 (line in Coconut source)
            production = _coconut.fields_of(NonTerminal)(p)[0]  #81 (line in Coconut source)
            return _lines_of(production()) if (isinstance)(production(), Alts) else [production(),]  #81 (line in Coconut source)
        if _coconut.isinstance(p, Alts):  #82 (line in Coconut source)
            options = _coconut.fields_of(Alts)(p)[0]  #82 (line in Coconut source)
            return options  #82 (line in Coconut source)
        return [p,]  #83 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'Prod', "return": '_coconut.typing.Iterable[Prod]'})  #79 (line in Coconut source)
    def _lines_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """The lines of a rule."""  #78 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #78 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #78 (line in Coconut source)
        while True:  #78 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            if not _coconut_match_check_1:  #81 (line in Coconut source)
                if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #81 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, NonTerminal):  #81 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, NonTerminal, 'NonTerminal', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_production = _coconut_match_temp_16[0]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_1 = True  #81 (line in Coconut source)
                if _coconut_match_check_1:  #81 (line in Coconut source)
                    production = _coconut_match_set_name_production  #81 (line in Coconut source)

                    if (isinstance)(production(), Alts):  #81 (line in Coconut source)
                        try:  #81 (line in Coconut source)
                            _coconut_tre_check_0 = _lines_of is _coconut_recursive_func_0  #81 (line in Coconut source)
                        except _coconut.NameError:  #81 (line in Coconut source)
                            _coconut_tre_check_0 = False  #81 (line in Coconut source)
                        if _coconut_tre_check_0:  #81 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(production())  #81 (line in Coconut source)
                            continue  #81 (line in Coconut source)
                        else:  #81 (line in Coconut source)
                            return _coconut_tail_call_of(_lines_of)(production())  #81 (line in Coconut source)
                    return [production(),]  #81 (line in Coconut source)

            if not _coconut_match_check_1:  #82 (line in Coconut source)
                if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #82 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Alts):  #82 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Alts, 'Alts', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_options = _coconut_match_temp_18[0]  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_1 = True  #82 (line in Coconut source)
                if _coconut_match_check_1:  #82 (line in Coconut source)
                    options = _coconut_match_set_name_options  #82 (line in Coconut source)

                    return options  #82 (line in Coconut source)

            if not _coconut_match_check_1:  #83 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #83 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_19  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_1 = True  #83 (line in Coconut source)
                if _coconut_match_check_1:  #83 (line in Coconut source)
                    p = _coconut_match_set_name_p  #83 (line in Coconut source)

                    return [p,]  #83 (line in Coconut source)



            if _coconut_match_check_1 is False:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _lines_of:', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            return None  #78 (line in Coconut source)

    _coconut_recursive_func_0 = _lines_of  #78 (line in Coconut source)



def tableOf(p: T.Any) -> Table:  #86 (line in Coconut source)
    """The rules of a grammar, whose first one is p itself."""  #87 (line in Coconut source)
    start = asProd(p)  #88 (line in Coconut source)
    rules: T.List[(_coconut.typing.Tuple[Prod, T.List[(_coconut.typing.Tuple[T.List[Prod], T.Tuple[_Op, ...]])]])] = [(start, [_flat(start),]),]  #89 (line in Coconut source)
    numbers: T.Dict[int, int] = {}  #90 (line in Coconut source)

    def number(prod: Prod) -> int:  #92 (line in Coconut source)
        if id(prod) not in numbers:  #93 (line in Coconut source)
            numbers.setdefault(id(prod), len(rules))  #94 (line in Coconut source)
            rules.append((prod, list(map(_flat, _lines_of(prod)))))  #95 (line in Coconut source)
        return numbers[id(prod)]  #96 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(number, None, lambda: {"Prod": lambda: Prod, "int": lambda: int})  #92 (line in Coconut source)


    if TYPE_CHECKING:  #98 (line in Coconut source)
        def step_of(prod: Prod) -> _Step:  #98 (line in Coconut source)

            _coconut_case_fields_9 = _coconut_match_fields(None, Terminal, 'Terminal', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
            _coconut_case_fields_10 = _coconut_match_fields(None, Named, 'Named', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
            if _coconut.isinstance(prod, Terminal):  #100 (line in Coconut source)
                test = _coconut.fields_of(Terminal)(prod)[0]  #100 (line in Coconut source)
                return _Match(test)  #100 (line in Coconut source)
            if _coconut.isinstance(prod, Named):  #101 (line in Coconut source)
                name = _coconut.fields_of(Named)(prod)[1]  #101 (line in Coconut source)
                return _Say(name)  #101 (line in Coconut source)
            return _Use(number(prod))  #102 (line in Coconut source)

# (this goes on to the rules that it adds)
    else:  #98 (line in Coconut source)
        @_coconut_match_params('0 prod', {"prod": 'Prod', "return": '_Step'}, closure={"Prod": lambda: Prod, "_Step": lambda: _Step})  #98 (line in Coconut source)
        def step_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #98 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
            if not _coconut_match_check_2:  #100 (line in Coconut source)
                if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Terminal):  #100 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Terminal, 'Terminal', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_test = _coconut_match_temp_21[0]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_2 = True  #100 (line in Coconut source)
                if _coconut_match_check_2:  #100 (line in Coconut source)
                    test = _coconut_match_set_name_test  #100 (line in Coconut source)

                    return _Match(test)  #100 (line in Coconut source)

            if not _coconut_match_check_2:  #101 (line in Coconut source)
                if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #101 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Named):  #101 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Named, 'Named', 2)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #101 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_23[1]  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_2 = True  #101 (line in Coconut source)
                if _coconut_match_check_2:  #101 (line in Coconut source)
                    name = _coconut_match_set_name_name  #101 (line in Coconut source)

                    return _Say(name)  #101 (line in Coconut source)

            if not _coconut_match_check_2:  #102 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prod" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prod")  #102 (line in Coconut source)
                    _coconut_match_set_name_prod = _coconut_match_temp_24  #102 (line in Coconut source)
                    if not _coconut_match_kwargs:  #102 (line in Coconut source)
                        _coconut_match_check_2 = True  #102 (line in Coconut source)
                if _coconut_match_check_2:  #102 (line in Coconut source)
                    prod = _coconut_match_set_name_prod  #102 (line in Coconut source)

                    return _Use(number(prod))  #102 (line in Coconut source)



            if _coconut_match_check_2 is False:  #98 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def step_of:', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




    lines = [[_Line(tuple(map(step_of, steps)), ops) for steps, ops in options] for _, options in rules]  #105 (line in Coconut source)
    nullable = _nullable(lines)  #106 (line in Coconut source)
    nulls = _coconut_partial(_nulls, lines, nullable, {}, frozenset())  #107 (line in Coconut source)
    return [_Rule(options, nulls(i)[0]) for i, options in enumerate(lines)]  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableOf)  #86 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def _nullable(lines: T.List[T.List[_Line]]) -> frozenset[int]:  #111 (line in Coconut source)
    """The rules that match nothing at all, among others."""  #112 (line in Coconut source)

    def more(known: frozenset[int]) -> frozenset[int]:  #114 (line in Coconut source)
        return frozenset(  #115 (line in Coconut source)
            (i for i, options in enumerate(lines)  #116 (line in Coconut source)
            if i in known or any((all((_is_null(known, step) for step in line.steps)) for line in options))))  #117 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(more, None, lambda: {"frozenset": lambda: frozenset, "int": lambda: int})  #114 (line in Coconut source)


    return _coconut_tail_call_of(_settled)(more, frozenset())  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nullable)  #111 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def _settled(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_A_0], x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #123 (line in Coconut source)
    """The first that func doesn't change, from x on."""  #124 (line in Coconut source)
    while True:  #123 (line in Coconut source)
        y = func(x)  #125 (line in Coconut source)
        if y == x:  #126 (line in Coconut source)
            return x  #126 (line in Coconut source)
        try:  #126 (line in Coconut source)
            _coconut_tre_check_0 = _settled is _coconut_recursive_func_1  #126 (line in Coconut source)
        except _coconut.NameError:  #126 (line in Coconut source)
            _coconut_tre_check_0 = False  #126 (line in Coconut source)
        if _coconut_tre_check_0:  #126 (line in Coconut source)
            (func, x,) = (func, y,)  #126 (line in Coconut source)
            continue  #126 (line in Coconut source)
        else:  #126 (line in Coconut source)
            return _coconut_tail_call_of(_settled)(func, y)  #126 (line in Coconut source)
        return None  #123 (line in Coconut source)


_coconut_recursive_func_1 = _settled  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settled)  #123 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    def _is_null(known: frozenset[int], step: _Step) -> bool:  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(step, _Match) or _coconut.isinstance(step, _Say) or _coconut.isinstance(step, _Use):  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(step)  #129 (line in Coconut source)
        if _coconut.isinstance(step, _Match):  #131 (line in Coconut source)
            return False  #131 (line in Coconut source)
        if _coconut.isinstance(step, _Say):  #132 (line in Coconut source)
            return True  #132 (line in Coconut source)
        if _coconut.isinstance(step, _Use):  #133 (line in Coconut source)
            number = step.number  #133 (line in Coconut source)
            return number in known  #133 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('2 known, step', {"known": 'frozenset[int]', "step": '_Step', "return": 'bool'})  #129 (line in Coconut source)
    def _is_null(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_3:  #131 (line in Coconut source)
            if _coconut_match_args_len == 2:  #131 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Match):  #131 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Match and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, _Match, '_Match', 1)  #131 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_3 = True  #131 (line in Coconut source)
            if _coconut_match_check_3:  #131 (line in Coconut source)

                return False  #131 (line in Coconut source)

        if not _coconut_match_check_3:  #132 (line in Coconut source)
            if _coconut_match_args_len == 2:  #132 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Say):  #132 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Say and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, _Say, '_Say', 1)  #132 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_3 = True  #132 (line in Coconut source)
            if _coconut_match_check_3:  #132 (line in Coconut source)

                return True  #132 (line in Coconut source)

        if not _coconut_match_check_3:  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("known" not in _coconut_match_kwargs):  #133 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, _Use):  #133 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is _Use and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, _Use, '_Use', 1)  #133 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_number = _coconut_match_temp_30[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_3 = True  #133 (line in Coconut source)
            if _coconut_match_check_3:  #133 (line in Coconut source)
                known = _coconut_match_set_name_known  #133 (line in Coconut source)
                number = _coconut_match_set_name_number  #133 (line in Coconut source)

                return number in known  #133 (line in Coconut source)



        if _coconut_match_check_3 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_null:', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




def _nulls(  #136 (line in Coconut source)
    lines: T.List[T.List[_Line]],  #137 (line in Coconut source)
    nullable: frozenset[int],  #138 (line in Coconut source)
    known: T.Dict[int, T.List[T.Any]],  #139 (line in Coconut source)
    inside: frozenset[int],  #140 (line in Coconut source)
    number: int,  #141 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.List[T.Any], bool]):  #142 (line in Coconut source)
    """
    A rule's results without input, and whether that's all of them: a rule
    that's in itself without input has no end of them, so those are left out.
    """  #146 (line in Coconut source)
    if number in inside or number not in nullable:  #147 (line in Coconut source)
        return ([], number not in inside)  #148 (line in Coconut source)
    if number in known:  #149 (line in Coconut source)
        return (known[number], True)  #150 (line in Coconut source)
    within = _coconut_partial(_nulls, lines, nullable, known, inside | {number})  #151 (line in Coconut source)
    options = [  #152 (line in Coconut source)
        (line, [within(step.number) for step in line.steps if (isinstance)(step, _Use)])  #153 (line in Coconut source)
        for line in lines[number] if all((_is_null(nullable, step) for step in line.steps))]  #154 (line in Coconut source)
    found = [  #156 (line in Coconut source)
        madeOf(line, xs) for line, parts in options for xs in _itertools.product(*(values for values, _ in parts))]  #157 (line in Coconut source)
    every = all((whole for _, parts in options for _, whole in parts))  #159 (line in Coconut source)
    return (known.setdefault(number, found) if every else found, every)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nulls)  #136 (line in Coconut source)


def madeOf(line: _Line, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #163 (line in Coconut source)
    """The result of a line whose steps have these results."""  #164 (line in Coconut source)
    return reduce(_coconut_partial(_op, iter(xs)), line.ops, None)[0]  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(madeOf)  #163 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    def _op(xs: T.Iterator[T.Any], stack: T.Any, op: _Op) -> T.Any:  #168 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #168 (line in Coconut source)
            if _coconut.isinstance(op, _Take) or _coconut.isinstance(op, _Value):  #168 (line in Coconut source)
                pass  #168 (line in Coconut source)
            elif _coconut.isinstance(op, _Func):  #168 (line in Coconut source)
                _coconut.match_unhandled(op)  #168 (line in Coconut source)
                if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #168 (line in Coconut source)
                    pass  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #168 (line in Coconut source)
            elif _coconut.isinstance(op, _Call):  #168 (line in Coconut source)
                _coconut.match_unhandled(op)  #168 (line in Coconut source)
                if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #168 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = stack[1]  #168 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #168 (line in Coconut source)
                        pass  #168 (line in Coconut source)
                    else:  #168 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #168 (line in Coconut source)
            else:  #168 (line in Coconut source)
                _coconut.match_must_be_total(op)  #168 (line in Coconut source)
        if _coconut.isinstance(op, _Take):  #170 (line in Coconut source)
            return (next(xs), stack)  #170 (line in Coconut source)
        if _coconut.isinstance(op, _Value):  #171 (line in Coconut source)
            _coconut_case_x_0 = op.x  #171 (line in Coconut source)
            return (_coconut_case_x_0, stack)  #171 (line in Coconut source)
        _coconut_case_item_0 = stack  #172 (line in Coconut source)
        if _coconut.isinstance(op, _Func) and _coconut.bool():  #172 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #172 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #172 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #172 (line in Coconut source)
            _coconut_case_stack_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #172 (line in Coconut source)
            _coconut_case_func_0 = op.func  #172 (line in Coconut source)
            return (_coconut_case_func_0(_coconut_case_x_1), _coconut_case_stack_0)  #172 (line in Coconut source)
        _coconut_case_item_1 = stack  #173 (line in Coconut source)
        if _coconut.isinstance(op, _Call) and _coconut.bool():  #173 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #173 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #173 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #173 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #173 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #173 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #173 (line in Coconut source)
            _coconut_case_func_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #173 (line in Coconut source)
            _coconut_case_stack_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #173 (line in Coconut source)
            return (_coconut_case_func_1(_coconut_case_x_2), _coconut_case_stack_1)  #173 (line in Coconut source)


# Results:


        raise _coconut.NotImplementedError  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    @_coconut_match_params('3 xs, stack, op', {"xs": 'T.Iterator[T.Any]', "stack": 'T.Any', "op": '_Op', "return": 'T.Any'})  #168 (line in Coconut source)
    def _op(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        if not _coconut_match_check_4:  #170 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("xs" not in _coconut_match_kwargs) and ("stack" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[1]  #170 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, _Take):  #170 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is _Take and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, _Take, '_Take', 0)  #170 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_4 = True  #170 (line in Coconut source)
            if _coconut_match_check_4:  #170 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #170 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #170 (line in Coconut source)

                return (next(xs), stack)  #170 (line in Coconut source)

        if not _coconut_match_check_4:  #171 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("stack" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[1]  #171 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, _Value):  #171 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is _Value and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, _Value, '_Value', 1)  #171 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_4 = True  #171 (line in Coconut source)
            if _coconut_match_check_4:  #171 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #171 (line in Coconut source)
                x = _coconut_match_set_name_x  #171 (line in Coconut source)

                return (x, stack)  #171 (line in Coconut source)

        if not _coconut_match_check_4:  #172 (line in Coconut source)
            if _coconut_match_args_len == 3:  #172 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1]  #172 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2]  #172 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2) and (_coconut.isinstance(_coconut_match_temp_36, _Func)):  #172 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35[0]  #172 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_match_temp_35[1]  #172 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _Func and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, _Func, '_Func', 1)  #172 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_37[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_4 = True  #172 (line in Coconut source)
            if _coconut_match_check_4:  #172 (line in Coconut source)
                x = _coconut_match_set_name_x  #172 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #172 (line in Coconut source)
                func = _coconut_match_set_name_func  #172 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #172 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _op:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)

                return (func(x), stack)  #172 (line in Coconut source)

        if not _coconut_match_check_4:  #173 (line in Coconut source)
            if _coconut_match_args_len == 3:  #173 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #173 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2]  #173 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 2) and (_coconut.isinstance(_coconut_match_temp_39, _Call)):  #173 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38[0]  #173 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_38[1]  #173 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Call and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, _Call, '_Call', 0)  #173 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2) and (_coconut_match_temp_41 is not None):  #173 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_40[0]  #173 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_40[1]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_4 = True  #173 (line in Coconut source)
            if _coconut_match_check_4:  #173 (line in Coconut source)
                x = _coconut_match_set_name_x  #173 (line in Coconut source)
                func = _coconut_match_set_name_func  #173 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #173 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #173 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _op:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)

                return (func(x), stack)  #173 (line in Coconut source)






        if _coconut_match_check_4 is False:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _op:', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)




if TYPE_CHECKING:  # a linked list of the results of a line's steps so far, the last one first  #179 (line in Coconut source)
    _Got = _coconut.TypeAliasType("_Got", 'T.Any')  # type: _coconut.typing.TypeAlias  # a linked list of the results of a line's steps so far, the last one first  #179 (line in Coconut source)
else:  # a linked list of the results of a line's steps so far, the last one first  #179 (line in Coconut source)
    _Got = _coconut_type_alias('_Got', 'T.Any', _coconut.globals())  # a linked list of the results of a line's steps so far, the last one first  #179 (line in Coconut source)



class _coconut_union_Results(_coconut.union_base):  #182 (line in Coconut source)
    """Results that are only worked out when they're needed, and then kept in found."""  #183 (line in Coconut source)
    __slots__ = ()  #182 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Parts], _coconut.typing.Type[_Around]], ...]]'  #182 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Results]]'  #182 (line in Coconut source)
    else:  #182 (line in Coconut source)
        _coconut_union_variants = ('_Parts', '_Around')  #182 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Results'))(_coconut_union_Results)  #182 (line in Coconut source)
class _Parts(_coconut_union_Results, _coconut.typing.NamedTuple("_Parts", [("parts", 'T.List[(_coconut.typing.Tuple[_Line, _Got])]'), ("found", 'T.List[T.List[T.Any]]'), ("begun", 'T.List[bool]')]), _coconut.union_variant):  #184 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('parts', 'found', 'begun')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        parts: T.List[(_coconut.typing.Tuple[_Line, _Got])]  #184 (line in Coconut source)
        found: T.List[T.List[T.Any]]  #184 (line in Coconut source)
        begun: T.List[bool]  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, found, begun,) = _coconut.data_field_getters(3)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'found', 'begun'))  #184 (line in Coconut source)
class _Around(_coconut_union_Results, _coconut.typing.NamedTuple("_Around", [("inner", 'Results'), ("around", 'T.Any'), ("found", 'T.List[T.List[T.Any]]'), ("begun", 'T.List[bool]')]), _coconut.union_variant):  #185 (line in Coconut source)
    __slots__ = ()  #185 (line in Coconut source)
    _coconut_is_data = True  #185 (line in Coconut source)
    __match_args__ = ('inner', 'around', 'found', 'begun')  #185 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #185 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #185 (line in Coconut source)
    def __eq__(self, other):  #185 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #185 (line in Coconut source)
    def __hash__(self):  #185 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #185 (line in Coconut source)
    if not TYPE_CHECKING:  #185 (line in Coconut source)
        inner: Results  #185 (line in Coconut source)
        around: T.Any  #185 (line in Coconut source)
        found: T.List[T.List[T.Any]]  #185 (line in Coconut source)
        begun: T.List[bool]  #185 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #185 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #185 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #185 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #185 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #185 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, around, found, begun,) = _coconut.data_field_getters(4)  #185 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #185 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'around', 'found', 'begun'))  #185 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    Results = _Parts | _Around  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    _coconut_union_Results.__union_variants__ = (_Parts, _Around)  #182 (line in Coconut source)
    _coconut_union_Results.__union__ = _coconut_union_Results  #182 (line in Coconut source)
    Results = _coconut_union_Results  #182 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def _items(links: T.Any) -> _coconut.typing.Iterable[T.Any]:  #188 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(ident, links)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #188 (line in Coconut source)


def _delayed(got: _Got) -> T.List[Results]:  #191 (line in Coconut source)
    return [x for x in _items(got) if (isinstance)(x, Results)]  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delayed)  #191 (line in Coconut source)


if TYPE_CHECKING:  #194 (line in Coconut source)
    def _needs(results: Results) -> T.List[Results]:  #194 (line in Coconut source)
        """What results are made of."""  #194 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #194 (line in Coconut source)
            if _coconut.isinstance(results, _Parts) or _coconut.isinstance(results, _Around):  #194 (line in Coconut source)
                pass  #194 (line in Coconut source)
            else:  #194 (line in Coconut source)
                _coconut.match_must_be_total(results)  #194 (line in Coconut source)
        if _coconut.isinstance(results, _Parts):  #197 (line in Coconut source)
            parts = results.parts  #197 (line in Coconut source)
            return [x for _, got in parts for x in _delayed(got)]  #197 (line in Coconut source)
        if _coconut.isinstance(results, _Around):  #198 (line in Coconut source)
            inner = results.inner  #198 (line in Coconut source)
            around = results.around  #198 (line in Coconut source)
            return [inner, *(x for _, got in _items(around) for x in _delayed(got))]  #198 (line in Coconut source)


        raise _coconut.NotImplementedError  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    @_coconut_match_params('1 results', {"results": 'Results', "return": 'T.List[Results]'})  #194 (line in Coconut source)
    def _needs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """What results are made of."""  #194 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        if not _coconut_match_check_5:  #197 (line in Coconut source)
            if _coconut_match_args_len == 1:  #197 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, _Parts):  #197 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is _Parts and _coconut.len(_coconut_match_temp_42) == 3 else _coconut_match_data_fields(_coconut_match_temp_42, _Parts, '_Parts', 3)  #197 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #197 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_43[0]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_5 = True  #197 (line in Coconut source)
            if _coconut_match_check_5:  #197 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #197 (line in Coconut source)

                return [x for _, got in parts for x in _delayed(got)]  #197 (line in Coconut source)

        if not _coconut_match_check_5:  #198 (line in Coconut source)
            if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, _Around):  #198 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is _Around and _coconut.len(_coconut_match_temp_44) == 4 else _coconut_match_data_fields(_coconut_match_temp_44, _Around, '_Around', 4)  #198 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #198 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_45[0]  #198 (line in Coconut source)
                        _coconut_match_set_name_around = _coconut_match_temp_45[1]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_5 = True  #198 (line in Coconut source)
            if _coconut_match_check_5:  #198 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #198 (line in Coconut source)
                around = _coconut_match_set_name_around  #198 (line in Coconut source)

                return [inner, *(x for _, got in _items(around) for x in _delayed(got))]  #198 (line in Coconut source)



        if _coconut_match_check_5 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _needs:', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




if TYPE_CHECKING:  #201 (line in Coconut source)
    Build = _coconut.TypeAliasType("Build", '_coconut.typing.Callable[[_Line, _coconut.typing.Iterable[T.Any]], T.Any]')  # type: _coconut.typing.TypeAlias  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    Build = _coconut_type_alias('Build', '_coconut.typing.Callable[[_Line, _coconut.typing.Iterable[T.Any]], T.Any]', _coconut.globals())  #201 (line in Coconut source)



def _line_results(build: Build, line: _Line, got: _Got) -> T.List[T.Any]:  #204 (line in Coconut source)
    return [build(line, xs[::-1]) for xs in _itertools.product(*(  #205 (line in Coconut source)
        x.found[0] if (isinstance)(x, Results) else x for x in _items(got)))]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_results)  #204 (line in Coconut source)


if TYPE_CHECKING:  #210 (line in Coconut source)
    def _results(build: Build, results: Results) -> T.List[T.Any]:  #210 (line in Coconut source)
        """The results, when what they need is there."""  #210 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #210 (line in Coconut source)
            if _coconut.isinstance(results, _Parts) or _coconut.isinstance(results, _Around):  #210 (line in Coconut source)
                pass  #210 (line in Coconut source)
            else:  #210 (line in Coconut source)
                _coconut.match_must_be_total(results)  #210 (line in Coconut source)
        if _coconut.isinstance(results, _Parts):  #213 (line in Coconut source)
            parts = results.parts  #213 (line in Coconut source)
            return [x for line, got in reversed(parts) for x in _line_results(build, line, got)]  #213 (line in Coconut source)
        if _coconut.isinstance(results, _Around):  #214 (line in Coconut source)
            inner = results.inner  #214 (line in Coconut source)
            around = results.around  #214 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_lambda_0 = (lambda xs, _coconut_lambda_arg_1: ([(_line_results(build, line, (xs, got))) for [line, got] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #217 (line in Coconut source)
            else:  #217 (line in Coconut source)
                @_coconut_tco  #217 (line in Coconut source)
                @_coconut_match_params('2 xs, _coconut_match_arg_1')  #217 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)
                    _coconut_match_check_6 = False  #217 (line in Coconut source)
                    if TYPE_CHECKING:  #217 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_sentinel  #217 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_sentinel  #217 (line in Coconut source)
                        _coconut_match_set_name_got = _coconut_sentinel  #217 (line in Coconut source)
                        xs = _coconut_sentinel  #217 (line in Coconut source)
                        line = _coconut_sentinel  #217 (line in Coconut source)
                        got = _coconut_sentinel  #217 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_args[0]  #217 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[1]  #217 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2):  #217 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_46[0]  #217 (line in Coconut source)
                            _coconut_match_set_name_got = _coconut_match_temp_46[1]  #217 (line in Coconut source)
                            if not _coconut_match_kwargs:  #217 (line in Coconut source)
                                _coconut_match_check_6 = True  #217 (line in Coconut source)
                    if _coconut_match_check_6:  #217 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #217 (line in Coconut source)
                        line = _coconut_match_set_name_line  #217 (line in Coconut source)
                        got = _coconut_match_set_name_got  #217 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #217 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (xs, (line, got)) => _line_results(build, line, (xs, got))), _items(around), inner.found[0]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)
                    if _coconut_match_check_6 is False:  #217 (line in Coconut source)
                        raise _coconut_FunctionMatchError('(def (xs, (line, got)) => _line_results(build, line, (xs, got))), _items(around), inner.found[0]', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)
                    return _coconut_tail_call_of(_line_results)(build, line, (xs, got))  #217 (line in Coconut source)

            return reduce(  #214 (line in Coconut source)
                (((lambda xs, _coconut_lambda_arg_1: ([(_line_results(build, line, (xs, got))) for [line, got] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _items(around), inner.found[0])  #215 (line in Coconut source)


        raise _coconut.NotImplementedError  #210 (line in Coconut source)
else:  #210 (line in Coconut source)
    @_coconut_match_params('2 build, results', {"build": 'Build', "results": 'Results', "return": 'T.List[T.Any]'})  #210 (line in Coconut source)
    def _results(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """The results, when what they need is there."""  #210 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        if not _coconut_match_check_7:  #213 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("build" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_build = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #213 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, _Parts):  #213 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is _Parts and _coconut.len(_coconut_match_temp_47) == 3 else _coconut_match_data_fields(_coconut_match_temp_47, _Parts, '_Parts', 3)  #213 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #213 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_48[0]  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_7 = True  #213 (line in Coconut source)
            if _coconut_match_check_7:  #213 (line in Coconut source)
                build = _coconut_match_set_name_build  #213 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #213 (line in Coconut source)

                return [x for line, got in reversed(parts) for x in _line_results(build, line, got)]  #213 (line in Coconut source)

        if not _coconut_match_check_7:  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("build" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_build = _coconut_match_args[0]  #214 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, _Around):  #214 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is _Around and _coconut.len(_coconut_match_temp_49) == 4 else _coconut_match_data_fields(_coconut_match_temp_49, _Around, '_Around', 4)  #214 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #214 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_50[0]  #214 (line in Coconut source)
                        _coconut_match_set_name_around = _coconut_match_temp_50[1]  #214 (line in Coconut source)
                        if not _coconut_match_kwargs:  #214 (line in Coconut source)
                            _coconut_match_check_7 = True  #214 (line in Coconut source)
            if _coconut_match_check_7:  #214 (line in Coconut source)
                build = _coconut_match_set_name_build  #214 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #214 (line in Coconut source)
                around = _coconut_match_set_name_around  #214 (line in Coconut source)

                if TYPE_CHECKING:  #217 (line in Coconut source)
                    _coconut_lambda_0 = (lambda xs, _coconut_lambda_arg_1: ([(_line_results(build, line, (xs, got))) for [line, got] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #217 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    @_coconut_tco  #217 (line in Coconut source)
                    @_coconut_match_params('2 xs, _coconut_match_arg_1')  #217 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)
                        _coconut_match_check_6 = False  #217 (line in Coconut source)
                        if TYPE_CHECKING:  #217 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_sentinel  #217 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_sentinel  #217 (line in Coconut source)
                            _coconut_match_set_name_got = _coconut_sentinel  #217 (line in Coconut source)
                            xs = _coconut_sentinel  #217 (line in Coconut source)
                            line = _coconut_sentinel  #217 (line in Coconut source)
                            got = _coconut_sentinel  #217 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
                        if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_args[0]  #217 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_args[1]  #217 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2):  #217 (line in Coconut source)
                                _coconut_match_set_name_line = _coconut_match_temp_46[0]  #217 (line in Coconut source)
                                _coconut_match_set_name_got = _coconut_match_temp_46[1]  #217 (line in Coconut source)
                                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                                    _coconut_match_check_6 = True  #217 (line in Coconut source)
                        if _coconut_match_check_6:  #217 (line in Coconut source)
                            xs = _coconut_match_set_name_xs  #217 (line in Coconut source)
                            line = _coconut_match_set_name_line  #217 (line in Coconut source)
                            got = _coconut_match_set_name_got  #217 (line in Coconut source)
                        if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #217 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def (xs, (line, got)) => _line_results(build, line, (xs, got))), _items(around), inner.found[0]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)
                        if _coconut_match_check_6 is False:  #217 (line in Coconut source)
                            raise _coconut_FunctionMatchError('(def (xs, (line, got)) => _line_results(build, line, (xs, got))), _items(around), inner.found[0]', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)
                        return _coconut_tail_call_of(_line_results)(build, line, (xs, got))  #217 (line in Coconut source)

                return reduce(  #214 (line in Coconut source)
                    (((lambda xs, _coconut_lambda_arg_1: ([(_line_results(build, line, (xs, got))) for [line, got] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _items(around), inner.found[0])  #215 (line in Coconut source)



        if _coconut_match_check_7 is False:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _results:', _coconut_match_args, _coconut_match_kwargs)  #210 (line in Coconut source)




def _work_on(build: Build, todo: T.List[Results]) -> None:  #219 (line in Coconut source)
    """Work out the last of these, or what it needs first."""  #220 (line in Coconut source)
    results = todo[-1]  #221 (line in Coconut source)
    if results.found:  #222 (line in Coconut source)
        todo.pop()  #223 (line in Coconut source)
        return  #224 (line in Coconut source)
    missing = [x for x in _needs(results) if not x.found]  #225 (line in Coconut source)
    if not missing:  #226 (line in Coconut source)
        results.found.append(_results(build, results))  #227 (line in Coconut source)
        todo.pop()  #228 (line in Coconut source)
    elif results.begun:  #229 (line in Coconut source)
# (it's in itself: there's no end to how the input can be parsed)
        raise NonTermination()  #231 (line in Coconut source)
    else:  #232 (line in Coconut source)
        results.begun.append(True)  #233 (line in Coconut source)
        todo.extend(missing)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_work_on)  #219 (line in Coconut source)


def resultsOf(build: Build, done: T.List[Results]) -> T.List[T.Any]:  #237 (line in Coconut source)
    """All of these results, the last ones first."""  #238 (line in Coconut source)
    todo = list(done)  #239 (line in Coconut source)
    while todo:  #240 (line in Coconut source)
        _work_on(build, todo)  #241 (line in Coconut source)
    return [x for results in reversed(done) for x in results.found[0]]  #242 (line in Coconut source)


# States:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultsOf)  #237 (line in Coconut source)


class _Cont(_coconut.typing.NamedTuple("_Cont", [("line", '_Line'), ("at", 'int'), ("got", '_Got'), ("conts", 'T.Any'), ("around", 'T.Any')])):  #248 (line in Coconut source)
    """
    A line that waits for the results of its step number at, which first go
    through the ends of the lines in around. conts are those that wait for it.
    """  #252 (line in Coconut source)


    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('line', 'at', 'got', 'conts', 'around')  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        line: _Line  #248 (line in Coconut source)
        at: int  #248 (line in Coconut source)
        got: _Got  #248 (line in Coconut source)
        conts: T.Any  #248 (line in Coconut source)
        around: T.Any  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, at, got, conts, around,) = _coconut.data_field_getters(5)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    def __new__(cls, line: _Line, at: int, got: _Got, conts: T.Any, around: T.Any=None):  #248 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (line, at, got, conts, around))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #248 (line in Coconut source)
        _field_defaults = {"around": __new__.__defaults__[0]}  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'at', 'got', 'conts', 'around'))  #248 (line in Coconut source)

class _Done(_coconut.typing.NamedTuple("_Done", [("around", 'T.Any')])):  #255 (line in Coconut source)
    """That what's waited for is the result."""  #256 (line in Coconut source)


    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('around',)  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        around: T.Any  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (around,) = _coconut.data_field_getters(1)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    def __new__(cls, around: T.Any=None):  #255 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (around,))  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #255 (line in Coconut source)
        _field_defaults = {"around": __new__.__defaults__[0]}  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('around',))  #255 (line in Coconut source)

if TYPE_CHECKING:  #259 (line in Coconut source)
    _Conts = _coconut.TypeAliasType("_Conts", 'T.List[_coconut.typing.Union[_Cont, _Done]]')  # type: _coconut.typing.TypeAlias  #259 (line in Coconut source)
else:  #259 (line in Coconut source)
    _Conts = _coconut_type_alias('_Conts', 'T.List[_coconut.typing.Union[_Cont, _Done]]', _coconut.globals())  #259 (line in Coconut source)



class State(_coconut.typing.NamedTuple("State", [("line", '_Line'), ("at", 'int'), ("got", '_Got'), ("conts", '_Conts'), ("isNew", 'bool')])):  #262 (line in Coconut source)
    """How far a line is; isNew says that it began at this position, and hasn't gone past any input."""  #263 (line in Coconut source)


    __slots__ = ()  #262 (line in Coconut source)
    _coconut_is_data = True  #262 (line in Coconut source)
    __match_args__ = ('line', 'at', 'got', 'conts', 'isNew')  #262 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #262 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #262 (line in Coconut source)
    def __eq__(self, other):  #262 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #262 (line in Coconut source)
    def __hash__(self):  #262 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #262 (line in Coconut source)
    if not TYPE_CHECKING:  #262 (line in Coconut source)
        line: _Line  #262 (line in Coconut source)
        at: int  #262 (line in Coconut source)
        got: _Got  #262 (line in Coconut source)
        conts: _Conts  #262 (line in Coconut source)
        isNew: bool  #262 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #262 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #262 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #262 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #262 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #262 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, at, got, conts, isNew,) = _coconut.data_field_getters(5)  #262 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #262 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'at', 'got', 'conts', 'isNew'))  #262 (line in Coconut source)

class Here(_coconut.typing.NamedTuple("Here", [("look", '_coconut.typing.Callable[[T.Any], T.List[T.Any]]'), ("todo", 'T.List[State]'), ("later", 'T.List[State]'), ("names", 'T.List[T.Any]'), ("done", 'T.List[Results]'), ("waiting", 'T.Dict[int, _Conts]'), ("followed", 'T.Dict[int, (_coconut.typing.Tuple[_Conts, T.Any])]')])):  #266 (line in Coconut source)
    """
    A position: what its token is to a terminal, the states that are left, the
    states at the next position, the names of what's expected here, the
    results, and what waits for each of the rules that begin here. followed has
    the results of what ends here, by what waits for them.
    """  #280 (line in Coconut source)


    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('look', 'todo', 'later', 'names', 'done', 'waiting', 'followed')  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        look: _coconut.typing.Callable[[T.Any], T.List[T.Any]]  #266 (line in Coconut source)
        todo: T.List[State]  #266 (line in Coconut source)
        later: T.List[State]  #266 (line in Coconut source)
        names: T.List[T.Any]  #266 (line in Coconut source)
        done: T.List[Results]  #266 (line in Coconut source)
        waiting: T.Dict[int, _Conts]  #266 (line in Coconut source)
        followed: T.Dict[int, (_coconut.typing.Tuple[_Conts, T.Any])]  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (look, todo, later, names, done, waiting, followed,) = _coconut.data_field_getters(7)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('look', 'todo', 'later', 'names', 'done', 'waiting', 'followed'))  #266 (line in Coconut source)

def startOf(table: Table) -> T.List[State]:  #283 (line in Coconut source)
    """The states to start with."""  #284 (line in Coconut source)
    return [State(line, 0, None, [_Done(),], False) for line in table[0].options]  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startOf)  #283 (line in Coconut source)


def position(table: Table, look: _coconut.typing.Callable[[T.Any], T.List[T.Any]], plain: _coconut.typing.Callable[[T.Any], T.Any], states: T.List[State]) -> Here:  #288 (line in Coconut source)
    """Work through a position. plain makes a result that's without input."""  #289 (line in Coconut source)
    here = Here(look, list(states), [], [], [], {}, {})  #290 (line in Coconut source)
    while here.todo:  #291 (line in Coconut source)
        _advance(table, plain, here, here.todo.pop())  #292 (line in Coconut source)
    return here  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(position)  #288 (line in Coconut source)


def _advance(table: Table, plain: _coconut.typing.Callable[[T.Any], T.Any], here: Here, st: State) -> None:  #296 (line in Coconut source)
    line, at, got, conts, is_new = st  #297 (line in Coconut source)
    if at == len(line.steps):  #298 (line in Coconut source)
# (what a rule is without input is in its nulls already)
        if not is_new:  #300 (line in Coconut source)
            _end(here, line, got, conts)  #301 (line in Coconut source)
        return  #302 (line in Coconut source)
    _coconut_case_match_to_0 = line.steps[at]  #303 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #304 (line in Coconut source)
    if TYPE_CHECKING:  #304 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #304 (line in Coconut source)
        _coconut_match_set_name_test = _coconut_sentinel  #304 (line in Coconut source)
        test = _coconut_sentinel  #304 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _Match):  #304 (line in Coconut source)
        _coconut_match_temp_51 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Match and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Match, '_Match', 1)  #304 (line in Coconut source)
        if _coconut_match_temp_51 is not None:  #304 (line in Coconut source)
            _coconut_match_set_name_test = _coconut_match_temp_51[0]  #304 (line in Coconut source)
            _coconut_case_match_check_0 = True  #304 (line in Coconut source)
    if _coconut_case_match_check_0:  #304 (line in Coconut source)
        test = _coconut_match_set_name_test  #304 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #304 (line in Coconut source)
        found = here.look(test)  #305 (line in Coconut source)
        if found:  #306 (line in Coconut source)
            here.later.append(State(line, at + 1, (found, got), conts, False))  #307 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #308 (line in Coconut source)
        if TYPE_CHECKING:  #308 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #308 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #308 (line in Coconut source)
            name = _coconut_sentinel  #308 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Say):  #308 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Say and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Say, '_Say', 1)  #308 (line in Coconut source)
            if _coconut_match_temp_52 is not None:  #308 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_52[0]  #308 (line in Coconut source)
                _coconut_case_match_check_0 = True  #308 (line in Coconut source)
        if _coconut_case_match_check_0:  #308 (line in Coconut source)
            name = _coconut_match_set_name_name  #308 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #308 (line in Coconut source)
            here.names.append(name)  #309 (line in Coconut source)
            here.todo.append(State(line, at + 1, got, conts, is_new))  #310 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #311 (line in Coconut source)
        if TYPE_CHECKING:  #311 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #311 (line in Coconut source)
            _coconut_match_set_name_number = _coconut_sentinel  #311 (line in Coconut source)
            number = _coconut_sentinel  #311 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Use):  #311 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Use and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Use, '_Use', 1)  #311 (line in Coconut source)
            if _coconut_match_temp_53 is not None:  #311 (line in Coconut source)
                _coconut_match_set_name_number = _coconut_match_temp_53[0]  #311 (line in Coconut source)
                _coconut_case_match_check_0 = True  #311 (line in Coconut source)
        if _coconut_case_match_check_0:  #311 (line in Coconut source)
            number = _coconut_match_set_name_number  #311 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #311 (line in Coconut source)
            options, nulls = table[number]  #312 (line in Coconut source)
            cont = _Cont(line, at, got, conts)  #313 (line in Coconut source)
            if number in here.waiting:  #314 (line in Coconut source)
                here.waiting[number].append(cont)  #315 (line in Coconut source)
            else:  #316 (line in Coconut source)
                begun: _Conts = here.waiting.setdefault(number, [cont,])  #317 (line in Coconut source)
                here.todo.extend((State(option, 0, None, begun, True) for option in reversed(options)))  #318 (line in Coconut source)
            if nulls:  #319 (line in Coconut source)
                here.todo.append(State(line, at + 1, (list(map(plain, nulls)), got), conts, is_new))  #320 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #303 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Match) or _coconut.isinstance(_coconut_case_match_to_0, _Say) or _coconut.isinstance(_coconut_case_match_to_0, _Use):  #303 (line in Coconut source)
                _coconut.match_already_handled()  #303 (line in Coconut source)
            else:  #303 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #303 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #303 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #296 (line in Coconut source)


def _end(here: Here, line: _Line, got: _Got, conts: _Conts) -> None:  #323 (line in Coconut source)
    """A line is done, so go on with what waited for it, unless something else already did."""  #324 (line in Coconut source)
    if id(conts) in here.followed:  #325 (line in Coconut source)
        here.followed[id(conts)][1].parts.append((line, got))  #326 (line in Coconut source)
        return  #327 (line in Coconut source)
# (conts is kept too, so that nothing else can have its id)
    _, results = here.followed.setdefault(id(conts), (conts, _Parts([(line, got),], [], [])))  #329 (line in Coconut source)
    _shorten(conts, None)  #330 (line in Coconut source)
    consume(map(_coconut_partial(_go_on, here, results), conts))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #323 (line in Coconut source)


def _go_on(here: Here, results: Results, cont: _coconut.typing.Union[_Cont, _Done]) -> None:  #334 (line in Coconut source)
    inner = results if cont.around is None else _Around(results, cont.around, [], [])  #335 (line in Coconut source)
    _coconut_case_match_to_1 = cont  #336 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #337 (line in Coconut source)
    if TYPE_CHECKING:  #337 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #337 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Done):  #337 (line in Coconut source)
        _coconut_match_temp_54 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Done and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Done, '_Done', 1)  #337 (line in Coconut source)
        if _coconut_match_temp_54 is not None:  #337 (line in Coconut source)
            _coconut_case_match_check_1 = True  #337 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #337 (line in Coconut source)
        here.done.append(inner)  #338 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #339 (line in Coconut source)
        if TYPE_CHECKING:  #339 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #339 (line in Coconut source)
            _coconut_match_set_name_line = _coconut_sentinel  #339 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #339 (line in Coconut source)
            _coconut_match_set_name_got = _coconut_sentinel  #339 (line in Coconut source)
            _coconut_match_set_name_conts = _coconut_sentinel  #339 (line in Coconut source)
            line = _coconut_sentinel  #339 (line in Coconut source)
            at = _coconut_sentinel  #339 (line in Coconut source)
            got = _coconut_sentinel  #339 (line in Coconut source)
            conts = _coconut_sentinel  #339 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Cont):  #339 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Cont and _coconut.len(_coconut_case_match_to_1) == 5 else _coconut_match_data_fields(_coconut_case_match_to_1, _Cont, '_Cont', 5)  #339 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #339 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_55[0]  #339 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_55[1]  #339 (line in Coconut source)
                _coconut_match_set_name_got = _coconut_match_temp_55[2]  #339 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_temp_55[3]  #339 (line in Coconut source)
                _coconut_case_match_check_1 = True  #339 (line in Coconut source)
        if _coconut_case_match_check_1:  #339 (line in Coconut source)
            line = _coconut_match_set_name_line  #339 (line in Coconut source)
            at = _coconut_match_set_name_at  #339 (line in Coconut source)
            got = _coconut_match_set_name_got  #339 (line in Coconut source)
            conts = _coconut_match_set_name_conts  #339 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #339 (line in Coconut source)
            here.todo.append(State(line, at + 1, (inner, got), conts, False))  #340 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #336 (line in Coconut source)
        if TYPE_CHECKING:  #336 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #336 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Done) or _coconut.isinstance(_coconut_case_match_to_1, _Cont):  #336 (line in Coconut source)
                _coconut.match_already_handled()  #336 (line in Coconut source)
            else:  #336 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #336 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #336 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #334 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def _shorten(conts: _Conts, chain: T.Any) -> None:  #343 (line in Coconut source)
    """
    If only one line waits, and it's done then, what waits for that can go on
    at once: without this, a rule that ends with itself would take time that
    grows with the square of the input's length. chain has the conts that led
    to these, the last of them first.
    """  #349 (line in Coconut source)
    while True:  #343 (line in Coconut source)
        _coconut_case_match_to_2 = conts  #349 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            _coconut_match_set_name_line = _coconut_sentinel  #351 (line in Coconut source)
            _coconut_match_set_name_at = _coconut_sentinel  #351 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut_sentinel  #351 (line in Coconut source)
            line = _coconut_sentinel  #351 (line in Coconut source)
            at = _coconut_sentinel  #351 (line in Coconut source)
            outer = _coconut_sentinel  #351 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 1):  #351 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_case_match_to_2[0]  #351 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_56, _Cont):  #351 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is _Cont and _coconut.len(_coconut_match_temp_56) == 5 else _coconut_match_data_fields(_coconut_match_temp_56, _Cont, '_Cont', 5)  #351 (line in Coconut source)
                if (_coconut_match_temp_57 is not None) and (_coconut_match_temp_57[4] is None):  #351 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_57[0]  #351 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_57[1]  #351 (line in Coconut source)
                    _coconut_match_set_name_outer = _coconut_match_temp_57[3]  #351 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #351 (line in Coconut source)
        if _coconut_case_match_check_2:  #351 (line in Coconut source)
            line = _coconut_match_set_name_line  #351 (line in Coconut source)
            at = _coconut_match_set_name_at  #351 (line in Coconut source)
            outer = _coconut_match_set_name_outer  #351 (line in Coconut source)
        if _coconut_case_match_check_2 and not (at + 1 == len(line.steps)):  #351 (line in Coconut source)
            _coconut_case_match_check_2 = False  #351 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #351 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [_Cont(line, at, _, outer, None)] if at + 1 == len(line.steps):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                try: assert conts is not None  #351 (line in Coconut source)
                finally: pass  #351 (line in Coconut source)
                assert at + 1 == len(line.steps)  #351 (line in Coconut source)
            try:  #352 (line in Coconut source)
                _coconut_tre_check_0 = _shorten is _coconut_recursive_func_2  #352 (line in Coconut source)
            except _coconut.NameError:  #352 (line in Coconut source)
                _coconut_tre_check_0 = False  #352 (line in Coconut source)
            if _coconut_tre_check_0:  #352 (line in Coconut source)
                (conts, chain,) = (outer, (conts, chain),)  #352 (line in Coconut source)
                continue  #352 (line in Coconut source)
            else:  #352 (line in Coconut source)
                return _coconut_tail_call_of(_shorten)(outer, (conts, chain))  #352 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #353 (line in Coconut source)
            consume(scan(_replaced, _items(chain), conts))  #354 (line in Coconut source)
        return None  #343 (line in Coconut source)

_coconut_recursive_func_2 = _shorten  #343 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shorten)  #343 (line in Coconut source)


def _replaced(outer: _Conts, conts: _Conts) -> _Conts:  #357 (line in Coconut source)
    """Have what waits for the only one of conts, which is outer, wait for conts' results instead."""  #358 (line in Coconut source)
    only = T.cast(_Cont, conts.pop())  #359 (line in Coconut source)
    conts.extend((cont._replace(around=((only.line, only.got), cont.around)) for cont in outer))  #360 (line in Coconut source)
    return conts  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #357 (line in Coconut source)


__all__ = [  #364 (line in Coconut source)
    "tableOf",  #365 (line in Coconut source)
    "madeOf",  #366 (line in Coconut source)
    "Results",  #367 (line in Coconut source)
    "resultsOf",  #368 (line in Coconut source)
    "State",  #369 (line in Coconut source)
    "Here",  #370 (line in Coconut source)
    "startOf",  #371 (line in Coconut source)
    "position",  #372 (line in Coconut source)
    "Table",  #373 (line in Coconut source)
    "Build"]  #374 (line in Coconut source)
