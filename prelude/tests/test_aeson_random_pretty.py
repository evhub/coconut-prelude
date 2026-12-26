#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3dbbb9d6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_aeson_random_pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Aeson, System.Random, Prettyprinter, Control.DeepSeq, Data.HashMap/HashSet, and Data.Vector."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.foldable import traverse  #7 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.types import compare  #10 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Ordering  #13 (line in Coconut source)
from prelude.base.types import lt  #13 (line in Coconut source)
from prelude.base.types import eq  #13 (line in Coconut source)
from prelude.base.types import gt  #13 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #14 (line in Coconut source)
import prelude.Data.Aeson as A  #15 (line in Coconut source)
from prelude.Data.Aeson import _coconut_op_U2e_U21_U3d  #16 (line in Coconut source)
import prelude.System.Random as R  #17 (line in Coconut source)
import prelude.Prettyprinter as P  #18 (line in Coconut source)
from prelude.Prettyprinter import _coconut_op_U3c_U2b_U3e  #19 (line in Coconut source)
from prelude.Control.DeepSeq import force  #20 (line in Coconut source)
from prelude.Control.DeepSeq import deepseq  #20 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #20 (line in Coconut source)
from prelude.Control.DeepSeq import _coconut_op_U24_U21_U21  #21 (line in Coconut source)
import prelude.Data.HashMap.Strict as HM  #22 (line in Coconut source)
import prelude.Data.HashMap.Lazy as HML  #23 (line in Coconut source)
import prelude.Data.HashSet as HS  #24 (line in Coconut source)
import prelude.Data.Vector as V  #25 (line in Coconut source)
import prelude.Data.Vector.Mutable as MV  #26 (line in Coconut source)


# Data.Aeson:


class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'int'), ("email", 'Maybe[str]')])):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('name', 'age', 'email')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        name: str  #32 (line in Coconut source)
        age: int  #32 (line in Coconut source)
        email: Maybe[str]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, email,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'email'))  #32 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Rect]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Rect')  #35 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #35 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("r", 'float')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('r',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        r: float  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (r,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('r',))  #36 (line in Coconut source)
class Rect(_coconut_union_Shape, _coconut.NamedTuple("Rect", [("w", 'float'), ("h", 'float')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('w', 'h')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        w: float  #37 (line in Coconut source)
        h: float  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (w, h,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('w', 'h'))  #37 (line in Coconut source)


if TYPE_CHECKING:  #35 (line in Coconut source)
    Shape = Circle | Rect  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Rect)  #35 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #35 (line in Coconut source)
    Shape = _coconut_union_Shape  #35 (line in Coconut source)

class _coconut_union_Color(_coconut.union_base):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('Red', 'Green')  #40 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Color = _coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #40 (line in Coconut source)
class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #42 (line in Coconut source)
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



if TYPE_CHECKING:  #40 (line in Coconut source)
    Color = Red | Green  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Red, Green)  #40 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #40 (line in Coconut source)
    Color = _coconut_union_Color  #40 (line in Coconut source)

class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('x', 'y')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        x: int  #45 (line in Coconut source)
        y: int  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    @_coconut_tco  #46 (line in Coconut source)
    def __toJSON__(self) -> A.Value:  #46 (line in Coconut source)
        return _coconut_tail_call_of(A.Array)((A.Number(self.x), A.Number(self.y)))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __parseJSON__(v: A.Value) -> Either:  #49 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                xs = _coconut.typing.cast(_coconut.typing.Any, None)  #50 (line in Coconut source)
            else:  #50 (line in Coconut source)
                try: xs = _coconut_lambda_locals_0['xs'] if 'xs' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #50 (line in Coconut source)
                except _coconut.NameError: pass  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Point(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #53 (line in Coconut source)
            else:  #50 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #50 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
                    if TYPE_CHECKING:  #50 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #50 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #50 (line in Coconut source)
                        x = _coconut_sentinel  #50 (line in Coconut source)
                        y = _coconut_sentinel  #50 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #50 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #50 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #50 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #50 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #50 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_0[1]  #50 (line in Coconut source)
                    if _coconut_match_kwargs:  #50 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)
                    y = _coconut_match_set_name_y  #50 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #50 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)
                    return Point(x, y)  #53 (line in Coconut source)

            return _coconut_lambda_0  #50 (line in Coconut source)
        return _coconut_tail_call_of(A.withArray)(  #50 (line in Coconut source)
            "Point",  #51 (line in Coconut source)
            lambda xs: (fmap)(  #52 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(Point(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #53 (line in Coconut source)
            (lambda: (lambda: xs, )))), traverse(_coconut_partial(A.parseJSON, int), xs)  #52 (line in Coconut source)
            ) if len(xs) == 2 else Left("expected 2 numbers"),  #54 (line in Coconut source)
            v)  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #50 (line in Coconut source)

