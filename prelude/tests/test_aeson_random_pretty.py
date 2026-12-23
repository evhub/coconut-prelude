#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84a2f414

# Compiled with Coconut version 3.4.0-post_dev27
# This file was compiled from ../../prelude-source/tests/test_aeson_random_pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Aeson, System.Random, Prettyprinter, Control.DeepSeq, Data.HashMap/HashSet, and Data.Vector."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.types import compare  #9 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import Ordering  #12 (line in Coconut source)
from prelude.base.types import lt  #12 (line in Coconut source)
from prelude.base.types import eq  #12 (line in Coconut source)
from prelude.base.types import gt  #12 (line in Coconut source)
from prelude.System.IO.Unsafe import unsafePerformIO  #13 (line in Coconut source)
import prelude.Data.Aeson as A  #14 (line in Coconut source)
from prelude.Data.Aeson import _coconut_op_U2e_U21_U3d  #15 (line in Coconut source)
import prelude.System.Random as R  #16 (line in Coconut source)
import prelude.Prettyprinter as P  #17 (line in Coconut source)
from prelude.Prettyprinter import _coconut_op_U3c_U2b_U3e  #18 (line in Coconut source)
from prelude.Control.DeepSeq import force  #19 (line in Coconut source)
from prelude.Control.DeepSeq import deepseq  #19 (line in Coconut source)
from prelude.Control.DeepSeq import rnf  #19 (line in Coconut source)
from prelude.Control.DeepSeq import _coconut_op_U24_U21_U21  #20 (line in Coconut source)
import prelude.Data.HashMap.Strict as HM  #21 (line in Coconut source)
import prelude.Data.HashMap.Lazy as HML  #22 (line in Coconut source)
import prelude.Data.HashSet as HS  #23 (line in Coconut source)
import prelude.Data.Vector as V  #24 (line in Coconut source)
import prelude.Data.Vector.Mutable as MV  #25 (line in Coconut source)


# Data.Aeson:


class Person(_coconut.typing.NamedTuple("Person", [("name", 'str'), ("age", 'int'), ("email", 'Maybe[str]')])):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('name', 'age', 'email')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        name: str  #31 (line in Coconut source)
        age: int  #31 (line in Coconut source)
        email: Maybe[str]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, email,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'email'))  #31 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Rect]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Rect')  #34 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #34 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.typing.NamedTuple("Circle", [("r", 'float')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('r',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        r: float  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (r,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('r',))  #35 (line in Coconut source)
class Rect(_coconut_union_Shape, _coconut.typing.NamedTuple("Rect", [("w", 'float'), ("h", 'float')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('w', 'h')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        w: float  #36 (line in Coconut source)
        h: float  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (w, h,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('w', 'h'))  #36 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    Shape = Circle | Rect  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Rect)  #34 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #34 (line in Coconut source)
    Shape = _coconut_union_Shape  #34 (line in Coconut source)

class _coconut_union_Color(_coconut.union_base):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('Red', 'Green')  #39 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #39 (line in Coconut source)
class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)



if TYPE_CHECKING:  #39 (line in Coconut source)
    Color = Red | Green  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Red, Green)  #39 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #39 (line in Coconut source)
    Color = _coconut_union_Color  #39 (line in Coconut source)

class Point(_coconut.typing.NamedTuple("Point", [("x", 'int'), ("y", 'int')])):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('x', 'y')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        x: int  #44 (line in Coconut source)
        y: int  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    @_coconut_tco  #45 (line in Coconut source)
    def __toJSON__(self) -> A.Value:  #45 (line in Coconut source)
        return _coconut_tail_call_of(A.Array)((A.Number(self.x), A.Number(self.y)))  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    @_coconut_tco  #48 (line in Coconut source)
    def __parseJSON__(v: A.Value) -> Either:  #48 (line in Coconut source)
        return _coconut_tail_call_of(A.withArray)(  #49 (line in Coconut source)
            "Point",  #50 (line in Coconut source)
            lambda xs: Right(Point(*(A.parseJSON(int, x).x for x in xs))) if len(xs) == 2 else Left("expected 2 numbers"),  #51 (line in Coconut source)
            v)  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #49 (line in Coconut source)

def test_aeson_encode() -> None:  #56 (line in Coconut source)
    assert A.encode(Person("Ada", 36, nothing)) == b'{"name":"Ada","age":36,"email":null}'  #57 (line in Coconut source)
    assert A.encode(Person("Ada", 36, Just("ada@example.com"))) == b'{"name":"Ada","age":36,"email":"ada@example.com"}'  #58 (line in Coconut source)
    assert A.encode([Circle(1.0), Rect(2, 3)]) == b'[{"tag":"Circle","r":1.0},{"tag":"Rect","w":2,"h":3}]'  #59 (line in Coconut source)
    assert A.encode([Red(), Green()]) == b'["Red","Green"]'  #60 (line in Coconut source)
    assert A.encode({"a": Just(1), "b": Left(2), "c": Right("x")}) == b'{"a":1,"b":{"Left":2},"c":{"Right":"x"}}'  #61 (line in Coconut source)
    assert A.encode({1: True, 2: None}) == b'{"1":true,"2":null}'  #62 (line in Coconut source)
    assert A.encode(frozenset({3, 1, 2})) == b"[1,2,3]"  #63 (line in Coconut source)
    assert A.encode((1, "é", 2.5)) == '[1,"é",2.5]'.encode("utf-8")  #64 (line in Coconut source)
    assert A.encode(Point(1, 2)) == b"[1,2]"  #65 (line in Coconut source)
    assert A.encodePretty({"a": [1,]}, indent=2) == b'{\n  "a": [\n    1\n  ]\n}'  #66 (line in Coconut source)
    assert A.toJSON("s") == A.String("s")  #67 (line in Coconut source)
    assert A.object([A.pair("x", 1),], y=[True,]) == A.Object(_coconut_frozendict({"x": A.Number(1), "y": A.Array((A.Bool(True),))}))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aeson_encode)  #56 (line in Coconut source)


