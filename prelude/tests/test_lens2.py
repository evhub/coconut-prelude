#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbdca430f

# Compiled with Coconut version 3.4.0-post_dev27
# This file was compiled from ../../prelude-source/tests/test_lens2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of Control.Lens: isos, prisms, folds, indices, Plated, zoom, and the operators."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev27', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import dataclasses  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)


from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import ErrorCall  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import IO  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude import foldMap  #7 (line in Coconut source)
from prelude import compare  #7 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
import prelude.Control.Lens as L  #10 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e  #11 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e_U2e  #11 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U3f  #11 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U3f_U21  #11 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U40_U2e  #11 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U40_U2e_U2e  #11 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U40_U3f  #11 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U40_U3f_U21  #11 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U2e  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U2e_U3e  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U25_U7e  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U40_U7e  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U40_U7e  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U40_U7e_U3d  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U26_U7e  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U7e  #30 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U7e  #30 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U25_U7e  #30 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U7e_U3d  #30 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e  #30 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3c_U2e_U7e  #30 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e_U3d  #30 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3f_U7e  #30 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2b_U7e  #40 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U2b_U7e  #40 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3c_U2b_U7e  #40 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2b_U7e_U3d  #40 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2d_U7e  #40 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U2d_U7e_U3d  #40 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2a_U7e  #40 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3c_U2a_U7e_U3d  #40 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2f_U2f_U7e  #50 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U7e  #50 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2a_U2a_U7e  #50 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U7c_U7c_U7e  #50 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U26_U26_U7e  #50 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3c_U3e_U7e  #50 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U7c_U7e  #50 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U7c_U3e_U7e  #50 (line in Coconut source)
from prelude.Control.Monad.Except import ExceptT  #60 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #60 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #61 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #61 (line in Coconut source)
from prelude.Control.Monad.State import State  #62 (line in Coconut source)
from prelude.Control.Monad.State import runState  #62 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #62 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #62 (line in Coconut source)
from prelude.Control.Monad.State import state  #62 (line in Coconut source)
import prelude.Control.Monad.State.Class as SC  #63 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #64 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #64 (line in Coconut source)
from prelude.Control.Comonad.Store import peek  #65 (line in Coconut source)
from prelude.Control.Comonad.Store import pos  #65 (line in Coconut source)
from prelude.Data.Array import listArray  #66 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #67 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #67 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #68 (line in Coconut source)
from prelude.Data.Monoid import Sum  #69 (line in Coconut source)
from prelude.Data.Monoid import Product  #69 (line in Coconut source)
from prelude.Data.Sequence import Seq  #70 (line in Coconut source)
from prelude.Data.Tree import Node  #71 (line in Coconut source)
from prelude.tests.helpers import raised  #72 (line in Coconut source)


class Point(_coconut.typing.NamedTuple("Point", [("x", 'T.Any'), ("y", 'T.Any')])):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('x', 'y')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        x: T.Any  #75 (line in Coconut source)
        y: T.Any  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #75 (line in Coconut source)


@dataclasses.dataclass(frozen=True)  #78 (line in Coconut source)
class Config():  #79 (line in Coconut source)
    name: str  #80 (line in Coconut source)
    port: int  #81 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #81 (line in Coconut source)

class _coconut_union_Expr(_coconut.union_base):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    if TYPE_CHECKING:  #84 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Var], _coconut.typing.Type[Neg], _coconut.typing.Type[Add], _coconut.typing.Type[Call], _coconut.typing.Type[Unknown]], ...]]'  #84 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #84 (line in Coconut source)
    else:  #84 (line in Coconut source)
        _coconut_union_variants = ('Var', 'Neg', 'Add', 'Call', 'Unknown')  #84 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #84 (line in Coconut source)
