#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcdad83d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_lens2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of Control.Lens: isos, prisms, folds, indices, Plated, zoom, and the operators."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import dataclasses  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)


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
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
import prelude.Control.Lens as L  #21 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e  #22 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e_U2e  #22 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U3f  #22 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U3f_U21  #22 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U40_U2e  #22 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U40_U2e_U2e  #22 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U40_U3f  #22 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U40_U3f_U21  #22 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U2e  #32 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U2e_U3e  #32 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U25_U7e  #32 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U40_U7e  #32 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U40_U7e  #32 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U40_U7e_U3d  #32 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U26_U7e  #32 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U7e  #41 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U7e  #41 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U25_U7e  #41 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U25_U7e_U3d  #41 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e  #41 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3c_U2e_U7e  #41 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e_U3d  #41 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3f_U7e  #41 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2b_U7e  #51 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U2b_U7e  #51 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3c_U2b_U7e  #51 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2b_U7e_U3d  #51 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2d_U7e  #51 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U2d_U7e_U3d  #51 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2a_U7e  #51 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3c_U2a_U7e_U3d  #51 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2f_U2f_U7e  #61 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U7e  #61 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2a_U2a_U7e  #61 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U7c_U7c_U7e  #61 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U26_U26_U7e  #61 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U3c_U3e_U7e  #61 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U3c_U7c_U7e  #61 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U7c_U3e_U7e  #61 (line in Coconut source)
from prelude.Control.Monad.Except import ExceptT  #71 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #71 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #72 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #72 (line in Coconut source)
from prelude.Control.Monad.State import State  #73 (line in Coconut source)
from prelude.Control.Monad.State import runState  #73 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #73 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #73 (line in Coconut source)
from prelude.Control.Monad.State import state  #73 (line in Coconut source)
import prelude.Control.Monad.State.Class as SC  #74 (line in Coconut source)
from prelude.Control.Monad.Writer import runWriter  #75 (line in Coconut source)
from prelude.Control.Monad.Writer import tell  #75 (line in Coconut source)
from prelude.Control.Comonad.Store import peek  #76 (line in Coconut source)
from prelude.Control.Comonad.Store import pos  #76 (line in Coconut source)
from prelude.Data.Array import listArray  #77 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #78 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #78 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #79 (line in Coconut source)
from prelude.Data.Monoid import Sum  #80 (line in Coconut source)
from prelude.Data.Monoid import Product  #80 (line in Coconut source)
from prelude.Data.Sequence import Seq  #81 (line in Coconut source)
from prelude.Data.Tree import Node  #82 (line in Coconut source)
from prelude.tests.helpers import raised  #83 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("x", 'T.Any'), ("y", 'T.Any')])):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('x', 'y')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        x: T.Any  #86 (line in Coconut source)
        y: T.Any  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #86 (line in Coconut source)


@dataclasses.dataclass(frozen=True)  #89 (line in Coconut source)
class Config():  #90 (line in Coconut source)
    name: str  #91 (line in Coconut source)
    port: int  #92 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #92 (line in Coconut source)

class _coconut_union_Expr(_coconut.union_base):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Var], _coconut.typing.Type[Neg], _coconut.typing.Type[Add], _coconut.typing.Type[Call], _coconut.typing.Type[Unknown]], ...]]'  #95 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #95 (line in Coconut source)
    else:  #95 (line in Coconut source)
        _coconut_union_variants = ('Var', 'Neg', 'Add', 'Call', 'Unknown')  #95 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Expr = _coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #95 (line in Coconut source)