def test_aeson_encode() -> None:  #59 (line in Coconut source)
    assert (  #60 (line in Coconut source)
        A.encode(Person("Ada", 36, nothing)) == b'{"name":"Ada","age":36,"email":null}')  #61 (line in Coconut source)
    assert (  #63 (line in Coconut source)
        A.encode(Person("Ada", 36, Just("ada@example.com")))  #64 (line in Coconut source)
        == b'{"name":"Ada","age":36,"email":"ada@example.com"}')  #65 (line in Coconut source)
    assert (  #67 (line in Coconut source)
        A.encode([Circle(1.0), Rect(2, 3)])  #68 (line in Coconut source)
        == b'[{"tag":"Circle","r":1.0},{"tag":"Rect","w":2,"h":3}]')  #69 (line in Coconut source)
    assert A.encode([Red(), Green()]) == b'["Red","Green"]'  #71 (line in Coconut source)
    assert (  #72 (line in Coconut source)
        A.encode({"a": Just(1), "b": Left(2), "c": Right("x")})  #73 (line in Coconut source)
        == b'{"a":1,"b":{"Left":2},"c":{"Right":"x"}}')  #74 (line in Coconut source)
    assert A.encode({1: True, 2: None}) == b'{"1":true,"2":null}'  #76 (line in Coconut source)
    assert A.encode(frozenset({3, 1, 2})) == b"[1,2,3]"  #77 (line in Coconut source)
    assert A.encode((1, "é", 2.5)) == '[1,"é",2.5]'.encode("utf-8")  #78 (line in Coconut source)
    assert A.encode(Point(1, 2)) == b"[1,2]"  #79 (line in Coconut source)
    assert A.encodePretty({"a": [1,]}, indent=2) == b'{\n  "a": [\n    1\n  ]\n}'  #80 (line in Coconut source)
    assert A.toJSON("s") == A.String("s")  #81 (line in Coconut source)
    assert A.object([A.pair("x", 1),], y=[True,]) == A.Object(  #82 (line in Coconut source)
        _coconut_frozendict({"x": A.Number(1), "y": A.Array((A.Bool(True),))}))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aeson_encode)  #59 (line in Coconut source)


def test_aeson_decode() -> None:  #87 (line in Coconut source)
    assert A.decode(Person, b'{"name":"Ada","age":36}') == Just(  #88 (line in Coconut source)
        Person("Ada", 36, nothing))  #89 (line in Coconut source)
    assert A.decode(Person, b'{"name":"Ada","age":36,"email":"e"}') == Just(  #91 (line in Coconut source)
        Person("Ada", 36, Just("e")))  #92 (line in Coconut source)
    assert A.decode(T.List[Shape], b'[{"tag":"Circle","r":1},{"tag":"Rect","w":2,"h":3}]') == Just(  #94 (line in Coconut source)
        [Circle(1.0), Rect(2.0, 3.0)])  #95 (line in Coconut source)
    assert A.decode(T.List[Color], b'["Green","Red"]') == Just([Green(), Red()])  #97 (line in Coconut source)
    assert A.decode(T.Dict[str, Either[int, str]], b'{"x":{"Left":1},"y":{"Right":"s"}}') == Just(  #98 (line in Coconut source)
        {"x": Left(1), "y": Right("s")})  #99 (line in Coconut source)
    assert A.decode(T.Dict[int, T.Tuple[int, str]], b'{"1":[2,"a"]}') == Just(  #101 (line in Coconut source)
        {1: (2, "a")})  #102 (line in Coconut source)
    assert A.decode(T.Any, b'{"a":[1,2,null]}') == Just({"a": [1, 2, None]})  #104 (line in Coconut source)
    assert A.decode(T.FrozenSet[int], b"[1,2,1]") == Just(frozenset({1, 2}))  #105 (line in Coconut source)
    assert A.decode(T.Optional[int], b"null") == Just(None)  #106 (line in Coconut source)
    assert A.decode(T.Union[int, str], b'"s"') == Just("s")  #107 (line in Coconut source)
    assert A.decode(Maybe[int], b"null") == Just(nothing)  #108 (line in Coconut source)
    assert A.decode(Maybe[int], b"3") == Just(Just(3))  #109 (line in Coconut source)
    assert A.decode(int, b"3.0") == Just(3)  #110 (line in Coconut source)
    assert A.decode(float, b"3") == Just(3.0)  #111 (line in Coconut source)
    assert A.decode(Point, b"[3,4]") == Just(Point(3, 4))  #112 (line in Coconut source)
    assert A.decode(A.Value, b"[true]") == Just(A.Array((A.Bool(True),)))  #113 (line in Coconut source)
    assert A.decode(int, b"[") == nothing  #114 (line in Coconut source)
    assert A.fromJSON(int, A.Number(1)) == A.Success(1)  #115 (line in Coconut source)
    assert A.fromJSON(int, A.String("x")) == A.Error(  #116 (line in Coconut source)
        "parsing Int failed, expected Number, but encountered String")  #117 (line in Coconut source)
    # a round trip:
    people = [Person("Ada", 36, nothing), Person("Alan", 41, Just("a@b"))]  #120 (line in Coconut source)
    assert A.decode(T.List[Person], A.encode(people)) == Just(people)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aeson_decode)  #87 (line in Coconut source)