def test_aeson_decode() -> None:  #71 (line in Coconut source)
    assert A.decode(Person, b'{"name":"Ada","age":36}') == Just(Person("Ada", 36, nothing))  #72 (line in Coconut source)
    assert A.decode(Person, b'{"name":"Ada","age":36,"email":"e"}') == Just(Person("Ada", 36, Just("e")))  #73 (line in Coconut source)
    assert A.decode(T.List[Shape], b'[{"tag":"Circle","r":1},{"tag":"Rect","w":2,"h":3}]') == Just(  #74 (line in Coconut source)
        [Circle(1.0), Rect(2.0, 3.0)])  #75 (line in Coconut source)
    assert A.decode(T.List[Color], b'["Green","Red"]') == Just([Green(), Red()])  #77 (line in Coconut source)
    assert A.decode(T.Dict[str, Either[int, str]], b'{"x":{"Left":1},"y":{"Right":"s"}}') == Just(  #78 (line in Coconut source)
        {"x": Left(1), "y": Right("s")})  #79 (line in Coconut source)
    assert A.decode(T.Dict[int, T.Tuple[int, str]], b'{"1":[2,"a"]}') == Just({1: (2, "a")})  #81 (line in Coconut source)
    assert A.decode(T.Any, b'{"a":[1,2,null]}') == Just({"a": [1, 2, None]})  #82 (line in Coconut source)
    assert A.decode(T.FrozenSet[int], b"[1,2,1]") == Just(frozenset({1, 2}))  #83 (line in Coconut source)
    assert A.decode(T.Optional[int], b"null") == Just(None)  #84 (line in Coconut source)
    assert A.decode(T.Union[int, str], b'"s"') == Just("s")  #85 (line in Coconut source)
    assert A.decode(Maybe[int], b"null") == Just(nothing)  #86 (line in Coconut source)
    assert A.decode(Maybe[int], b"3") == Just(Just(3))  #87 (line in Coconut source)
    assert A.decode(int, b"3.0") == Just(3)  #88 (line in Coconut source)
    assert A.decode(float, b"3") == Just(3.0)  #89 (line in Coconut source)
    assert A.decode(Point, b"[3,4]") == Just(Point(3, 4))  #90 (line in Coconut source)
    assert A.decode(A.Value, b"[true]") == Just(A.Array((A.Bool(True),)))  #91 (line in Coconut source)
    assert A.decode(int, b"[") == nothing  #92 (line in Coconut source)
    assert A.fromJSON(int, A.Number(1)) == A.Success(1)  #93 (line in Coconut source)
    assert A.fromJSON(int, A.String("x")) == A.Error("parsing Int failed, expected Number, but encountered String")  #94 (line in Coconut source)
# a round trip:
    people = [Person("Ada", 36, nothing), Person("Alan", 41, Just("a@b"))]  #96 (line in Coconut source)
    assert A.decode(T.List[Person], A.encode(people)) == Just(people)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aeson_decode)  #71 (line in Coconut source)


def test_aeson_errors() -> None:  #100 (line in Coconut source)
    assert A.eitherDecode(Person, b'{"name":"Ada"}') == Left('Error in $: parsing Person failed, key "age" not found')  #101 (line in Coconut source)
    assert A.eitherDecode(T.List[Person], b'[{"name":"Ada","age":"x"}]') == Left(  #102 (line in Coconut source)
        "Error in $[0].age: parsing Int failed, expected Number, but encountered String")  #103 (line in Coconut source)
    assert A.eitherDecode(int, b"1.5") == Left("Error in $: parsing Int failed, unexpected floating number 1.5")  #105 (line in Coconut source)
    assert A.eitherDecode(T.Tuple[int, int], b"[1]") == Left(  #106 (line in Coconut source)
        "Error in $: parsing 2-tuple failed, expected an array of length 2, but encountered an array of length 1")  #107 (line in Coconut source)
    assert A.eitherDecode(Color, b'"Blue"') == Left(  #109 (line in Coconut source)
        "Error in $: parsing Color failed, expected one of the tags ['Green', 'Red']")  #110 (line in Coconut source)
    assert A.eitherDecode(Point, b"{}") == Left(  #112 (line in Coconut source)
        "Error in $: parsing Point failed, expected Array, but encountered Object")  #113 (line in Coconut source)
    assert A.eitherDecode(int, b"").x.startswith("Error in $: ")  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aeson_errors)  #100 (line in Coconut source)


