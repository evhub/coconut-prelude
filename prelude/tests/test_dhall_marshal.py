#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe771992d

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_dhall_marshal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Dhall's conversions to and from values, JSON, and YAML."""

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



import datetime  #3 (line in Coconut source)
import enum  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import Either  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import liftA2  #9 (line in Coconut source)
from prelude import mappend  #9 (line in Coconut source)
from prelude import Maybe  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #10 (line in Coconut source)
from prelude.Data.Aeson import encode  #10 (line in Coconut source)
from prelude.Data.Aeson import Null  #10 (line in Coconut source)
from prelude.Data.Aeson import Value  #10 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #11 (line in Coconut source)
from prelude.Data.Word import Word8  #12 (line in Coconut source)
from prelude.Dhall import auto  #13 (line in Coconut source)
from prelude.Dhall import constructor  #13 (line in Coconut source)
from prelude.Dhall import defaultInputSettings  #13 (line in Coconut source)
from prelude.Dhall import encodeConstructor  #13 (line in Coconut source)
from prelude.Dhall import encodeField  #13 (line in Coconut source)
from prelude.Dhall import ExtractErrors  #13 (line in Coconut source)
from prelude.Dhall import field  #13 (line in Coconut source)
from prelude.Dhall import fromExpr  #13 (line in Coconut source)
from prelude.Dhall import input_  #13 (line in Coconut source)
from prelude.Dhall import inputExpr  #13 (line in Coconut source)
from prelude.Dhall import inputFile  #13 (line in Coconut source)
from prelude.Dhall import inputWithSettings  #13 (line in Coconut source)
from prelude.Dhall import natural  #13 (line in Coconut source)
from prelude.Dhall import rawInput  #13 (line in Coconut source)
from prelude.Dhall import record  #13 (line in Coconut source)
from prelude.Dhall import recordEncoder  #13 (line in Coconut source)
from prelude.Dhall import strictText  #13 (line in Coconut source)
from prelude.Dhall import toDhall  #13 (line in Coconut source)
from prelude.Dhall import union_  #13 (line in Coconut source)
from prelude.Dhall import unionEncoder  #13 (line in Coconut source)
from prelude.Dhall import unit  #13 (line in Coconut source)
from prelude.Dhall import _coconut_op_U3e_U2a_U3c  #36 (line in Coconut source)
from prelude.Dhall import _coconut_op_U3e_U7c_U3c  #36 (line in Coconut source)
from prelude.Dhall.Core import pretty  #37 (line in Coconut source)
from prelude.Dhall.Core import throws  #37 (line in Coconut source)
from prelude.Dhall.Import import MissingImports  #38 (line in Coconut source)
import prelude.Dhall.JSON as J  #39 (line in Coconut source)
import prelude.Dhall.JSONToDhall as F  #40 (line in Coconut source)
import prelude.Dhall.Marshal.Decode as D  #41 (line in Coconut source)
from prelude.Dhall.Marshal.Encode import genericToDhallWith  #42 (line in Coconut source)
from prelude.Dhall.Parser import exprFromText  #43 (line in Coconut source)
from prelude.Dhall.Parser import ParseError  #43 (line in Coconut source)
from prelude.Dhall.Syntax import denote  #44 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #44 (line in Coconut source)
from prelude.Dhall.TypeCheck import TypeError_  #45 (line in Coconut source)
from prelude.Dhall.Yaml import dhallFromYaml  #46 (line in Coconut source)
from prelude.Dhall.Yaml import dhallToYaml  #46 (line in Coconut source)
from prelude.Dhall.Yaml import Options  #46 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #47 (line in Coconut source)
from prelude.tests.helpers import raised  #48 (line in Coconut source)


class Server(_coconut.typing.NamedTuple("Server", [("host", 'str'), ("port", 'int'), ("tags", 'list[str]')])):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('host', 'port', 'tags')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        host: str  #51 (line in Coconut source)
        port: int  #51 (line in Coconut source)
        tags: list[str]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port, tags,) = _coconut.data_field_getters(3)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port', 'tags'))  #51 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    if TYPE_CHECKING:  #54 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Square], _coconut.typing.Type[Dot]], ...]]'  #54 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Square', 'Dot')  #54 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #54 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.typing.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('radius',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        radius: float  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #55 (line in Coconut source)
