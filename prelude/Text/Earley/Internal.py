#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdab1de89

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import itertools as _itertools  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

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


class _coconut_union__Step(_coconut.union_base):  #33 (line in Coconut source)
    """What a line goes on with."""  #34 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Match], _coconut.typing.Type[_Use], _coconut.typing.Type[_Say]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Step]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('_Match', '_Use', '_Say')  #33 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Step = _coconut.class_named(_coconut_py_str('_Step'))(_coconut_union__Step)  #33 (line in Coconut source)
class _Match(_coconut_union__Step, _coconut.NamedTuple("_Match", [("test", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('test',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        test: _coconut.typing.Callable[[T.Any], T.Any]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (test,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('test',))  #35 (line in Coconut source)
class _Use(_coconut_union__Step, _coconut.NamedTuple("_Use", [("number", 'int')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('number',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        number: int  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #36 (line in Coconut source)
class _Say(_coconut_union__Step, _coconut.NamedTuple("_Say", [("name", 'T.Any')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('name',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        name: T.Any  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #37 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    _Step: _coconut.typing.TypeAlias = _Match | _Use | _Say  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union__Step.__union_variants__ = (_Match, _Use, _Say)  #33 (line in Coconut source)
    _coconut_union__Step.__union__ = _coconut_union__Step  #33 (line in Coconut source)
    _Step = _coconut_union__Step  #33 (line in Coconut source)

class _coconut_union__Op(_coconut.union_base):  #40 (line in Coconut source)
    """How a line's result is made: these work on a stack, and _Take puts the next step's result on it."""  #41 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Take], _coconut.typing.Type[_Value], _coconut.typing.Type[_Func], _coconut.typing.Type[_Call]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Op]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('_Take', '_Value', '_Func', '_Call')  #40 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Op = _coconut.class_named(_coconut_py_str('_Op'))(_coconut_union__Op)  #40 (line in Coconut source)
class _Take(_coconut_union__Op, _coconut.collections.namedtuple("_Take", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class _Value(_coconut_union__Op, _coconut.NamedTuple("_Value", [("x", 'T.Any')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('x',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        x: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #43 (line in Coconut source)
class _Func(_coconut_union__Op, _coconut.NamedTuple("_Func", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('func',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #44 (line in Coconut source)
class _Call(_coconut_union__Op, _coconut.collections.namedtuple("_Call", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)



if TYPE_CHECKING:  #40 (line in Coconut source)
    _Op: _coconut.typing.TypeAlias = _Take | _Value | _Func | _Call  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union__Op.__union_variants__ = (_Take, _Value, _Func, _Call)  #40 (line in Coconut source)
    _coconut_union__Op.__union__ = _coconut_union__Op  #40 (line in Coconut source)
    _Op = _coconut_union__Op  #40 (line in Coconut source)

class _Line(_coconut.NamedTuple("_Line", [("steps", 'T.Tuple[_Step, ...]'), ("ops", 'T.Tuple[_Op, ...]')])):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('steps', 'ops')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        steps: T.Tuple[_Step, ...]  #48 (line in Coconut source)
        ops: T.Tuple[_Op, ...]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (steps, ops,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('steps', 'ops'))  #48 (line in Coconut source)


class _Rule(_coconut.NamedTuple("_Rule", [("options", 'T.List[_Line]'), ("nulls", 'T.List[T.Any]')])):  #51 (line in Coconut source)
    """
    The lines of a rule, and all the results that it has without any input
    (but only some, if there's no end to them).
    """  #55 (line in Coconut source)


    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('options', 'nulls')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        options: T.List[_Line]  #51 (line in Coconut source)
        nulls: T.List[T.Any]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, nulls,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'nulls'))  #51 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    Table = _coconut.TypeAliasType("Table", 'T.List[_Rule]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    Table = _coconut_type_alias('Table', 'T.List[_Rule]', _coconut.globals())  #58 (line in Coconut source)



if TYPE_CHECKING:  #61 (line in Coconut source)
    def _expanded(p: _coconut.typing.Union[Prod, _Op]) -> (_coconut.typing.Tuple[_coconut.typing.Union[Prod, None], _coconut.typing.Union[_Op, None], T.List[_coconut.Union[Prod, _Op]]]):  #61 (line in Coconut source)
        """What a production's step and op are, and what else there's to do before the ones after it."""  #61 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Terminal, 'Terminal', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NonTerminal, 'NonTerminal', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Alts, 'Alts', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Named, 'Named', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _Pure, '_Pure', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _Map, '_Map', 2)  # type: _coconut_matched_fields  #69 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _Ap, '_Ap', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        if _coconut.isinstance(p, Terminal):  #64 (line in Coconut source)
            _coconut_case_p_0 = p  #64 (line in Coconut source)
            return (_coconut_case_p_0, _Take(), [])  #64 (line in Coconut source)
        if _coconut.isinstance(p, NonTerminal):  #65 (line in Coconut source)
            _coconut_case_p_1 = p  #65 (line in Coconut source)
            return (_coconut_case_p_1, _Take(), [])  #65 (line in Coconut source)
        if _coconut.isinstance(p, Alts):  #66 (line in Coconut source)
            _coconut_case_p_2 = p  #66 (line in Coconut source)
            return (_coconut_case_p_2, _Take(), [])  #66 (line in Coconut source)
        if _coconut.isinstance(p, Named):  #67 (line in Coconut source)
            _coconut_case_p_3 = _coconut_sentinel  #67 (line in Coconut source)
            named = p  #67 (line in Coconut source)
            return (named, None, [_coconut_case_p_3,])  #67 (line in Coconut source)
        if _coconut.isinstance(p, _Pure):  #68 (line in Coconut source)
            x = _coconut_sentinel  #68 (line in Coconut source)
            return (None, _Value(x), [])  #68 (line in Coconut source)
        if _coconut.isinstance(p, _Map):  #69 (line in Coconut source)
            func = _coconut_case_p_4 = _coconut_sentinel  #69 (line in Coconut source)
            return (None, None, [_coconut_case_p_4, _Func(func)])  #69 (line in Coconut source)
        if _coconut.isinstance(p, _Ap):  #70 (line in Coconut source)
            funcs = args = _coconut_sentinel  #70 (line in Coconut source)
            return (None, None, [funcs, args, _Call()])  #70 (line in Coconut source)
        op = p  #71 (line in Coconut source)
        return (None, op, [])  #71 (line in Coconut source)


else:  #61 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": '_coconut.typing.Union[Prod, _Op]', "return": '(_coconut.typing.Tuple[_coconut.typing.Union[Prod, None], _coconut.typing.Union[_Op, None], T.List[_coconut.Union[Prod, _Op]]])'})  #61 (line in Coconut source)
    def _expanded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)
        """What a production's step and op are, and what else there's to do before the ones after it."""  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Terminal if TYPE_CHECKING or _coconut_type(Terminal) is _coconut_type else _coconut_checkable(Terminal)):  #64 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_0  #64 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Terminal, 'Terminal', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #64 (line in Coconut source)
                        _coconut_match_check_0 = None  #64 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Terminal, 'Terminal', 1, ())  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                p = _coconut_match_set_name_p  #64 (line in Coconut source)

                return (p, _Take(), [])  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, NonTerminal if TYPE_CHECKING or _coconut_type(NonTerminal) is _coconut_type else _coconut_checkable(NonTerminal)):  #65 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_2  #65 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, NonTerminal, 'NonTerminal', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #65 (line in Coconut source)
                        _coconut_match_check_0 = None  #65 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, NonTerminal, 'NonTerminal', 1, ())  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                p = _coconut_match_set_name_p  #65 (line in Coconut source)

                return (p, _Take(), [])  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Alts if TYPE_CHECKING or _coconut_type(Alts) is _coconut_type else _coconut_checkable(Alts)):  #66 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_4  #66 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Alts, 'Alts', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #66 (line in Coconut source)
                        _coconut_match_check_0 = None  #66 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Alts, 'Alts', 1, ())  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                p = _coconut_match_set_name_p  #66 (line in Coconut source)

                return (p, _Take(), [])  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("named" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("named")  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Named if TYPE_CHECKING or _coconut_type(Named) is _coconut_type else _coconut_checkable(Named)):  #67 (line in Coconut source)
                    _coconut_match_set_name_named = _coconut_match_temp_6  #67 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Named, 'Named', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_7[0]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #67 (line in Coconut source)
                        _coconut_match_check_0 = None  #67 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Named, 'Named', 2, ())  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                named = _coconut_match_set_name_named  #67 (line in Coconut source)
                p = _coconut_match_set_name_p  #67 (line in Coconut source)

                return (named, None, [p,])  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Pure if TYPE_CHECKING or _coconut_type(_Pure) is _coconut_type else _coconut_checkable(_Pure)):  #68 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, _Pure, '_Pure', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #68 (line in Coconut source)
                        _coconut_match_check_0 = None  #68 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, _Pure, '_Pure', 1, ())  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)

                return (None, _Value(x), [])  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Map if TYPE_CHECKING or _coconut_type(_Map) is _coconut_type else _coconut_checkable(_Map)):  #69 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, _Map, '_Map', 2)  # type: _coconut_matched_fields  #69 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #69 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11[0]  #69 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_11[1]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #69 (line in Coconut source)
                        _coconut_match_check_0 = None  #69 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, _Map, '_Map', 2, ())  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                func = _coconut_match_set_name_func  #69 (line in Coconut source)
                p = _coconut_match_set_name_p  #69 (line in Coconut source)

                return (None, None, [p, _Func(func)])  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Ap if TYPE_CHECKING or _coconut_type(_Ap) is _coconut_type else _coconut_checkable(_Ap)):  #70 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, _Ap, '_Ap', 2)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_funcs = _coconut_match_temp_13[0]  #70 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_13[1]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #70 (line in Coconut source)
                        _coconut_match_check_0 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, _Ap, '_Ap', 2, ())  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                funcs = _coconut_match_set_name_funcs  #70 (line in Coconut source)
                args = _coconut_match_set_name_args  #70 (line in Coconut source)

                return (None, None, [funcs, args, _Call()])  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #71 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_14  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                op = _coconut_match_set_name_op  #71 (line in Coconut source)

                return (None, op, [])  #71 (line in Coconut source)



        if not _coconut_match_check_0:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expanded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #61 (line in Coconut source)




def _flat(p: Prod) -> (_coconut.typing.Tuple[T.List[Prod], T.Tuple[_Op, ...]]):  #74 (line in Coconut source)
    """The steps of a production, as productions, and how to make its result."""  #75 (line in Coconut source)

    def step(todo: T.Any) -> T.Any:  #77 (line in Coconut source)
        if todo is None:  #78 (line in Coconut source)
            return None  #79 (line in Coconut source)
        here, rest = todo  #80 (line in Coconut source)
        prod, op, more = _expanded(here)  #81 (line in Coconut source)
        return ((prod, op), reduce(lambda after, x: (x, after), reversed(more), rest))  #82 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T})  #77 (line in Coconut source)


    parts = list(unfold(step, (p, None)))  #84 (line in Coconut source)
    return (  #85 (line in Coconut source)
        [prod for prod, _ in parts if prod is not None],  #86 (line in Coconut source)
        tuple((op for _, op in parts if op is not None)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flat)  #74 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def _lines_of(p: Prod) -> _coconut.typing.Iterable[Prod]:  #91 (line in Coconut source)
        """The lines of a rule."""  #91 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, NonTerminal, 'NonTerminal', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Alts, 'Alts', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        if _coconut.isinstance(p, NonTerminal):  #94 (line in Coconut source)
            production = _coconut.data_fields_tuple(_coconut.fields_of(NonTerminal)(p))[0]  #94 (line in Coconut source)
            return (_lines_of(production()) if (isinstance)(production(), Alts) else [production(),])  #95 (line in Coconut source)
        if _coconut.isinstance(p, Alts):  #97 (line in Coconut source)
            options = _coconut.data_fields_tuple(_coconut.fields_of(Alts)(p))[0]  #97 (line in Coconut source)
            return options  #97 (line in Coconut source)
        return [p,]  #98 (line in Coconut source)


else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('0 p', {"p": 'Prod', "return": '_coconut.typing.Iterable[Prod]'})  #91 (line in Coconut source)
    def _lines_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """The lines of a rule."""  #91 (line in Coconut source)
        while True:  #91 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #91 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
            if not _coconut_match_check_1:  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, NonTerminal if TYPE_CHECKING or _coconut_type(NonTerminal) is _coconut_type else _coconut_checkable(NonTerminal)):  #94 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, NonTerminal, 'NonTerminal', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #94 (line in Coconut source)
                            _coconut_match_set_name_production = _coconut_match_temp_16[0]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_1 = True  #94 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #94 (line in Coconut source)
                            _coconut_match_check_1 = None  #94 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_15, NonTerminal, 'NonTerminal', 1, ())  #94 (line in Coconut source)
                if _coconut_match_check_1:  #94 (line in Coconut source)
                    production = _coconut_match_set_name_production  #94 (line in Coconut source)

                    if (isinstance)(production(), Alts):  #95 (line in Coconut source)
                        try:  #95 (line in Coconut source)
                            _coconut_tre_check_0 = _lines_of is _coconut_recursive_func_0  #95 (line in Coconut source)
                        except _coconut.NameError:  #95 (line in Coconut source)
                            _coconut_tre_check_0 = False  #95 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #95 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (production(),), {}  #94 (line in Coconut source)
                            continue  #94 (line in Coconut source)
                        else:  #95 (line in Coconut source)
                            return _coconut_tail_call_of(_lines_of)(production())  #95 (line in Coconut source)
                    return [production(),]  #95 (line in Coconut source)

            if not _coconut_match_check_1:  #97 (line in Coconut source)
                if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #97 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Alts if TYPE_CHECKING or _coconut_type(Alts) is _coconut_type else _coconut_checkable(Alts)):  #97 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Alts, 'Alts', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #97 (line in Coconut source)
                            _coconut_match_set_name_options = _coconut_match_temp_18[0]  #97 (line in Coconut source)
                            if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                _coconut_match_check_1 = True  #97 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #97 (line in Coconut source)
                            _coconut_match_check_1 = None  #97 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_17, Alts, 'Alts', 1, ())  #97 (line in Coconut source)
                if _coconut_match_check_1:  #97 (line in Coconut source)
                    options = _coconut_match_set_name_options  #97 (line in Coconut source)

                    return options  #97 (line in Coconut source)

            if not _coconut_match_check_1:  #98 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #98 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_19  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_1 = True  #98 (line in Coconut source)
                if _coconut_match_check_1:  #98 (line in Coconut source)
                    p = _coconut_match_set_name_p  #98 (line in Coconut source)

                    return [p,]  #98 (line in Coconut source)



            if not _coconut_match_check_1:  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _lines_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #91 (line in Coconut source)
            return None  #91 (line in Coconut source)

    _coconut_recursive_func_0 = _lines_of  #91 (line in Coconut source)



def tableOf(p: T.Any) -> Table:  #101 (line in Coconut source)
    """The rules of a grammar, whose first one is p itself."""  #102 (line in Coconut source)
    start = asProd(p)  #103 (line in Coconut source)
    rules: T.List[(_coconut.typing.Tuple[Prod, T.List[(_coconut.typing.Tuple[T.List[Prod], T.Tuple[_Op, ...]])]])] = [  #104 (line in Coconut source)
        (start, [_flat(start),]),]  #105 (line in Coconut source)
    numbers: T.Dict[int, int] = {}  #107 (line in Coconut source)

    def number(prod: Prod) -> int:  #109 (line in Coconut source)
        if id(prod) not in numbers:  #110 (line in Coconut source)
            numbers.setdefault(id(prod), len(rules))  # NOQA (the parser's own state)  #111 (line in Coconut source)
            rules.append((prod, list(map(_flat, _lines_of(prod)))))  # NOQA (the parser's own state)  #112 (line in Coconut source)
        return numbers[id(prod)]  #113 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(number, None, lambda: {"Prod": lambda: Prod, "int": lambda: int})  #109 (line in Coconut source)


    if TYPE_CHECKING:  #115 (line in Coconut source)
        def step_of(prod: Prod) -> _Step:  #115 (line in Coconut source)

            _coconut_case_fields_9 = _coconut_match_fields(None, Terminal, 'Terminal', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
            _coconut_case_fields_10 = _coconut_match_fields(None, Named, 'Named', 2)  # type: _coconut_matched_fields  #118 (line in Coconut source)
            if _coconut.isinstance(prod, Terminal):  #117 (line in Coconut source)
                test = _coconut.data_fields_tuple(_coconut.fields_of(Terminal)(prod))[0]  #117 (line in Coconut source)
                return _Match(test)  #117 (line in Coconut source)
            if _coconut.isinstance(prod, Named):  #118 (line in Coconut source)
                name = _coconut.data_fields_tuple(_coconut.fields_of(Named)(prod))[1]  #118 (line in Coconut source)
                return _Say(name)  #118 (line in Coconut source)
            return _Use(number(prod))  #119 (line in Coconut source)

    # (this goes on to the rules that it adds)
    else:  #115 (line in Coconut source)
        @_coconut_match_params('0 prod', {"prod": 'Prod', "return": '_Step'}, closure={"Prod": lambda: Prod, "_Step": lambda: _Step})  #115 (line in Coconut source)
        def step_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #115 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
            if not _coconut_match_check_2:  #117 (line in Coconut source)
                if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Terminal if TYPE_CHECKING or _coconut_type(Terminal) is _coconut_type else _coconut_checkable(Terminal)):  #117 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Terminal, 'Terminal', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_test = _coconut_match_temp_21[0]  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_2 = True  #117 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #117 (line in Coconut source)
                            _coconut_match_check_2 = None  #117 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_20, Terminal, 'Terminal', 1, ())  #117 (line in Coconut source)
                if _coconut_match_check_2:  #117 (line in Coconut source)
                    test = _coconut_match_set_name_test  #117 (line in Coconut source)

                    return _Match(test)  #117 (line in Coconut source)

            if not _coconut_match_check_2:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Named if TYPE_CHECKING or _coconut_type(Named) is _coconut_type else _coconut_checkable(Named)):  #118 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, Named, 'Named', 2)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_23[1]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_2 = True  #118 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #118 (line in Coconut source)
                            _coconut_match_check_2 = None  #118 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_22, Named, 'Named', 2, ())  #118 (line in Coconut source)
                if _coconut_match_check_2:  #118 (line in Coconut source)
                    name = _coconut_match_set_name_name  #118 (line in Coconut source)

                    return _Say(name)  #118 (line in Coconut source)

            if not _coconut_match_check_2:  #119 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("prod" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prod")  #119 (line in Coconut source)
                    _coconut_match_set_name_prod = _coconut_match_temp_24  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_2 = True  #119 (line in Coconut source)
                if _coconut_match_check_2:  #119 (line in Coconut source)
                    prod = _coconut_match_set_name_prod  #119 (line in Coconut source)

                    return _Use(number(prod))  #119 (line in Coconut source)



            if not _coconut_match_check_2:  #115 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def step_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #115 (line in Coconut source)




    lines = [  #122 (line in Coconut source)
        [_Line(tuple(map(step_of, steps)), ops) for steps, ops in options]  #123 (line in Coconut source)
        for _, options in rules]  #124 (line in Coconut source)
    nullable = _nullable(lines)  #126 (line in Coconut source)
    nulls = _coconut_partial(_nulls, lines, nullable, {}, frozenset())  #127 (line in Coconut source)
    return [_Rule(options, nulls(i)[0]) for i, options in enumerate(lines)]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableOf)  #101 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _nullable(lines: T.List[T.List[_Line]]) -> frozenset[int]:  #131 (line in Coconut source)
    """The rules that match nothing at all, among others."""  #132 (line in Coconut source)

    def more(known: frozenset[int]) -> frozenset[int]:  #134 (line in Coconut source)
        return frozenset(  #135 (line in Coconut source)
            (i for i, options in enumerate(lines)  #136 (line in Coconut source)
            if i in known or any(  #137 (line in Coconut source)
                (all((_is_null(known, step) for step in line.steps)) for line in options))))  #138 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(more, None, lambda: {"frozenset": lambda: frozenset, "int": lambda: int})  #134 (line in Coconut source)


    return _coconut_tail_call_of(_settled)(more, frozenset())  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nullable)  #131 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def _settled(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_A_0], x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #145 (line in Coconut source)
    """The first that func doesn't change, from x on."""  #146 (line in Coconut source)
    while True:  #145 (line in Coconut source)
        y = func(x)  #147 (line in Coconut source)
        if y == x:  #148 (line in Coconut source)
            return x  #148 (line in Coconut source)
        try:  #148 (line in Coconut source)
            _coconut_tre_check_0 = _settled is _coconut_recursive_func_1  #148 (line in Coconut source)
        except _coconut.NameError:  #148 (line in Coconut source)
            _coconut_tre_check_0 = False  #148 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #148 (line in Coconut source)
            (func, x,) = (func, y,)  #148 (line in Coconut source)
            continue  #148 (line in Coconut source)
        else:  #148 (line in Coconut source)
            return _coconut_tail_call_of(_settled)(func, y)  #148 (line in Coconut source)
        return None  #145 (line in Coconut source)


_coconut_recursive_func_1 = _settled  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settled)  #145 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    def _is_null(known: frozenset[int], step: _Step) -> bool:  #151 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #151 (line in Coconut source)
            if _coconut.isinstance(step, _Match) or _coconut.isinstance(step, _Say) or _coconut.isinstance(step, _Use):  #151 (line in Coconut source)
                pass  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                _coconut.match_must_be_total(step)  #151 (line in Coconut source)
        if _coconut.isinstance(step, _Match):  #153 (line in Coconut source)
            return False  #153 (line in Coconut source)
        if _coconut.isinstance(step, _Say):  #154 (line in Coconut source)
            return True  #154 (line in Coconut source)
        if _coconut.isinstance(step, _Use):  #155 (line in Coconut source)
            number = step.number  #155 (line in Coconut source)
            return number in known  #155 (line in Coconut source)


        raise _coconut.NotImplementedError  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    @_coconut_match_params('2 known, step', {"known": 'frozenset[int]', "step": '_Step', "return": 'bool'})  #151 (line in Coconut source)
    def _is_null(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if not _coconut_match_check_3:  #153 (line in Coconut source)
            if _coconut_match_args_len == 2:  #153 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, _Match):  #153 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Match and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, _Match, '_Match', 1)  #153 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_3 = True  #153 (line in Coconut source)
            if _coconut_match_check_3:  #153 (line in Coconut source)

                return False  #153 (line in Coconut source)

        if not _coconut_match_check_3:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2:  #154 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, _Say):  #154 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Say and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, _Say, '_Say', 1)  #154 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_3 = True  #154 (line in Coconut source)
            if _coconut_match_check_3:  #154 (line in Coconut source)

                return True  #154 (line in Coconut source)

        if not _coconut_match_check_3:  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("known" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_known = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, _Use):  #155 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is _Use and _coconut.len(_coconut_match_temp_29) == 1 else _coconut_match_data_fields(_coconut_match_temp_29, _Use, '_Use', 1)  #155 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_number = _coconut_match_temp_30[0]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_3 = True  #155 (line in Coconut source)
            if _coconut_match_check_3:  #155 (line in Coconut source)
                known = _coconut_match_set_name_known  #155 (line in Coconut source)
                number = _coconut_match_set_name_number  #155 (line in Coconut source)

                return number in known  #155 (line in Coconut source)



        if _coconut_match_check_3 is False:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_null', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)




def _nulls(  #158 (line in Coconut source)
    lines: T.List[T.List[_Line]],  #159 (line in Coconut source)
    nullable: frozenset[int],  #160 (line in Coconut source)
    known: T.Dict[int, T.List[T.Any]],  #161 (line in Coconut source)
    inside: frozenset[int],  #162 (line in Coconut source)
    number: int) -> (  #163 (line in Coconut source)
    _coconut.typing.Tuple[T.List[T.Any], bool]):  #164 (line in Coconut source)
    """
    A rule's results without input, and whether that's all of them: a rule
    that's in itself without input has no end of them, so those are left out.
    """  #168 (line in Coconut source)
    if number in inside or number not in nullable:  #169 (line in Coconut source)
        return ([], number not in inside)  #170 (line in Coconut source)
    if number in known:  #171 (line in Coconut source)
        return (known[number], True)  #172 (line in Coconut source)
    within = _coconut_partial(_nulls, lines, nullable, known, inside | {number})  #173 (line in Coconut source)
    options = [  #174 (line in Coconut source)
        (line, [within(step.number) for step in line.steps if (_coconut.isinstance)(step, _Use)])  #175 (line in Coconut source)
        for line in lines[number] if all((_is_null(nullable, step) for step in line.steps))]  #176 (line in Coconut source)
    found = [  #178 (line in Coconut source)
        madeOf(line, xs)  #179 (line in Coconut source)
        for line, parts in options  #180 (line in Coconut source)
        for xs in _itertools.product(*(values for values, _ in parts))]  #181 (line in Coconut source)
    every = all((whole for _, parts in options for _, whole in parts))  #183 (line in Coconut source)
    return (known.setdefault(number, found) if every else found, every)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nulls)  #158 (line in Coconut source)


def madeOf(line: _Line, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #187 (line in Coconut source)
    """The result of a line whose steps have these results."""  #188 (line in Coconut source)
    return reduce(_coconut_partial(_op, iter(xs)), line.ops, None)[0]  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(madeOf)  #187 (line in Coconut source)


if TYPE_CHECKING:  #192 (line in Coconut source)
    def _op(xs: T.Iterator[T.Any], stack: T.Any, op: _Op) -> T.Any:  #192 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #192 (line in Coconut source)
            if _coconut.isinstance(op, _Take) or _coconut.isinstance(op, _Value):  #192 (line in Coconut source)
                pass  #192 (line in Coconut source)
            elif _coconut.isinstance(op, _Func):  #192 (line in Coconut source)
                _coconut.match_unhandled(op)  #192 (line in Coconut source)
                if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #192 (line in Coconut source)
                    pass  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #192 (line in Coconut source)
            elif _coconut.isinstance(op, _Call):  #192 (line in Coconut source)
                _coconut.match_unhandled(op)  #192 (line in Coconut source)
                if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #192 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = stack[1]  #192 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #192 (line in Coconut source)
                        pass  #192 (line in Coconut source)
                    else:  #192 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #192 (line in Coconut source)
                else:  #192 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #192 (line in Coconut source)
            else:  #192 (line in Coconut source)
                _coconut.match_must_be_total(op)  #192 (line in Coconut source)
        if _coconut.isinstance(op, _Take):  #194 (line in Coconut source)
            return (next(xs), stack)  #194 (line in Coconut source)
        if _coconut.isinstance(op, _Value):  #195 (line in Coconut source)
            _coconut_case_x_0 = op.x  #195 (line in Coconut source)
            return (_coconut_case_x_0, stack)  #195 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #196 (line in Coconut source)
        _coconut_case_item_0 = stack  #196 (line in Coconut source)
        if _coconut.isinstance(op, _Func) and _coconut.bool():  #196 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #196 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #196 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #196 (line in Coconut source)
            _coconut_case_stack_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #196 (line in Coconut source)
            _coconut_case_func_0 = op.func  #196 (line in Coconut source)
            return (_coconut_case_func_0(_coconut_case_x_1), _coconut_case_stack_0)  #196 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #197 (line in Coconut source)
        _coconut_case_item_1 = stack  #197 (line in Coconut source)
        if _coconut.isinstance(op, _Call) and _coconut.bool():  #197 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #197 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #197 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #197 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #197 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            _coconut_case_func_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            _coconut_case_stack_1 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #197 (line in Coconut source)
            return (_coconut_case_func_1(_coconut_case_x_2), _coconut_case_stack_1)  #197 (line in Coconut source)


        # Results:


        raise _coconut.NotImplementedError  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    @_coconut_match_params('3 xs, stack, op', {"xs": 'T.Iterator[T.Any]', "stack": 'T.Any', "op": '_Op', "return": 'T.Any'})  #192 (line in Coconut source)
    def _op(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        if not _coconut_match_check_4:  #194 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("xs" not in _coconut_match_kwargs) and ("stack" not in _coconut_match_kwargs):  #194 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_args[0]  #194 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[1]  #194 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, _Take):  #194 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is _Take and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, _Take, '_Take', 0)  #194 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_4 = True  #194 (line in Coconut source)
            if _coconut_match_check_4:  #194 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #194 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #194 (line in Coconut source)

                return (next(xs), stack)  #194 (line in Coconut source)

        if not _coconut_match_check_4:  #195 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("stack" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[1]  #195 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, _Value):  #195 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is _Value and _coconut.len(_coconut_match_temp_33) == 1 else _coconut_match_data_fields(_coconut_match_temp_33, _Value, '_Value', 1)  #195 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_4 = True  #195 (line in Coconut source)
            if _coconut_match_check_4:  #195 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #195 (line in Coconut source)
                x = _coconut_match_set_name_x  #195 (line in Coconut source)

                return (x, stack)  #195 (line in Coconut source)

        if not _coconut_match_check_4:  #196 (line in Coconut source)
            if not TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #196 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #196 (line in Coconut source)
                if _coconut_match_args_len == 3:  #196 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #196 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[2]  #196 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 2) and (_coconut.isinstance(_coconut_match_temp_36, _Func)):  #196 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #196 (line in Coconut source)
                        _coconut_match_set_name_stack = _coconut_match_temp_35[1]  #196 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _Func and _coconut.len(_coconut_match_temp_36) == 1 else _coconut_match_data_fields(_coconut_match_temp_36, _Func, '_Func', 1)  #196 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #196 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_37[0]  #196 (line in Coconut source)
                            if not _coconut_match_kwargs:  #196 (line in Coconut source)
                                _coconut_match_check_4 = True  #196 (line in Coconut source)
                if _coconut_match_check_4:  #196 (line in Coconut source)
                    x = _coconut_match_set_name_x  #196 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #196 (line in Coconut source)
                    func = _coconut_match_set_name_func  #196 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #196 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (x, stack), _Func(func))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #196 (line in Coconut source)

                    return (func(x), stack)  #196 (line in Coconut source)

        if not _coconut_match_check_4:  #197 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #197 (line in Coconut source)
                if _coconut_match_args_len == 3:  #197 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1]  #197 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2]  #197 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 2) and (_coconut.isinstance(_coconut_match_temp_39, _Call)):  #197 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_38[0]  #197 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_38[1]  #197 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is _Call and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, _Call, '_Call', 0)  #197 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 2) and (_coconut_match_temp_41 is not None):  #197 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_40[0]  #197 (line in Coconut source)
                            _coconut_match_set_name_stack = _coconut_match_temp_40[1]  #197 (line in Coconut source)
                            if not _coconut_match_kwargs:  #197 (line in Coconut source)
                                _coconut_match_check_4 = True  #197 (line in Coconut source)
                if _coconut_match_check_4:  #197 (line in Coconut source)
                    x = _coconut_match_set_name_x  #197 (line in Coconut source)
                    func = _coconut_match_set_name_func  #197 (line in Coconut source)
                    stack = _coconut_match_set_name_stack  #197 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #197 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (x, (func, stack)), _Call())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)

                    return (func(x), stack)  #197 (line in Coconut source)






        if _coconut_match_check_4 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _op', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




if TYPE_CHECKING:  # a linked list of the results of a line's steps so far, the last one first  #203 (line in Coconut source)
    _Got = _coconut.TypeAliasType("_Got", 'T.Any')  # type: _coconut.typing.TypeAlias  # a linked list of the results of a line's steps so far, the last one first  #203 (line in Coconut source)
else:  # a linked list of the results of a line's steps so far, the last one first  #203 (line in Coconut source)
    _Got = _coconut_type_alias('_Got', 'T.Any', _coconut.globals())  # a linked list of the results of a line's steps so far, the last one first  #203 (line in Coconut source)



class _coconut_union_Results(_coconut.union_base):  #206 (line in Coconut source)
    """Results that are only worked out when they're needed, and then kept in found."""  #207 (line in Coconut source)

    __slots__ = ()  #206 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Parts], _coconut.typing.Type[_Around]], ...]]'  #206 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Results]]'  #206 (line in Coconut source)
    else:  #206 (line in Coconut source)
        _coconut_union_variants = ('_Parts', '_Around')  #206 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Results = _coconut.class_named(_coconut_py_str('Results'))(_coconut_union_Results)  #206 (line in Coconut source)
class _Parts(_coconut_union_Results, _coconut.NamedTuple("_Parts", [("parts", 'T.List[(_coconut.typing.Tuple[_Line, _Got])]'), ("found", 'T.List[T.List[T.Any]]'), ("begun", 'T.List[bool]')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('parts', 'found', 'begun')  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        parts: T.List[(_coconut.typing.Tuple[_Line, _Got])]  #209 (line in Coconut source)
        found: T.List[T.List[T.Any]]  #209 (line in Coconut source)
        begun: T.List[bool]  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, found, begun,) = _coconut.data_field_getters(3)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'found', 'begun'))  #209 (line in Coconut source)

class _Around(_coconut_union_Results, _coconut.NamedTuple("_Around", [("inner", 'Results'), ("around", 'T.Any'), ("found", 'T.List[T.List[T.Any]]'), ("begun", 'T.List[bool]')]), _coconut.union_variant):  #215 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('inner', 'around', 'found', 'begun')  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        inner: Results  #215 (line in Coconut source)
        around: T.Any  #215 (line in Coconut source)
        found: T.List[T.List[T.Any]]  #215 (line in Coconut source)
        begun: T.List[bool]  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner, around, found, begun,) = _coconut.data_field_getters(4)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner', 'around', 'found', 'begun'))  #215 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    Results: _coconut.typing.TypeAlias = _Parts | _Around  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    _coconut_union_Results.__union_variants__ = (_Parts, _Around)  #206 (line in Coconut source)
    _coconut_union_Results.__union__ = _coconut_union_Results  #206 (line in Coconut source)
    Results = _coconut_union_Results  #206 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def _items(links: T.Any) -> _coconut.typing.Iterable[T.Any]:  #223 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(ident, links)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #223 (line in Coconut source)


def _delayed(got: _Got) -> T.List[Results]:  #226 (line in Coconut source)
    return [x for x in _items(got) if (_coconut.isinstance)(x, Results)]  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delayed)  #226 (line in Coconut source)


if TYPE_CHECKING:  #231 (line in Coconut source)
    def _needs(results: Results) -> T.List[Results]:  #231 (line in Coconut source)
        """What results are made of."""  #231 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #231 (line in Coconut source)
            if _coconut.isinstance(results, _Parts) or _coconut.isinstance(results, _Around):  #231 (line in Coconut source)
                pass  #231 (line in Coconut source)
            else:  #231 (line in Coconut source)
                _coconut.match_must_be_total(results)  #231 (line in Coconut source)
        if _coconut.isinstance(results, _Parts):  #234 (line in Coconut source)
            parts = results.parts  #234 (line in Coconut source)
            return [x for _, got in parts for x in _delayed(got)]  #234 (line in Coconut source)
        if _coconut.isinstance(results, _Around):  #235 (line in Coconut source)
            inner = results.inner  #235 (line in Coconut source)
            around = results.around  #235 (line in Coconut source)
            return [inner, *(x for _, got in _items(around) for x in _delayed(got))]  #236 (line in Coconut source)


        raise _coconut.NotImplementedError  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    @_coconut_match_params('1 results', {"results": 'Results', "return": 'T.List[Results]'})  #231 (line in Coconut source)
    def _needs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #231 (line in Coconut source)
        """What results are made of."""  #231 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #231 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #231 (line in Coconut source)
        if not _coconut_match_check_5:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, _Parts):  #234 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is _Parts and _coconut.len(_coconut_match_temp_42) == 3 else _coconut_match_data_fields(_coconut_match_temp_42, _Parts, '_Parts', 3)  #234 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_43[0]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_5 = True  #234 (line in Coconut source)
            if _coconut_match_check_5:  #234 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #234 (line in Coconut source)

                return [x for _, got in parts for x in _delayed(got)]  #234 (line in Coconut source)

        if not _coconut_match_check_5:  #235 (line in Coconut source)
            if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, _Around):  #235 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is _Around and _coconut.len(_coconut_match_temp_44) == 4 else _coconut_match_data_fields(_coconut_match_temp_44, _Around, '_Around', 4)  #235 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_45[0]  #235 (line in Coconut source)
                        _coconut_match_set_name_around = _coconut_match_temp_45[1]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_5 = True  #235 (line in Coconut source)
            if _coconut_match_check_5:  #235 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #235 (line in Coconut source)
                around = _coconut_match_set_name_around  #235 (line in Coconut source)

                return [inner, *(x for _, got in _items(around) for x in _delayed(got))]  #236 (line in Coconut source)



        if _coconut_match_check_5 is False:  #231 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _needs', _coconut_match_args, _coconut_match_kwargs)  #231 (line in Coconut source)




if TYPE_CHECKING:  #240 (line in Coconut source)
    Build = _coconut.TypeAliasType("Build", '_coconut.typing.Callable[[_Line, _coconut.typing.Iterable[T.Any]], T.Any]')  # type: _coconut.typing.TypeAlias  #240 (line in Coconut source)
else:  #240 (line in Coconut source)
    Build = _coconut_type_alias('Build', '_coconut.typing.Callable[[_Line, _coconut.typing.Iterable[T.Any]], T.Any]', _coconut.globals())  #240 (line in Coconut source)



def _line_results(build: Build, line: _Line, got: _Got) -> T.List[T.Any]:  #243 (line in Coconut source)
    return [build(line, xs[::-1]) for xs in _itertools.product(*(  #244 (line in Coconut source)
        x.found[0] if (_coconut.isinstance)(x, Results) else x for x in _items(got)))]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line_results)  #243 (line in Coconut source)


if TYPE_CHECKING:  #249 (line in Coconut source)
    def _results(build: Build, results: Results) -> T.List[T.Any]:  #249 (line in Coconut source)
        """The results, when what they need is there."""  #249 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #249 (line in Coconut source)
            if _coconut.isinstance(results, _Parts) or _coconut.isinstance(results, _Around):  #249 (line in Coconut source)
                pass  #249 (line in Coconut source)
            else:  #249 (line in Coconut source)
                _coconut.match_must_be_total(results)  #249 (line in Coconut source)
        if _coconut.isinstance(results, _Parts):  #252 (line in Coconut source)
            parts = results.parts  #252 (line in Coconut source)
            return [x for line, got in reversed(parts) for x in _line_results(build, line, got)]  #253 (line in Coconut source)
        if _coconut.isinstance(results, _Around):  #255 (line in Coconut source)
            inner = results.inner  #255 (line in Coconut source)
            around = results.around  #255 (line in Coconut source)
            if TYPE_CHECKING:  #255 (line in Coconut source)
                _coconut_lambda_0 = (lambda xs, _coconut_lambda_arg_1: ([(_line_results(build, line, (xs, got))) for [line, got] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #256 (line in Coconut source)
            else:  #255 (line in Coconut source)
                @_coconut_tco  #255 (line in Coconut source)
                @_coconut_match_params('2 xs, _coconut_match_arg_1')  #255 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
                    if TYPE_CHECKING:  #255 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut.unmatched  #255 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut.unmatched  #255 (line in Coconut source)
                        _coconut_match_set_name_got = _coconut.unmatched  #255 (line in Coconut source)
                        xs = _coconut.unmatched  #256 (line in Coconut source)
                        line = _coconut.unmatched  #256 (line in Coconut source)
                        got = _coconut.unmatched  #256 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
                    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs)):  #255 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (xs, (line, got))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[0]  #255 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1]  #255 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_46, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_46) == 2)):  #255 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (xs, (line, got))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_46[0]  #255 (line in Coconut source)
                    _coconut_match_set_name_got = _coconut_match_temp_46[1]  #255 (line in Coconut source)
                    if _coconut_match_kwargs:  #255 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (xs, (line, got))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #255 (line in Coconut source)
                    line = _coconut_match_set_name_line  #255 (line in Coconut source)
                    got = _coconut_match_set_name_got  #255 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #255 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (xs, (line, got))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)
                    return _coconut_tail_call_of(_line_results)(build, line, (xs, got))  #256 (line in Coconut source)

            return reduce(  #255 (line in Coconut source)
                (((lambda xs, _coconut_lambda_arg_1: ([(_line_results(build, line, (xs, got))) for [line, got] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #256 (line in Coconut source)
                _items(around),  #257 (line in Coconut source)
                inner.found[0])  #258 (line in Coconut source)


        raise _coconut.NotImplementedError  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    @_coconut_match_params('2 build, results', {"build": 'Build', "results": 'Results', "return": 'T.List[T.Any]'})  #249 (line in Coconut source)
    def _results(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
        """The results, when what they need is there."""  #249 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        if not _coconut_match_check_6:  #252 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("build" not in _coconut_match_kwargs):  #252 (line in Coconut source)
                _coconut_match_set_name_build = _coconut_match_args[0]  #252 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #252 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, _Parts):  #252 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is _Parts and _coconut.len(_coconut_match_temp_47) == 3 else _coconut_match_data_fields(_coconut_match_temp_47, _Parts, '_Parts', 3)  #252 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #252 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_48[0]  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_6 = True  #252 (line in Coconut source)
            if _coconut_match_check_6:  #252 (line in Coconut source)
                build = _coconut_match_set_name_build  #252 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #252 (line in Coconut source)

                return [x for line, got in reversed(parts) for x in _line_results(build, line, got)]  #253 (line in Coconut source)

        if not _coconut_match_check_6:  #255 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("build" not in _coconut_match_kwargs):  #255 (line in Coconut source)
                _coconut_match_set_name_build = _coconut_match_args[0]  #255 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, _Around):  #255 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is _Around and _coconut.len(_coconut_match_temp_49) == 4 else _coconut_match_data_fields(_coconut_match_temp_49, _Around, '_Around', 4)  #255 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_50[0]  #255 (line in Coconut source)
                        _coconut_match_set_name_around = _coconut_match_temp_50[1]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_6 = True  #255 (line in Coconut source)
            if _coconut_match_check_6:  #255 (line in Coconut source)
                build = _coconut_match_set_name_build  #255 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #255 (line in Coconut source)
                around = _coconut_match_set_name_around  #255 (line in Coconut source)

                if TYPE_CHECKING:  #255 (line in Coconut source)
                    _coconut_lambda_0 = (lambda xs, _coconut_lambda_arg_1: ([(_line_results(build, line, (xs, got))) for [line, got] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #256 (line in Coconut source)
                else:  #255 (line in Coconut source)
                    @_coconut_tco  #255 (line in Coconut source)
                    @_coconut_match_params('2 xs, _coconut_match_arg_1')  #255 (line in Coconut source)
                    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)
                        if TYPE_CHECKING:  #255 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut.unmatched  #255 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut.unmatched  #255 (line in Coconut source)
                            _coconut_match_set_name_got = _coconut.unmatched  #255 (line in Coconut source)
                            xs = _coconut.unmatched  #256 (line in Coconut source)
                            line = _coconut.unmatched  #256 (line in Coconut source)
                            got = _coconut.unmatched  #256 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
                        if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("xs" not in _coconut_match_kwargs)):  #255 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (xs, (line, got))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_args[0]  #255 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_args[1]  #255 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_46, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_46) == 2)):  #255 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (xs, (line, got))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_46[0]  #255 (line in Coconut source)
                        _coconut_match_set_name_got = _coconut_match_temp_46[1]  #255 (line in Coconut source)
                        if _coconut_match_kwargs:  #255 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def (xs, (line, got))', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)
                        xs = _coconut_match_set_name_xs  #255 (line in Coconut source)
                        line = _coconut_match_set_name_line  #255 (line in Coconut source)
                        got = _coconut_match_set_name_got  #255 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #255 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (xs, (line, got))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)
                        return _coconut_tail_call_of(_line_results)(build, line, (xs, got))  #256 (line in Coconut source)

                return reduce(  #255 (line in Coconut source)
                    (((lambda xs, _coconut_lambda_arg_1: ([(_line_results(build, line, (xs, got))) for [line, got] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #256 (line in Coconut source)
                    _items(around),  #257 (line in Coconut source)
                    inner.found[0])  #258 (line in Coconut source)



        if _coconut_match_check_6 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _results', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




def _work_on(build: Build, todo: T.List[Results]) -> None:  #262 (line in Coconut source)
    """Work out the last of these, or what it needs first."""  #263 (line in Coconut source)
    results = todo[-1]  #264 (line in Coconut source)
    if results.found:  #265 (line in Coconut source)
        todo.pop()  # NOQA (the parser's own state)  #266 (line in Coconut source)
        return  #267 (line in Coconut source)
    missing = [x for x in _needs(results) if not x.found]  #268 (line in Coconut source)
    if not missing:  #269 (line in Coconut source)
        results.found.append(_results(build, results))  # NOQA (the parser's own state)  #270 (line in Coconut source)
        todo.pop()  # NOQA (the parser's own state)  #271 (line in Coconut source)
    elif results.begun:  #272 (line in Coconut source)
        # (it's in itself: there's no end to how the input can be parsed)
        raise NonTermination()  #274 (line in Coconut source)
    else:  #275 (line in Coconut source)
        results.begun.append(True)  # NOQA (the parser's own state)  #276 (line in Coconut source)
        todo.extend(missing)  # NOQA (the parser's own state)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_work_on)  #262 (line in Coconut source)


def resultsOf(build: Build, done: T.List[Results]) -> T.List[T.Any]:  #280 (line in Coconut source)
    """All of these results, the last ones first."""  #281 (line in Coconut source)
    todo = list(done)  #282 (line in Coconut source)
    while todo:  #283 (line in Coconut source)
        _work_on(build, todo)  #284 (line in Coconut source)
    return [x for results in reversed(done) for x in results.found[0]]  #285 (line in Coconut source)


# States:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultsOf)  #280 (line in Coconut source)


class _Cont(_coconut.NamedTuple("_Cont", [("line", '_Line'), ("at", 'int'), ("got", '_Got'), ("conts", 'T.Any'), ("around", 'T.Any')])):  #291 (line in Coconut source)
    """
    A line that waits for the results of its step number at, which first go
    through the ends of the lines in around. conts are those that wait for it.
    """  #295 (line in Coconut source)


    __slots__ = ()  #291 (line in Coconut source)
    _coconut_is_data = True  #291 (line in Coconut source)
    __match_args__ = ('line', 'at', 'got', 'conts', 'around')  #291 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #291 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #291 (line in Coconut source)
    def __eq__(self, other):  #291 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #291 (line in Coconut source)
    def __hash__(self):  #291 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #291 (line in Coconut source)
    if not TYPE_CHECKING:  #291 (line in Coconut source)
        line: _Line  #291 (line in Coconut source)
        at: int  #291 (line in Coconut source)
        got: _Got  #291 (line in Coconut source)
        conts: T.Any  #291 (line in Coconut source)
        around: T.Any  #291 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #291 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #291 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #291 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #291 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #291 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, at, got, conts, around,) = _coconut.data_field_getters(5)  #291 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #291 (line in Coconut source)
    def __new__(cls, line: _Line, at: int, got: _Got, conts: T.Any, around: T.Any=None):  #291 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (line, at, got, conts, around))  #291 (line in Coconut source)
    if not TYPE_CHECKING:  #291 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #291 (line in Coconut source)
        _field_defaults = {"around": __new__.__defaults__[0]}  #291 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'at', 'got', 'conts', 'around'))  #291 (line in Coconut source)

class _Done(_coconut.NamedTuple("_Done", [("around", 'T.Any')])):  #298 (line in Coconut source)
    """That what's waited for is the result."""  #299 (line in Coconut source)


    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ('around',)  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        around: T.Any  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (around,) = _coconut.data_field_getters(1)  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)
    def __new__(cls, around: T.Any=None):  #298 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (around,))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #298 (line in Coconut source)
        _field_defaults = {"around": __new__.__defaults__[0]}  #298 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('around',))  #298 (line in Coconut source)

if TYPE_CHECKING:  #302 (line in Coconut source)
    _Conts = _coconut.TypeAliasType("_Conts", 'T.List[_coconut.Union[_Cont, _Done]]')  # type: _coconut.typing.TypeAlias  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    _Conts = _coconut_type_alias('_Conts', 'T.List[_coconut.Union[_Cont, _Done]]', _coconut.globals())  #302 (line in Coconut source)



class State(_coconut.NamedTuple("State", [("line", '_Line'), ("at", 'int'), ("got", '_Got'), ("conts", '_Conts'), ("isNew", 'bool')])):  #305 (line in Coconut source)
    """How far a line is; isNew says that it began at this position, and hasn't gone past any input."""  #306 (line in Coconut source)


    __slots__ = ()  #305 (line in Coconut source)
    _coconut_is_data = True  #305 (line in Coconut source)
    __match_args__ = ('line', 'at', 'got', 'conts', 'isNew')  #305 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #305 (line in Coconut source)
    def __eq__(self, other):  #305 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #305 (line in Coconut source)
    def __hash__(self):  #305 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #305 (line in Coconut source)
    if not TYPE_CHECKING:  #305 (line in Coconut source)
        line: _Line  #305 (line in Coconut source)
        at: int  #305 (line in Coconut source)
        got: _Got  #305 (line in Coconut source)
        conts: _Conts  #305 (line in Coconut source)
        isNew: bool  #305 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #305 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #305 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #305 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #305 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #305 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (line, at, got, conts, isNew,) = _coconut.data_field_getters(5)  #305 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #305 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('line', 'at', 'got', 'conts', 'isNew'))  #305 (line in Coconut source)

class Here(_coconut.NamedTuple("Here", [("look", '_coconut.typing.Callable[[T.Any], T.List[T.Any]]'), ("todo", 'T.List[State]'), ("later", 'T.List[State]'), ("names", 'T.List[T.Any]'), ("done", 'T.List[Results]'), ("waiting", 'T.Dict[int, _Conts]'), ("followed", 'T.Dict[int, (_coconut.typing.Tuple[_Conts, T.Any])]')])):  #309 (line in Coconut source)
    """
    A position: what its token is to a terminal, the states that are left, the
    states at the next position, the names of what's expected here, the
    results, and what waits for each of the rules that begin here. followed has
    the results of what ends here, by what waits for them.
    """  #323 (line in Coconut source)


    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ('look', 'todo', 'later', 'names', 'done', 'waiting', 'followed')  #309 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #309 (line in Coconut source)
    def __eq__(self, other):  #309 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #309 (line in Coconut source)
    def __hash__(self):  #309 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        look: _coconut.typing.Callable[[T.Any], T.List[T.Any]]  #309 (line in Coconut source)
        todo: T.List[State]  #309 (line in Coconut source)
        later: T.List[State]  #309 (line in Coconut source)
        names: T.List[T.Any]  #309 (line in Coconut source)
        done: T.List[Results]  #309 (line in Coconut source)
        waiting: T.Dict[int, _Conts]  #309 (line in Coconut source)
        followed: T.Dict[int, (_coconut.typing.Tuple[_Conts, T.Any])]  #309 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #309 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #309 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #309 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #309 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #309 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (look, todo, later, names, done, waiting, followed,) = _coconut.data_field_getters(7)  #309 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #309 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('look', 'todo', 'later', 'names', 'done', 'waiting', 'followed'))  #309 (line in Coconut source)

def startOf(table: Table) -> T.List[State]:  #326 (line in Coconut source)
    """The states to start with."""  #327 (line in Coconut source)
    return [State(line, 0, None, [_Done(),], False) for line in table[0].options]  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(startOf)  #326 (line in Coconut source)


def position(  #331 (line in Coconut source)
    table: Table,  #332 (line in Coconut source)
    look: _coconut.typing.Callable[[T.Any], T.List[T.Any]],  #333 (line in Coconut source)
    plain: _coconut.typing.Callable[[T.Any], T.Any],  #334 (line in Coconut source)
    states: T.List[State]  #335 (line in Coconut source)
    ) -> Here:  #336 (line in Coconut source)
    """Work through a position. plain makes a result that's without input."""  #337 (line in Coconut source)
    here = Here(look, list(states), [], [], [], {}, {})  #338 (line in Coconut source)
    while here.todo:  #339 (line in Coconut source)
        _advance(table, plain, here, here.todo.pop())  #340 (line in Coconut source)
    return here  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(position)  #331 (line in Coconut source)


def _advance(table: Table, plain: _coconut.typing.Callable[[T.Any], T.Any], here: Here, st: State) -> None:  #344 (line in Coconut source)
    line, at, got, conts, is_new = st  #345 (line in Coconut source)
    if at == len(line.steps):  #346 (line in Coconut source)
        # (what a rule is without input is in its nulls already)
        if not is_new:  #348 (line in Coconut source)
            _end(here, line, got, conts)  #349 (line in Coconut source)
        return  #350 (line in Coconut source)
    _coconut_case_match_to_0 = line.steps[at]  #351 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #352 (line in Coconut source)
    if TYPE_CHECKING:  #352 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #352 (line in Coconut source)
        _coconut_match_set_name_test = _coconut.unmatched  #352 (line in Coconut source)
        test = _coconut.unmatched  #352 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _Match):  #352 (line in Coconut source)
        _coconut_match_temp_51 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Match and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Match, '_Match', 1)  #352 (line in Coconut source)
        if _coconut_match_temp_51 is not None:  #352 (line in Coconut source)
            _coconut_match_set_name_test = _coconut_match_temp_51[0]  #352 (line in Coconut source)
            _coconut_case_match_check_0 = True  #352 (line in Coconut source)
    if _coconut_case_match_check_0:  #352 (line in Coconut source)
        test = _coconut_match_set_name_test  #352 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #352 (line in Coconut source)
        found = here.look(test)  #353 (line in Coconut source)
        if found:  #354 (line in Coconut source)
            here.later.append(State(line, at + 1, (found, got), conts, False))  # NOQA (the parser's own state)  #355 (line in Coconut source)
    else:  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #356 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #356 (line in Coconut source)
            name = _coconut.unmatched  #356 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Say):  #356 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Say and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Say, '_Say', 1)  #356 (line in Coconut source)
            if _coconut_match_temp_52 is not None:  #356 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_52[0]  #356 (line in Coconut source)
                _coconut_case_match_check_0 = True  #356 (line in Coconut source)
        if _coconut_case_match_check_0:  #356 (line in Coconut source)
            name = _coconut_match_set_name_name  #356 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #356 (line in Coconut source)
            here.names.append(name)  # NOQA (the parser's own state)  #357 (line in Coconut source)
            here.todo.append(State(line, at + 1, got, conts, is_new))  # NOQA (the parser's own state)  #358 (line in Coconut source)
        else:  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #359 (line in Coconut source)
                _coconut_match_set_name_number = _coconut.unmatched  #359 (line in Coconut source)
                number = _coconut.unmatched  #359 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Use):  #359 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Use and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Use, '_Use', 1)  #359 (line in Coconut source)
                if _coconut_match_temp_53 is not None:  #359 (line in Coconut source)
                    _coconut_match_set_name_number = _coconut_match_temp_53[0]  #359 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #359 (line in Coconut source)
            if _coconut_case_match_check_0:  #359 (line in Coconut source)
                number = _coconut_match_set_name_number  #359 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #359 (line in Coconut source)
                options, nulls = table[number]  #360 (line in Coconut source)
                cont = _Cont(line, at, got, conts)  #361 (line in Coconut source)
                if number in here.waiting:  #362 (line in Coconut source)
                    here.waiting[number].append(cont)  # NOQA (the parser's own state)  #363 (line in Coconut source)
                else:  #364 (line in Coconut source)
                    begun: _Conts = here.waiting.setdefault(number, [cont,])  #365 (line in Coconut source)
                    here.todo.extend((State(option, 0, None, begun, True) for option in reversed(options)))  # NOQA (the parser's own state)  #366 (line in Coconut source)
                if nulls:  #369 (line in Coconut source)
                    here.todo.append(State(line, at + 1, (list(map(plain, nulls)), got), conts, is_new))  # NOQA (the parser's own state)  #370 (line in Coconut source)


            else:  #351 (line in Coconut source)
                if TYPE_CHECKING:  #351 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #351 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _Match) or _coconut.isinstance(_coconut_case_match_to_0, _Say) or _coconut.isinstance(_coconut_case_match_to_0, _Use):  #351 (line in Coconut source)
                        _coconut.match_already_handled()  #351 (line in Coconut source)
                    else:  #351 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #351 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #351 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #344 (line in Coconut source)


def _end(here: Here, line: _Line, got: _Got, conts: _Conts) -> None:  #375 (line in Coconut source)
    """A line is done, so go on with what waited for it, unless something else already did."""  #376 (line in Coconut source)
    if id(conts) in here.followed:  #377 (line in Coconut source)
        here.followed[id(conts)][1].parts.append((line, got))  #378 (line in Coconut source)
        return  #379 (line in Coconut source)
    # (conts is kept too, so that nothing else can have its id)
    _, results = here.followed.setdefault(  #381 (line in Coconut source)
        id(conts), (conts, _Parts([(line, got),], [], [])))  #382 (line in Coconut source)
    _shorten(conts, None)  #384 (line in Coconut source)
    consume(map(_coconut_partial(_go_on, here, results), conts))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #375 (line in Coconut source)


def _go_on(here: Here, results: Results, cont: _coconut.typing.Union[_Cont, _Done]) -> None:  #388 (line in Coconut source)
    inner = results if cont.around is None else _Around(results, cont.around, [], [])  #389 (line in Coconut source)
    _coconut_case_match_to_1 = cont  #390 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #391 (line in Coconut source)
    if TYPE_CHECKING:  #391 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #391 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Done):  #391 (line in Coconut source)
        _coconut_match_temp_54 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Done and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Done, '_Done', 1)  #391 (line in Coconut source)
        if _coconut_match_temp_54 is not None:  #391 (line in Coconut source)
            _coconut_case_match_check_1 = True  #391 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #391 (line in Coconut source)
        here.done.append(inner)  # NOQA (the parser's own state)  #392 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #393 (line in Coconut source)
        if TYPE_CHECKING:  #393 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #393 (line in Coconut source)
            _coconut_match_set_name_line = _coconut.unmatched  #393 (line in Coconut source)
            _coconut_match_set_name_at = _coconut.unmatched  #393 (line in Coconut source)
            _coconut_match_set_name_got = _coconut.unmatched  #393 (line in Coconut source)
            _coconut_match_set_name_conts = _coconut.unmatched  #393 (line in Coconut source)
            line = _coconut.unmatched  #393 (line in Coconut source)
            at = _coconut.unmatched  #393 (line in Coconut source)
            got = _coconut.unmatched  #393 (line in Coconut source)
            conts = _coconut.unmatched  #393 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Cont):  #393 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Cont and _coconut.len(_coconut_case_match_to_1) == 5 else _coconut_match_data_fields(_coconut_case_match_to_1, _Cont, '_Cont', 5)  #393 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #393 (line in Coconut source)
                _coconut_match_set_name_line = _coconut_match_temp_55[0]  #393 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_temp_55[1]  #393 (line in Coconut source)
                _coconut_match_set_name_got = _coconut_match_temp_55[2]  #393 (line in Coconut source)
                _coconut_match_set_name_conts = _coconut_match_temp_55[3]  #393 (line in Coconut source)
                _coconut_case_match_check_1 = True  #393 (line in Coconut source)
        if _coconut_case_match_check_1:  #393 (line in Coconut source)
            line = _coconut_match_set_name_line  #393 (line in Coconut source)
            at = _coconut_match_set_name_at  #393 (line in Coconut source)
            got = _coconut_match_set_name_got  #393 (line in Coconut source)
            conts = _coconut_match_set_name_conts  #393 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #393 (line in Coconut source)
            here.todo.append(State(line, at + 1, (inner, got), conts, False))  # NOQA (the parser's own state)  #394 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #390 (line in Coconut source)
        if TYPE_CHECKING:  #390 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #390 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Done) or _coconut.isinstance(_coconut_case_match_to_1, _Cont):  #390 (line in Coconut source)
                _coconut.match_already_handled()  #390 (line in Coconut source)
            else:  #390 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #390 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #390 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #388 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def _shorten(conts: _Conts, chain: T.Any) -> None:  #397 (line in Coconut source)
    """
    If only one line waits, and it's done then, what waits for that can go on
    at once: without this, a rule that ends with itself would take time that
    grows with the square of the input's length. chain has the conts that led
    to these, the last of them first.
    """  #403 (line in Coconut source)
    while True:  #397 (line in Coconut source)
        _coconut_case_match_to_2 = conts  #403 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #405 (line in Coconut source)
        if TYPE_CHECKING:  #405 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #405 (line in Coconut source)
            _coconut_match_set_name_line = _coconut.unmatched  #405 (line in Coconut source)
            _coconut_match_set_name_at = _coconut.unmatched  #405 (line in Coconut source)
            _coconut_match_set_name_outer = _coconut.unmatched  #405 (line in Coconut source)
            line = _coconut.unmatched  #405 (line in Coconut source)
            at = _coconut.unmatched  #405 (line in Coconut source)
            outer = _coconut.unmatched  #405 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 1):  #405 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_case_match_to_2[0]  #405 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_56, _Cont):  #405 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is _Cont and _coconut.len(_coconut_match_temp_56) == 5 else _coconut_match_data_fields(_coconut_match_temp_56, _Cont, '_Cont', 5)  #405 (line in Coconut source)
                if (_coconut_match_temp_57 is not None) and (_coconut_match_temp_57[4] is None):  #405 (line in Coconut source)
                    _coconut_match_set_name_line = _coconut_match_temp_57[0]  #405 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_57[1]  #405 (line in Coconut source)
                    _coconut_match_set_name_outer = _coconut_match_temp_57[3]  #405 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #405 (line in Coconut source)
        if _coconut_case_match_check_2:  #405 (line in Coconut source)
            line = _coconut_match_set_name_line  #405 (line in Coconut source)
            at = _coconut_match_set_name_at  #405 (line in Coconut source)
            outer = _coconut_match_set_name_outer  #405 (line in Coconut source)
        if _coconut_case_match_check_2 and not (at + 1 == len(line.steps)):  #405 (line in Coconut source)
            _coconut_case_match_check_2 = False  #405 (line in Coconut source)

        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #405 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [_Cont(line, at, _, outer, None)]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #405 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                assert conts is not None  #405 (line in Coconut source)
                assert at + 1 == len(line.steps)  #405 (line in Coconut source)
            try:  #406 (line in Coconut source)
                _coconut_tre_check_0 = _shorten is _coconut_recursive_func_2  #406 (line in Coconut source)
            except _coconut.NameError:  #406 (line in Coconut source)
                _coconut_tre_check_0 = False  #406 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #406 (line in Coconut source)
                (conts, chain,) = (outer, (conts, chain),)  #406 (line in Coconut source)
                continue  #406 (line in Coconut source)
            else:  #406 (line in Coconut source)
                return _coconut_tail_call_of(_shorten)(outer, (conts, chain))  #406 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #407 (line in Coconut source)
            consume(scan(_replaced, _items(chain), conts))  #408 (line in Coconut source)
        return None  #397 (line in Coconut source)

_coconut_recursive_func_2 = _shorten  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shorten)  #397 (line in Coconut source)


def _replaced(outer: _Conts, conts: _Conts) -> _Conts:  #411 (line in Coconut source)
    """Have what waits for the only one of conts, which is outer, wait for conts' results instead."""  #412 (line in Coconut source)
    only = T.cast(_Cont, conts.pop())  #413 (line in Coconut source)
    conts.extend((cont._replace(around=((only.line, only.got), cont.around)) for cont in outer))  # NOQA (the parser's own state)  #414 (line in Coconut source)
    return conts  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #411 (line in Coconut source)


__all__ = [  #420 (line in Coconut source)
    "tableOf",  #421 (line in Coconut source)
    "madeOf",  #422 (line in Coconut source)
    "Results",  #423 (line in Coconut source)
    "resultsOf",  #424 (line in Coconut source)
    "State",  #425 (line in Coconut source)
    "Here",  #426 (line in Coconut source)
    "startOf",  #427 (line in Coconut source)
    "position",  #428 (line in Coconut source)
    "Table",  #429 (line in Coconut source)
    "Build"]  #430 (line in Coconut source)