def test_aeson_parsers() -> None:  #118 (line in Coconut source)
    v = A.Object(_coconut_frozendict({"a": A.Number(1), "b": A.Null()}))  #119 (line in Coconut source)
    assert A.withObject("P", lambda o: A.field(o, "a", int), v) == Right(1)  #120 (line in Coconut source)
    assert A.withObject("P", lambda o: A.field(o, "c", int), v) == Left('key "c" not found')  #121 (line in Coconut source)
    assert A.withObject("P", lambda o: A.field(o, "a", str), v) == Left(  #122 (line in Coconut source)
        ".a: parsing Text failed, expected String, but encountered Number")  #123 (line in Coconut source)
    assert A.withObject("P", lambda o: A.fieldMaybe(o, "b", int), v) == Right(nothing)  #125 (line in Coconut source)
    assert A.withObject("P", lambda o: (_coconut_op_U2e_U21_U3d)(A.fieldMaybe(o, "b", int), 5), v) == Right(5)  #126 (line in Coconut source)
    assert A.withObject("P", lambda o: (_coconut_op_U2e_U21_U3d)(A.fieldMaybe(o, "a", int), 5), v) == Right(1)  #127 (line in Coconut source)
    assert A.withText("T", Right, v) == Left("parsing T failed, expected String, but encountered Object")  #128 (line in Coconut source)
    assert A.parseMaybe(_coconut_lambda_partial(A.withScientific, "N", lambda n: Right(n * 2)), A.Number(2)) == Just(4)  #129 (line in Coconut source)
    assert A.parseEither(_coconut_partial(A.withBool, "B", Right), A.Bool(False)) == Right(False)  #130 (line in Coconut source)


# System.Random:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aeson_parsers)  #118 (line in Coconut source)


def test_random_matches_haskell() -> None:  #136 (line in Coconut source)
# mkStdGen 42 in random >= 1.2 shows as StdGen {unStdGen = SMGen 9297814886316923340 13679457532755275413}
    assert R.mkStdGen(42) == R.StdGen(9297814886316923340, 13679457532755275413)  #138 (line in Coconut source)
# from the random documentation: rolls 10 (mkStdGen 137) == [4,2,6,1,6,6,5,1,1,5]
    assert list(_coconut_iter_getitem(R.randomRs((1, 6), R.mkStdGen(137)), _coconut.slice(None, 10))) == [4, 2, 6, 1, 6, 6, 5, 1, 1, 5]  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_matches_haskell)  #136 (line in Coconut source)


def test_random_types() -> None:  #143 (line in Coconut source)
    g = R.mkStdGen(2024)  #144 (line in Coconut source)
    x, g2 = R.randomR((10, 20), g)  #145 (line in Coconut source)
    assert 10 <= x <= 20 and g2 != g  #146 (line in Coconut source)
    assert R.randomR((10, 20), g) == (x, g2)  # pure: the same generator gives the same value  #147 (line in Coconut source)
    assert all((0.0 <= f <= 1.0 for f in _coconut_iter_getitem(R.randoms(float, g), _coconut.slice(None, 100))))  #148 (line in Coconut source)
    assert all((-2.5 <= f <= 2.5 for f in _coconut_iter_getitem(R.randomRs((-2.5, 2.5), g), _coconut.slice(None, 100))))  #149 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randomRs((False, True), g), _coconut.slice(None, 100))) == {False, True}  #150 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randomRs(("a", "c"), g), _coconut.slice(None, 100))) == {"a", "b", "c"}  #151 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randomRs((lt, gt), g), _coconut.slice(None, 100))) == {lt, eq, gt}  #152 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randoms(Ordering, g), _coconut.slice(None, 100))) == {lt, eq, gt}  #153 (line in Coconut source)
    assert set(_coconut_iter_getitem(R.randomRs((5, 1), g), _coconut.slice(None, 200))) == {1, 2, 3, 4, 5}  #154 (line in Coconut source)
    big, _ = R.randomR((0, 2**200), g)  #155 (line in Coconut source)
    assert 0 <= big <= 2**200  #156 (line in Coconut source)
    n, _ = R.random(int, g)  #157 (line in Coconut source)
    assert -(2**63) <= n < 2**63  #158 (line in Coconut source)
    (i, b), _ = R.random(T.Tuple[int, bool], g)  #159 (line in Coconut source)
    assert (isinstance)(i, int) and (isinstance)(b, bool)  #160 (line in Coconut source)
    assert R.randomR(((1, "a"), (3, "c")), g)[0] in [(i, c) for i in (1, 2, 3) for c in "abc"]  #161 (line in Coconut source)
    w, _ = R.genWord32(g)  #162 (line in Coconut source)
    assert 0 <= w < 2**32  #163 (line in Coconut source)
    assert R.genWord64R(3, g)[0] in (0, 1, 2, 3)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_types)  #143 (line in Coconut source)