class Var(_coconut_union_Expr, _coconut.NamedTuple("Var", [("name", 'str')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('name',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        name: str  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #96 (line in Coconut source)
class Neg(_coconut_union_Expr, _coconut.NamedTuple("Neg", [("expr", 'Expr')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('expr',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        expr: Expr  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expr,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expr',))  #97 (line in Coconut source)
class Add(_coconut_union_Expr, _coconut.NamedTuple("Add", [("left", 'Expr'), ("right", 'Expr')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('left', 'right')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        left: Expr  #98 (line in Coconut source)
        right: Expr  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #98 (line in Coconut source)
class Call(_coconut_union_Expr, _coconut.NamedTuple("Call", [("func", 'str'), ("args", 'T.List[Expr]')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('func', 'args')  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        func: str  #99 (line in Coconut source)
        args: T.List[Expr]  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, args,) = _coconut.data_field_getters(2)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'args'))  #99 (line in Coconut source)
class Unknown(_coconut_union_Expr, _coconut.collections.namedtuple("Unknown", ()), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ()  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)



if TYPE_CHECKING:  #95 (line in Coconut source)
    Expr = Var | Neg | Add | Call | Unknown  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (Var, Neg, Add, Call, Unknown)  #95 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #95 (line in Coconut source)
    Expr = _coconut_union_Expr  #95 (line in Coconut source)

P = L.makeLenses(Point)  #103 (line in Coconut source)
E = L.makePrisms(Expr)  #104 (line in Coconut source)
digits = L.iso(int, str)  #105 (line in Coconut source)


def test_isos() -> None:  #108 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)("5", digits) == 5  #109 (line in Coconut source)
    assert ((_coconut_op_U2b_U7e)(digits, 1))("5") == "6"  #110 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(5, L.from_(digits)) == "5"  #111 (line in Coconut source)
    assert L.review(digits, 5) == "5"  #112 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(digits, L._2), (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))))((1, "2")) == (1, "20")  #113 (line in Coconut source)
    assert L.under(digits, (_coconut_complex_partial(_coconut.operator.add, {1: "0"}, 2, ())), 5) == 50  #114 (line in Coconut source)
    assert L.withIso(digits, lambda there, back: (there("1"), back(2))) == (1, "2")  #115 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(["1", "2"], L.mapping(digits)) == [1, 2]  #116 (line in Coconut source)
    assert L.review(L.mapping(digits), [1, 2]) == ["1", "2"]  #117 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(("1", 2), L.bimapping(digits, L.from_(digits))) == (1, "2")  #118 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)((1, 2), L.swapped), (_coconut_op_U5e_U2e)(Left(1), L.swapped)) == ((2, 1), Right(1))  #119 (line in Coconut source)
    assert L.over(L.swapped, lambda x: x, (1, "a")) == (1, "a")  #120 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L._head, L.reversed_), "z"))("abc") == "abz"  #121 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)((lambda x, y: x - y), L.flipped))(1, 5) == 4  #122 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #123 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        if TYPE_CHECKING:  #123 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #123 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #123 (line in Coconut source)
            x = _coconut_sentinel  #123 (line in Coconut source)
            y = _coconut_sentinel  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #123 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #123 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #123 (line in Coconut source)
        if _coconut_match_kwargs:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
        x = _coconut_match_set_name_x  #123 (line in Coconut source)
        y = _coconut_match_set_name_y  #123 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #123 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)
        return x - y  #123 (line in Coconut source)

    assert ((_coconut_op_U5e_U2e)((_coconut_lambda_0), L.curried))(5, 1) == 4  #123 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)((lambda x, y: x - y), L.uncurried))((5, 1)) == 4  #124 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(98, L.enum(str)) == "b"  #125 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(str, L.dimapping(digits, digits)))("7") == 7  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_isos)  #108 (line in Coconut source)


def test_non() -> None:  #129 (line in Coconut source)
    assert ((_coconut_op_U2b_U7e)(_coconut_forward_compose(L.non(0), L.at("b")), 1))({"a": 1}) == {"a": 1, "b": 1}  #130 (line in Coconut source)
    assert ((_coconut_op_U2d_U7e)(_coconut_forward_compose(L.non(0), L.at("a")), 1))({"a": 1}) == {}  #131 (line in Coconut source)
    nested = ((_coconut_op_U3f_U7e)(_coconut_forward_compose(L.at("y"), L.non({}), L.at("x")), 1))({})  #132 (line in Coconut source)
    assert nested == {"x": {"y": 1}}  #133 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L.at("y"), L.non_(L._Empty), L.at("x")), nothing))(nested) == {}  #134 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(nothing, L.anon("", (_coconut_complex_partial(_coconut.operator.eq, {1: ""}, 2, ())))) == ""  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_non)  #129 (line in Coconut source)


def test_prisms() -> None:  #138 (line in Coconut source)
    assert L.review(_coconut_forward_compose(L._Left, L._Just), 1) == Just(Left(1))  #139 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L._Left, L._Just), 2))(Just(Left(1))) == Just(Left(2))  #140 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L._Left, L._Just), 2))(Just(Right(1))) == Just(Right(1))  #141 (line in Coconut source)
    assert L.matching(_coconut_forward_compose(L._Left, L._Just), Just(Left(1))) == Right(1)  #142 (line in Coconut source)
    assert L.matching(_coconut_forward_compose(L._Left, L._Just), Just(Right(1))) == Left(Just(Right(1)))  #143 (line in Coconut source)
    assert L.isn_t(L._Just, nothing) and not L.isn_t(L._Just, Just(1))  #144 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(1, L.re(L._Just)) == Just(1)  #145 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)("5", L._Show(int)), (_coconut_op_U5e_U3f)("x", L._Show(int)), L.review(L._Show(int), 5)) == (  #146 (line in Coconut source)
        Just(5), nothing, "5")  #147 (line in Coconut source)
    assert L.has(L.only(3), 3) and not L.has(L.only(3), 4)  #149 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)(nothing, L._Nothing), (_coconut_op_U5e_U3f)(Just(1), L._Nothing)) == (Just(()), nothing)  #150 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)("prefix", L.prefixed("pre")), (_coconut_op_U5e_U3f)("x", L.prefixed("pre"))) == (  #151 (line in Coconut source)
        Just("fix"), nothing)  #152 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.suffixed(".py"), str.upper))("a.py") == "A.py"  #154 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)("aba", L.suffixed("")) == Just("aba")  #155 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(("a", Just(1)), L.aside(L._Just)) == Just(("a", 1))  #156 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(Left(Just(1)), L.without(L._Just, L._Just)) == Just(Left(1))  #157 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(Right(nothing), L.without(L._Just, L._Just)) == nothing  #158 (line in Coconut source)
    assert (  #159 (line in Coconut source)
        ((_coconut_op_U5e_U3f)([Just(1), Just(2)], L.below(L._Just)), (_coconut_op_U5e_U3f)([Just(1), nothing], L.below(L._Just)))  #160 (line in Coconut source)
        == (Just([1, 2]), nothing))  #161 (line in Coconut source)
    handler = ((_coconut_op_U2e_U7e)(L.outside(L._Just), len))(const(0))  #163 (line in Coconut source)
    assert (handler(Just("ab")), handler(nothing)) == (2, 0)  #164 (line in Coconut source)
    assert L.review(L.un(L._1), (1, 2)) == 1  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_prisms)  #138 (line in Coconut source)


def test_making_optics() -> None:  #168 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(_coconut_forward_compose(P.x, P.y), str))(Point(1, Point(2, 3))) == Point(1, Point("2", 3))  #169 (line in Coconut source)
    config = Config("web", 80)  #170 (line in Coconut source)
    C = L.makeLenses(Config)  #171 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(config, C.name), ((_coconut_op_U2e_U7e)(C.port, 8080))(config)) == ("web", Config("web", 8080))  #172 (line in Coconut source)
    Q = L.makeLensesFor([("x", "horizontal"), ("z", "missing")], Point)  #173 (line in Coconut source)
    assert (list)(vars(Q).keys()) == ["horizontal",]  #174 (line in Coconut source)
    exprs = [Var("a"), Add(Var("b"), Var("c")), Unknown()]  #175 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(exprs, _coconut_forward_compose(E._Var, L.traversed)) == ["a",]  #176 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(exprs, _coconut_forward_compose(L._2, E._Add, L.traversed)) == [Var("c"),]  #177 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(exprs, _coconut_forward_compose(E._Unknown, L.traversed)) == [(),]  #178 (line in Coconut source)
    assert L.review(E._Add, (Var("x"), Var("y"))) == Add(Var("x"), Var("y"))  #179 (line in Coconut source)
    assert L.review(E._Unknown, ()) == Unknown()  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_making_optics)  #168 (line in Coconut source)


def test_misuse() -> None:  #183 (line in Coconut source)
    assert (isinstance)(raised(lambda: ((_coconut_op_U2e_U7e)(L.to(sum), 5))((1, 2))), TypeError)  #184 (line in Coconut source)
    assert (isinstance)(raised(lambda: ((_coconut_op_U2e_U7e)(L.folded, 5))([1,])), TypeError)  #185 (line in Coconut source)
    assert (isinstance)(raised(lambda: L.review(L._1, 5)), TypeError)  #186 (line in Coconut source)
    assert (isinstance)(raised(lambda: L.from_(L.traversed)), TypeError)  #187 (line in Coconut source)
    assert (isinstance)(raised(lambda: (_coconut_op_U5e_U3f_U21)([], L.traversed)), ErrorCall)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_misuse)  #183 (line in Coconut source)


def test_lenses() -> None:  #191 (line in Coconut source)
    either = L.choosing(L._1, L._2)  #192 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(Left((1, 2)), either), ((_coconut_op_U2e_U7e)(either, 5))(Right((1, 2)))) == (1, Right((1, 5)))  #193 (line in Coconut source)
    assert ((_coconut_op_U2b_U7e)(L.chosen, 1))(Left(1)) == Left(2)  #194 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(((1, 2), (3, 4)), L.alongside(L._1, L._2)) == (1, 4)  #195 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.alongside(L._1, L._2), ("a", "b")))(((1, 2), (3, 4))) == (  #196 (line in Coconut source)
        ("a", 2), (3, "b"))  #197 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.inside(L._2), str))((lambda n: (n, 0))))(5) == (5, "5")  #199 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)("x", L.united) == ()  #200 (line in Coconut source)
    context = L.storing(L._1, (1, 2))  #201 (line in Coconut source)
    assert (pos(context), peek("a", context)) == (1, ("a", 2))  #202 (line in Coconut source)
    assert L.withLens(L._1, lambda get_it, set_it: set_it((1, 2), get_it((5, 6)))) == (5, 2)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #191 (line in Coconut source)


def test_returning_operators() -> None:  #206 (line in Coconut source)
    assert ((_coconut_op_U3c_U2b_U7e)(L._1, 1))((1, 2)) == (2, (2, 2))  #207 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U2b_U7e)(L._1, 1))((1, 2)) == (1, (2, 2))  #208 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U2e_U7e)(L._1, "a"))((1, 2)) == (1, ("a", 2))  #209 (line in Coconut source)
    assert ((_coconut_op_U3c_U3c_U3e_U7e)(L._1, [2,]))(([1,], 2)) == ([1, 2], ([1, 2], 2))  #210 (line in Coconut source)
    assert ((_coconut_op_U3c_U25_U7e)(_coconut_forward_compose(L.traversed, L._1), str.upper))((["a", "b"], 2)) == (  #211 (line in Coconut source)
        "AB", (["A", "B"], 2))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_returning_operators)  #206 (line in Coconut source)


def test_arithmetic_operators() -> None:  #216 (line in Coconut source)
    assert [  #217 (line in Coconut source)
        (op)(6) for op in [(_coconut_op_U2b_U7e)(  #218 (line in Coconut source)
            L.simple, 2), (_coconut_op_U2d_U7e)(  #219 (line in Coconut source)
            L.simple, 2), (_coconut_op_U2a_U7e)(  #220 (line in Coconut source)
            L.simple, 2), (_coconut_op_U2f_U2f_U7e)(  #221 (line in Coconut source)
            L.simple, 4), (_coconut_op_U5e_U7e)(  #222 (line in Coconut source)
            L.simple, 2), (_coconut_op_U2a_U2a_U7e)(  #223 (line in Coconut source)
            L.simple, 2), (_coconut_op_U3f_U7e)(  #224 (line in Coconut source)
            L.simple, 1)]  #225 (line in Coconut source)
        ] == [8, 4, 12, 1.5, 36, 36, Just(1)]  #227 (line in Coconut source)
    assert ((_coconut_op_U7c_U7c_U7e)(L.both, True))((True, False)) == (True, True)  #228 (line in Coconut source)
    assert ((_coconut_op_U26_U26_U7e)(L.both, True))((True, False)) == (True, False)  #229 (line in Coconut source)
    assert ((_coconut_op_U3c_U7c_U7e)(L._2, "a"))(((_coconut_op_U7c_U3e_U7e)(L._1, 2))(((_coconut_op_U3c_U7c_U7e)(L._1, 0))(([1,], "b")))) == ([0, 1, 2], "ab")  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_arithmetic_operators)  #216 (line in Coconut source)


def test_folds() -> None:  #233 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(1, L.taking(5, L.iterated((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))) == [1, 2, 4, 8, 16]  #234 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(1, _coconut_forward_compose(L.filtered((_coconut_complex_partial(_coconut.operator.gt, {1: 1000}, 2, ()))), L.iterated((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))) == Just(1001)  #235 (line in Coconut source)
    assert L.anyOf(L.repeated, (_coconut_complex_partial(_coconut.operator.eq, {1: 1}, 2, ())), 1) and L.has(L.iterated((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), 0)  #236 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("ab", L.taking(5, L.cycled(L.folded))) == ["a", "b", "a", "b", "a"]  #237 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(3, L.replicated(3)) == [3, 3, 3]  #238 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(3, L.unfolded(lambda n: Just((n, n - 1)) if n else nothing)) == [3, 2, 1]  #239 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(count(), L.taking(3, L.folded)) == [0, 1, 2]  #240 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([1, 2, 3, 2, 1], L.takingWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), L.folded)) == [1, 2]  #241 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([1, 2, 3, 2, 1], L.droppingWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), L.folded)) == [3, 2, 1]  #242 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.droppingWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), L.traversed), 10))([1, 2, 3, 2, 1]) == [  #243 (line in Coconut source)
        1, 2, 30, 20, 10]  #244 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.takingWhile((_coconut_complex_partial(_coconut.operator.lt, {1: 3}, 2, ())), L.traversed), 10))([1, 2, 3, 2, 1]) == [  #246 (line in Coconut source)
        10, 20, 3, 2, 1]  #247 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("a b\nc", _coconut_forward_compose(L.worded, L.lined)) == ["a", "b", "c"]  #249 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.worded, _coconut.operator.itemgetter((_coconut.slice(None, None, -1)))))("a bc") == "a cb"  #250 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([1, 2, 3], L.backwards(L.traversed)) == [3, 2, 1]  #251 (line in Coconut source)
    assert L.foldrOf(L.folded, lambda x, acc: [x, acc], 0, [1, 2]) == [1, [2, 0]]  #252 (line in Coconut source)
    assert L.foldlOf(L.folded, lambda acc, x: [acc, x], 0, [1, 2]) == [[0, 1], 2]  #253 (line in Coconut source)
    assert (  #254 (line in Coconut source)
        (L.foldr1Of(L.folded, (_coconut_minus), [1, 2, 3]), L.foldl1Of(L.folded, (_coconut_minus), [1, 2, 3]))  #255 (line in Coconut source)
        == (2, -4))  #256 (line in Coconut source)
    assert L.toNonEmptyOf(L.both, (1, 2)) == NonEmpty(1, [2,])  #258 (line in Coconut source)
    assert (  #259 (line in Coconut source)
        (L.first1Of(L.both, (1, 2)), L.last1Of(L.both, (1, 2)), L.lastOf(L.folded, []))  #260 (line in Coconut source)
        == (1, 2, nothing))  #261 (line in Coconut source)
    assert ((  #263 (line in Coconut source)
            L.productOf(L.both, (2, 5)),  #265 (line in Coconut source)
            L.lengthOf(L.folded, "abc"),  #266 (line in Coconut source)
            L.nullOf(L.folded, []))  #267 (line in Coconut source)
        == (10, 3, True))  #269 (line in Coconut source)
    assert ((  #271 (line in Coconut source)
            L.minimumByOf(L.folded, compare, [2, 1]),  #273 (line in Coconut source)
            L.maximumByOf(L.folded, compare, [2, 1]))  #274 (line in Coconut source)
        == (Just(1), Just(2)))  #276 (line in Coconut source)
    assert (  #278 (line in Coconut source)
        L.maximumByOf(L.folded, lambda x, y: compare(len(x), len(y)), ["a", "bc", "de"])  #279 (line in Coconut source)
        == Just("de"))  #280 (line in Coconut source)
    assert L.findOf(L.folded, (_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), [1, 2, 3]) == Just(2)  #282 (line in Coconut source)
    assert L.findMOf(L.folded, lambda x: Just(x > 1), [1, 2, 3]) == Just(Just(2))  #283 (line in Coconut source)
    assert L.lookupOf(L.folded, "b", [("a", 1), ("b", 2)]) == Just(2)  #284 (line in Coconut source)
    assert L.concatMapOf(L.both, lambda x: [x, x], (1, 2)) == [1, 1, 2, 2]  #285 (line in Coconut source)
    assert L.asumOf(L.folded, [nothing, Just(1), Just(2)]) == Just(1)  #286 (line in Coconut source)
    assert L.foldMapOf(L.folded, Sum, [1, 2]) == Sum(3)  #287 (line in Coconut source)
    assert L.foldBy((_coconut.operator.add), 0, [1, 2, 3]) == 6  #288 (line in Coconut source)
    assert L.foldlMOf(L.folded, lambda acc, x: Just(acc - x), 0, [1, 2]) == Just(-3)  #289 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)([1, 2], L.pre(L.folded)), (_coconut_op_U5e_U2e)([], L.pre(L.folded))) == (Just(1), nothing)  #290 (line in Coconut source)
    assert L.toListOf(L.filteredBy(_coconut_forward_compose(L.only(1), L._1)), (1, 2)) == [(1, 2),]  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_folds)  #233 (line in Coconut source)


def test_traversals() -> None:  #294 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(([1,], ("a", 2)), L.beside(L.traversed, L._1)) == [1, "a"]  #295 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.beside(L.traversed, L._1), str))(([1,], ("a", 2))) == (["1",], ("a", 2))  #296 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.taking(2, L.traversed), 10))([1, 2, 3, 4]) == [10, 20, 3, 4]  #297 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.dropping(2, L.traversed), 10))([1, 2, 3, 4]) == [1, 2, 30, 40]  #298 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.elements(lambda n: n % 2 == 1), 0))([1, 2, 3, 4]) == [1, 0, 3, 0]  #299 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)([1, 2, 3], L.element(1)), ((_coconut_op_U2e_U7e)(L.element(5), 0))([1, 2, 3])) == (  #300 (line in Coconut source)
        Just(2), [1, 2, 3])  #301 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(count(), L.elementOf(L.folded, 100)) == Just(100)  #303 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.partsOf(L.traversed), sorted))([3, 1, 2]) == [1, 2, 3]  #304 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.partsOf(L.beside(L.both, L.simple)), sorted))(((3, 1), 2)) == ((1, 2), 3)  #305 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.partsOf(L.traversed), [9,]))([1, 2, 3]) == [9, 2, 3]  #306 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.unsafePartsOf(L.traversed), ["a", "b", "c"]))([1, 2]) == ["a", "b"]  #307 (line in Coconut source)
    assert (  #308 (line in Coconut source)
        (isinstance)(  #310 (line in Coconut source)
        raised(lambda: ((_coconut_op_U2e_U7e)(L.unsafePartsOf(L.traversed), ["a",]))([1, 2])),  #309 (line in Coconut source)
        ValueError))  #310 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.singular(_coconut_forward_compose(L.filtered((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ()))), L.traversed)), 0))([1, 2, 3]) == [1, 0, 3]  #312 (line in Coconut source)
    assert (isinstance)(raised(lambda: (_coconut_op_U5e_U2e)([], L.singular(L.traversed))), ValueError)  #313 (line in Coconut source)
    assert (((_coconut_op_U2b_U7e)(L.failing(L._Right, L._Left), 1))(Left(1)), ((_coconut_op_U2b_U7e)(L.failing(L._Right, L._Left), 1))(Right(1))) == (  #314 (line in Coconut source)
        Left(2), Right(2))  #315 (line in Coconut source)
    assert [peek(0, hole) for hole in L.holesOf(L.traversed, [1, 2])] == [[0, 2], [1, 0]]  #317 (line in Coconut source)
    assert L.transposeOf(L.traversed, [[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]  #318 (line in Coconut source)
    assert L.mapAccumLOf(L.both, lambda acc, x: (acc + x, acc), 0, (1, 2)) == (3, (0, 1))  #319 (line in Coconut source)
    assert L.mapAccumROf(L.both, lambda acc, x: (acc + x, acc), 0, (1, 2)) == (3, (2, 0))  #320 (line in Coconut source)
    assert ((  #321 (line in Coconut source)
            L.scanl1Of(L.traversed, (_coconut.operator.add), [1, 2, 3]),  #323 (line in Coconut source)
            L.scanr1Of(L.traversed, (_coconut.operator.add), [1, 2, 3]))  #324 (line in Coconut source)
        == ([1, 3, 6], [6, 5, 3]))  #326 (line in Coconut source)
    assert (  #328 (line in Coconut source)
        (L.failover(L._Left, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Right(1)), L.failover(L._Left, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Left(1)))  #329 (line in Coconut source)
        == (nothing, Just(Left(2))))  #330 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.traverseMin, 0))({"b": 1, "a": 2}), ((_coconut_op_U2e_U7e)(L.traverseMax, 0))({})) == (  #332 (line in Coconut source)
        {"b": 1, "a": 0}, {})  #333 (line in Coconut source)
    assert ((_coconut_op_U2a_U7e)(L.each, 2))((3 + 4j)) == 6 + 8j  #335 (line in Coconut source)
    assert (((_coconut_op_U25_U7e)(L.each, str.upper))("ab"), (_coconut_op_U5e_U2e_U2e)(b"ab", L.each)) == ("AB", [97, 98])  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_traversals)  #294 (line in Coconut source)