def test_aeson_errors() -> None:  #124 (line in Coconut source)
    assert A.eitherDecode(Person, b'{"name":"Ada"}') == Left(  #125 (line in Coconut source)
        'Error in $: parsing Person failed, key "age" not found')  #126 (line in Coconut source)
    assert A.eitherDecode(T.List[Person], b'[{"name":"Ada","age":"x"}]') == Left(  #128 (line in Coconut source)
        "Error in $[0].age: parsing Int failed, expected Number, but encountered String")  #129 (line in Coconut source)
    assert A.eitherDecode(int, b"1.5") == Left(  #131 (line in Coconut source)
        "Error in $: parsing Int failed, unexpected floating number 1.5")  #132 (line in Coconut source)
    assert A.eitherDecode(T.Tuple[int, int], b"[1]") == Left(  #134 (line in Coconut source)
        "Error in $: parsing 2-tuple failed, expected an array of length 2, but encountered an array of length 1")  #135 (line in Coconut source)
    assert A.eitherDecode(Color, b'"Blue"') == Left(  #137 (line in Coconut source)
        "Error in $: parsing Color failed, expected one of the tags ['Green', 'Red']")  #138 (line in Coconut source)
    assert A.eitherDecode(Point, b"{}") == Left(  #140 (line in Coconut source)
        "Error in $: parsing Point failed, expected Array, but encountered Object")  #141 (line in Coconut source)
    assert str(A.eitherDecode(int, b"").x).startswith("Error in $: ")  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aeson_errors)  #124 (line in Coconut source)


def test_aeson_parsers() -> None:  #146 (line in Coconut source)
    v = A.Object(_coconut_frozendict({"a": A.Number(1), "b": A.Null()}))  #147 (line in Coconut source)
    assert A.withObject("P", lambda o: A.field(o, "a", int), v) == Right(1)  #148 (line in Coconut source)
    assert A.withObject("P", lambda o: A.field(o, "c", int), v) == Left('key "c" not found')  #149 (line in Coconut source)
    assert A.withObject("P", lambda o: A.field(o, "a", str), v) == Left(  #150 (line in Coconut source)
        ".a: parsing Text failed, expected String, but encountered Number")  #151 (line in Coconut source)
    assert A.withObject("P", lambda o: A.fieldMaybe(o, "b", int), v) == Right(nothing)  #153 (line in Coconut source)
    assert A.withObject("P", lambda o: (_coconut_op_U2e_U21_U3d)(A.fieldMaybe(o, "b", int), 5), v) == Right(5)  #154 (line in Coconut source)
    assert A.withObject("P", lambda o: (_coconut_op_U2e_U21_U3d)(A.fieldMaybe(o, "a", int), 5), v) == Right(1)  #155 (line in Coconut source)
    assert A.withText("T", Right, v) == Left(  #156 (line in Coconut source)
        "parsing T failed, expected String, but encountered Object")  #157 (line in Coconut source)
    assert A.parseMaybe(_coconut_lambda_partial(A.withScientific, "N", lambda n: Right(n * 2)), A.Number(2)) == Just(  #159 (line in Coconut source)
        4)  #160 (line in Coconut source)
    assert A.parseEither(_coconut_partial(A.withBool, "B", Right), A.Bool(False)) == Right(False)  #162 (line in Coconut source)


# System.Random:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aeson_parsers)  #146 (line in Coconut source)


def test_random_matches_haskell() -> None:  #168 (line in Coconut source)
    # mkStdGen 42 in random >= 1.2 shows as StdGen {unStdGen = SMGen 9297814886316923340 13679457532755275413}
    assert R.mkStdGen(42) == R.StdGen(9297814886316923340, 13679457532755275413)  #170 (line in Coconut source)
    # from the random documentation: rolls 10 (mkStdGen 137) == [4,2,6,1,6,6,5,1,1,5]
    assert list(_coconut_iter_getitem(R.randomRs((1, 6), R.mkStdGen(137)), _coconut.slice(None, 10))) == [  #172 (line in Coconut source)
        4, 2, 6, 1, 6, 6, 5, 1, 1, 5]  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_matches_haskell)  #168 (line in Coconut source)


def test_random_types() -> None:  #177 (line in Coconut source)
    g = R.mkStdGen(2024)  #178 (line in Coconut source)
    x, g2 = R.randomR((10, 20), g)  #179 (line in Coconut source)
    assert 10 <= x <= 20 and g2 != g  #180 (line in Coconut source)
    assert R.randomR((10, 20), g) == (x, g2)  # pure: the same generator gives the same value  #181 (line in Coconut source)
    assert all((0.0 <= f <= 1.0 for f in _coconut_iter_getitem(R.randoms(float, g), _coconut.slice(None, 100))))  #182 (line in Coconut source)
    assert all((-2.5 <= f <= 2.5 for f in _coconut_iter_getitem(R.randomRs((-2.5, 2.5), g), _coconut.slice(None, 100))))  #183 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randomRs((False, True), g), _coconut.slice(None, 100))) == {False, True}  #184 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randomRs(("a", "c"), g), _coconut.slice(None, 100))) == {"a", "b", "c"}  #185 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randomRs((lt, gt), g), _coconut.slice(None, 100))) == {lt, eq, gt}  #186 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randoms(Ordering, g), _coconut.slice(None, 100))) == {lt, eq, gt}  #187 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randomRs((5, 1), g), _coconut.slice(None, 200))) == {1, 2, 3, 4, 5}  #188 (line in Coconut source)
    big, _ = R.randomR((0, 2**200), g)  #189 (line in Coconut source)
    assert 0 <= big <= 2**200  #190 (line in Coconut source)
    n, _ = R.random(int, g)  #191 (line in Coconut source)
    assert -(2**63) <= n < 2**63  #192 (line in Coconut source)
    (i, b), _ = R.random(T.Tuple[int, bool], g)  #193 (line in Coconut source)
    assert (isinstance)(i, int) and (isinstance)(b, bool)  #194 (line in Coconut source)
    assert R.randomR(((1, "a"), (3, "c")), g)[0] in [  #195 (line in Coconut source)
        (i, c) for i in (1, 2, 3) for c in "abc"]  #196 (line in Coconut source)
    w, _ = R.genWord32(g)  #198 (line in Coconut source)
    assert 0 <= w < 2**32  #199 (line in Coconut source)
    assert R.genWord64R(3, g)[0] in (0, 1, 2, 3)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_types)  #177 (line in Coconut source)