class Square(_coconut_union_Shape, _coconut.typing.NamedTuple("Square", [("side", 'float')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('side',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        side: float  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (side,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('side',))  #56 (line in Coconut source)
class Dot(_coconut_union_Shape, _coconut.collections.namedtuple("Dot", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)



if TYPE_CHECKING:  #54 (line in Coconut source)
    Shape = Circle | Square | Dot  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Square, Dot)  #54 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #54 (line in Coconut source)
    Shape = _coconut_union_Shape  #54 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)
class _coconut_union_Tree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any]], ...]]'  #60 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tree[_coconut.typing.Any]]]'  #60 (line in Coconut source)
    else:  #60 (line in Coconut source)
        _coconut_union_variants = ('Leaf', 'Node')  #60 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Tree'))(_coconut_union_Tree)  #60 (line in Coconut source)
class Leaf(_coconut_union_Tree[_coconut_typevar_A_0], _coconut.collections.namedtuple("Leaf", ()), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ()  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.Tuple['Tree[_coconut_typevar_A_0]', '_coconut_typevar_A_0', 'Tree[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __match_args__ = ('left', 'value', 'right')  #62 (line in Coconut source)
        def __new__(cls, left: 'Tree[_coconut_typevar_A_0]', value: '_coconut_typevar_A_0', right: 'Tree[_coconut_typevar_A_0]'):  #62 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def left(self) -> 'Tree[_coconut_typevar_A_0]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
        @_coconut.property  #62 (line in Coconut source)
        def right(self) -> 'Tree[_coconut_typevar_A_0]':  #62 (line in Coconut source)
            raise _coconut.NotImplementedError()  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.typing.NamedTuple("Node", [("left", 'Tree[_coconut_typevar_A_0]'), ("value", '_coconut_typevar_A_0'), ("right", 'Tree[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #62 (line in Coconut source)
        __slots__ = ()  #62 (line in Coconut source)
class Node(_coconut_union_Tree[_coconut_typevar_A_0], _coconut_data_fields_Node[_coconut_typevar_A_0], _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('left', 'value', 'right')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        left: Tree[_coconut_typevar_A_0]  #62 (line in Coconut source)
        value: _coconut_typevar_A_0  #62 (line in Coconut source)
        right: Tree[_coconut_typevar_A_0]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, value, right,) = _coconut.data_field_getters(3)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'value', 'right'))  #62 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    Tree = _coconut.typing.Union[Leaf[_coconut_typevar_A_0], Node[_coconut_typevar_A_0]]  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _coconut_union_Tree.__union_variants__ = (Leaf, Node)  #60 (line in Coconut source)
    _coconut_union_Tree.__union__ = _coconut_union_Tree  #60 (line in Coconut source)
    Tree = _coconut_union_Tree  #60 (line in Coconut source)

class Rose(_coconut.typing.NamedTuple("Rose", [("value", 'int'), ("children", 'list[Rose]')])):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('value', 'children')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        value: int  #65 (line in Coconut source)
        children: list[Rose]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, children,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'children'))  #65 (line in Coconut source)


class Color(enum.Enum):  #68 (line in Coconut source)
    RED = 1  #69 (line in Coconut source)
    BLUE = 2  #70 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, str])')  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, str])', _coconut.globals())  #73 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    Endo = _coconut.TypeAliasType("Endo", '_coconut.typing.Callable[[int], int]')  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    Endo = _coconut_type_alias('Endo', '_coconut.typing.Callable[[int], int]', _coconut.globals())  #74 (line in Coconut source)



@_coconut_tco  #77 (line in Coconut source)
def read(tp: T.Any, text: str) -> T.Any:  #77 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(input_(tp, text))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def expr(text: str) -> Expr:  #80 (line in Coconut source)
    return _coconut_tail_call_of(denote)(throws(exprFromText("(input)", text)))  #80 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expr)  #80 (line in Coconut source)


@pytest.mark.parametrize("tp, text, expected", [  #86 (line in Coconut source)
    (int, "2 + 2", 4),  #87 (line in Coconut source)
    (int, "-3", -3),  #88 (line in Coconut source)
    (Word8, "200", Word8(200)),  #89 (line in Coconut source)
    (float, "1.5", 1.5),  #90 (line in Coconut source)
    (Maybe[int], "Some 1", Just(1)),  #91 (line in Coconut source)
    (Maybe[int], "None Natural", nothing),  #92 (line in Coconut source)
    (Pair, '{ _1 = 1, _2 = "b" }', (1, "b")),  #93 (line in Coconut source)
    (T.Mapping[str, int], "toMap { a = 1 }", {"a": 1}),  #94 (line in Coconut source)
    (Either[int, str], "< Left : Natural | Right : Text >.Left 3", Left(3)),  #95 (line in Coconut source)
    (NonEmpty[int], "[ 1, 2 ]", NonEmpty(1, [2,])),  #96 (line in Coconut source)
    (Color, "< RED | BLUE >.BLUE", Color.BLUE),  #97 (line in Coconut source)
    (Server, '{ host = "a", port = 80, tags = [ "x" ] }', Server("a", 80, ["x",])),  #98 (line in Coconut source)
    (Shape, "< Circle : { radius : Double } | Dot | Square : { side : Double } >.Dot", Dot()),  #99 (line in Coconut source)
    (datetime.date, "2020-01-02", datetime.date(2020, 1, 2)),  #100 (line in Coconut source)
    (datetime.datetime, "2020-01-02T03:04:05.25", datetime.datetime(2020, 1, 2, 3, 4, 5, 250000))])  #101 (line in Coconut source)
def test_input(tp: T.Any, text: str, expected: T.Any) -> None:  #103 (line in Coconut source)
    assert read(tp, text) == expected  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_input)  #86 (line in Coconut source)