def test_effects() -> None:  #339 (line in Coconut source)
    assert ((_coconut_op_U25_U25_U7e)(L.traversed, (lambda x: [x, -x])))([1, 2]) == [  #340 (line in Coconut source)
        [1, 2], [1, -2], [-1, 2], [-1, -2]]  #341 (line in Coconut source)
    assert (((_coconut_op_U25_U25_U7e)(  #343 (line in Coconut source)
        L.traversed, (lambda s: Just(int(s)) if s.isdigit() else nothing)))(["1", "x"])  #344 (line in Coconut source)
        == nothing)  #345 (line in Coconut source)
    seen = []  #347 (line in Coconut source)
    see = lambda x: IO(lambda: seen.append(x))  # NOQA (recording the order of effects)  #348 (line in Coconut source)
    unIO(L.traverseOf_(L.folded, see, [1, 2]))  #349 (line in Coconut source)
    unIO(((_coconut_op_U25_U25_U7e)(L.backwards(L.traversed), see))([3, 4]))  #350 (line in Coconut source)
    unIO(L.mapMOf_(L.both, see, (5, 6)))  #351 (line in Coconut source)
    assert seen == [1, 2, 4, 3, 5, 6]  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_effects)  #339 (line in Coconut source)


def test_indexed() -> None:  #355 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)({"a": 1, "b": 2}, L.itraversed) == [("a", 1), ("b", 2)]  #356 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)({"a": (1, 2)}, _coconut_forward_compose(L._2, L.itraversed)) == [("a", 2),]  #357 (line in Coconut source)
    assert ((_coconut_op_U25_U40_U7e)(L.itraversed, (lambda i, x: x * (i + 1))))(["x", "y"]) == ["x", "yy"]  #358 (line in Coconut source)
    assert ((_coconut_op_U2e_U40_U7e)(L.itraversed, str))(["x", "y"]) == ["0", "1"]  #359 (line in Coconut source)
    nested = {"a": [5, 6], "b": [7,]}  #360 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(nested, _coconut_forward_compose(L.itraversed, L.itraversed)) == [(0, 5), (1, 6), (0, 7)]  #361 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(nested, ((_coconut_op_U3c_U2e)(L.itraversed, L.itraversed))) == [("a", 5), ("a", 6), ("b", 7)]  #362 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(nested, ((_coconut_op_U3c_U2e_U3e)(L.itraversed, L.itraversed))) == [  #363 (line in Coconut source)
        (("a", 0), 5), (("a", 1), 6), (("b", 0), 7)]  #364 (line in Coconut source)
    assert ((_coconut_op_U25_U40_U7e)(((_coconut_op_U3c_U2e_U3e)(L.itraversed, L.itraversed)), (lambda i, x: (i, x))))(nested) == {  #366 (line in Coconut source)
        "a": [(("a", 0), 5), (("a", 1), 6)], "b": [(("b", 0), 7),]}  #367 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(nested, _coconut_forward_compose(L._head, L.traversed)) == [(0, 5), (1, 7)]  #369 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("abcd", _coconut_forward_compose(L.indices(lambda n: n % 2 == 1), L.itraversed)) == ["b", "d"]  #370 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(_coconut_forward_compose(L.index("a"), L.itraversed), []))(nested) == {"a": [], "b": [7,]}  #371 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("ab", _coconut_forward_compose(L.withIndex, L.itraversed)) == [(0, "a"), (1, "b")]  #372 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)("ab", _coconut_forward_compose(L.asIndex, L.itraversed)) == [0, 1]  #373 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)("abc", _coconut_forward_compose(L.ifiltered(lambda i, x: i > 0 and x != "b"), L.itraversed)) == [  #374 (line in Coconut source)
        (2, "c"),]  #375 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)("abc", L.dropping(1, L.itraversed)) == [(1, "b"), (2, "c")]  #377 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)({"a": 1, "b": 2}, L.taking(1, L.itraversed)) == [("a", 1),]  #378 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)("ab", L.reindexed(str, L.itraversed)) == [("0", "a"), ("1", "b")]  #379 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(Node(1, [Node(2, [Node(3),]),]), L.itraversed) == [  #380 (line in Coconut source)
        ((), 1), ((0,), 2), ((0, 0), 3)]  #381 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)(listArray((5, 6), [1, 2]), L.itraversed) == [(5, 1), (6, 2)]  #383 (line in Coconut source)
    assert ((_coconut_op_U5e_U40_U3f)(Just(1), L.itraversed), (_coconut_op_U5e_U40_U2e)((1, 2), L._1), (_coconut_op_U5e_U40_U3f_U21)([7,], L.itraversed)) == (  #384 (line in Coconut source)
        Just(((), 1)), ((), 1), (0, 7))  #385 (line in Coconut source)
    assert (L.findIndexOf(L.ifolded, (_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), {"a": 1, "b": 2}), L.elemIndicesOf(L.folded, 1, [1, 2, 1])) == (  #387 (line in Coconut source)
        Just("b"), [0, 2])  #388 (line in Coconut source)
    assert L.ifoldrOf(L.ifolded, lambda i, x, acc: [(i, x), *acc], [], "ab") == [  #390 (line in Coconut source)
        (0, "a"), (1, "b")]  #391 (line in Coconut source)
    assert L.ifindMOf(L.ifolded, lambda i, x: Just(i == 1), "abc") == Just(Just((1, "b")))  #393 (line in Coconut source)
    assert L.imapAccumLOf(L.itraversed, lambda i, acc, x: (acc + x, i * x), 0, [5, 6]) == (  #394 (line in Coconut source)
        11, [0, 6])  #395 (line in Coconut source)
    assert (  #397 (line in Coconut source)
        L.imapAccumROf(L.itraversed, lambda i, acc, x: (acc + x, (i, acc)), 0, [5, 6])  #398 (line in Coconut source)
        == (11, [(0, 6), (1, 0)]))  #399 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e)(5, L.ilike("i", "x")) == ("i", "x")  #401 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e)((1, 2), _coconut_forward_compose(L._1, L.selfIndex)) == ((1, 2), 1)  #402 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)([Just(1), nothing], _coconut_forward_compose(L._Just, L.itraversed)) == [(0, 1),]  #403 (line in Coconut source)
    assert ((_coconut_op_U25_U40_U7e)(_coconut_forward_compose(digits, L.itraversed), (_coconut.operator.add)))(["5",]) == ["5",]  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_indexed)  #355 (line in Coconut source)