def test_random_split_and_io() -> None:  #167 (line in Coconut source)
    g1, g2 = R.split(R.mkStdGen(1))  #168 (line in Coconut source)
    assert list(_coconut_iter_getitem(R.randoms(int, g1), _coconut.slice(None, 5))) != list(_coconut_iter_getitem(R.randoms(int, g2), _coconut.slice(None, 5)))  #169 (line in Coconut source)
    assert 1 <= unsafePerformIO(R.randomRIO((1, 100))) <= 100  #170 (line in Coconut source)
    assert unsafePerformIO(R.randomIO(bool)) in (False, True)  #171 (line in Coconut source)
    unsafePerformIO(R.setStdGen(R.mkStdGen(7)))  #172 (line in Coconut source)
    first = unsafePerformIO(R.randomRIO((1, 10**9)))  #173 (line in Coconut source)
    unsafePerformIO(R.setStdGen(R.mkStdGen(7)))  #174 (line in Coconut source)
    assert unsafePerformIO(R.randomRIO((1, 10**9))) == first  #175 (line in Coconut source)
    assert (isinstance)(unsafePerformIO(R.newStdGen), R.StdGen)  #176 (line in Coconut source)
    assert (isinstance)(unsafePerformIO(R.initStdGen()), R.StdGen)  #177 (line in Coconut source)
    assert (isinstance)(unsafePerformIO(R.getStdRandom(lambda g: (g, g))), R.StdGen)  #178 (line in Coconut source)


# Prettyprinter:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_split_and_io)  #167 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def render(w: int, doc: T.Any) -> str:  #184 (line in Coconut source)
    return _coconut_tail_call_of(P.renderString)(  #184 (line in Coconut source)
        P.layoutPretty(P.LayoutOptions(P.AvailablePerLine(w, 1.0)), doc))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #184 (line in Coconut source)


def test_pretty_layouts() -> None:  #189 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def application(name, args):  #190 (line in Coconut source)
        return _coconut_tail_call_of((mappend))(P.pretty(name), P.align(P.tupled(map(P.pretty, args))))  #190 (line in Coconut source)

    doc = application("frobnicate", ["an argument", "another argument", "a third"])  #191 (line in Coconut source)
    assert str(doc) == "frobnicate(an argument, another argument, a third)"  #192 (line in Coconut source)
    assert render(30, doc) == "frobnicate( an argument\n          , another argument\n          , a third )"  #193 (line in Coconut source)
    assert render(80, P.sep(["a", "b", "c"])) == "a b c"  #194 (line in Coconut source)
    assert render(3, P.sep(["a", "b", "c"])) == "a\nb\nc"  #195 (line in Coconut source)
    assert render(10, P.fillSep(map(P.pretty, "the quick brown fox jumps over the lazy dog".split()))) == (  #196 (line in Coconut source)
        "the quick\nbrown fox\njumps over\nthe lazy\ndog")  #197 (line in Coconut source)
    prog = P.vsep([(_coconut_op_U3c_U2b_U3e)("if", P.pretty("x")), P.indent(4, P.vsep(["a", "b"])), "end"])  #199 (line in Coconut source)
    assert str(prog) == "if x\n    a\n    b\nend"  #200 (line in Coconut source)
    assert str(P.hsep(["prefix", P.align(P.vsep(["one", "two"]))])) == "prefix one\n       two"  #201 (line in Coconut source)
    assert str(P.vsep([(_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(P.fill(6, P.pretty(n)), "::"), t) for n, t in [("x", "Int"), ("longer", "Bool")]])) == (  #202 (line in Coconut source)
        "x      :: Int\nlonger :: Bool")  #203 (line in Coconut source)
    assert render(20, (_coconut_op_U3c_U2b_U3e)((_coconut_op_U3c_U2b_U3e)(P.pretty("a"), P.fillBreak(3, P.pretty("long"))), "x")) == "a long\n    x"  #205 (line in Coconut source)
# empty lines lose their indentation:
    assert str(P.vsep(["a", P.nest(4, P.vsep(["", "b"]))])) == "a\n\n    b"  #207 (line in Coconut source)
# a hardline can't be flattened, so its group breaks:
    assert str(P.group(P.vsep(["a", P.hardline, "b"]))) == "a\n\n\nb"  #209 (line in Coconut source)
    assert render(5, P.hsep(["aaaa", "bbbb"])) == "aaaa bbbb"  #210 (line in Coconut source)
    assert str(P.pretty("a") + "b" + P.pretty(1)) == "ab1" and str("x" + P.pretty("y")) == "xy"  #211 (line in Coconut source)
