#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x85ebe82f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_messagepack.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Data.MessagePack (the msgpack package).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import dataclasses  #5 (line in Coconut source)
import math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from fractions import Fraction  #8 (line in Coconut source)
from random import Random  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import GT  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Ordering  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Binary.Get import runGetOrFail  #24 (line in Coconut source)
from prelude.Data.Binary.Put import runPut  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #26 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.MessagePack")  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Data.MessagePack import *  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Data.Monoid import Sum  #28 (line in Coconut source)
from prelude.tests.helpers import raised  #29 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Rectangle], _coconut.typing.Type[Everything]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Rectangle', 'Everything')  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #32 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('radius',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        radius: float  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #33 (line in Coconut source)

class Rectangle(_coconut_union_Shape, _coconut.NamedTuple("Rectangle", [("width", 'float'), ("height", 'float')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('width', 'height')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        width: float  #35 (line in Coconut source)
        height: float  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height'))  #35 (line in Coconut source)

class Everything(_coconut_union_Shape, _coconut.collections.namedtuple("Everything", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)



if TYPE_CHECKING:  #32 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = Circle | Rectangle | Everything  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Rectangle, Everything)  #32 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #32 (line in Coconut source)
    Shape = _coconut_union_Shape  #32 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Sequence[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __match_args__ = ('first', 'second')  #40 (line in Coconut source)
        def __new__(cls, first: '_coconut_typevar_A_0', second: '_coconut.typing.Sequence[_coconut_typevar_A_0]'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def first(self) -> '_coconut_typevar_A_0':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def second(self) -> '_coconut.typing.Sequence[_coconut_typevar_A_0]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.NamedTuple("Pair", [("first", '_coconut_typevar_A_0'), ("second", '_coconut.typing.Sequence[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class Pair(_coconut_data_fields_Pair[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('first', 'second')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        first: _coconut_typevar_A_0  #40 (line in Coconut source)
        second: _coconut.typing.Sequence[_coconut_typevar_A_0]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #40 (line in Coconut source)


class Only(_coconut.NamedTuple("Only", [("name", 'str')])):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('name',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        name: str  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #43 (line in Coconut source)


@dataclasses.dataclass(frozen=True)  #46 (line in Coconut source)
class Person():  #47 (line in Coconut source)
    name: str  #48 (line in Coconut source)
    age: Maybe[int]  #49 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #49 (line in Coconut source)

class Color(_coconut.NamedTuple("Color", [("red", 'int'), ("green", 'int'), ("blue", 'int')])):  #52 (line in Coconut source)
    """A type that says how it's written."""  #53 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        red: int  #52 (line in Coconut source)
        green: int  #52 (line in Coconut source)
        blue: int  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue,) = _coconut.data_field_getters(3)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

    @_coconut_tco  #54 (line in Coconut source)
    def __toObject__(self) -> Object:  #54 (line in Coconut source)
        return _coconut_tail_call_of(bytes)(self)  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def __fromObject__(obj: Object) -> Maybe[Color]:  #57 (line in Coconut source)
        return _coconut_tail_call_of(fromObject(bytes, obj).__bind__)(  #58 (line in Coconut source)
            lambda bs: Just(Color(*bs)) if len(bs) == 3 else nothing)  #59 (line in Coconut source)


    # From the format's specification:


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue'))  #58 (line in Coconut source)

_known: T.List[(_coconut.typing.Tuple[T.Any, str])] = [  #65 (line in Coconut source)
    ({"compact": True, "schema": 0}, "82a7636f6d70616374c3a6736368656d6100"),  #66 (line in Coconut source)
    (None, "c0"),  #67 (line in Coconut source)
    (False, "c2"),  #68 (line in Coconut source)
    (True, "c3"),  #69 (line in Coconut source)
    (0, "00"),  #70 (line in Coconut source)
    (127, "7f"),  #71 (line in Coconut source)
    (128, "cc80"),  #72 (line in Coconut source)
    (255, "ccff"),  #73 (line in Coconut source)
    (256, "cd0100"),  #74 (line in Coconut source)
    (65535, "cdffff"),  #75 (line in Coconut source)
    (65536, "ce00010000"),  #76 (line in Coconut source)
    (2**32, "cf0000000100000000"),  #77 (line in Coconut source)
    (2**64 - 1, "cfffffffffffffffff"),  #78 (line in Coconut source)
    (-1, "ff"),  #79 (line in Coconut source)
    (-32, "e0"),  #80 (line in Coconut source)
    (-33, "d0df"),  #81 (line in Coconut source)
    (-128, "d080"),  #82 (line in Coconut source)
    (-129, "d1ff7f"),  #83 (line in Coconut source)
    (-32769, "d2ffff7fff"),  #84 (line in Coconut source)
    (-2**31 - 1, "d3ffffffff7fffffff"),  #85 (line in Coconut source)
    (-2**63, "d38000000000000000"),  #86 (line in Coconut source)
    (1.5, "cb3ff8000000000000"),  #87 (line in Coconut source)
    ("", "a0"),  #88 (line in Coconut source)
    ("é", "a2c3a9"),  #89 (line in Coconut source)
    ("a" * 32, "d920" + "61" * 32),  #90 (line in Coconut source)
    ("a" * 256, "da0100" + "61" * 256),  #91 (line in Coconut source)
    ("a" * 65536, "db00010000" + "61" * 65536),  #92 (line in Coconut source)
    (b"\1", "c40101"),  #93 (line in Coconut source)
    (bytes(256), "c50100" + "00" * 256),  #94 (line in Coconut source)
    (bytes(65536), "c600010000" + "00" * 65536),  #95 (line in Coconut source)
    ([1, [2,]], "92019102"),  #96 (line in Coconut source)
    ([0,] * 16, "dc0010" + "00" * 16),  #97 (line in Coconut source)
    ({i: 0 for i in range(16)}, "de0010" + "".join([f"{_coconut_comp_i:02x}00" for _coconut_comp_i in range(16)])),  #98 (line in Coconut source)
    (ObjectExt(5, b"\1"), "d40501"),  #99 (line in Coconut source)
    (ObjectExt(5, bytes(16)), "d805" + "00" * 16),  #100 (line in Coconut source)
    (ObjectExt(255, b"\1\2\3"), "c703ff010203"),  #101 (line in Coconut source)
    (ObjectExt(1, bytes(256)), "c8010001" + "00" * 256)]  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


def test_known_bytes() -> None:  #106 (line in Coconut source)
    assert [pack(x).hex() for x, _ in _known] == [raw for _, raw in _known]  #107 (line in Coconut source)
    assert [unpack(T.Any, bytes.fromhex(raw)) for _, raw in _known] == [  #108 (line in Coconut source)
        Just(x) for x, _ in _known]  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_known_bytes)  #106 (line in Coconut source)


def test_other_ways_to_write_the_same() -> None:  #113 (line in Coconut source)
    raws = [  #114 (line in Coconut source)
        "cc01",  #115 (line in Coconut source)
        "cd0001",  #116 (line in Coconut source)
        "ce00000001",  #117 (line in Coconut source)
        "cf0000000000000001",  #118 (line in Coconut source)
        "d001",  #119 (line in Coconut source)
        "d30000000000000001"]  #120 (line in Coconut source)
    assert [unpack(int, bytes.fromhex(raw)) for raw in raws] == [Just(1),] * 6  #122 (line in Coconut source)
    assert unpack(float, bytes.fromhex("ca3fc00000")) == Just(1.5)  #123 (line in Coconut source)
    assert unpack(str, bytes.fromhex("d90161")) == Just("a")  #124 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #125 (line in Coconut source)
    assert unpack(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0], bytes.fromhex("dc000101")) == Just([1,])  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_ways_to_write_the_same)  #113 (line in Coconut source)


_coconut_type_expr_1 = lambda: not TYPE_CHECKING and Maybe[int]  #128 (line in Coconut source)
_coconut_type_expr_2 = lambda: not TYPE_CHECKING and Maybe[int]  #128 (line in Coconut source)
_coconut_type_expr_3 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int,  #128 (line in Coconut source)
        str, bool])  #136 (line in Coconut source)
_coconut_type_expr_4 = lambda: not TYPE_CHECKING and T.List[(_coconut.typing.Tuple[str, float])]  #128 (line in Coconut source)
_coconut_type_expr_5 = lambda: not TYPE_CHECKING and T.Tuple[int, ...]  #128 (line in Coconut source)
_coconut_type_expr_6 = lambda: not TYPE_CHECKING and T.Dict[(_coconut.typing.Tuple[int, int]), str]  #128 (line in Coconut source)
_coconut_type_expr_7 = lambda: not TYPE_CHECKING and T.FrozenSet[int]  #128 (line in Coconut source)
_coconut_type_expr_8 = lambda: not TYPE_CHECKING and NonEmpty[int]  #128 (line in Coconut source)
_coconut_type_expr_9 = lambda: not TYPE_CHECKING and Assoc[T.List[(_coconut.typing.Tuple[str, int])]]  #128 (line in Coconut source)
_coconut_type_expr_10 = lambda: not TYPE_CHECKING and Assoc[T.Dict[str, int]]  #128 (line in Coconut source)
_coconut_type_expr_11 = lambda: not TYPE_CHECKING and Sum[int]  #128 (line in Coconut source)
_coconut_type_expr_12 = lambda: not TYPE_CHECKING and Either[str, int]  #128 (line in Coconut source)
_coconut_type_expr_13 = lambda: not TYPE_CHECKING and Either[str, int]  #128 (line in Coconut source)
_coconut_type_expr_14 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #128 (line in Coconut source)
_coconut_type_expr_15 = lambda: not TYPE_CHECKING and Pair[int]  #128 (line in Coconut source)
_coconut_type_expr_16 = lambda: not TYPE_CHECKING and Pair[Shape]  #128 (line in Coconut source)
_coconut_type_expr_17 = lambda: not TYPE_CHECKING and T.List[Person]  #128 (line in Coconut source)
@pytest.mark.parametrize(  #128 (line in Coconut source)
    "tp, x", [  #129 (line in Coconut source)
        (int, 3),  #131 (line in Coconut source)
        (Unit, ()),  #132 (line in Coconut source)
        (float, 0.1),  #133 (line in Coconut source)
        (_coconut.Annotated['Maybe[int]', _coconut_type_expr_1], nothing),  #134 (line in Coconut source)
        (_coconut.Annotated['Maybe[int]', _coconut_type_expr_2], Just(3)),  #135 (line in Coconut source)
        (_coconut.Annotated['(_coconut.tuple[int, str, bool])', _coconut_type_expr_3], (1, "a", True)),  #136 (line in Coconut source)
        (_coconut.Annotated['T.List[(_coconut.tuple[str, float])]', _coconut_type_expr_4], [("a", 1.0), ("b", 2.0)]),  #137 (line in Coconut source)
        (_coconut.Annotated['T.Tuple[int, ...]', _coconut_type_expr_5], (1, 2, 3)), (_coconut.Annotated['T.Dict[(_coconut.tuple[int, int]), str]', _coconut_type_expr_6],  #138 (line in Coconut source)
        _coconut_frozendict({(1, 2): "a", (3, 4): "b"})),  #139 (line in Coconut source)
        (_coconut.Annotated['T.FrozenSet[int]', _coconut_type_expr_7], frozenset({1, 2})),  #140 (line in Coconut source)
        (_coconut.Annotated['NonEmpty[int]', _coconut_type_expr_8], NonEmpty(1, [2,])), (_coconut.Annotated['Assoc[T.List[(_coconut.tuple[str, int])]]', _coconut_type_expr_9]  #141 (line in Coconut source)
        , Assoc([("b", 1), ("a", 2), ("b", 3)])),  #142 (line in Coconut source)
        (_coconut.Annotated['Assoc[T.Dict[str, int]]', _coconut_type_expr_10], Assoc(_coconut_frozendict({"a": 1}))),  #143 (line in Coconut source)
        (Fraction, Fraction(1, 3)),  #144 (line in Coconut source)
        (_coconut.Annotated['Sum[int]', _coconut_type_expr_11], Sum(3)),  #145 (line in Coconut source)
        (_coconut.Annotated['Either[str, int]', _coconut_type_expr_12], Left("a")),  #146 (line in Coconut source)
        (_coconut.Annotated['Either[str, int]', _coconut_type_expr_13], Right(1)),  #147 (line in Coconut source)
        (_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_14], "a"),  #148 (line in Coconut source)
        (Ordering, GT()),  #149 (line in Coconut source)
        (Shape, Circle(1.5)),  #150 (line in Coconut source)
        (Shape, Rectangle(1.0, 2.0)),  #151 (line in Coconut source)
        (Shape, Everything()),  #152 (line in Coconut source)
        (_coconut.Annotated['Pair[int]', _coconut_type_expr_15], Pair(1, [2, 3])),  #153 (line in Coconut source)
        (_coconut.Annotated['Pair[Shape]', _coconut_type_expr_16], Pair(Everything(), [Circle(1.0),])),  #154 (line in Coconut source)
        (Only, Only("a")),  #155 (line in Coconut source)
        (Person, Person("a", Just(3))),  #156 (line in Coconut source)
        (_coconut.Annotated['T.List[Person]', _coconut_type_expr_17], [Person("a", nothing),]),  #157 (line in Coconut source)
        (Color, Color(1, 2, 3))])  #158 (line in Coconut source)
@_coconut_lazy_annotated  #161 (line in Coconut source)
def test_there_and_back(tp: T.Any, x: T.Any) -> None:  #161 (line in Coconut source)
    assert unpack(tp, pack(x)) == Just(x)  #162 (line in Coconut source)



def test_how_types_are_written() -> None:  #165 (line in Coconut source)
    values = [  #166 (line in Coconut source)
        Circle(1.5),  #167 (line in Coconut source)
        Rectangle(1.0, 2.0),  #168 (line in Coconut source)
        Everything(),  #169 (line in Coconut source)
        Only("a"),  #170 (line in Coconut source)
        Person("a", Just(3)),  #171 (line in Coconut source)
        Color(1, 2, 3)]  #172 (line in Coconut source)
    assert list(map(toObject, values)) == [  #174 (line in Coconut source)
        [0, 1.5], [1, [1.0, 2.0]], 2, "a", ["a", 3], b"\1\2\3"]  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_how_types_are_written)  #165 (line in Coconut source)


def test_what_is_something_else() -> None:  #179 (line in Coconut source)
    _coconut_type_expr_18 = lambda: not TYPE_CHECKING and T.List[int]  #180 (line in Coconut source)
    _coconut_type_expr_19 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int])  #180 (line in Coconut source)
    _coconut_type_expr_20 = lambda: not TYPE_CHECKING and NonEmpty[int]  #180 (line in Coconut source)
    _coconut_type_expr_21 = lambda: not TYPE_CHECKING and T.Dict[str, int]  #180 (line in Coconut source)
    _coconut_type_expr_22 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #180 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = [  #180 (line in Coconut source)
        (int, "a"),  #181 (line in Coconut source)
        (int, True),  #182 (line in Coconut source)
        (int, 1.0),  #183 (line in Coconut source)
        (float, True),  #184 (line in Coconut source)
        (str, b"a"),  #185 (line in Coconut source)
        (_coconut.Annotated['T.List[int]', _coconut_type_expr_18], [1, "a"]),  #186 (line in Coconut source)
        (_coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_19], [1,]),  #187 (line in Coconut source)
        (Unit, []),  #188 (line in Coconut source)
        (_coconut.Annotated['NonEmpty[int]', _coconut_type_expr_20], []),  #189 (line in Coconut source)
        (Fraction, [1, 0]),  #190 (line in Coconut source)
        (Shape, 0),  #191 (line in Coconut source)
        (Shape, 3),  #192 (line in Coconut source)
        (Shape, -1),  #193 (line in Coconut source)
        (Shape, [2, None]),  #194 (line in Coconut source)
        (Shape, [1, [1.0,]]),  #195 (line in Coconut source)
        (Shape, "a"),  #196 (line in Coconut source)
        (_coconut.Annotated['T.Dict[str, int]', _coconut_type_expr_21], {1: 1}),  #197 (line in Coconut source)
        (Color, b"\1\2"),  #198 (line in Coconut source)
        (_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_22], 1.5)]  #199 (line in Coconut source)
    assert [fromObject(tp, obj) for tp, obj in cases] == [nothing,] * len(cases)  #201 (line in Coconut source)
    assert fromObject(float, 1) == Just(1.0)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_something_else)  #179 (line in Coconut source)