def test_containers() -> None:  #407 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.contains(3), True))(((_coconut_op_U2e_U7e)(L.contains(1), False))({1, 2})) == {2, 3}  #408 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(frozenset([1,]), L.contains(1)), (_coconut_op_U5e_U2e)({1}, L.at(2)), ((_coconut_op_U3f_U7e)(L.at(2), ()))({1})) == (  #409 (line in Coconut source)
        True, nothing, {1, 2})  #410 (line in Coconut source)
    assert L.sans("a", {"a": 1, "b": 2}) == {"b": 2}  #412 (line in Coconut source)
    assert ((_coconut_op_U25_U40_U7e)(L.iat("a"), (lambda key, val: Just((key, val)))))({"a": 1}) == {  #413 (line in Coconut source)
        "a": ("a", Just(1))}  #414 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(1), "z"))("abc") == "azc"  #416 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(1), 65))(b"abc") == b"aAc"  #417 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.ix(0), 5))(Seq(1, 2)), ((_coconut_op_U2e_U7e)(L.ix(0), 5))(Seq(1))) == (Seq(5, 2), Seq(5))  #418 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(1), 5))(NonEmpty(1, [2,])) == NonEmpty(1, [5,])  #419 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix((0,)), 5))(Node(1, [Node(2),])) == Node(1, [Node(5),])  #420 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(Node(1, [Node(2),]), L.ix((3,))) == nothing  #421 (line in Coconut source)
    assert ((_coconut_op_U2e_U7e)(L.ix(2), "z"))(listArray((1, 2), "ab")) == listArray((1, 2), "az")  #422 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.ix(5), 0))(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))(5) == 0  #423 (line in Coconut source)
    assert (_coconut_op_U5e_U40_U2e_U2e)([1, 2], L.iix(1)) == [(1, 2),]  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_containers)  #407 (line in Coconut source)