# the ribbon limits the non-indentation characters on a line:
    assert (  #213 (line in Coconut source)
        P.renderString(P.layoutPretty(P.LayoutOptions(P.AvailablePerLine(80, 0.1)), P.sep(["aaaa", "bbbb"])))  #214 (line in Coconut source)
        == "aaaa\nbbbb")  #215 (line in Coconut source)
    assert P.renderString(P.layoutPretty(P.LayoutOptions(P.Unbounded()), P.sep(["a",] * 100))) == " ".join(["a",] * 100)  #217 (line in Coconut source)
    assert P.renderString(P.layoutCompact(P.nest(4, P.sep(["a", "b"])))) == "a\nb"  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty_layouts)  #189 (line in Coconut source)


def test_pretty_values() -> None:  #221 (line in Coconut source)
    assert str(P.pretty([1, 2, 3])) == "[1, 2, 3]"  #222 (line in Coconut source)
    assert render(5, P.pretty([1, 2, 3])) == "[ 1\n, 2\n, 3 ]"  #223 (line in Coconut source)
    assert show(P.pretty((1, "a", None, True))) == "(1, a, (), True)"  #224 (line in Coconut source)
    assert str(P.pretty(Just(1.5))) == "1.5" and str(P.pretty(nothing)) == ""  #225 (line in Coconut source)
    assert str(P.pretty("two\nlines")) == "two\nlines"  #226 (line in Coconut source)
    assert str(P.viaShow(Just("x"))) == 'Just "x"'  #227 (line in Coconut source)
    assert str(mappend("x", P.pretty("y"))) == "xy" and str(mappend(P.pretty("y"), "x")) == "yx"  #228 (line in Coconut source)
    assert str(P.hcat(P.punctuate(P.comma, ["a", "b", "c"]))) == "a,b,c"  #229 (line in Coconut source)
    assert str((mappend)(P.parens(P.dquotes("s")), P.brackets(P.emptyDoc))) == '("s")[]'  #230 (line in Coconut source)
    assert str(P.encloseSep(P.lbrace, P.rbrace, P.semi, ["a", "b"])) == "{a;b}"  #231 (line in Coconut source)
    assert str(P.plural("cat", "cats", 2)) == "cats"  #232 (line in Coconut source)
    assert str(P.pageWidth(lambda w: P.pretty(w.lineLength))) == "80"  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty_values)  #221 (line in Coconut source)


def test_pretty_annotations_and_depth() -> None:  #236 (line in Coconut source)
    opts = P.LayoutOptions(P.AvailablePerLine(80, 1.0))  #237 (line in Coconut source)
    assert P.layoutPretty(opts, (mappend)(P.annotate("bold", "hi"), "!")) == (  #238 (line in Coconut source)
        P.SAnnPush("bold"), P.SText("hi"), P.SAnnPop(), P.SText("!"))  #239 (line in Coconut source)
    assert P.layoutPretty(opts, P.reAnnotate(str.upper, P.annotate("bold", "hi"))) == (  #241 (line in Coconut source)
        P.SAnnPush("BOLD"), P.SText("hi"), P.SAnnPop())  #242 (line in Coconut source)
    assert P.layoutPretty(opts, P.unAnnotate(P.annotate("bold", "hi"))) == (P.SText("hi"),)  #244 (line in Coconut source)
    assert P.layoutPretty(opts, fmap(str.upper, P.annotate("x", "y"))) == (P.SAnnPush("X"), P.SText("y"), P.SAnnPop())  #245 (line in Coconut source)
# deep documents don't overflow the stack:
    assert str(P.group(P.vsep((P.pretty(i) for i in range(20000))))).count("\n") == 19999  #247 (line in Coconut source)
    assert len(str(P.pretty(list(range(3000))))) > 3000  #248 (line in Coconut source)
    assert str(P.pretty(reduce(lambda d, _: P.pretty([d,]), range(2000), P.pretty(0)))).count("[") == 2000  #249 (line in Coconut source)


# Control.DeepSeq:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty_annotations_and_depth)  #236 (line in Coconut source)


class Pair(_coconut.typing.NamedTuple("Pair", [("first", 'T.Any'), ("second", 'T.Any')])):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    _coconut_is_data = True  #255 (line in Coconut source)
    __match_args__ = ('first', 'second')  #255 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #255 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #255 (line in Coconut source)
    def __eq__(self, other):  #255 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #255 (line in Coconut source)
    def __hash__(self):  #255 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #255 (line in Coconut source)
    if not TYPE_CHECKING:  #255 (line in Coconut source)
        first: T.Any  #255 (line in Coconut source)
        second: T.Any  #255 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #255 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #255 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #255 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #255 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #255 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #255 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #255 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #255 (line in Coconut source)