def test_random_split_and_io() -> None:  #203 (line in Coconut source)
    g1, g2 = R.split(R.mkStdGen(1))  #204 (line in Coconut source)
    assert list(_coconut_iter_getitem(R.randoms(int, g1), _coconut.slice(None, 5))) != list(_coconut_iter_getitem(R.randoms(int, g2), _coconut.slice(None, 5)))  #205 (line in Coconut source)
    assert 1 <= unsafePerformIO(R.randomRIO((1, 100))) <= 100  #206 (line in Coconut source)
    assert unsafePerformIO(R.randomIO(bool)) in (False, True)  #207 (line in Coconut source)
    unsafePerformIO(R.setStdGen(R.mkStdGen(7)))  #208 (line in Coconut source)
    first = unsafePerformIO(R.randomRIO((1, 10**9)))  #209 (line in Coconut source)
    unsafePerformIO(R.setStdGen(R.mkStdGen(7)))  #210 (line in Coconut source)
    assert unsafePerformIO(R.randomRIO((1, 10**9))) == first  #211 (line in Coconut source)
    assert (isinstance)(unsafePerformIO(R.newStdGen), R.StdGen)  #212 (line in Coconut source)
    assert (isinstance)(unsafePerformIO(R.initStdGen()), R.StdGen)  #213 (line in Coconut source)
    assert (isinstance)(unsafePerformIO(R.getStdRandom(lambda g: (g, g))), R.StdGen)  #214 (line in Coconut source)


# Prettyprinter:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_split_and_io)  #203 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def render(w: int, doc: T.Any) -> str:  #220 (line in Coconut source)
    return _coconut_tail_call_of(P.renderString)(  #220 (line in Coconut source)
        P.layoutPretty(P.LayoutOptions(P.AvailablePerLine(w, 1.0)), doc))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #220 (line in Coconut source)


def test_pretty_layouts() -> None:  #225 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def application(name, args):  #226 (line in Coconut source)
        return _coconut_tail_call_of((mappend))(P.pretty(name), P.align(  #226 (line in Coconut source)
            P.tupled(map(P.pretty, args))))  #227 (line in Coconut source)


    doc = application("frobnicate", ["an argument", "another argument", "a third"])  #230 (line in Coconut source)
    assert str(doc) == "frobnicate(an argument, another argument, a third)"  #231 (line in Coconut source)
    assert (  #232 (line in Coconut source)
        render(30, doc)  #233 (line in Coconut source)
        == "frobnicate( an argument\n          , another argument\n          , a third )")  #234 (line in Coconut source)
    assert render(80, P.sep(["a", "b", "c"])) == "a b c"  #236 (line in Coconut source)
    assert render(3, P.sep(["a", "b", "c"])) == "a\nb\nc"  #237 (line in Coconut source)
    assert render(10, P.fillSep(map(P.pretty, "the quick brown fox jumps over the lazy dog".split()))) == (  #238 (line in Coconut source)
        "the quick\nbrown fox\njumps over\nthe lazy\ndog")  #239 (line in Coconut source)
    prog = P.vsep([(_coconut_op_U3c_U2b_U3e)("if", P.pretty("x")), P.indent(4, P.vsep(["a", "b"])), "end"])  #241 (line in Coconut source)
    assert str(prog) == "if x\n    a\n    b\nend"  #242 (line in Coconut source)
    assert (  #243 (line in Coconut source)
        str(P.hsep(["prefix", P.align(P.vsep(["one", "two"]))]))  #244 (line in Coconut source)
        == "prefix one\n       two")  #245 (line in Coconut source)
    assert str(P.vsep([(_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(P.fill(6, P.pretty(n)), "::"), t) for n, t in [("x", "Int"), ("longer", "Bool")]])) == (  #247 (line in Coconut source)
        "x      :: Int\nlonger :: Bool")  #248 (line in Coconut source)
    assert (  #250 (line in Coconut source)
        render(20, (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(P.pretty("a"), P.fillBreak(3, P.pretty("long"))), "x"))  #251 (line in Coconut source)
        == "a long\n    x")  #252 (line in Coconut source)
    # empty lines lose their indentation:
    assert str(P.vsep(["a", P.nest(4, P.vsep(["", "b"]))])) == "a\n\n    b"  #255 (line in Coconut source)
    # a hardline can't be flattened, so its group breaks:
    assert str(P.group(P.vsep(["a", P.hardline, "b"]))) == "a\n\n\nb"  #257 (line in Coconut source)
    assert render(5, P.hsep(["aaaa", "bbbb"])) == "aaaa bbbb"  #258 (line in Coconut source)
    assert (  #259 (line in Coconut source)
        str(P.pretty("a") + "b" + P.pretty(1)) == "ab1"  #260 (line in Coconut source)
        and str("x" + P.pretty("y")) == "xy")  #261 (line in Coconut source)
    # the ribbon limits the non-indentation characters on a line:
    assert (  #264 (line in Coconut source)
        P.renderString(  #265 (line in Coconut source)
            P.layoutPretty(  #266 (line in Coconut source)
                P.LayoutOptions(P.AvailablePerLine(80, 0.1)), P.sep(["aaaa", "bbbb"])))  #267 (line in Coconut source)
        == "aaaa\nbbbb")  #270 (line in Coconut source)
    assert (  #272 (line in Coconut source)
        P.renderString(  #273 (line in Coconut source)
            P.layoutPretty(P.LayoutOptions(P.Unbounded()), P.sep(["a",] * 100)))  #274 (line in Coconut source)
        == " ".join(["a",] * 100))  #276 (line in Coconut source)
    assert P.renderString(P.layoutCompact(P.nest(4, P.sep(["a", "b"])))) == "a\nb"  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty_layouts)  #225 (line in Coconut source)