def test_cons() -> None:  #427 (line in Coconut source)
    assert ((_coconut_op_U5e_U3f)([1, 2, 3], L._head), (_coconut_op_U5e_U3f)([], L._head), (_coconut_op_U5e_U3f)([1, 2, 3], L._last)) == (  #428 (line in Coconut source)
        Just(1), nothing, Just(3))  #429 (line in Coconut source)
    assert (((_coconut_op_U25_U7e)(L._tail, str.upper))("abc"), ((_coconut_op_U25_U7e)(L._init, str.upper))("abc")) == (  #431 (line in Coconut source)
        "aBC", "ABc")  #432 (line in Coconut source)
    assert (L.uncons("ab"), L.unsnoc(Seq(1, 2))) == (Just(("a", "b")), Just((Seq(1), 2)))  #434 (line in Coconut source)
    assert (L.cons(1, (2,)), L.snoc("a", "b"), L.uncons([])) == ((1, 2), "ab", nothing)  #435 (line in Coconut source)
    assert (L.has(L._Empty, {}), L.has(L._Empty, nothing), L.has(L._Empty, [0,])) == (  #436 (line in Coconut source)
        True, True, False)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cons)  #427 (line in Coconut source)


def test_wrapped() -> None:  #441 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(Sum(5), L._Wrapped), ((_coconut_op_U2b_U7e)(L._Wrapped, 1))(Sum(5))) == (5, Sum(6))  #442 (line in Coconut source)
    assert (  #443 (line in Coconut source)
        (L.ala(Sum, foldMap, [1, 2, 3]), L.alaf(Product, foldMap, len, ["ab", "cde"]))  #444 (line in Coconut source)
        == (6, 6))  #445 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(5, L._Unwrapping(Sum)), L.op(Sum, Sum(1))) == (Sum(5), 1)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrapped)  #441 (line in Coconut source)