def test_deepseq() -> None:  #258 (line in Coconut source)
    assert force(Just(map(abs, [-1, -2]))) == Just([1, 2])  #259 (line in Coconut source)
    assert force(Pair("a", (c for c in "xy"))) == Pair("a", ["x", "y"])  #260 (line in Coconut source)
    assert force({1: filter(bool, [0, 1])}) == {1: [1,]}  #261 (line in Coconut source)
    assert force((1, zip([1,], [2,]))) == (1, [(1, 2),])  #262 (line in Coconut source)
    assert force(_coconut_frozendict({1: map(str, [1,])})) == _coconut_frozendict({1: ["1",]})  #263 (line in Coconut source)
    assert force(range(3)) == range(3)  #264 (line in Coconut source)
    seen: T.List[int] = []  #265 (line in Coconut source)
    assert deepseq(map(seen.append, [1, 2]), "done") == "done" and seen == [1, 2]  #266 (line in Coconut source)
    assert rnf([map(abs, [1,]),]) is None  #267 (line in Coconut source)
    assert ((_coconut_op_U24_U21_U21)(len, map(abs, [1, 2]))) == 2  #268 (line in Coconut source)


# Data.HashMap and Data.HashSet:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deepseq)  #258 (line in Coconut source)


def test_hashmap_hashset() -> None:  #274 (line in Coconut source)
    m = HM.fromList([(1, "a"), (2, "b")])  #275 (line in Coconut source)
    assert HM.lookup(1, m) == Just("a") and HM.lookupDefault("d", 5, m) == "d"  #276 (line in Coconut source)
    assert HM.compose({"a": "x"}, m) == {1: "x"}  #277 (line in Coconut source)
    assert HM.intersectionWithKey(lambda k, a, b: (k, a, b), m, {2: "z"}) == {2: (2, "b", "z")}  #278 (line in Coconut source)
    assert HM.alterF(lambda v: [nothing, Just("q")], 1, m) == [{2: "b"}, {1: "q", 2: "b"}]  #279 (line in Coconut source)
    assert HM.isSubmapOfBy(lambda a, b: a <= b, {1: 1}, {1: 2}) and not HM.isSubmapOfBy(lambda a, b: a > b, {1: 1}, {1: 2})  #280 (line in Coconut source)
    assert HM.foldr_(lambda v, acc: acc + v, "", m) in ("ab", "ba")  #281 (line in Coconut source)
    assert HML.insert(3, "c", m) == {1: "a", 2: "b", 3: "c"}  #282 (line in Coconut source)
    s = HS.fromList([1, 2, 2])  #283 (line in Coconut source)
    assert HS.size(s) == 2 and HS.member(1, s)  #284 (line in Coconut source)
    assert HS.toMap(s) == {1: None, 2: None} and HS.fromMap({3: None}) == frozenset({3})  #285 (line in Coconut source)


# Data.Vector:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashmap_hashset)  #274 (line in Coconut source)


def test_vector_construction_and_access() -> None:  #291 (line in Coconut source)
    v = V.generate(5, (_coconut_complex_partial(_coconut.operator.pow, {1: 2}, 2, ())))  #292 (line in Coconut source)
    assert v == (0, 1, 4, 9, 16)  #293 (line in Coconut source)
    assert V.index(v, 2) == 4 and V.indexMaybe(v, 9) == nothing and V.indexMaybe(v, 4) == Just(16)  #294 (line in Coconut source)
    with pytest.raises(IndexError):  #295 (line in Coconut source)
        V.index(v, 5)  #296 (line in Coconut source)
    assert V.replicate(3, "x") == ("x", "x", "x") and V.replicate(-1, 0) == ()  #297 (line in Coconut source)
    assert V.iterateN(4, (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), 1) == (1, 2, 4, 8)  #298 (line in Coconut source)
    assert V.unfoldr(lambda n: Just((n, n - 1)) if n > 0 else nothing, 3) == (3, 2, 1)  #299 (line in Coconut source)
    assert V.unfoldrN(2, lambda n: Just((n, n + 1)), 0) == (0, 1)  #300 (line in Coconut source)
    assert V.unfoldrExactN(3, lambda n: (n, n * 10), 1) == (1, 10, 100)  #301 (line in Coconut source)
    assert V.constructN(5, lambda xs: V.sum(xs) + 1) == (1, 2, 4, 8, 16)  #302 (line in Coconut source)
    assert V.enumFromN(5, 3) == (5, 6, 7) and V.enumFromStepN(1.0, 0.5, 3) == (1.0, 1.5, 2.0)  #303 (line in Coconut source)
    assert V.enumFromTo(1, 4) == (1, 2, 3, 4) and V.enumFromThenTo(10, 7, 0) == (10, 7, 4, 1)  #304 (line in Coconut source)
    assert V.cons(0, (1,)) == (0, 1) and V.snoc((1,), 2) == (1, 2) and V.append((1,), (2,)) == (1, 2)  #305 (line in Coconut source)
    assert V.concat([(1,), (), (2, 3)]) == (1, 2, 3)  #306 (line in Coconut source)
    assert V.slice(1, 2, v) == (1, 4) and V.init(v) == (0, 1, 4, 9) and V.tail(v) == (1, 4, 9, 16)  #307 (line in Coconut source)
    with pytest.raises(IndexError):  #308 (line in Coconut source)
        V.slice(4, 2, v)  #309 (line in Coconut source)
    assert V.splitAt(2, v) == ((0, 1), (4, 9, 16)) and V.uncons(()) == nothing and V.unsnoc((1, 2)) == Just(((1,), 2))  #310 (line in Coconut source)
    assert V.head(v) == 0 and V.last(v) == 16 and V.length(v) == 5 and not V.null(v)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vector_construction_and_access)  #291 (line in Coconut source)