def test_pretty_values() -> None:  #281 (line in Coconut source)
    assert str(P.pretty([1, 2, 3])) == "[1, 2, 3]"  #282 (line in Coconut source)
    assert render(5, P.pretty([1, 2, 3])) == "[ 1\n, 2\n, 3 ]"  #283 (line in Coconut source)
    assert show(P.pretty((1, "a", None, True))) == "(1, a, (), True)"  #284 (line in Coconut source)
    assert str(P.pretty(Just(1.5))) == "1.5" and str(P.pretty(nothing)) == ""  #285 (line in Coconut source)
    assert str(P.pretty("two\nlines")) == "two\nlines"  #286 (line in Coconut source)
    assert str(P.viaShow(Just("x"))) == 'Just "x"'  #287 (line in Coconut source)
    assert (  #288 (line in Coconut source)
        str(mappend("x", P.pretty("y"))) == "xy"  #289 (line in Coconut source)
        and str(mappend(P.pretty("y"), "x")) == "yx")  #290 (line in Coconut source)
    assert str(P.hcat(P.punctuate(P.comma, ["a", "b", "c"]))) == "a,b,c"  #292 (line in Coconut source)
    assert str((mappend)(P.parens(P.dquotes("s")), P.brackets(P.emptyDoc))) == '("s")[]'  #293 (line in Coconut source)
    assert str(P.encloseSep(P.lbrace, P.rbrace, P.semi, ["a", "b"])) == "{a;b}"  #294 (line in Coconut source)
    assert str(P.plural("cat", "cats", 2)) == "cats"  #295 (line in Coconut source)
    assert str(P.pageWidth(lambda w: P.pretty(w.lineLength))) == "80"  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty_values)  #281 (line in Coconut source)


def test_pretty_annotations_and_depth() -> None:  #299 (line in Coconut source)
    opts = P.LayoutOptions(P.AvailablePerLine(80, 1.0))  #300 (line in Coconut source)
    assert P.layoutPretty(opts, (mappend)(P.annotate("bold", "hi"), "!")) == (  #301 (line in Coconut source)
        P.SAnnPush("bold"), P.SText("hi"), P.SAnnPop(), P.SText("!"))  #302 (line in Coconut source)
    assert P.layoutPretty(opts, P.reAnnotate(str.upper, P.annotate("bold", "hi"))) == (  #304 (line in Coconut source)
        P.SAnnPush("BOLD"), P.SText("hi"), P.SAnnPop())  #305 (line in Coconut source)
    assert P.layoutPretty(opts, P.unAnnotate(P.annotate("bold", "hi"))) == (  #307 (line in Coconut source)
        P.SText("hi"),)  #308 (line in Coconut source)
    assert P.layoutPretty(opts, fmap(str.upper, P.annotate("x", "y"))) == (  #310 (line in Coconut source)
        P.SAnnPush("X"), P.SText("y"), P.SAnnPop())  #311 (line in Coconut source)
    # deep documents don't overflow the stack:
    assert str(P.group(P.vsep((P.pretty(i) for i in range(20000))))).count("\n") == 19999  #314 (line in Coconut source)
    assert len(str(P.pretty(list(range(3000))))) > 3000  #315 (line in Coconut source)
    assert (  #316 (line in Coconut source)
        str(P.pretty(reduce(lambda d, _: P.pretty([d,]), range(2000), P.pretty(0)))).count(  #317 (line in Coconut source)
            "[")  #318 (line in Coconut source)
        == 2000)  #320 (line in Coconut source)


# Control.DeepSeq:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty_annotations_and_depth)  #299 (line in Coconut source)


class Pair(_coconut.NamedTuple("Pair", [("first", 'T.Any'), ("second", 'T.Any')])):  #327 (line in Coconut source)
    __slots__ = ()  #327 (line in Coconut source)
    _coconut_is_data = True  #327 (line in Coconut source)
    __match_args__ = ('first', 'second')  #327 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #327 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #327 (line in Coconut source)
    def __eq__(self, other):  #327 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #327 (line in Coconut source)
    def __hash__(self):  #327 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #327 (line in Coconut source)
    if not TYPE_CHECKING:  #327 (line in Coconut source)
        first: T.Any  #327 (line in Coconut source)
        second: T.Any  #327 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #327 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #327 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #327 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #327 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #327 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #327 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #327 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #327 (line in Coconut source)