def test_input_functions() -> None:  #107 (line in Coconut source)
    assert read(Endo, r"\(x : Natural) -> x + 1")(4) == 5  #108 (line in Coconut source)
    assert read(Endo, "Integer/negate")(4) == -4  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_input_functions)  #107 (line in Coconut source)


def test_input_recursive() -> None:  #112 (line in Coconut source)
    assert read(Rose, r"""
        \(R : Type) -> \(make : { children : List R, value : Natural } -> R) ->
          make { value = 1, children = [ make { value = 2, children = [] : List R } ] }
    """) == Rose(1, [Rose(2, []),])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_input_recursive)  #112 (line in Coconut source)


def test_input_dynamic() -> None:  #119 (line in Coconut source)
    assert read(T.Any, '{ a = [ 1, 2 ], b = Some "x", c = None Bool, d = < A | B >.A }') == {  #120 (line in Coconut source)
        "a": [1, 2], "b": "x", "c": None, "d": "A"}  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_input_dynamic)  #119 (line in Coconut source)


@pytest.mark.parametrize("tp, text, error", [  #125 (line in Coconut source)
    (int, "1 +", ParseError),  #126 (line in Coconut source)
    (int, "1 + True", TypeError_),  #127 (line in Coconut source)
    (int, "./nothing.dhall", MissingImports),  #128 (line in Coconut source)
    (str, "1", TypeError_),  #129 (line in Coconut source)
    (Server, '{ host = "a", port = 80 }', TypeError_),  #130 (line in Coconut source)
    (Word8, "300", ExtractErrors),  #131 (line in Coconut source)
    (NonEmpty[int], "[] : List Natural", ExtractErrors)])  #132 (line in Coconut source)
def test_input_errors(tp: T.Any, text: str, error: T.Any) -> None:  #134 (line in Coconut source)
    assert (isinstance)(raised(lambda: read(tp, text)), error)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_input_errors)  #125 (line in Coconut source)


def test_input_file_and_settings(tmp_path) -> None:  #138 (line in Coconut source)
    (tmp_path / "port.dhall").write_text("80")  #139 (line in Coconut source)
    (tmp_path / "server.dhall").write_text('{ host = "a", port = ./port.dhall, tags = [] : List Text }')  #140 (line in Coconut source)
    assert unIO(inputFile(Server, str(tmp_path / "server.dhall"))) == Server("a", 80, [])  #141 (line in Coconut source)
    settings = defaultInputSettings._replace(rootDirectory=str(tmp_path), substitutions={"Port": expr("Natural")})  #142 (line in Coconut source)
    assert unIO(inputWithSettings(settings, int, "./port.dhall : Port")) == 80  #143 (line in Coconut source)
    assert (  #144 (line in Coconut source)
        (isinstance)(  #146 (line in Coconut source)
        raised(lambda: unIO(inputWithSettings(settings._replace(imports=False), int, "./port.dhall"))),  #145 (line in Coconut source)
        MissingImports))  #146 (line in Coconut source)
    assert unIO(inputExpr("1 + 1")) == expr("2")  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_input_file_and_settings)  #138 (line in Coconut source)