def test_vector_updates_and_folds() -> None:  #314 (line in Coconut source)
    v = (10, 20, 30)  #315 (line in Coconut source)
    assert V.update(v, [(0, 1), (2, 3), (0, 5)]) == (5, 20, 3)  #316 (line in Coconut source)
    with pytest.raises(IndexError):  #317 (line in Coconut source)
        V.update(v, [(3, 0),])  # NOQA (Data.Vector.update, not dict.update)  #318 (line in Coconut source)
    assert V.accum((_coconut.operator.add), v, [(1, 1), (1, 2), (0, 5)]) == (15, 23, 30)  #319 (line in Coconut source)
    assert V.backpermute(("a", "b", "c"), (2, 0, 2)) == ("c", "a", "c")  #320 (line in Coconut source)
    assert V.imap(lambda i, x: i * x, v) == (0, 20, 60)  #321 (line in Coconut source)
    assert V.izipWith(lambda i, a, b: i + a + b, (1, 1), (2, 2)) == (3, 4)  #322 (line in Coconut source)
    assert V.indexed(("a", "b")) == ((0, "a"), (1, "b"))  #323 (line in Coconut source)
    assert V.ifilter(lambda i, x: i % 2 == 0, (5, 6, 7)) == (5, 7)  #324 (line in Coconut source)
    assert V.mapMaybe(lambda x: Just(x * 2) if x > 1 else nothing, (1, 2, 3)) == (4, 6)  #325 (line in Coconut source)
    assert V.uniq((1, 1, 2, 2, 1)) == (1, 2, 1)  #326 (line in Coconut source)
    assert V.span((_coconut_complex_partial(_coconut.operator.lt, {1: 2}, 2, ())), (1, 2, 1)) == ((1,), (2, 1)) and V.break_((_coconut_complex_partial(_coconut.operator.gt, {1: 1}, 2, ())), (1, 2, 1)) == ((1,), (2, 1))  #327 (line in Coconut source)
    assert (  #328 (line in Coconut source)
        V.find((_coconut_complex_partial(_coconut.operator.gt, {1: 15}, 2, ())), v) == Just(20) and V.findIndex((_coconut_complex_partial(_coconut.operator.gt, {1: 50}, 2, ())), v) == nothing and V.elemIndices(1, (1, 0, 1)) == (0, 2))  #329 (line in Coconut source)
    assert V.foldr(lambda x, acc: [x,] + acc, [], (1, 2)) == [1, 2] and V.foldl(lambda acc, x: acc + [x,], [], (1, 2)) == [  #331 (line in Coconut source)
        1, 2]  #332 (line in Coconut source)
    assert V.ifoldl(lambda acc, i, x: acc + i * x, 0, v) == 80  #334 (line in Coconut source)
    assert V.ifoldr(lambda i, x, acc: acc + [(i, x),], [], ("a", "b")) == [(1, "b"), (0, "a")]  #335 (line in Coconut source)
    assert V.maxIndex((3, 9, 2)) == 1 and V.minIndex((3, 9, 2)) == 2  #336 (line in Coconut source)
    assert V.maximumBy(lambda a, b: compare(len(a), len(b)), ("aa", "b", "cc")) == "aa"  #337 (line in Coconut source)
    assert V.scanl((_coconut.operator.add), 0, (1, 2, 3)) == (0, 1, 3, 6) and V.prescanl((_coconut.operator.add), 0, (1, 2, 3)) == (0, 1, 3)  #338 (line in Coconut source)
    assert V.postscanl((_coconut.operator.add), 0, (1, 2, 3)) == (1, 3, 6) and V.scanr((_coconut.operator.add), 0, (1, 2, 3)) == (6, 5, 3, 0)  #339 (line in Coconut source)
    assert V.scanr1((_coconut.operator.add), (1, 2, 3)) == (6, 5, 3) and V.iscanl(lambda i, acc, x: acc + i * x, 0, (5, 5)) == (0, 0, 5)  #340 (line in Coconut source)
    assert (  #341 (line in Coconut source)
        V.mapM(lambda x: Just(x + 1), (1, 2)) == Just((2, 3))  #342 (line in Coconut source)
        and V.mapM(lambda x: nothing if x > 1 else Just(x), (1, 2)) == nothing)  #343 (line in Coconut source)
    assert V.product((2, 3)) == 6 and V.all((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ())), (1, 2)) and not V.any((_coconut_complex_partial(_coconut.operator.gt, {1: 5}, 2, ())), (1, 2))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vector_updates_and_folds)  #314 (line in Coconut source)