def test_deepseq() -> None:  #330 (line in Coconut source)
    assert force(Just(map(abs, [-1, -2]))) == Just([1, 2])  #331 (line in Coconut source)
    assert force(Pair("a", (c for c in "xy"))) == Pair("a", ["x", "y"])  #332 (line in Coconut source)
    assert force({1: filter(bool, [0, 1])}) == {1: [1,]}  #333 (line in Coconut source)
    assert force((1, zip([1,], [2,]))) == (1, [(1, 2),])  #334 (line in Coconut source)
    assert force(_coconut_frozendict({1: map(str, [1,])})) == _coconut_frozendict({1: ["1",]})  #335 (line in Coconut source)
    assert force(range(3)) == range(3)  #336 (line in Coconut source)
    seen: T.List[int] = []  #337 (line in Coconut source)
    assert deepseq(map(seen.append, [1, 2]), "done") == "done" and seen == [1, 2]  #338 (line in Coconut source)
    assert rnf([map(abs, [1,]),]) is None  #339 (line in Coconut source)
    assert ((_coconut_op_U24_U21_U21)(len, map(abs, [1, 2]))) == 2  #340 (line in Coconut source)


# Data.HashMap and Data.HashSet:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deepseq)  #330 (line in Coconut source)


def test_hashmap_hashset() -> None:  #346 (line in Coconut source)
    m = HM.fromList([(1, "a"), (2, "b")])  #347 (line in Coconut source)
    assert HM.lookup(1, m) == Just("a") and HM.lookupDefault("d", 5, m) == "d"  #348 (line in Coconut source)
    assert HM.compose({"a": "x"}, m) == {1: "x"}  #349 (line in Coconut source)
    assert HM.intersectionWithKey(lambda k, a, b: (k, a, b), m, {2: "z"}) == {  #350 (line in Coconut source)
        2: (2, "b", "z")}  #351 (line in Coconut source)
    assert HM.alterF(lambda v: [nothing, Just("q")], 1, m) == [{2: "b"}, {1: "q", 2: "b"}]  #353 (line in Coconut source)
    assert HM.isSubmapOfBy(lambda a, b: a <= b, {1: 1}, {1: 2}) and not HM.isSubmapOfBy(  #354 (line in Coconut source)
        lambda a, b: a > b, {1: 1}, {1: 2})  #355 (line in Coconut source)
    assert HM.foldr_(lambda v, acc: acc + v, "", m) in ("ab", "ba")  #357 (line in Coconut source)
    assert HML.insert(3, "c", m) == {1: "a", 2: "b", 3: "c"}  #358 (line in Coconut source)
    s = HS.fromList([1, 2, 2])  #359 (line in Coconut source)
    assert HS.size(s) == 2 and HS.member(1, s)  #360 (line in Coconut source)
    assert HS.toMap(s) == {1: None, 2: None} and HS.fromMap({3: None}) == frozenset({3})  #361 (line in Coconut source)


# Data.Vector:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashmap_hashset)  #346 (line in Coconut source)


def test_vector_construction_and_access() -> None:  #367 (line in Coconut source)
    v = V.generate(5, (_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())))  #368 (line in Coconut source)
    assert v == (0, 1, 4, 9, 16)  #369 (line in Coconut source)
    assert (  #370 (line in Coconut source)
        V.index(v, 2) == 4  #371 (line in Coconut source)
        and V.indexMaybe(v, 9) == nothing  #372 (line in Coconut source)
        and V.indexMaybe(v, 4) == Just(16))  #373 (line in Coconut source)
    with pytest.raises(IndexError):  #375 (line in Coconut source)
        V.index(v, 5)  #376 (line in Coconut source)
    assert V.replicate(3, "x") == ("x", "x", "x") and V.replicate(-1, 0) == ()  #377 (line in Coconut source)
    assert V.iterateN(4, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), 1) == (1, 2, 4, 8)  #378 (line in Coconut source)
    assert V.unfoldr(lambda n: Just((n, n - 1)) if n > 0 else nothing, 3) == (3, 2, 1)  #379 (line in Coconut source)
    assert V.unfoldrN(2, lambda n: Just((n, n + 1)), 0) == (0, 1)  #380 (line in Coconut source)
    assert V.unfoldrExactN(3, lambda n: (n, n * 10), 1) == (1, 10, 100)  #381 (line in Coconut source)
    assert V.constructN(5, lambda xs: V.sum(xs) + 1) == (1, 2, 4, 8, 16)  #382 (line in Coconut source)
    assert V.enumFromN(5, 3) == (5, 6, 7) and V.enumFromStepN(1.0, 0.5, 3) == (  #383 (line in Coconut source)
        1.0, 1.5, 2.0)  #384 (line in Coconut source)
    assert V.enumFromTo(1, 4) == (1, 2, 3, 4) and V.enumFromThenTo(10, 7, 0) == (  #386 (line in Coconut source)
        10, 7, 4, 1)  #387 (line in Coconut source)
    assert (  #389 (line in Coconut source)
        V.cons(0, (1,)) == (0, 1)  #390 (line in Coconut source)
        and V.snoc((1,), 2) == (1, 2)  #391 (line in Coconut source)
        and V.append((1,), (2,)) == (1, 2))  #392 (line in Coconut source)
    assert V.concat([(1,), (), (2, 3)]) == (1, 2, 3)  #394 (line in Coconut source)
    assert (  #395 (line in Coconut source)
        V.slice(1, 2, v) == (1, 4)  #396 (line in Coconut source)
        and V.init(v) == (0, 1, 4, 9)  #397 (line in Coconut source)
        and V.tail(v) == (1, 4, 9, 16))  #398 (line in Coconut source)
    with pytest.raises(IndexError):  #400 (line in Coconut source)
        V.slice(4, 2, v)  #401 (line in Coconut source)
    assert (  #402 (line in Coconut source)
        V.splitAt(2, v) == ((0, 1), (4, 9, 16))  #403 (line in Coconut source)
        and V.uncons(()) == nothing  #404 (line in Coconut source)
        and V.unsnoc((1, 2)) == Just(((1,), 2)))  #405 (line in Coconut source)
    assert V.head(v) == 0 and V.last(v) == 16 and V.length(v) == 5 and not V.null(v)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vector_construction_and_access)  #367 (line in Coconut source)