def test_decoders() -> None:  #151 (line in Coconut source)
    server = record(liftA2(lambda h, p: (h, p), field("host", strictText), field("port", natural)))  #152 (line in Coconut source)
    assert read(server, '{ host = "x", port = 1 }') == ("x", 1)  #153 (line in Coconut source)
    named = union_((mappend)(constructor("Name", strictText), constructor("Nobody", unit)))  # type: ignore  #154 (line in Coconut source)
    assert read(named, '< Name : Text | Nobody >.Name "x"') == "x"  #155 (line in Coconut source)
    assert read(D.list_(D.maybe_(D.bool_)), "[ Some True, None Bool ]") == [Just(True), nothing]  #156 (line in Coconut source)
    assert rawInput(auto(int), expr("1 + 1")) == 2  #157 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decoders)  #151 (line in Coconut source)


@pytest.mark.parametrize("tp, x", [  #163 (line in Coconut source)
    (Server, Server("h", 1, [])),  #164 (line in Coconut source)
    (Shape, Square(1.5)),  #165 (line in Coconut source)
    (Shape, Dot()),  #166 (line in Coconut source)
    (Tree[int], Node(Leaf(), 3, Node(Leaf(), 4, Leaf()))),  #167 (line in Coconut source)
    (Rose, Rose(1, [Rose(2, []),])),  #168 (line in Coconut source)
    (T.Mapping[str, Maybe[Natural]], {"a": Just(Natural(1)), "b": nothing}),  #169 (line in Coconut source)
    (Color, Color.RED),  #170 (line in Coconut source)
    (datetime.datetime, datetime.datetime(2020, 1, 2, 3, 4, 5, tzinfo=datetime.timezone.utc)),  #171 (line in Coconut source)
    (Either[int, str], Right("a")),  #172 (line in Coconut source)
    (T.Tuple[int, ...], (1, 2)),  #173 (line in Coconut source)
    (T.FrozenSet[str], frozenset(["a",])),  #174 (line in Coconut source)
    (Pair, (1, "a")),  #175 (line in Coconut source)
    (Word8, Word8(3)),  #176 (line in Coconut source)
    (bytes, b"ab")])  #177 (line in Coconut source)
def test_round_trip(tp: T.Any, x: T.Any) -> None:  #179 (line in Coconut source)
    assert unIO(fromExpr(tp, toDhall(tp, x))) == x  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_round_trip)  #163 (line in Coconut source)


def test_to_dhall() -> None:  #183 (line in Coconut source)
    assert pretty(toDhall(Server, Server("h", 1, ["a",]))) == '{ host = "h", port = +1, tags = [ "a" ] }'  #184 (line in Coconut source)
    assert pretty(toDhall(Color, Color.RED)) == "< RED | BLUE >.RED"  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_to_dhall)  #183 (line in Coconut source)


def test_encoders() -> None:  #188 (line in Coconut source)
    server = recordEncoder((_coconut_op_U3e_U2a_U3c)(encodeField(str, "host"), encodeField(Natural, "port")))  #189 (line in Coconut source)
    assert pretty(server.embed(("a", 1))) == '{ host = "a", port = 1 }'  #190 (line in Coconut source)
    assert pretty(server.declared) == "{ host : Text, port : Natural }"  #191 (line in Coconut source)
    named = unionEncoder((_coconut_op_U3e_U7c_U3c)(encodeConstructor(str, "Name"), encodeConstructor(T.Tuple[()], "Nobody")))  #192 (line in Coconut source)
    assert pretty(named.embed(Left("a"))) == '< Name : Text | Nobody >.Name "a"'  #193 (line in Coconut source)
    assert pretty(named.embed(Right(()))) == "< Name : Text | Nobody >.Nobody"  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encoders)  #188 (line in Coconut source)


def test_options() -> None:  #197 (line in Coconut source)
    options = D.defaultInterpretOptions._replace(fieldModifier=(lambda name: "server_" + name))  #198 (line in Coconut source)
    assert pretty(genericToDhallWith(options, Server).embed(Server("h", 1, ["a",]))).startswith("{ server_host =")  #199 (line in Coconut source)
    assert (  #200 (line in Coconut source)
        unIO(  #201 (line in Coconut source)
            input_(D.genericAutoWith(options, Server), '{ server_host = "h", server_port = 1, server_tags = [ "a" ] }'))  #202 (line in Coconut source)
        == Server("h", 1, ["a",]))  #204 (line in Coconut source)