def test_plated() -> None:  #450 (line in Coconut source)
    e = Add(Neg(Var("x")), Call("f", [Var("y"), Neg(Neg(Var("z")))]))  #451 (line in Coconut source)
    assert L.children(e) == [e.left, e.right]  #452 (line in Coconut source)
    assert L.children(e.right) == [Var("y"), Neg(Neg(Var("z")))]  #453 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(e, _coconut_forward_compose(E._Var, L.cosmos)) == ["x", "y", "z"]  #454 (line in Coconut source)
    assert len(L.universe(e)) == 8  #455 (line in Coconut source)
    assert L.transform(lambda x: ((_coconut_op_U25_U7e)(E._Var, str.upper))(x), e) == Add(  #456 (line in Coconut source)
        Neg(Var("X")), Call("f", [Var("Y"), Neg(Neg(Var("Z")))]))  #457 (line in Coconut source)

    if TYPE_CHECKING:  #460 (line in Coconut source)
        @_coconut_tco  #460 (line in Coconut source)
        def simplify(x: Expr) -> Maybe[Expr]:  #460 (line in Coconut source)

            if _coconut.isinstance(x, Neg) and _coconut.isinstance(x.expr, Neg) and _coconut.bool():  #462 (line in Coconut source)
                _coconut_case_x_0 = x.expr.expr  #462 (line in Coconut source)
                return Just(_coconut_case_x_0)  #462 (line in Coconut source)
            return nothing  #463 (line in Coconut source)

    else:  #460 (line in Coconut source)
        @_coconut_tco  #460 (line in Coconut source)
        @_coconut_match_params('1 x', {"x": 'Expr', "return": 'Maybe[Expr]'}, closure={"Expr": lambda: Expr, "Maybe": lambda: Maybe})  #460 (line in Coconut source)
        def simplify(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #460 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #460 (line in Coconut source)
            if not _coconut_match_check_0:  #462 (line in Coconut source)
                if _coconut_match_args_len == 1:  #462 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #462 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Neg):  #462 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Neg and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, Neg, 'Neg', 1)  #462 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #462 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #462 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_3, Neg):  #462 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Neg and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, Neg, 'Neg', 1)  #462 (line in Coconut source)
                                if _coconut_match_temp_4 is not None:  #462 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_4[0]  #462 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #462 (line in Coconut source)
                                        _coconut_match_check_0 = True  #462 (line in Coconut source)
                if _coconut_match_check_0:  #462 (line in Coconut source)
                    x = _coconut_match_set_name_x  #462 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #462 (line in Coconut source)

            if not _coconut_match_check_0:  #463 (line in Coconut source)
                if _coconut_match_args_len == 1:  #463 (line in Coconut source)
                    if not _coconut_match_kwargs:  #463 (line in Coconut source)
                        _coconut_match_check_0 = True  #463 (line in Coconut source)
                if _coconut_match_check_0:  #463 (line in Coconut source)

                    return nothing  #463 (line in Coconut source)


            if _coconut_match_check_0 is False:  #460 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def simplify', _coconut_match_args, _coconut_match_kwargs)  #460 (line in Coconut source)




    assert L.rewrite(simplify, Neg(Neg(Neg(Neg(e))))) == Add(  #465 (line in Coconut source)
        Neg(Var("x")), Call("f", [Var("y"), Var("z")]))  #466 (line in Coconut source)
    assert L.para(lambda _, sizes: 1 + sum(sizes), e) == 8  #468 (line in Coconut source)
    assert L.transformM(lambda x: nothing if x == Var("z") else Just(x), e) == nothing  #469 (line in Coconut source)
    assert L.rewriteM(lambda x: Just(simplify(x)), Neg(Neg(Var("a")))) == Just(Var("a"))  #470 (line in Coconut source)
    assert [pos(c) for c in L.contexts(Neg(Var("a")))] == [Neg(Var("a")), Var("a")]  #471 (line in Coconut source)
    assert [peek(Var("b"), c) for c in L.contexts(Neg(Var("a")))] == [  #472 (line in Coconut source)
        Var("b"), Neg(Var("b"))]  #473 (line in Coconut source)
    assert ((_coconut_op_U25_U7e)(L.parts, _coconut.operator.itemgetter((_coconut.slice(None, None, -1)))))(Add(Var("a"), Var("b"))) == Add(Var("b"), Var("a"))  #475 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)([1, 2, 3], L.cosmos) == [[1, 2, 3], [2, 3], [3,], []]  #476 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(e, L.deep(E._Neg)) == [Var("x"), Neg(Var("z"))]  #477 (line in Coconut source)
    assert (_coconut_op_U5e_U2e_U2e)(Point([Var("a"),], Neg(Var("b"))), L.uniplate(Expr)) == [  #478 (line in Coconut source)
        Var("a"), Neg(Var("b"))]  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plated)  #450 (line in Coconut source)