def test_vector_mutable() -> None:  #348 (line in Coconut source)
    def squares(mv):  #349 (line in Coconut source)
        return reduce(lambda io, i: (seqM)(io, MV.write(mv, i, i * i)), range(MV.length(mv)), pure(()))  #350 (line in Coconut source)


    assert V.create((bind)(MV.new(4), (lambda mv: (seqM)(squares(mv), pure(mv))))) == (0, 1, 4, 9)  #352 (line in Coconut source)
    assert V.modify(lambda mv: MV.swap(mv, 0, 2), (1, 2, 3)) == (3, 2, 1)  #353 (line in Coconut source)
    assert V.modify(lambda mv: MV.set(MV.slice(1, 2, mv), 0), (1, 2, 3, 4)) == (1, 0, 0, 4)  #354 (line in Coconut source)

    @_coconut_tco  #356 (line in Coconut source)
    def program() -> T.Any:  #356 (line in Coconut source)
        return _coconut_tail_call_of((bind))(MV.thaw((5, 6, 7)), (lambda mv:  #357 (line in Coconut source)
            (bind)((seqM)(MV.modify(mv, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 0), MV.exchange(mv, 2, 0)), (lambda old:  #358 (line in Coconut source)
            (bind)(MV.readMaybe(mv, 5), (lambda missing:  #359 (line in Coconut source)
            (bind)(MV.foldl((_coconut.operator.add), 0, mv), (lambda total:  #360 (line in Coconut source)
            (fmap)(lambda frozen: (old, missing, total, frozen), MV.freeze(mv))))))))))  #361 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"T": lambda: T})  #356 (line in Coconut source)


    assert runST(program()) == (7, nothing, 12, (6, 6, 0))  #363 (line in Coconut source)

    @_coconut_tco  #365 (line in Coconut source)
    def permutations() -> T.Any:  #365 (line in Coconut source)
        return _coconut_tail_call_of((bind))(MV.thaw((1, 2, 3)), (lambda mv:  #366 (line in Coconut source)
            reduce(lambda io, _: (bind)(io, (lambda acc: (fmap)(lambda v: acc + [v,], (seqM)(MV.nextPermutation(mv), MV.freeze(mv))))), range(5), pure([]))))  #367 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(permutations, None, lambda: {"T": lambda: T})  #365 (line in Coconut source)


    assert runST(permutations()) == [(1, 3, 2), (2, 1, 3), (2, 3, 1), (3, 1, 2), (3, 2, 1)]  #369 (line in Coconut source)
    target_source = runST(  #370 (line in Coconut source)
        (bind)(MV.replicate(2, 0), (lambda t: (bind)(MV.generate(2, (_coconut_complex_partial(_coconut.operator.add, {1: 5}, 2, ()))), (lambda s: (seqM)(MV.copy(t, s), MV.freeze(t)))))))  #371 (line in Coconut source)
    assert target_source == (5, 6)  #373 (line in Coconut source)
    assert V.toList(V.force(V.convert(range(2)))) == [0, 1]  #374 (line in Coconut source)


# Strict and lazy module aliases:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vector_mutable)  #348 (line in Coconut source)


def test_strict_lazy_aliases() -> None:  #380 (line in Coconut source)
    import prelude.Data.Map as M  #381 (line in Coconut source)
    import prelude.Data.Map.Strict as MS  #382 (line in Coconut source)
    import prelude.Data.IntMap.Lazy as IML  #383 (line in Coconut source)
    import prelude.Control.Monad.State.Strict as SS  #384 (line in Coconut source)
    import prelude.Control.Monad.Trans.State.Lazy as TSL  #385 (line in Coconut source)
    import prelude.Control.Monad.Trans.Writer.Strict as TWS  #386 (line in Coconut source)
    import prelude.Control.Monad.Trans.RWS.Strict as TRS  #387 (line in Coconut source)
    import prelude.Control.Monad.RWS.Lazy as RWSL  #388 (line in Coconut source)
    import prelude.Control.Monad.Writer.Lazy as WL  #389 (line in Coconut source)
    import prelude.Data.Text.Lazy as TL  #390 (line in Coconut source)
    import prelude.Data.ByteString.Lazy as BL  #391 (line in Coconut source)

    assert MS.insert is M.insert and MS.__all__ == M.__all__  #393 (line in Coconut source)
    assert IML.fromList([(1, "a"),]) == {1: "a"}  #394 (line in Coconut source)
    assert SS.runState(SS.modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), 1) == ((), 2)  #395 (line in Coconut source)
    assert all((mod.__all__ for mod in (TSL, TWS, TRS, RWSL, WL)))  #396 (line in Coconut source)
    assert TL.toUpper("a") == "A" and BL.length(b"ab") == 2  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_strict_lazy_aliases)  #380 (line in Coconut source)