def test_vector_updates_and_folds() -> None:  #410 (line in Coconut source)
    v = (10, 20, 30)  #411 (line in Coconut source)
    assert V.update(v, [(0, 1), (2, 3), (0, 5)]) == (5, 20, 3)  #412 (line in Coconut source)
    with pytest.raises(IndexError):  #413 (line in Coconut source)
        V.update(v, [(3, 0),])  # NOQA (Data.Vector.update, not dict.update)  #414 (line in Coconut source)
    assert V.accum((_coconut.operator.add), v, [(1, 1), (1, 2), (0, 5)]) == (15, 23, 30)  #415 (line in Coconut source)
    assert V.backpermute(("a", "b", "c"), (2, 0, 2)) == ("c", "a", "c")  #416 (line in Coconut source)
    assert V.imap(lambda i, x: i * x, v) == (0, 20, 60)  #417 (line in Coconut source)
    assert V.izipWith(lambda i, a, b: i + a + b, (1, 1), (2, 2)) == (3, 4)  #418 (line in Coconut source)
    assert V.indexed(("a", "b")) == ((0, "a"), (1, "b"))  #419 (line in Coconut source)
    assert V.ifilter(lambda i, x: i % 2 == 0, (5, 6, 7)) == (5, 7)  #420 (line in Coconut source)
    assert V.mapMaybe(lambda x: Just(x * 2) if x > 1 else nothing, (1, 2, 3)) == (4, 6)  #421 (line in Coconut source)
    assert V.uniq((1, 1, 2, 2, 1)) == (1, 2, 1)  #422 (line in Coconut source)
    assert V.span((_coconut_complex_partial(_coconut.operator.lt, {1: 2}, 2, ())), (1, 2, 1)) == ((1,), (2, 1)) and V.break_((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), (1, 2, 1)) == (  #423 (line in Coconut source)
        (1,), (2, 1))  #424 (line in Coconut source)
    assert (  #426 (line in Coconut source)
        V.find((_coconut_complex_partial(_coconut.operator.gt, {1: 15}, 2, ())), v) == Just(20)  #427 (line in Coconut source)
        and V.findIndex((_coconut_complex_partial(_coconut.operator.gt, {1: 50}, 2, ())), v) == nothing  #428 (line in Coconut source)
        and V.elemIndices(1, (1, 0, 1)) == (0, 2))  #429 (line in Coconut source)
    assert V.foldr(lambda x, acc: [x,] + acc, [], (1, 2)) == [1, 2] and V.foldl(lambda acc, x: acc + [x,], [], (1, 2)) == [  #431 (line in Coconut source)
        1, 2]  #432 (line in Coconut source)
    assert V.ifoldl(lambda acc, i, x: acc + i * x, 0, v) == 80  #434 (line in Coconut source)
    assert V.ifoldr(lambda i, x, acc: acc + [(i, x),], [], ("a", "b")) == [  #435 (line in Coconut source)
        (1, "b"), (0, "a")]  #436 (line in Coconut source)
    assert V.maxIndex((3, 9, 2)) == 1 and V.minIndex((3, 9, 2)) == 2  #438 (line in Coconut source)
    assert V.maximumBy(lambda a, b: compare(len(a), len(b)), ("aa", "b", "cc")) == "aa"  #439 (line in Coconut source)
    assert (  #440 (line in Coconut source)
        V.scanl((_coconut.operator.add), 0, (1, 2, 3)) == (0, 1, 3, 6)  #441 (line in Coconut source)
        and V.prescanl((_coconut.operator.add), 0, (1, 2, 3)) == (0, 1, 3))  #442 (line in Coconut source)
    assert (  #444 (line in Coconut source)
        V.postscanl((_coconut.operator.add), 0, (1, 2, 3)) == (1, 3, 6)  #445 (line in Coconut source)
        and V.scanr((_coconut.operator.add), 0, (1, 2, 3)) == (6, 5, 3, 0))  #446 (line in Coconut source)
    assert (  #448 (line in Coconut source)
        V.scanr1((_coconut.operator.add), (1, 2, 3)) == (6, 5, 3)  #449 (line in Coconut source)
        and V.iscanl(lambda i, acc, x: acc + i * x, 0, (5, 5)) == (0, 0, 5))  #450 (line in Coconut source)
    assert (  #452 (line in Coconut source)
        V.mapM(lambda x: Just(x + 1), (1, 2)) == Just((2, 3))  #453 (line in Coconut source)
        and V.mapM(lambda x: nothing if x > 1 else Just(x), (1, 2)) == nothing)  #454 (line in Coconut source)
    assert V.product((2, 3)) == 6 and V.all((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), (1, 2)) and not V.any((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), (1, 2))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vector_updates_and_folds)  #410 (line in Coconut source)