def test_bytes_that_are_wrong() -> None:  #205 (line in Coconut source)
    raws = ["", "c1", "a261", "a1ff", "9201", "8101", "cc", "0000", "d405", "dc0002"]  #206 (line in Coconut source)
    assert [unpack(T.Any, bytes.fromhex(raw)) for raw in raws] == [nothing,] * 10  #207 (line in Coconut source)
    # (which mustn't take long)
    assert unpack(T.Any, b"\xdd\xff\xff\xff\xff\0") == nothing  #209 (line in Coconut source)
    rng = Random(1)  #210 (line in Coconut source)
    assert all(  #211 (line in Coconut source)
        ((isinstance)(unpack(T.Any, rng.randbytes(30)), (Just, type(nothing)))  #212 (line in Coconut source)
        for _ in range(300)))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytes_that_are_wrong)  #205 (line in Coconut source)


def test_what_cannot_be_written() -> None:  #217 (line in Coconut source)
    assert (isinstance)(raised(lambda: pack(2**64)), OverflowError)  #218 (line in Coconut source)
    assert (isinstance)(raised(lambda: pack(-2**63 - 1)), OverflowError)  #219 (line in Coconut source)
    assert (isinstance)(raised(lambda: pack(object())), TypeError)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_cannot_be_written)  #217 (line in Coconut source)