# JSON:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #197 (line in Coconut source)


def value(text: str) -> T.Any:  #211 (line in Coconut source)
    return eitherDecode(Value, text).x  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(value)  #211 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #214 (line in Coconut source)
    ('{ a = 1, b = [ True ], c = Some -1.5, d = None Bool }', '{"a": 1, "b": [true], "c": -1.5, "d": null}'),  #215 (line in Coconut source)
    ("toMap { a = 1 }", '{"a": 1}'),  #216 (line in Coconut source)
    ("[ < A : Natural | B >.A 1, < A : Natural | B >.B ]", '[1, "B"]'),  #217 (line in Coconut source)
    ("[] : List { mapKey : Text, mapValue : Bool }", "{}"),  #218 (line in Coconut source)
    ("{ day = 2020-01-02, at = 2020-01-02T03:04:05Z }", '{"day": "2020-01-02", "at": "2020-01-02T03:04:05+00:00"}'),  #219 (line in Coconut source)
    ('''let Shape = < Circle : { radius : Natural } | Dot >
        let Way = < Inline | Nested : Text >
        in  { a = { field = "type", nesting = Way.Inline, contents = Shape.Circle { radius = 1 } }
            , b = { field = "type", nesting = Way.Nested "is", contents = Shape.Dot }
            }''', '{"a": {"type": "Circle", "radius": 1}, "b": {"type": "Dot", "is": null}}'),  #224 (line in Coconut source)
    ('''\\(JSON : Type) ->
        \\(json : { array : List JSON -> JSON, bool : Bool -> JSON, double : Double -> JSON, integer : Integer -> JSON
                 , null : JSON, object : List { mapKey : Text, mapValue : JSON } -> JSON, string : Text -> JSON }) ->
          json.object [ { mapKey = "x", mapValue = json.array [ json.null, json.integer +2 ] } ]''', '{"x": [null, 2]}')])  #228 (line in Coconut source)
def test_to_json(text: str, expected: str) -> None:  #230 (line in Coconut source)
    assert unIO(J.codeToValue(text)) == value(expected)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_to_json)  #214 (line in Coconut source)


def test_to_json_options() -> None:  #234 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(J.codeToValue("Natural"))), J.CompileError)  #235 (line in Coconut source)
    assert "λ(x : Bool) → x" in str(raised(lambda: unIO(J.codeToValue(r"\(x : Bool) -> x"))))  #236 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(J.codeToValue("Infinity"))), J.CompileError)  #237 (line in Coconut source)
    assert unIO(J.codeToValue("[ NaN, -Infinity ]", mode=J.ApproximateWithinJSON())) == value(  #238 (line in Coconut source)
        "[null, -1.7976931348623157e308]")  #239 (line in Coconut source)
    assert unIO(J.codeToValue("toMap { a = 1 }", J.NoConversion())) == value('[{"mapKey": "a", "mapValue": 1}]')  #241 (line in Coconut source)
    assert J.omitNull(value('{"a": null, "b": {}}')) == value('{"b": {}}')  #242 (line in Coconut source)
    assert J.omitEmpty(value('{"a": null, "b": {"c": [[]]}}')) == Null()  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_to_json_options)  #234 (line in Coconut source)


@pytest.mark.parametrize("schema, text, expected", [  #246 (line in Coconut source)
    ("{ a : Natural, b : Optional Bool }", '{"a": 1, "c": 2}', "{ a = 1, b = None Bool }"),  #247 (line in Coconut source)
    ("{ a : Double, b : List Integer }", '{"a": 1, "b": [-1]}', "{ a = 1.0, b = [ -1 ] }"),  #248 (line in Coconut source)
    ("List { mapKey : Text, mapValue : Natural }", '{"x": 1}', "toMap { x = 1 }"),  #249 (line in Coconut source)
    ("{ x : Natural }", '[{"key": "x", "value": 1}]', "{ x = 1 }"),  #250 (line in Coconut source)
    ("< A : Natural | B : Text >", '"x"', '< A : Natural | B : Text >.B "x"'),  #251 (line in Coconut source)
    ("< Off | On >", '"Off"', "< Off | On >.Off")])  #252 (line in Coconut source)