def test_vector_mutable() -> None:  #459 (line in Coconut source)
    def squares(mv):  #460 (line in Coconut source)
        return reduce(  #461 (line in Coconut source)
            lambda io, i: (seqM)(io, MV.write(mv, i, i * i)), range(MV.length(mv)), pure(()))  #462 (line in Coconut source)


    assert V.create((bind)(MV.new(4), (lambda mv: (seqM)(squares(mv), pure(mv))))) == (0, 1, 4, 9)  #465 (line in Coconut source)
    assert V.modify(lambda mv: MV.swap(mv, 0, 2), (1, 2, 3)) == (3, 2, 1)  #466 (line in Coconut source)
    assert V.modify(lambda mv: MV.set(MV.slice(1, 2, mv), 0), (1, 2, 3, 4)) == (1, 0, 0, 4)  #467 (line in Coconut source)

    @_coconut_tco  #469 (line in Coconut source)
    def program() -> T.Any:  #469 (line in Coconut source)
        return _coconut_tail_call_of((bind))(MV.thaw((5, 6, 7)), (lambda mv:  #470 (line in Coconut source)
            (bind)((seqM)(MV.modify(mv, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 0), MV.exchange(mv, 2, 0)), (lambda old:  #471 (line in Coconut source)
            (bind)(MV.readMaybe(mv, 5), (lambda missing:  #472 (line in Coconut source)
            (bind)(MV.foldl((_coconut.operator.add), 0, mv), (lambda total:  #473 (line in Coconut source)
            (fmap)(lambda frozen: (old, missing, total, frozen), MV.freeze(mv))))))))))  #474 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"T": lambda: T})  #469 (line in Coconut source)


    assert runST(program()) == (7, nothing, 12, (6, 6, 0))  #476 (line in Coconut source)

    @_coconut_tco  #478 (line in Coconut source)
    def permutations() -> T.Any:  #478 (line in Coconut source)
        return _coconut_tail_call_of((bind))(MV.thaw((1, 2, 3)), (lambda mv:  #479 (line in Coconut source)
            reduce(lambda io, _: (bind)(io, (lambda acc: (fmap)(lambda v: acc + [v,], (seqM)(MV.nextPermutation(mv), MV.freeze(mv))))), range(5), pure([]))))  #480 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations, None, lambda: {"T": lambda: T})  #478 (line in Coconut source)


    assert runST(permutations()) == [  #482 (line in Coconut source)
        (1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]  #483 (line in Coconut source)
    target_source = runST(  #485 (line in Coconut source)
        (bind)(  #487 (line in Coconut source)
        MV.replicate(2, 0),  #486 (line in Coconut source)
            (lambda t: (bind)(MV.generate(2, (_coconut_complex_partial(_coconut.operator.add, {1: 5}, 2, ()))), (lambda s: (seqM)(MV.copy(t, s), MV.freeze(t)))))))  #488 (line in Coconut source)
    assert target_source == (5, 6)  #491 (line in Coconut source)
    assert V.toList(V.force(V.convert(range(2)))) == [0, 1]  #492 (line in Coconut source)


# Strict and lazy module aliases:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vector_mutable)  #459 (line in Coconut source)


def test_strict_lazy_aliases() -> None:  #498 (line in Coconut source)
    import prelude.Data.Map as M  #499 (line in Coconut source)
    import prelude.Data.Map.Strict as MS  #500 (line in Coconut source)
    import prelude.Data.IntMap.Lazy as IML  #501 (line in Coconut source)
    import prelude.Control.Monad.State.Strict as SS  #502 (line in Coconut source)
    import prelude.Control.Monad.Trans.State.Lazy as TSL  #503 (line in Coconut source)
    import prelude.Control.Monad.Trans.Writer.Strict as TWS  #504 (line in Coconut source)
    import prelude.Control.Monad.Trans.RWS.Strict as TRS  #505 (line in Coconut source)
    import prelude.Control.Monad.RWS.Lazy as RWSL  #506 (line in Coconut source)
    import prelude.Control.Monad.Writer.Lazy as WL  #507 (line in Coconut source)
    import prelude.Data.Text.Lazy as TL  #508 (line in Coconut source)
    import prelude.Data.ByteString.Lazy as BL  #509 (line in Coconut source)

    assert MS.insert is M.insert and MS.__all__ == M.__all__  #511 (line in Coconut source)
    assert IML.fromList([(1, "a"),]) == {1: "a"}  #512 (line in Coconut source)
    assert SS.runState(SS.modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 1) == ((), 2)  #513 (line in Coconut source)
    assert all((mod.__all__ for mod in (TSL, TWS, TRS, RWSL, WL)))  #514 (line in Coconut source)
    assert TL.toUpper("a") == "A" and BL.length(b"ab") == 2  #515 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strict_lazy_aliases)  #498 (line in Coconut source)