def test_plated_deep() -> None:  #483 (line in Coconut source)
    deep = reduce(lambda e, _: Neg(e), range(5000), Var("x"))  #484 (line in Coconut source)
    assert L.lengthOf(L.cosmos, deep) == 5001  #485 (line in Coconut source)
    renamed = L.transform(lambda x: ((_coconut_op_U2e_U7e)(E._Var, "y"))(x), deep)  #486 (line in Coconut source)
    assert (_coconut_op_U5e_U3f)(renamed, _coconut_forward_compose(E._Var, L.cosmos)) == Just("y")  #487 (line in Coconut source)
    assert L.para(lambda _, depths: 1 + sum(depths), deep) == 5001  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plated_deep)  #483 (line in Coconut source)


def test_large() -> None:  #491 (line in Coconut source)
    xs = list(range(20000))  #492 (line in Coconut source)
    assert len((_coconut_op_U5e_U2e_U2e)(xs, L.traversed)) == 20000  #493 (line in Coconut source)
    assert (((_coconut_op_U25_U7e)(L.partsOf(L.traversed), _coconut.operator.itemgetter((_coconut.slice(None, None, -1)))))(xs)) == xs[::-1]  #494 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(L.taking(10000, L.traversed), 0))(xs))[9999:10001] == [0, 10000]  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_large)  #491 (line in Coconut source)