class Var(_coconut_union_Expr, _coconut.typing.NamedTuple("Var", [("name", 'str')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('name',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        name: str  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #85 (line in Coconut source)
class Neg(_coconut_union_Expr, _coconut.typing.NamedTuple("Neg", [("expr", 'Expr')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('expr',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        expr: Expr  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expr,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expr',))  #86 (line in Coconut source)
class Add(_coconut_union_Expr, _coconut.typing.NamedTuple("Add", [("left", 'Expr'), ("right", 'Expr')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('left', 'right')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        left: Expr  #87 (line in Coconut source)
        right: Expr  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #87 (line in Coconut source)
class Call(_coconut_union_Expr, _coconut.typing.NamedTuple("Call", [("func", 'str'), ("args", 'T.List[Expr]')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('func', 'args')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        func: str  #88 (line in Coconut source)
        args: T.List[Expr]  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, args,) = _coconut.data_field_getters(2)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'args'))  #88 (line in Coconut source)
class Unknown(_coconut_union_Expr, _coconut.collections.namedtuple("Unknown", ()), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ()  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)



if TYPE_CHECKING:  #84 (line in Coconut source)
    Expr = Var | Neg | Add | Call | Unknown  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (Var, Neg, Add, Call, Unknown)  #84 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #84 (line in Coconut source)
    Expr = _coconut_union_Expr  #84 (line in Coconut source)

P = L.makeLenses(Point)  #92 (line in Coconut source)
E = L.makePrisms(Expr)  #93 (line in Coconut source)
digits = L.iso(int, str)  #94 (line in Coconut source)


def test_isos() -> None:  #97 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)("5", digits) == 5  #98 (line in Coconut source)
    assert ((_coconut_op_U2b_U7e)(digits, 1))("5") == "6"  #99 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(5, L.from_(digits)) == "5"  #100 (line in Coconut source)
    assert L.review(digits, 5) == "5"  #101 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(digits, L._2), (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))((1, "2")) == (1, "20")  #102 (line in Coconut source)
    assert L.under(digits, (_coconut_complex_partial(_coconut.operator.add, {1: "0"}, 2, ())), 5) == 50  #103 (line in Coconut source)
    assert L.withIso(digits, lambda there, back: (there("1"), back(2))) == (1, "2")  #104 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(["1", "2"], L.mapping(digits)) == [1, 2]  #105 (line in Coconut source)
    assert L.review(L.mapping(digits), [1, 2]) == ["1", "2"]  #106 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(("1", 2), L.bimapping(digits, L.from_(digits))) == (1, "2")  #107 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)((1, 2), L.swapped), (_coconut_op_U5e_U2e)(Left(1), L.swapped)) == ((2, 1), Right(1))  #108 (line in Coconut source)
    assert L.over(L.swapped, lambda x: x, (1, "a")) == (1, "a")  #109 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L._head, L.reversed_), "z"))("abc") == "abz"  #110 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)((lambda x, y: x - y), L.flipped))(1, 5) == 4  #111 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #112 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        _coconut_match_check_0 = False  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #112 (line in Coconut source)
            x = _coconut_sentinel  #112 (line in Coconut source)
            y = _coconut_sentinel  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if _coconut_match_args_len == 1:  #112 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #112 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #112 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_0[1]  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_0 = True  #112 (line in Coconut source)
        if _coconut_match_check_0:  #112 (line in Coconut source)
            x = _coconut_match_set_name_x  #112 (line in Coconut source)
            y = _coconut_match_set_name_y  #112 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #112 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'assert ((def ((x, y)) => x - y) ^. L.curried)(5, 1) == 4\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #112 (line in Coconut source)
        if _coconut_match_check_0 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('assert ((def ((x, y)) => x - y) ^. L.curried)(5, 1) == 4', _coconut_match_args)  #112 (line in Coconut source)
        return x - y  #112 (line in Coconut source)

    assert ((_coconut_op_U5e_U2e)((_coconut_lambda_0), L.curried))(5, 1) == 4  #112 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)((lambda x, y: x - y), L.uncurried))((5, 1)) == 4  #113 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(98, L.enum(str)) == "b"  #114 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(str, L.dimapping(digits, digits)))("7") == 7  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_isos)  #97 (line in Coconut source)


def test_non() -> None:  #118 (line in Coconut source)
    assert ((_coconut_op_U2b_U7e)(_coconut_forward_compose(L.non(0), L.at("b")), 1))({"a": 1}) == {"a": 1, "b": 1}  #119 (line in Coconut source)
    assert ((_coconut_op_U2d_U7e)(_coconut_forward_compose(L.non(0), L.at("a")), 1))({"a": 1}) == {}  #120 (line in Coconut source)
    nested = ((_coconut_op_U3f_U7e)(_coconut_forward_compose(L.at("y"), L.non({}), L.at("x")), 1))({})  #121 (line in Coconut source)
    assert nested == {"x": {"y": 1}}  #122 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L.at("y"), L.non_(L._Empty), L.at("x")), nothing))(nested) == {}  #123 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(nothing, L.anon("", (_coconut_complex_partial(_coconut.operator.eq, {1: ""}, 2, ())))) == ""  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_non)  #118 (line in Coconut source)


def test_prisms() -> None:  #127 (line in Coconut source)
    assert L.review(_coconut_forward_compose(L._Left, L._Just), 1) == Just(Left(1))  #128 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L._Left, L._Just), 2))(Just(Left(1))) == Just(Left(2))  #129 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L._Left, L._Just), 2))(Just(Right(1))) == Just(Right(1))  #130 (line in Coconut source)
    assert L.matching(_coconut_forward_compose(L._Left, L._Just), Just(Left(1))) == Right(1)  #131 (line in Coconut source)
    assert L.matching(_coconut_forward_compose(L._Left, L._Just), Just(Right(1))) == Left(Just(Right(1)))  #132 (line in Coconut source)
    assert L.isn_t(L._Just, nothing) and not L.isn_t(L._Just, Just(1))  #133 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(1, L.re(L._Just)) == Just(1)  #134 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)("5", L._Show(int)), (_coconut_op_U5e_U3f)("x", L._Show(int)), L.review(L._Show(int), 5)) == (Just(5), nothing, "5")  #135 (line in Coconut source)
    assert L.has(L.only(3), 3) and not L.has(L.only(3), 4)  #136 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(nothing, L._Nothing), (_coconut_op_U5e_U3f)(Just(1), L._Nothing)) == (Just(()), nothing)  #137 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)("prefix", L.prefixed("pre")), (_coconut_op_U5e_U3f)("x", L.prefixed("pre"))) == (Just("fix"), nothing)  #138 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.suffixed(".py"), str.upper))("a.py") == "A.py"  #139 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)("aba", L.suffixed("")) == Just("aba")  #140 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(("a", Just(1)), L.aside(L._Just)) == Just(("a", 1))  #141 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(Left(Just(1)), L.without(L._Just, L._Just)) == Just(Left(1))  #142 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(Right(nothing), L.without(L._Just, L._Just)) == nothing  #143 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)([Just(1), Just(2)], L.below(L._Just)), (_coconut_op_U5e_U3f)([Just(1), nothing], L.below(L._Just))) == (Just([1, 2]), nothing)  #144 (line in Coconut source)
    handler = ((_coconut_op_U2e_U7e)(L.outside(L._Just), len))(const(0))  #145 (line in Coconut source)
    assert (handler(Just("ab")), handler(nothing)) == (2, 0)  #146 (line in Coconut source)
    assert L.review(L.un(L._1), (1, 2)) == 1  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_prisms)  #127 (line in Coconut source)


def test_making_optics() -> None:  #150 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(P.x, P.y), str))(Point(1, Point(2, 3))) == Point(1, Point("2", 3))  #151 (line in Coconut source)
    config = Config("web", 80)  #152 (line in Coconut source)
    C = L.makeLenses(Config)  #153 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(config, C.name), ((_coconut_op_U2e_U7e)(C.port, 8080))(config)) == ("web", Config("web", 8080))  #154 (line in Coconut source)
    Q = L.makeLensesFor([("x", "horizontal"), ("z", "missing")], Point)  #155 (line in Coconut source)
    assert (list)(vars(Q).keys()) == ["horizontal",]  #156 (line in Coconut source)
    exprs = [Var("a"), Add(Var("b"), Var("c")), Unknown()]  #157 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(exprs, _coconut_forward_compose(E._Var, L.traversed)) == ["a",]  #158 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(exprs, _coconut_forward_compose(L._2, E._Add, L.traversed)) == [Var("c"),]  #159 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(exprs, _coconut_forward_compose(E._Unknown, L.traversed)) == [(),]  #160 (line in Coconut source)
    assert L.review(E._Add, (Var("x"), Var("y"))) == Add(Var("x"), Var("y"))  #161 (line in Coconut source)
    assert L.review(E._Unknown, ()) == Unknown()  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making_optics)  #150 (line in Coconut source)


def test_misuse() -> None:  #165 (line in Coconut source)
    assert (isinstance)(raised(lambda: ((_coconut_op_U2e_U7e)(L.to(sum), 5))((1, 2))), TypeError)  #166 (line in Coconut source)
    assert (isinstance)(raised(lambda: ((_coconut_op_U2e_U7e)(L.folded, 5))([1,])), TypeError)  #167 (line in Coconut source)
    assert (isinstance)(raised(lambda: L.review(L._1, 5)), TypeError)  #168 (line in Coconut source)
    assert (isinstance)(raised(lambda: L.from_(L.traversed)), TypeError)  #169 (line in Coconut source)
    assert (isinstance)(raised(lambda: (_coconut_op_U5e_U3f_U21)([], L.traversed)), ErrorCall)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_misuse)  #165 (line in Coconut source)


def test_lenses() -> None:  #173 (line in Coconut source)
    either = L.choosing(L._1, L._2)  #174 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(Left((1, 2)), either), ((_coconut_op_U2e_U7e)(either, 5))(Right((1, 2)))) == (1, Right((1, 5)))  #175 (line in Coconut source)
    assert ((_coconut_op_U2b_U7e)(L.chosen, 1))(Left(1)) == Left(2)  #176 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(((1, 2), (3, 4)), L.alongside(L._1, L._2)) == (1, 4)  #177 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.alongside(L._1, L._2), ("a", "b")))(((1, 2), (3, 4))) == (("a", 2), (3, "b"))  #178 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.inside(L._2), str))((lambda n: (n, 0))))(5) == (5, "5")  #179 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)("x", L.united) == ()  #180 (line in Coconut source)
    context = L.storing(L._1, (1, 2))  #181 (line in Coconut source)
    assert (pos(context), peek("a", context)) == (1, ("a", 2))  #182 (line in Coconut source)
    assert L.withLens(L._1, lambda get_it, set_it: set_it((1, 2), get_it((5, 6)))) == (5, 2)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #173 (line in Coconut source)


def test_returning_operators() -> None:  #186 (line in Coconut source)
    assert ((_coconut_op_U3c_U2b_U7e)(L._1, 1))((1, 2)) == (2, (2, 2))  #187 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U2b_U7e)(L._1, 1))((1, 2)) == (1, (2, 2))  #188 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U2e_U7e)(L._1, "a"))((1, 2)) == (1, ("a", 2))  #189 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U3e_U7e)(L._1, [2,]))(([1,], 2)) == ([1, 2], ([1, 2], 2))  #190 (line in Coconut source)
    assert ((_coconut_op_U3c_U25_U7e)(_coconut_forward_compose(L.traversed, L._1), str.upper))((["a", "b"], 2)) == ("AB", (["A", "B"], 2))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_returning_operators)  #186 (line in Coconut source)


def test_arithmetic_operators() -> None:  #194 (line in Coconut source)
    assert [  #195 (line in Coconut source)
        (op)(6) for op in [(_coconut_op_U2b_U7e)(  #196 (line in Coconut source)
            L.simple, 2), (_coconut_op_U2d_U7e)(L.simple, 2), (_coconut_op_U2a_U7e)(L.simple, 2), (_coconut_op_U2f_U2f_U7e)(L.simple, 4), (_coconut_op_U5e_U7e)(L.simple, 2), (_coconut_op_U2a_U2a_U7e)(L.simple, 2), (_coconut_op_U3f_U7e)(L.simple, 1)]  #197 (line in Coconut source)
        ] == [8, 4, 12, 1.5, 36, 36, Just(1)]  #199 (line in Coconut source)
    assert ((_coconut_op_U7c_U7c_U7e)(L.both, True))((True, False)) == (True, True)  #200 (line in Coconut source)
    assert ((_coconut_op_U26_U26_U7e)(L.both, True))((True, False)) == (True, False)  #201 (line in Coconut source)
    assert ((_coconut_op_U3c_U7c_U7e)(L._2, "a"))(((_coconut_op_U7c_U3e_U7e)(L._1, 2))(((_coconut_op_U3c_U7c_U7e)(L._1, 0))(([1,], "b")))) == ([0, 1, 2], "ab")  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic_operators)  #194 (line in Coconut source)


def test_folds() -> None:  #205 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(1, L.taking(5, L.iterated((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))) == [1, 2, 4, 8, 16]  #206 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(1, _coconut_forward_compose(L.filtered((_coconut_complex_partial(_coconut.operator.gt, {1: 1000}, 2, ()))), L.iterated((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))) == Just(1001)  #207 (line in Coconut source)
    assert L.anyOf(L.repeated, (_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), 1) and L.has(L.iterated((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), 0)  #208 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("ab", L.taking(5, L.cycled(L.folded))) == ["a", "b", "a", "b", "a"]  #209 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(3, L.replicated(3)) == [3, 3, 3]  #210 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(3, L.unfolded(lambda n: Just((n, n - 1)) if n else nothing)) == [3, 2, 1]  #211 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(count(), L.taking(3, L.folded)) == [0, 1, 2]  #212 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([1, 2, 3, 2, 1], L.takingWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), L.folded)) == [1, 2]  #213 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([1, 2, 3, 2, 1], L.droppingWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), L.folded)) == [3, 2, 1]  #214 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.droppingWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), L.traversed), 10))([1, 2, 3, 2, 1]) == [1, 2, 30, 20, 10]  #215 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.takingWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), L.traversed), 10))([1, 2, 3, 2, 1]) == [10, 20, 3, 2, 1]  #216 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("a b\nc", _coconut_forward_compose(L.worded, L.lined)) == ["a", "b", "c"]  #217 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.worded, _coconut.operator.itemgetter((_coconut.slice(None, None, -1)))))("a bc") == "a cb"  #218 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([1, 2, 3], L.backwards(L.traversed)) == [3, 2, 1]  #219 (line in Coconut source)
    assert L.foldrOf(L.folded, lambda x, acc: [x, acc], 0, [1, 2]) == [1, [2, 0]]  #220 (line in Coconut source)
    assert L.foldlOf(L.folded, lambda acc, x: [acc, x], 0, [1, 2]) == [[0, 1], 2]  #221 (line in Coconut source)
    assert (L.foldr1Of(L.folded, (_coconut_minus), [1, 2, 3]), L.foldl1Of(L.folded, (_coconut_minus), [1, 2, 3])) == (2, -4)  #222 (line in Coconut source)
    assert L.toNonEmptyOf(L.both, (1, 2)) == NonEmpty(1, [2,])  #223 (line in Coconut source)
    assert (L.first1Of(L.both, (1, 2)), L.last1Of(L.both, (1, 2)), L.lastOf(L.folded, [])) == (1, 2, nothing)  #224 (line in Coconut source)
    assert (L.productOf(L.both, (2, 5)), L.lengthOf(L.folded, "abc"), L.nullOf(L.folded, [])) == (10, 3, True)  #225 (line in Coconut source)
    assert (L.minimumByOf(L.folded, compare, [2, 1]), L.maximumByOf(L.folded, compare, [2, 1])) == (Just(1), Just(2))  #226 (line in Coconut source)
    assert L.maximumByOf(L.folded, lambda x, y: compare(len(x), len(y)), ["a", "bc", "de"]) == Just("de")  #227 (line in Coconut source)
    assert L.findOf(L.folded, (_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), [1, 2, 3]) == Just(2)  #228 (line in Coconut source)
    assert L.findMOf(L.folded, lambda x: Just(x > 1), [1, 2, 3]) == Just(Just(2))  #229 (line in Coconut source)
    assert L.lookupOf(L.folded, "b", [("a", 1), ("b", 2)]) == Just(2)  #230 (line in Coconut source)
    assert L.concatMapOf(L.both, lambda x: [x, x], (1, 2)) == [1, 1, 2, 2]  #231 (line in Coconut source)
    assert L.asumOf(L.folded, [nothing, Just(1), Just(2)]) == Just(1)  #232 (line in Coconut source)
    assert L.foldMapOf(L.folded, Sum, [1, 2]) == Sum(3)  #233 (line in Coconut source)
    assert L.foldBy((_coconut.operator.add), 0, [1, 2, 3]) == 6  #234 (line in Coconut source)
    assert L.foldlMOf(L.folded, lambda acc, x: Just(acc - x), 0, [1, 2]) == Just(-3)  #235 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)([1, 2], L.pre(L.folded)), (_coconut_op_U5e_U2e)([], L.pre(L.folded))) == (Just(1), nothing)  #236 (line in Coconut source)
    assert L.toListOf(L.filteredBy(_coconut_forward_compose(L.only(1), L._1)), (1, 2)) == [(1, 2),]  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #205 (line in Coconut source)


def test_traversals() -> None:  #240 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(([1,], ("a", 2)), L.beside(L.traversed, L._1)) == [1, "a"]  #241 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.beside(L.traversed, L._1), str))(([1,], ("a", 2))) == (["1",], ("a", 2))  #242 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.taking(2, L.traversed), 10))([1, 2, 3, 4]) == [10, 20, 3, 4]  #243 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.dropping(2, L.traversed), 10))([1, 2, 3, 4]) == [1, 2, 30, 40]  #244 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.elements(lambda n: n % 2 == 1), 0))([1, 2, 3, 4]) == [1, 0, 3, 0]  #245 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)([1, 2, 3], L.element(1)), ((_coconut_op_U2e_U7e)(L.element(5), 0))([1, 2, 3])) == (Just(2), [1, 2, 3])  #246 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(count(), L.elementOf(L.folded, 100)) == Just(100)  #247 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.partsOf(L.traversed), sorted))([3, 1, 2]) == [1, 2, 3]  #248 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.partsOf(L.beside(L.both, L.simple)), sorted))(((3, 1), 2)) == ((1, 2), 3)  #249 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.partsOf(L.traversed), [9,]))([1, 2, 3]) == [9, 2, 3]  #250 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.unsafePartsOf(L.traversed), ["a", "b", "c"]))([1, 2]) == ["a", "b"]  #251 (line in Coconut source)
    assert (isinstance)(raised(lambda: ((_coconut_op_U2e_U7e)(L.unsafePartsOf(L.traversed), ["a",]))([1, 2])), ValueError)  #252 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.singular(_coconut_forward_compose(L.filtered((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), L.traversed)), 0))([1, 2, 3]) == [1, 0, 3]  #253 (line in Coconut source)
    assert (isinstance)(raised(lambda: (_coconut_op_U5e_U2e)([], L.singular(L.traversed))), ValueError)  #254 (line in Coconut source)
    assert (((_coconut_op_U2b_U7e)(L.failing(L._Right, L._Left), 1))(Left(1)), ((_coconut_op_U2b_U7e)(L.failing(L._Right, L._Left), 1))(Right(1))) == (  #255 (line in Coconut source)
        Left(2), Right(2))  #256 (line in Coconut source)
    assert [peek(0, hole) for hole in L.holesOf(L.traversed, [1, 2])] == [[0, 2], [1, 0]]  #258 (line in Coconut source)
    assert L.transposeOf(L.traversed, [[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]  #259 (line in Coconut source)
    assert L.mapAccumLOf(L.both, lambda acc, x: (acc + x, acc), 0, (1, 2)) == (3, (0, 1))  #260 (line in Coconut source)
    assert L.mapAccumROf(L.both, lambda acc, x: (acc + x, acc), 0, (1, 2)) == (3, (2, 0))  #261 (line in Coconut source)
    assert (L.scanl1Of(L.traversed, (_coconut.operator.add), [1, 2, 3]), L.scanr1Of(L.traversed, (_coconut.operator.add), [1, 2, 3])) == ([1, 3, 6], [6, 5, 3])  #262 (line in Coconut source)
    assert (L.failover(L._Left, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Right(1)), L.failover(L._Left, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Left(1))) == (nothing, Just(Left(2)))  #263 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.traverseMin, 0))({"b": 1, "a": 2}), ((_coconut_op_U2e_U7e)(L.traverseMax, 0))({})) == ({"b": 1, "a": 0}, {})  #264 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.each, 2))((3 + 4j)) == 6 + 8j  #265 (line in Coconut source)
    assert (((_coconut_op_U25_U7e)(L.each, str.upper))("ab"), (_coconut_op_U5e_U2e_U2e)(b"ab", L.each)) == ("AB", [97, 98])  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traversals)  #240 (line in Coconut source)


def test_effects() -> None:  #269 (line in Coconut source)
    assert ((_coconut_op_U25_U25_U7e)(L.traversed, (lambda x: [x, -x])))([1, 2]) == [[1, 2], [1, -2], [-1, 2], [-1, -2]]  #270 (line in Coconut source)
    assert ((_coconut_op_U25_U25_U7e)(L.traversed, (lambda s: Just(int(s)) if s.isdigit() else nothing)))(["1", "x"]) == nothing  #271 (line in Coconut source)
    seen = []  #272 (line in Coconut source)
    see = lambda x: IO(lambda: seen.append(x))  # NOQA (recording the order of effects)  #273 (line in Coconut source)
    unIO(L.traverseOf_(L.folded, see, [1, 2]))  #274 (line in Coconut source)
    unIO(((_coconut_op_U25_U25_U7e)(L.backwards(L.traversed), see))([3, 4]))  #275 (line in Coconut source)
    unIO(L.mapMOf_(L.both, see, (5, 6)))  #276 (line in Coconut source)
    assert seen == [1, 2, 4, 3, 5, 6]  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects)  #269 (line in Coconut source)


def test_indexed() -> None:  #280 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)({"a": 1, "b": 2}, L.itraversed) == [("a", 1), ("b", 2)]  #281 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)({"a": (1, 2)}, _coconut_forward_compose(L._2, L.itraversed)) == [("a", 2),]  #282 (line in Coconut source)
    assert ((_coconut_op_U25_U40_U7e)(L.itraversed, (lambda i, x: x * (i + 1))))(["x", "y"]) == ["x", "yy"]  #283 (line in Coconut source)
    assert ((_coconut_op_U2e_U40_U7e)(L.itraversed, str))(["x", "y"]) == ["0", "1"]  #284 (line in Coconut source)
    nested = {"a": [5, 6], "b": [7,]}  #285 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(nested, _coconut_forward_compose(L.itraversed, L.itraversed)) == [(0, 5), (1, 6), (0, 7)]  #286 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(nested, ((_coconut_op_U3c_U2e)(L.itraversed, L.itraversed))) == [("a", 5), ("a", 6), ("b", 7)]  #287 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(nested, ((_coconut_op_U3c_U2e_U3e)(L.itraversed, L.itraversed))) == [(("a", 0), 5), (("a", 1), 6), (("b", 0), 7)]  #288 (line in Coconut source)
    assert ((_coconut_op_U25_U40_U7e)(((_coconut_op_U3c_U2e_U3e)(L.itraversed, L.itraversed)), (lambda i, x: (i, x))))(nested) == {  #289 (line in Coconut source)
        "a": [(("a", 0), 5), (("a", 1), 6)], "b": [(("b", 0), 7),]}  #290 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(nested, _coconut_forward_compose(L._head, L.traversed)) == [(0, 5), (1, 7)]  #292 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("abcd", _coconut_forward_compose(L.indices(lambda n: n % 2 == 1), L.itraversed)) == ["b", "d"]  #293 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L.index("a"), L.itraversed), []))(nested) == {"a": [], "b": [7,]}  #294 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("ab", _coconut_forward_compose(L.withIndex, L.itraversed)) == [(0, "a"), (1, "b")]  #295 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("ab", _coconut_forward_compose(L.asIndex, L.itraversed)) == [0, 1]  #296 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)("abc", _coconut_forward_compose(L.ifiltered(lambda i, x: i > 0 and x != "b"), L.itraversed)) == [(2, "c"),]  #297 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)("abc", L.dropping(1, L.itraversed)) == [(1, "b"), (2, "c")]  #298 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)({"a": 1, "b": 2}, L.taking(1, L.itraversed)) == [("a", 1),]  #299 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)("ab", L.reindexed(str, L.itraversed)) == [("0", "a"), ("1", "b")]  #300 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(Node(1, [Node(2, [Node(3),]),]), L.itraversed) == [((), 1), ((0,), 2), ((0, 0), 3)]  #301 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(listArray((5, 6), [1, 2]), L.itraversed) == [(5, 1), (6, 2)]  #302 (line in Coconut source)
    assert ((_coconut_op_U5e_U40_U3f)(Just(1), L.itraversed), (_coconut_op_U5e_U40_U2e)((1, 2), L._1), (_coconut_op_U5e_U40_U3f_U21)([7,], L.itraversed)) == (Just(((), 1)), ((), 1), (0, 7))  #303 (line in Coconut source)
    assert (L.findIndexOf(L.ifolded, (_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), {"a": 1, "b": 2}), L.elemIndicesOf(L.folded, 1, [1, 2, 1])) == (  #304 (line in Coconut source)
        Just("b"), [0, 2])  #305 (line in Coconut source)
    assert L.ifoldrOf(L.ifolded, lambda i, x, acc: [(i, x), *acc], [], "ab") == [(0, "a"), (1, "b")]  #307 (line in Coconut source)
    assert L.ifindMOf(L.ifolded, lambda i, x: Just(i == 1), "abc") == Just(Just((1, "b")))  #308 (line in Coconut source)
    assert L.imapAccumLOf(L.itraversed, lambda i, acc, x: (acc + x, i * x), 0, [5, 6]) == (11, [0, 6])  #309 (line in Coconut source)
    assert L.imapAccumROf(L.itraversed, lambda i, acc, x: (acc + x, (i, acc)), 0, [5, 6]) == (11, [(0, 6), (1, 0)])  #310 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e)(5, L.ilike("i", "x")) == ("i", "x")  #311 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e)((1, 2), _coconut_forward_compose(L._1, L.selfIndex)) == ((1, 2), 1)  #312 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)([Just(1), nothing], _coconut_forward_compose(L._Just, L.itraversed)) == [(0, 1),]  #313 (line in Coconut source)
    assert ((_coconut_op_U25_U40_U7e)(_coconut_forward_compose(digits, L.itraversed), (_coconut.operator.add)))(["5",]) == ["5",]  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_indexed)  #280 (line in Coconut source)


def test_containers() -> None:  #317 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.contains(3), True))(((_coconut_op_U2e_U7e)(L.contains(1), False))({1, 2})) == {2, 3}  #318 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(frozenset([1,]), L.contains(1)), (_coconut_op_U5e_U2e)({1}, L.at(2)), ((_coconut_op_U3f_U7e)(L.at(2), ()))({1})) == (True, nothing, {1, 2})  #319 (line in Coconut source)
    assert L.sans("a", {"a": 1, "b": 2}) == {"b": 2}  #320 (line in Coconut source)
    assert ((_coconut_op_U25_U40_U7e)(L.iat("a"), (lambda key, val: Just((key, val)))))({"a": 1}) == {"a": ("a", Just(1))}  #321 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(1), "z"))("abc") == "azc"  #322 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(1), 65))(b"abc") == b"aAc"  #323 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.ix(0), 5))(Seq(1, 2)), ((_coconut_op_U2e_U7e)(L.ix(0), 5))(Seq(1))) == (Seq(5, 2), Seq(5))  #324 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(1), 5))(NonEmpty(1, [2,])) == NonEmpty(1, [5,])  #325 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix((0,)), 5))(Node(1, [Node(2),])) == Node(1, [Node(5),])  #326 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(Node(1, [Node(2),]), L.ix((3,))) == nothing  #327 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(2), "z"))(listArray((1, 2), "ab")) == listArray((1, 2), "az")  #328 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.ix(5), 0))(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))(5) == 0  #329 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)([1, 2], L.iix(1)) == [(1, 2),]  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_containers)  #317 (line in Coconut source)


def test_cons() -> None:  #333 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)([1, 2, 3], L._head), (_coconut_op_U5e_U3f)([], L._head), (_coconut_op_U5e_U3f)([1, 2, 3], L._last)) == (Just(1), nothing, Just(3))  #334 (line in Coconut source)
    assert (((_coconut_op_U25_U7e)(L._tail, str.upper))("abc"), ((_coconut_op_U25_U7e)(L._init, str.upper))("abc")) == ("aBC", "ABc")  #335 (line in Coconut source)
    assert (L.uncons("ab"), L.unsnoc(Seq(1, 2))) == (Just(("a", "b")), Just((Seq(1), 2)))  #336 (line in Coconut source)
    assert (L.cons(1, (2,)), L.snoc("a", "b"), L.uncons([])) == ((1, 2), "ab", nothing)  #337 (line in Coconut source)
    assert (L.has(L._Empty, {}), L.has(L._Empty, nothing), L.has(L._Empty, [0,])) == (True, True, False)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cons)  #333 (line in Coconut source)


def test_wrapped() -> None:  #341 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(Sum(5), L._Wrapped), ((_coconut_op_U2b_U7e)(L._Wrapped, 1))(Sum(5))) == (5, Sum(6))  #342 (line in Coconut source)
    assert (L.ala(Sum, foldMap, [1, 2, 3]), L.alaf(Product, foldMap, len, ["ab", "cde"])) == (6, 6)  #343 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(5, L._Unwrapping(Sum)), L.op(Sum, Sum(1))) == (Sum(5), 1)  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrapped)  #341 (line in Coconut source)


def test_plated() -> None:  #347 (line in Coconut source)
    e = Add(Neg(Var("x")), Call("f", [Var("y"), Neg(Neg(Var("z")))]))  #348 (line in Coconut source)
    assert L.children(e) == [e.left, e.right]  #349 (line in Coconut source)
    assert L.children(e.right) == [Var("y"), Neg(Neg(Var("z")))]  #350 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(e, _coconut_forward_compose(E._Var, L.cosmos)) == ["x", "y", "z"]  #351 (line in Coconut source)
    assert len(L.universe(e)) == 8  #352 (line in Coconut source)
    assert L.transform(lambda x: ((_coconut_op_U25_U7e)(E._Var, str.upper))(x), e) == Add(  #353 (line in Coconut source)
        Neg(Var("X")), Call("f", [Var("Y"), Neg(Neg(Var("Z")))]))  #354 (line in Coconut source)

    if TYPE_CHECKING:  #357 (line in Coconut source)
        @_coconut_tco  #357 (line in Coconut source)
        def simplify(x: Expr) -> Maybe[Expr]:  #357 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #357 (line in Coconut source)
    else:  #357 (line in Coconut source)
        @_coconut_tco  #357 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Expr', "return": 'Maybe[Expr]'}, closure={"Expr": lambda: Expr, "Maybe": lambda: Maybe})  #358 (line in Coconut source)
        def simplify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #357 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #357 (line in Coconut source)

            if TYPE_CHECKING:  #357 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #357 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
            if not _coconut_match_check_1:  #359 (line in Coconut source)
                if TYPE_CHECKING:  #359 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #359 (line in Coconut source)
                    x = _coconut_sentinel  #359 (line in Coconut source)
                if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #359 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Neg):  #359 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Neg and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Neg and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Neg, 'Neg', 1)  #359 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #359 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #359 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, Neg):  #359 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Neg and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Neg and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Neg, 'Neg', 1)  #359 (line in Coconut source)
                                if _coconut_match_temp_4 is not None:  #359 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  #359 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #359 (line in Coconut source)
                                        _coconut_match_check_1 = True  #359 (line in Coconut source)
                if _coconut_match_check_1:  #359 (line in Coconut source)
                    x = _coconut_match_set_name_x  #359 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #359 (line in Coconut source)

            if not _coconut_match_check_1:  #360 (line in Coconut source)
                if TYPE_CHECKING:  #360 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #360 (line in Coconut source)
                if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                    if not _coconut_match_kwargs:  #360 (line in Coconut source)
                        _coconut_match_check_1 = True  #360 (line in Coconut source)
                if _coconut_match_check_1:  #360 (line in Coconut source)

                    return nothing  #360 (line in Coconut source)


            if _coconut_match_check_1 is False:  #357 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def simplify:', _coconut_match_args)  #357 (line in Coconut source)




    assert L.rewrite(simplify, Neg(Neg(Neg(Neg(e))))) == Add(Neg(Var("x")), Call("f", [Var("y"), Var("z")]))  #362 (line in Coconut source)
    assert L.para(lambda _, sizes: 1 + sum(sizes), e) == 8  #363 (line in Coconut source)
    assert L.transformM(lambda x: nothing if x == Var("z") else Just(x), e) == nothing  #364 (line in Coconut source)
    assert L.rewriteM(lambda x: Just(simplify(x)), Neg(Neg(Var("a")))) == Just(Var("a"))  #365 (line in Coconut source)
    assert [pos(c) for c in L.contexts(Neg(Var("a")))] == [Neg(Var("a")), Var("a")]  #366 (line in Coconut source)
    assert [peek(Var("b"), c) for c in L.contexts(Neg(Var("a")))] == [Var("b"), Neg(Var("b"))]  #367 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.parts, _coconut.operator.itemgetter((_coconut.slice(None, None, -1)))))(Add(Var("a"), Var("b"))) == Add(Var("b"), Var("a"))  #368 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([1, 2, 3], L.cosmos) == [[1, 2, 3], [2, 3], [3,], []]  #369 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(e, L.deep(E._Neg)) == [Var("x"), Neg(Var("z"))]  #370 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(Point([Var("a"),], Neg(Var("b"))), L.uniplate(Expr)) == [Var("a"), Neg(Var("b"))]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plated)  #347 (line in Coconut source)


def test_plated_deep() -> None:  #374 (line in Coconut source)
    deep = reduce(lambda e, _: Neg(e), range(5000), Var("x"))  #375 (line in Coconut source)
    assert L.lengthOf(L.cosmos, deep) == 5001  #376 (line in Coconut source)
    renamed = L.transform(lambda x: ((_coconut_op_U2e_U7e)(E._Var, "y"))(x), deep)  #377 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(renamed, _coconut_forward_compose(E._Var, L.cosmos)) == Just("y")  #378 (line in Coconut source)
    assert L.para(lambda _, depths: 1 + sum(depths), deep) == 5001  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plated_deep)  #374 (line in Coconut source)


def test_large() -> None:  #382 (line in Coconut source)
    xs = list(range(20000))  #383 (line in Coconut source)
    assert len((_coconut_op_U5e_U2e_U2e)(xs, L.traversed)) == 20000  #384 (line in Coconut source)
    assert (((_coconut_op_U25_U7e)(L.partsOf(L.traversed), _coconut.operator.itemgetter((_coconut.slice(None, None, -1)))))(xs)) == xs[::-1]  #385 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.taking(10000, L.traversed), 0))(xs))[9999:10001] == [0, 10000]  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_large)  #382 (line in Coconut source)


def test_zoom() -> None:  #389 (line in Coconut source)
    assert runState(L.zoom(L._1, state(lambda s: (s, s + 1))), (1, "a")) == (1, (2, "a"))  #390 (line in Coconut source)
    assert runState(L.zoom(_coconut_forward_compose(L._1, L._2), SC.modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), (0, (1, 2))) == ((), (0, (2, 2)))  #391 (line in Coconut source)
    assert runState(L.zoom(L.traversed, state(lambda s: ([s,], s * 2))), [1, 2, 3]) == ([1, 2, 3], [2, 4, 6])  #392 (line in Coconut source)
    assert runStateT(L.zoom(L._1, StateT(lambda s: [(s, s), (s, -s)])), (1, "a")) == [(1, (1, "a")), (1, (-1, "a"))]  #393 (line in Coconut source)
    zoomed: T.Any = L.zoom(L._1, ExceptT(StateT(lambda s: Identity((Left("no"), s + 1)))))  #394 (line in Coconut source)
    assert runIdentity(runStateT(runExceptT(zoomed), (1, "a"))) == (Left("no"), (2, "a"))  #395 (line in Coconut source)
    assert L.magnify(L._1, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))((1, 2)) == 2  #396 (line in Coconut source)
    assert runReader(L.magnify(L._2, asks(len)), (1, "abc")) == 3  #397 (line in Coconut source)
    assert runReader(L.locally(L._1, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), asks(ident)), (1, 2)) == (2, 2)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zoom)  #389 (line in Coconut source)


def test_state_operators() -> None:  #401 (line in Coconut source)
    @do  #402 (line in Coconut source)
    async def program() -> State:  #403 (line in Coconut source)
        await ((_coconut_op_U2e_U7e_U3d)(P.x, 1))  #404 (line in Coconut source)
        await ((_coconut_op_U2b_U7e_U3d)(P.x, 10))  #405 (line in Coconut source)
        await ((_coconut_op_U25_U7e_U3d)(P.y, str.upper))  #406 (line in Coconut source)
        old = await ((_coconut_op_U3c_U3c_U2a_U7e_U3d)(P.x, 2))  #407 (line in Coconut source)
        new = await ((_coconut_op_U3c_U2d_U7e_U3d)(P.x, 1))  #408 (line in Coconut source)
        await ((_coconut_op_U3c_U7e)(P.y, L.use(P.x)))  #409 (line in Coconut source)
        return pure((old, new, await L.use(P.x), await L.preuse(_coconut_forward_compose(L._Just, P.y))))  #410 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"State": lambda: State})  #402 (line in Coconut source)


    assert runState(program(), Point(0, "a")) == ((11, 21, 21, nothing), Point(21, 21))  #412 (line in Coconut source)
    assert (_coconut_op_U26_U7e)((1, 2), ((_coconut_op_U2e_U7e_U3d)(L._1, 5))) == (5, 2)  #413 (line in Coconut source)
    assert (_coconut_op_U26_U7e)((1, [2,]), ((_coconut_op_U25_U40_U7e_U3d)(_coconut_forward_compose(L.itraversed, L._2), (_coconut.operator.add)))) == (1, [2,])  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_state_operators)  #401 (line in Coconut source)


def test_writer() -> None:  #417 (line in Coconut source)
    logged = (bind)(tell(["a",]), (lambda _: pure(1)))  #418 (line in Coconut source)
    assert runWriter(L.listening(L._head, logged)) == ((1, "a"), ["a",])  #419 (line in Coconut source)
    assert runWriter(L.censoring(L.traversed, str.upper, logged)) == (1, ["A",])  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writer)  #417 (line in Coconut source)