def test_deep_values() -> None:  #223 (line in Coconut source)
    # (writing takes some of the stack for each level, but reading doesn't)
    raw = b"\x91" * 50 + b"\0"  #225 (line in Coconut source)
    obj: T.Any = unpack(T.Any, raw)  #226 (line in Coconut source)
    assert runPut(putObject(obj.x)) == raw  #227 (line in Coconut source)
    assert (isinstance)(unpack(T.Any, b"\x91" * 3000 + b"\0"), Just)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deep_values)  #223 (line in Coconut source)


def test_parts() -> None:  #231 (line in Coconut source)
    def there_and_back(put: T.Any, get: T.Any) -> T.Any:  #232 (line in Coconut source)
        _coconut_case_match_to_0 = runGetOrFail(get, runPut(put))  #233 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #234 (line in Coconut source)
        if TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #234 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #234 (line in Coconut source)
            x = _coconut.unmatched  #234 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #234 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #234 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #234 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3) and (_coconut_match_temp_1[0] == b""):  #234 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[2]  #234 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #234 (line in Coconut source)
        if _coconut_case_match_check_0:  #234 (line in Coconut source)
            x = _coconut_match_set_name_x  #234 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #234 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((b"", _, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #234 (line in Coconut source)
            return x  #234 (line in Coconut source)
        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #235 (line in Coconut source)
        x = _coconut_case_match_to_0  #235 (line in Coconut source)
        return x  #235 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(there_and_back, None, lambda: {"T": lambda: T})  #232 (line in Coconut source)


    assert there_and_back(putFloat(1.5), getFloat) == 1.5  #237 (line in Coconut source)
    assert math.isnan(there_and_back(putDouble(math.nan), getDouble))  #238 (line in Coconut source)
    assert there_and_back(putArray(putStr, ["a", "b"]), getArray(getStr)) == ["a", "b"]  #239 (line in Coconut source)
    assert there_and_back(  #240 (line in Coconut source)
        putMap(putInt, putBool, [(1, True), (1, False)]), getMap(getInt, getBool)  #241 (line in Coconut source)
        ) == [(1, True), (1, False)]  #242 (line in Coconut source)
    assert there_and_back(putExt(3, b"abc"), getExt) == (3, b"abc")  #243 (line in Coconut source)
    assert there_and_back(putNil, getNil) == ()  #244 (line in Coconut source)
    assert there_and_back(putBin(b"a"), getBin) == b"a"  #245 (line in Coconut source)
    assert there_and_back(putInt64(-5), getInt64) == -5  #246 (line in Coconut source)
    assert there_and_back(putWord(5), getWord) == 5  #247 (line in Coconut source)
    assert (isinstance)(there_and_back(putInt(-5), getWord64), Left)  #248 (line in Coconut source)
    assert (isinstance)(there_and_back(putWord64(2**63), getInt64), Left)  #249 (line in Coconut source)
    assert (  #250 (line in Coconut source)
        there_and_back(putStr("a"), getInt).x[2]  #251 (line in Coconut source)
        == "expected an integer, but got the tag 0xa1")  #252 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #231 (line in Coconut source)