def test_zoom() -> None:  #498 (line in Coconut source)
    assert runState(L.zoom(L._1, state(lambda s: (s, s + 1))), (1, "a")) == (1, (2, "a"))  #499 (line in Coconut source)
    assert runState(L.zoom(_coconut_forward_compose(L._1, L._2), SC.modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), (0, (1, 2))) == (  #500 (line in Coconut source)
        (), (0, (2, 2)))  #501 (line in Coconut source)
    assert runState(L.zoom(L.traversed, state(lambda s: ([s,], s * 2))), [1, 2, 3]) == (  #503 (line in Coconut source)
        [1, 2, 3], [2, 4, 6])  #504 (line in Coconut source)
    assert runStateT(L.zoom(L._1, StateT(lambda s: [(s, s), (s, -s)])), (1, "a")) == [  #506 (line in Coconut source)
        (1, (1, "a")), (1, (-1, "a"))]  #507 (line in Coconut source)
    zoomed: T.Any = L.zoom(L._1, ExceptT(StateT(lambda s: Identity((Left("no"), s + 1)))))  #509 (line in Coconut source)
    assert runIdentity(runStateT(runExceptT(zoomed), (1, "a"))) == (Left("no"), (2, "a"))  #510 (line in Coconut source)
    assert L.magnify(L._1, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))((1, 2)) == 2  #511 (line in Coconut source)
    assert runReader(L.magnify(L._2, asks(len)), (1, "abc")) == 3  #512 (line in Coconut source)
    assert runReader(L.locally(L._1, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), asks(ident)), (1, 2)) == (2, 2)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zoom)  #498 (line in Coconut source)


def test_state_operators() -> None:  #516 (line in Coconut source)
    @do  #517 (line in Coconut source)
    async def program() -> State:  #518 (line in Coconut source)
        await ((_coconut_op_U2e_U7e_U3d)(P.x, 1))  #519 (line in Coconut source)
        await ((_coconut_op_U2b_U7e_U3d)(P.x, 10))  #520 (line in Coconut source)
        await ((_coconut_op_U25_U7e_U3d)(P.y, str.upper))  #521 (line in Coconut source)
        old = await ((_coconut_op_U3c_U3c_U2a_U7e_U3d)(P.x, 2))  #522 (line in Coconut source)
        new = await ((_coconut_op_U3c_U2d_U7e_U3d)(P.x, 1))  #523 (line in Coconut source)
        await ((_coconut_op_U3c_U7e)(P.y, L.use(P.x)))  #524 (line in Coconut source)
        return pure((old, new, await L.use(P.x), await L.preuse(_coconut_forward_compose(L._Just, P.y))))  #525 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"State": lambda: State})  #517 (line in Coconut source)


    assert runState(program(), Point(0, "a")) == ((11, 21, 21, nothing), Point(21, 21))  #527 (line in Coconut source)
    assert (_coconut_op_U26_U7e)((1, 2), ((_coconut_op_U2e_U7e_U3d)(L._1, 5))) == (5, 2)  #528 (line in Coconut source)
    assert (_coconut_op_U26_U7e)((1, [2,]), ((_coconut_op_U25_U40_U7e_U3d)(_coconut_forward_compose(L.itraversed, L._2), (_coconut.operator.add)))) == (1, [2,])  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_state_operators)  #516 (line in Coconut source)


def test_writer() -> None:  #532 (line in Coconut source)
    logged = (bind)(tell(["a",]), (lambda _: pure(1)))  #533 (line in Coconut source)
    assert runWriter(L.listening(L._head, logged)) == ((1, "a"), ["a",])  #534 (line in Coconut source)
    assert runWriter(L.censoring(L.traversed, str.upper, logged)) == (1, ["A",])  #535 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writer)  #532 (line in Coconut source)