def test_from_json(schema: str, text: str, expected: str) -> None:  #254 (line in Coconut source)
    assert pretty(throws(F.dhallFromJSON(expr(schema), value(text)))) == pretty(expr(expected))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_from_json)  #246 (line in Coconut source)


def test_from_json_options() -> None:  #258 (line in Coconut source)
    def failure(schema: str, text: str, conversion: F.Conversion=F.defaultConversion) -> str:  #259 (line in Coconut source)
        return str(F.dhallFromJSON(expr(schema), value(text), conversion).x)  #260 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure, None, lambda: {"str": lambda: str, "F": lambda: F})  #259 (line in Coconut source)


    assert "$.a[1]" in failure("{ a : List Natural }", '{"a": [1, "x"]}')  #262 (line in Coconut source)
    assert "Key b" in failure("{ b : Natural }", "{}")  #263 (line in Coconut source)
    assert "Key(s) c" in failure("{}", '{"c": 1}', F.Conversion(strictRecs=True))  #264 (line in Coconut source)
    assert "More than one" in failure("< A : Natural | B : Integer >", "1", F.Conversion(unions=F.UStrict()))  #265 (line in Coconut source)
    assert "UNone" in failure("< A : Natural >", "1", F.Conversion(unions=F.UNone()))  #266 (line in Coconut source)
    assert "noKeyValArr" in failure("{ x : Natural }", "[]", F.Conversion(noKeyValArr=True))  #267 (line in Coconut source)
    assert "noKeyValMap" in failure("List { mapKey : Text, mapValue : Natural }", "{}", F.Conversion(noKeyValMap=True))  #268 (line in Coconut source)
    assert (  #269 (line in Coconut source)
        pretty(throws(F.dhallFromJSON(expr("{ a : List Bool }"), value("{}"), F.Conversion(omissibleLists=True))))  #270 (line in Coconut source)
        == "{ a = [] : List Bool }")  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_from_json_options)  #258 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #275 (line in Coconut source)
    ("[1, -2]", "List Integer"),  #276 (line in Coconut source)
    ("[1, 2.5]", "List Double"),  #277 (line in Coconut source)
    ('[1, "a", true]', "List < Bool : Bool | Natural : Natural | Text : Text >"),  #278 (line in Coconut source)
    ('[{"a": 1}, {"b": null}]', "List { a : Optional Natural, b : Optional <> }"),  #279 (line in Coconut source)
    ("[]", "List <>")])  #280 (line in Coconut source)
def test_infer_schema(text: str, expected: str) -> None:  #282 (line in Coconut source)
    schema = F.schemaToDhallType(F.inferSchema(value(text)))  #283 (line in Coconut source)
    assert pretty(schema) == pretty(expr(expected))  #284 (line in Coconut source)
    assert (isinstance)(F.dhallFromJSON(schema, value(text)), Right)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_infer_schema)  #275 (line in Coconut source)


def test_infer_arbitrary() -> None:  #288 (line in Coconut source)
    mixed = value('[1, [2.5], {"a": null}]')  #289 (line in Coconut source)
    e = throws(F.dhallFromJSON(F.schemaToDhallType(F.inferSchema(mixed)), mixed))  #290 (line in Coconut source)
    assert J.dhallToJSON(e) == Right(mixed)  #291 (line in Coconut source)
    assert encode(unIO(J.codeToValue(pretty(e)))) == encode(mixed)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_infer_arbitrary)  #288 (line in Coconut source)


def test_yaml() -> None:  #295 (line in Coconut source)
    assert unIO(dhallToYaml('{ name = "x", ports = [ 80, 443 ] }')) == b"name: x\nports:\n- 80\n- 443\n"  #296 (line in Coconut source)
    assert unIO(dhallToYaml('[ "a", "b" ]', Options(documents=True, quoted=True))) == b'---\n"a"\n---\n"b"\n'  #297 (line in Coconut source)
    assert pretty(throws(dhallFromYaml(expr("{ a : Natural }"), "a: 1"))) == "{ a = 1 }"  #298 (line in Coconut source)
    assert (isinstance)(dhallFromYaml(expr("{ a : Natural }"), "a: ["), Left)  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_yaml)  #295 (line in Coconut source)
