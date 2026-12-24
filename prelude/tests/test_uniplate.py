#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x71bc1957

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_uniplate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Generics.Uniplate and its zippers."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import Nothing  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #9 (line in Coconut source)
from prelude.Data.IORef import newIORef  #9 (line in Coconut source)
from prelude.Data.IORef import readIORef  #9 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import biplate  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import children  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import childrenBi  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import contexts  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import contextsBi  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import descend  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import descendBi  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import descendBiM  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import descendM  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import holes  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import holesBi  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import para  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import rewrite  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import rewriteBi  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import rewriteBiM  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import rewriteM  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import transform  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import transformBi  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import transformBiM  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import transformBis  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import transformM  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import transformer  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import uniplate  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import universe  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Data import universeBi  #10 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import Zipper  #37 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import down  #37 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import fromZipper  #37 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import hole  #37 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import left  #37 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import replaceHole  #37 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import right  #37 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import up  #37 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import zipper  #37 (line in Coconut source)
from prelude.Data.Generics.Uniplate.Zipper import zipperBi  #37 (line in Coconut source)


class _coconut_union_Expr(_coconut.union_base):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Val], _coconut.typing.Type[Var], _coconut.typing.Type[Neg], _coconut.typing.Type[Add]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('Val', 'Var', 'Neg', 'Add')  #51 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #51 (line in Coconut source)
class Val(_coconut_union_Expr, _coconut.typing.NamedTuple("Val", [("x", 'int')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('x',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        x: int  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #52 (line in Coconut source)
class Var(_coconut_union_Expr, _coconut.typing.NamedTuple("Var", [("name", 'str')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('name',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        name: str  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #53 (line in Coconut source)
class Neg(_coconut_union_Expr, _coconut.typing.NamedTuple("Neg", [("expr", 'Expr')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('expr',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        expr: Expr  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expr,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expr',))  #54 (line in Coconut source)
class Add(_coconut_union_Expr, _coconut.typing.NamedTuple("Add", [("left", 'Expr'), ("right", 'Expr')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('left', 'right')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        left: Expr  #55 (line in Coconut source)
        right: Expr  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #55 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    Expr = Val | Var | Neg | Add  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (Val, Var, Neg, Add)  #51 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #51 (line in Coconut source)
    Expr = _coconut_union_Expr  #51 (line in Coconut source)

class _coconut_union_Stmt(_coconut.union_base):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Assign], _coconut.typing.Type[Block], _coconut.typing.Type[While]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stmt]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('Assign', 'Block', 'While')  #58 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Stmt'))(_coconut_union_Stmt)  #58 (line in Coconut source)
class Assign(_coconut_union_Stmt, _coconut.typing.NamedTuple("Assign", [("name", 'str'), ("value", 'Expr')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('name', 'value')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        name: str  #59 (line in Coconut source)
        value: Expr  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #59 (line in Coconut source)
class Block(_coconut_union_Stmt, _coconut.typing.NamedTuple("Block", [("stmts", '_coconut.typing.Sequence[Stmt]')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('stmts',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        stmts: _coconut.typing.Sequence[Stmt]  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stmts,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stmts',))  #60 (line in Coconut source)
class While(_coconut_union_Stmt, _coconut.typing.NamedTuple("While", [("cond", 'Expr'), ("body", 'Stmt')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('cond', 'body')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        cond: Expr  #61 (line in Coconut source)
        body: Stmt  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cond, body,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cond', 'body'))  #61 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    Stmt = Assign | Block | While  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_Stmt.__union_variants__ = (Assign, Block, While)  #58 (line in Coconut source)
    _coconut_union_Stmt.__union__ = _coconut_union_Stmt  #58 (line in Coconut source)
    Stmt = _coconut_union_Stmt  #58 (line in Coconut source)

_expr: Expr = Add(Neg(Val(1)), Add(Var("x"), Val(2)))  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
_stmt: Stmt = Block([Assign("a", _expr), While(Neg(Var("y")), Block([Assign("b", Val(3)),]))])  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _simplify(e: Expr) -> Maybe[Expr]:  #68 (line in Coconut source)
    _coconut_case_match_to_0 = e  #69 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #70 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #70 (line in Coconut source)
        n = _coconut_sentinel  #70 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Neg):  #70 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Neg and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Neg, 'Neg', 1)  #70 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #70 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_temp_0[0]  #70 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Val):  #70 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Val and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Val, 'Val', 1)  #70 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #70 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_2[0]  #70 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #70 (line in Coconut source)
    if _coconut_case_match_check_0:  #70 (line in Coconut source)
        n = _coconut_match_set_name_n  #70 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #70 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Val(-n))  #70 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #71 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #71 (line in Coconut source)
            inner = _coconut_sentinel  #71 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Neg):  #71 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Neg and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Neg, 'Neg', 1)  #71 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #71 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Neg):  #71 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Neg and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Neg, 'Neg', 1)  #71 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #71 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_5[0]  #71 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #71 (line in Coconut source)
        if _coconut_case_match_check_0:  #71 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #71 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #71 (line in Coconut source)
            return _coconut_tail_call_of(Just)(inner)  #71 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #72 (line in Coconut source)
        if TYPE_CHECKING:  #72 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #72 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #72 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #72 (line in Coconut source)
            a = _coconut_sentinel  #72 (line in Coconut source)
            b = _coconut_sentinel  #72 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Add):  #72 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Add and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Add, 'Add', 2)  #72 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #72 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[0]  #72 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_temp_6[1]  #72 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, Val)) and (_coconut.isinstance(_coconut_match_temp_8, Val)):  #72 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Val and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, Val, 'Val', 1)  #72 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Val and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Val, 'Val', 1)  #72 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #72 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #72 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_10[0]  #72 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #72 (line in Coconut source)
        if _coconut_case_match_check_0:  #72 (line in Coconut source)
            a = _coconut_match_set_name_a  #72 (line in Coconut source)
            b = _coconut_match_set_name_b  #72 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
            return _coconut_tail_call_of(Just)(Val(a + b))  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
            _coconut_match_set_name_other = _coconut_sentinel  #73 (line in Coconut source)
            other = _coconut_sentinel  #73 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Add):  #73 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Add and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Add, 'Add', 2)  #73 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #73 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_temp_11[0]  #73 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_11[1]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Val):  #73 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Val and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Val, 'Val', 1)  #73 (line in Coconut source)
                    if (_coconut_match_temp_13 is not None) and (_coconut_match_temp_13[0] == 0):  #73 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #73 (line in Coconut source)
        if _coconut_case_match_check_0:  #73 (line in Coconut source)
            other = _coconut_match_set_name_other  #73 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
            return _coconut_tail_call_of(Just)(other)  #73 (line in Coconut source)
    return nothing  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simplify)  #68 (line in Coconut source)


def _increment(e: Expr) -> Expr:  #77 (line in Coconut source)
    _coconut_case_match_to_1 = e  #78 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_sentinel  #79 (line in Coconut source)
        n = _coconut_sentinel  #79 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Val):  #79 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Val and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Val, 'Val', 1)  #79 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #79 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_match_temp_14[0]  #79 (line in Coconut source)
            _coconut_case_match_check_1 = True  #79 (line in Coconut source)
    if _coconut_case_match_check_1:  #79 (line in Coconut source)
        n = _coconut_match_set_name_n  #79 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #79 (line in Coconut source)
        return Val(n + 1)  #79 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        try: assert not _coconut.isinstance(e, Val)  #80 (line in Coconut source)
        finally: pass  #80 (line in Coconut source)
    return e  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_increment)  #77 (line in Coconut source)


def test_one_type() -> None:  #83 (line in Coconut source)
    assert children(_expr) == [Neg(Val(1)), Add(Var("x"), Val(2))]  #84 (line in Coconut source)
    assert universe(_expr) == [  #85 (line in Coconut source)
        _expr, Neg(Val(1)), Val(1), Add(Var("x"), Val(2)), Var("x"), Val(2)]  #86 (line in Coconut source)
    parts, rebuild = uniplate(_expr)  #88 (line in Coconut source)
    assert rebuild(parts) == _expr  #89 (line in Coconut source)
    assert rebuild([Val(0), Val(9)]) == Add(Val(0), Val(9))  #90 (line in Coconut source)
    assert uniplate(Val(1))[0] == [] and uniplate(Val(1))[1]([]) == Val(1)  #91 (line in Coconut source)
    def _coconut_lambda_0(_: Expr) -> Expr:  #92 (line in Coconut source)
        return Val(0)  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Expr": lambda: Expr})  #92 (line in Coconut source)



    assert descend((_coconut_lambda_0), _expr) == Add(Val(0), Val(0))  #92 (line in Coconut source)
    assert transform(_increment, _expr) == Add(Neg(Val(2)), Add(Var("x"), Val(3)))  #93 (line in Coconut source)
    assert rewrite(_simplify, Add(Neg(Val(1)), Add(Val(1), Var("x")))) == (  #94 (line in Coconut source)
        Add(Val(-1), Add(Val(1), Var("x"))))  #95 (line in Coconut source)
    assert rewrite(_simplify, Neg(Neg(Add(Val(1), Neg(Val(1)))))) == Val(0)  #97 (line in Coconut source)
    assert para(lambda _, depths: 1 + max(depths, default=0), _expr) == 3  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_one_type)  #83 (line in Coconut source)


def test_contexts_and_holes() -> None:  #101 (line in Coconut source)
    assert [e for e, _ in contexts(_expr)] == universe(_expr)  #102 (line in Coconut source)
    assert [e for e, _ in holes(_expr)] == children(_expr)  #103 (line in Coconut source)
    assert all((rebuild(e) == _expr for e, rebuild in contexts(_expr)))  #104 (line in Coconut source)
    assert [rebuild(Val(0)) for _, rebuild in contexts(_expr)] == [  #105 (line in Coconut source)
        Val(0),  #106 (line in Coconut source)
        Add(Val(0), Add(Var("x"), Val(2))),  #107 (line in Coconut source)
        Add(Neg(Val(0)), Add(Var("x"), Val(2))),  #108 (line in Coconut source)
        Add(Neg(Val(1)), Val(0)),  #109 (line in Coconut source)
        Add(Neg(Val(1)), Add(Val(0), Val(2))),  #110 (line in Coconut source)
        Add(Neg(Val(1)), Add(Var("x"), Val(0)))]  #111 (line in Coconut source)
    assert [rebuild(Val(0)) for _, rebuild in holes(_expr)] == [  #113 (line in Coconut source)
        Add(Val(0), Add(Var("x"), Val(2))), Add(Neg(Val(1)), Val(0))]  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_contexts_and_holes)  #101 (line in Coconut source)


def test_one_type_in_another() -> None:  #118 (line in Coconut source)
    assert childrenBi(Expr, _stmt) == [_expr, Neg(Var("y")), Val(3)]  #119 (line in Coconut source)
    assert universeBi(Expr, _stmt) == [*universe(_expr), Neg(Var("y")), Var("y"), Val(3)]  #120 (line in Coconut source)
    assert childrenBi(Expr, _expr) == [_expr,]  # the value itself, if it has the type  #121 (line in Coconut source)
    assert universeBi(int, _stmt) == [1, 2, 3]  #122 (line in Coconut source)
    assert universeBi(int, (True, 1, [False, 2])) == [1, 2]  # a bool isn't an int  #123 (line in Coconut source)
    assert universeBi(bool, (True, 1, [False, 2])) == [True, False]  #124 (line in Coconut source)
    assert universeBi(str, _stmt) == ["a", "x", "y", "b"]  #125 (line in Coconut source)
    assert universeBi(Assign, _stmt) == [Assign("a", _expr), Assign("b", Val(3))]  #126 (line in Coconut source)
    assert transformBi(str, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), Assign("ab", Var("cd"))) == Assign("AB", Var("CD"))  #127 (line in Coconut source)
    assert descendBi(Expr, lambda _: Val(0), _stmt) == Block(  #128 (line in Coconut source)
        [Assign("a", Val(0)), While(Val(0), Block([Assign("b", Val(0)),]))])  #129 (line in Coconut source)
    assert transformBi(Expr, _increment, _stmt) == transformBi(int, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), _stmt)  #131 (line in Coconut source)
    assert rewriteBi(Expr, _simplify, While(Neg(Val(3)), Assign("a", Neg(Neg(Val(1)))))) == (  #132 (line in Coconut source)
        While(Val(-3), Assign("a", Val(1))))  #133 (line in Coconut source)
    found, rebuild = biplate(int, _stmt)  #135 (line in Coconut source)
    assert found == [1, 2, 3] and rebuild([4, 5, 6]) == transformBi(int, (_coconut_complex_partial(_coconut.operator.add, {1: 3}, 2, ())), _stmt)  #136 (line in Coconut source)
    assert [n for n, _ in contextsBi(int, _stmt)] == [n for n, _ in holesBi(int, _stmt)] == [1, 2, 3]  #137 (line in Coconut source)
    assert [put("c") for _, put in holesBi(str, Assign("a", Var("b")))] == [  #138 (line in Coconut source)
        Assign("c", Var("b")), Assign("a", Var("c"))]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_one_type_in_another)  #118 (line in Coconut source)


if TYPE_CHECKING:  #143 (line in Coconut source)
    Named = _coconut.TypeAliasType("Named", '(_coconut.typing.Tuple[str, int])')  # type: _coconut.typing.TypeAlias  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    Named = _coconut_type_alias('Named', '(_coconut.typing.Tuple[str, int])', _coconut.globals())  #143 (line in Coconut source)



def test_type_aliases() -> None:  #146 (line in Coconut source)
    assert childrenBi(Named, [("a", 1), (2, "b"), ("c", 3)]) == [("a", 1), ("c", 3)]  #147 (line in Coconut source)
    assert childrenBi(Maybe[int], (Just(1), Just("a"), nothing)) == [Just(1), nothing]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_type_aliases)  #146 (line in Coconut source)


def test_effects() -> None:  #151 (line in Coconut source)
    ref = unIO(newIORef(()))  #152 (line in Coconut source)

    def visit(x: T.Any) -> IO[T.Any]:  #154 (line in Coconut source)
        return (fmap)(lambda _: x, modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: (x,)}, 2, ()))))  #154 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #154 (line in Coconut source)


    @_coconut_tco  #156 (line in Coconut source)
    def seen(action: IO[T.Any]) -> T.Any:  #156 (line in Coconut source)
        return _coconut_tail_call_of(unIO)((bind)((bind)(action, (lambda _: readIORef(ref))), (lambda xs:  #156 (line in Coconut source)
            ((fmap)(lambda _: list(xs), modifyIORef(ref, const(())))))))  #157 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(seen, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #156 (line in Coconut source)


    assert seen(transformBiM(int, visit, _stmt)) == [1, 2, 3]  #160 (line in Coconut source)
    assert seen(transformM(visit, Neg(Val(1)))) == [Val(1), Neg(Val(1))]  #161 (line in Coconut source)
    assert seen(descendM(visit, _expr)) == children(_expr)  #162 (line in Coconut source)
    assert seen(descendBiM(Expr, visit, _stmt)) == childrenBi(Expr, _stmt)  #163 (line in Coconut source)
    simplest = Neg(Neg(Add(Val(1), Neg(Val(1)))))  #164 (line in Coconut source)
    assert unIO(rewriteM(_coconut_base_compose(_simplify, (IO.__pure__, 0, False)), simplest)) == Val(0)  #165 (line in Coconut source)
    assert unIO(rewriteBiM(Expr, _coconut_base_compose(_simplify, (IO.__pure__, 0, False)), Assign("a", simplest))) == Assign("a", Val(0))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects)  #151 (line in Coconut source)


def test_transformBis() -> None:  #169 (line in Coconut source)
    groups = [[transformer(int, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), transformer(str, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))], [transformer(int, (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))),]]  #170 (line in Coconut source)
    assert transformBis(groups, Assign("a", Add(Val(1), Var("b")))) == Assign("A", Add(Val(11), Var("B")))  #171 (line in Coconut source)
    assert transformBis([], _stmt) == _stmt  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformBis)  #169 (line in Coconut source)


def test_deep() -> None:  #175 (line in Coconut source)
    deep: Expr = reduce(lambda e, _: Neg(e), range(5000), Val(1))  #176 (line in Coconut source)
    assert ((universe)(transform(_increment, deep)))[-1] == Val(2)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep)  #175 (line in Coconut source)


def test_zipper() -> None:  #180 (line in Coconut source)
    @do  #181 (line in Coconut source)
    async def moved() -> Maybe[Zipper[Expr, Expr]]:  #182 (line in Coconut source)
        neg = await down(zipper(_expr))  #183 (line in Coconut source)
        add = await right(neg)  #184 (line in Coconut source)
        x = await down(add)  #185 (line in Coconut source)
        two = await right(x)  #186 (line in Coconut source)
        assert [hole(z) for z in (neg, add, x, two)] == [Neg(Val(1)), Add(Var("x"), Val(2)), Var("x"), Val(2)]  #187 (line in Coconut source)
        assert left(two) == Just(x) and up(x) == Just(add) and left(neg) == right(two) == down(two) == nothing  #188 (line in Coconut source)
        back = await up(replaceHole(Val(9), two))  #189 (line in Coconut source)
        assert hole(back) == Add(Var("x"), Val(9))  #190 (line in Coconut source)
        return Just(back)  #191 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(moved, None, lambda: {"Maybe": lambda: Maybe, "Zipper": lambda: Zipper, "Expr": lambda: Expr})  #181 (line in Coconut source)


    _coconut_case_match_to_2 = moved()  #193 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #194 (line in Coconut source)
    if TYPE_CHECKING:  #194 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #194 (line in Coconut source)
        _coconut_match_set_name_z = _coconut_sentinel  #194 (line in Coconut source)
        z = _coconut_sentinel  #194 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #194 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #194 (line in Coconut source)
            _coconut_match_set_name_z = _coconut_match_temp_15[0]  #194 (line in Coconut source)
            _coconut_case_match_check_2 = True  #194 (line in Coconut source)
    if _coconut_case_match_check_2:  #194 (line in Coconut source)
        z = _coconut_match_set_name_z  #194 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #194 (line in Coconut source)
        assert fromZipper(z) == Add(Neg(Val(1)), Add(Var("x"), Val(9)))  #195 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #196 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #196 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #196 (line in Coconut source)
                _coconut_case_match_check_2 = True  #196 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #196 (line in Coconut source)
            pytest.fail("couldn't move")  #197 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #193 (line in Coconut source)
        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #193 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #193 (line in Coconut source)
                _coconut.match_already_handled()  #193 (line in Coconut source)
            else:  #193 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #193 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #193 (line in Coconut source)

    assert up(zipper(_expr)) == nothing and fromZipper(zipper(_expr)) == _expr  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zipper)  #180 (line in Coconut source)


def test_zipperBi() -> None:  #201 (line in Coconut source)
    assert zipperBi(Expr, [1, 2]) == nothing  #202 (line in Coconut source)

    @do  #204 (line in Coconut source)
    async def moved() -> Maybe[T.Any]:  #205 (line in Coconut source)
        first = await zipperBi(Expr, _stmt)  #206 (line in Coconut source)
        second = await right(first)  #207 (line in Coconut source)
        third = await right(replaceHole(Val(0), second))  #208 (line in Coconut source)
        assert (hole(first), hole(second), hole(third)) == (_expr, Neg(Var("y")), Val(3))  #209 (line in Coconut source)
        assert right(third) == up(third) == nothing and first != second  #210 (line in Coconut source)
        return Just(fromZipper(third))  #211 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(moved, None, lambda: {"Maybe": lambda: Maybe, "T": lambda: T})  #204 (line in Coconut source)


    assert moved() == Just(Block([Assign("a", _expr), While(Val(0), Block([Assign("b", Val(3)),]))]))  #213 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zipperBi)  #201 (line in Coconut source)
