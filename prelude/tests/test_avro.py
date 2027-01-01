#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x421b80b4

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_avro.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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

from decimal import Decimal as Dec  #1 (line in Coconut source)
import json  #2 (line in Coconut source)
if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.io import unIO  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.Aeson import encode  #9 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #9 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Avro")  # NOQA (all of it is tested)  #10 (line in Coconut source)
from prelude.Data.Avro import *  # NOQA (all of it is tested)  #10 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #10 (line in Coconut source)
from prelude.Data.Avro.Deriving import Custom  #11 (line in Coconut source)
from prelude.Data.Avro.Deriving import DeriveOptions  #11 (line in Coconut source)
from prelude.Data.Avro.Deriving import HandleNamespaces  #11 (line in Coconut source)
from prelude.Data.Avro.Deriving import deriveAvro  #11 (line in Coconut source)
from prelude.Data.Avro.Deriving import deriveAvroWithOptions_  #11 (line in Coconut source)
from prelude.Data.Avro.Deriving import deriveAvro_  #11 (line in Coconut source)
from prelude.Data.Avro.Deriving import makeSchemaFrom  #11 (line in Coconut source)
from prelude.Data.Avro.Deriving import makeSchemaFromText  #11 (line in Coconut source)
from prelude.Data.Avro.Deriving import mkPrefixedFieldName  #11 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import Value  #22 (line in Coconut source)
from prelude.Data.Avro.Encoding.FromAvro import readAvro  #22 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import put_long  #23 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import record  #23 (line in Coconut source)
from prelude.Data.Avro.JSON import decodeAvroJSON  #24 (line in Coconut source)
from prelude.Data.Avro.Schema import ReadSchema as R  #25 (line in Coconut source)
from prelude.Data.Fixed import Centi  #26 (line in Coconut source)
from prelude.Data.Int import Int8  #27 (line in Coconut source)
from prelude.Data.Int import Int32  #27 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #28 (line in Coconut source)
from prelude.Data.Monoid import Sum  #29 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #30 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #30 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #31 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #31 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #31 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #32 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #32 (line in Coconut source)
import prelude.Data.UUID as U  #33 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #34 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #34 (line in Coconut source)
from prelude.tests.helpers import compiled  #35 (line in Coconut source)
from prelude.tests.helpers import raised  #35 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'int'), ("email", '_coconut.typing.Optional[str]')])):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('name', 'age', 'email')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        name: str  #38 (line in Coconut source)
        age: int  #38 (line in Coconut source)
        email: _coconut.typing.Optional[str]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, email,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    def __new__(cls, name: str, age: int, email: _coconut.typing.Optional[str]=None):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, age, email))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #38 (line in Coconut source)
        _field_defaults = {"email": __new__.__defaults__[0]}  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'email'))  #38 (line in Coconut source)


class _coconut_union_Suit(_coconut.union_base):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Hearts], _coconut.typing.Type[Spades]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Suit]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('Hearts', 'Spades')  #41 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Suit = _coconut.class_named(_coconut_py_str('Suit'))(_coconut_union_Suit)  #41 (line in Coconut source)
class Hearts(_coconut_union_Suit, _coconut.collections.namedtuple("Hearts", ()), _coconut.union_variant):  #42 (line in Coconut source)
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

class Spades(_coconut_union_Suit, _coconut.collections.namedtuple("Spades", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)



if TYPE_CHECKING:  #41 (line in Coconut source)
    Suit: _coconut.typing.TypeAlias = Hearts | Spades  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_Suit.__union_variants__ = (Hearts, Spades)  #41 (line in Coconut source)
    _coconut_union_Suit.__union__ = _coconut_union_Suit  #41 (line in Coconut source)
    Suit = _coconut_union_Suit  #41 (line in Coconut source)

class _coconut_union_Shape(_coconut.union_base):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Square]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Square')  #46 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #46 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("radius", 'float')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('radius',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        radius: float  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #47 (line in Coconut source)
class Square(_coconut_union_Shape, _coconut.NamedTuple("Square", [("side", 'float'), ("suit", 'Suit')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('side', 'suit')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        side: float  #48 (line in Coconut source)
        suit: Suit  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (side, suit,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    def __new__(cls, side: float, suit: Suit=Spades()):  #48 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (side, suit))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #48 (line in Coconut source)
        _field_defaults = {"suit": __new__.__defaults__[0]}  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('side', 'suit'))  #48 (line in Coconut source)


if TYPE_CHECKING:  #46 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = Circle | Square  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Square)  #46 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #46 (line in Coconut source)
    Shape = _coconut_union_Shape  #46 (line in Coconut source)

class Node(_coconut.NamedTuple("Node", [("value", 'int'), ("next", '_coconut.typing.Optional[Node]')])):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('value', 'next')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        value: int  #51 (line in Coconut source)
        next: _coconut.typing.Optional[Node]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, next,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'next'))  #51 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #53 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_B_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #53 (line in Coconut source)
        __match_args__ = ('left', 'right')  #53 (line in Coconut source)
        def __new__(cls, left: '_coconut_typevar_A_0', right: '_coconut_typevar_B_0'):  #53 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def left(self) -> '_coconut_typevar_A_0':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def right(self) -> '_coconut_typevar_B_0':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.NamedTuple("Pair", [("left", '_coconut_typevar_A_0'), ("right", '_coconut_typevar_B_0')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
class Pair(_coconut_data_fields_Pair[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('left', 'right')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        left: _coconut_typevar_A_0  #53 (line in Coconut source)
        right: _coconut_typevar_B_0  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #53 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    Two = _coconut.TypeAliasType("Two", 'T.Annotated[bytes, Fixed(TypeName("Two", ()), 2)]')  # type: _coconut.typing.TypeAlias  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    Two = _coconut_type_alias('Two', 'T.Annotated[bytes, Fixed(TypeName("Two", ()), 2)]', _coconut.globals())  #55 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    Price = _coconut.TypeAliasType("Price", 'T.Annotated[Dec, Bytes(Decimal(9, 2))]')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Price = _coconut_type_alias('Price', 'T.Annotated[Dec, Bytes(Decimal(9, 2))]', _coconut.globals())  #56 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    Small = _coconut.TypeAliasType("Small", 'T.Annotated[int, Int()]')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    Small = _coconut_type_alias('Small', 'T.Annotated[int, Int()]', _coconut.globals())  #57 (line in Coconut source)



class Everything(_coconut.NamedTuple("Everything", [("shape", 'Shape'), ("shapes", '_coconut.typing.Sequence[Shape]'), ("day", 'Day'), ("at", 'UTCTime'), ("local", 'LocalTime'), ("delay", 'DiffTime'), ("clock", 'TimeOfDay'), ("ident_", 'U.UUID'), ("either", 'Either[int, str]'), ("maybe", 'Maybe[int]'), ("counts", 'T.Dict[str, int]'), ("node", 'Node'), ("raw", 'bytes'), ("two", 'Two'), ("some", '_coconut.typing.Union[int, str, None]'), ("price", 'Price'), ("cents", 'Centi'), ("total", 'Sum[int]'), ("few", 'Int8'), ("small", 'Small'), ("tags", 'T.FrozenSet[str]'), ("first", 'NonEmpty[int]'), ("pair", 'Pair[int, str]'), ("suit", 'Suit'), ("other", 'Suit')])):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('shape', 'shapes', 'day', 'at', 'local', 'delay', 'clock', 'ident_', 'either', 'maybe', 'counts', 'node', 'raw', 'two', 'some', 'price', 'cents', 'total', 'few', 'small', 'tags', 'first', 'pair', 'suit', 'other')  #60 (line in Coconut source)
    def __add__(self,  #60 (line in Coconut source)
        other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self,  #60 (line in Coconut source)
        other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self,  #60 (line in Coconut source)
        other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self,  #60 (line in Coconut source)
        other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        shape: Shape  #60 (line in Coconut source)
        shapes: _coconut.typing.Sequence[Shape]  #60 (line in Coconut source)
        day: Day  #60 (line in Coconut source)
        at: UTCTime  #60 (line in Coconut source)
        local: LocalTime  #60 (line in Coconut source)
        delay: DiffTime  #60 (line in Coconut source)
        clock: TimeOfDay  #60 (line in Coconut source)
        ident_: U.UUID  #60 (line in Coconut source)
        either: Either[int, str]  #60 (line in Coconut source)
        maybe: Maybe[int]  #60 (line in Coconut source)
        counts: T.Dict[str, int]  #60 (line in Coconut source)
        node: Node  #60 (line in Coconut source)
        raw: bytes  #60 (line in Coconut source)
        two: Two  #60 (line in Coconut source)
        some: _coconut.typing.Union[int, str, None]  #60 (line in Coconut source)
        price: Price  #60 (line in Coconut source)
        cents: Centi  #60 (line in Coconut source)
        total: Sum[int]  #60 (line in Coconut source)
        few: Int8  #60 (line in Coconut source)
        small: Small  #60 (line in Coconut source)
        tags: T.FrozenSet[str]  #60 (line in Coconut source)
        first: NonEmpty[int]  #60 (line in Coconut source)
        pair: Pair[int, str]  #60 (line in Coconut source)
        suit: Suit  #60 (line in Coconut source)
        other: Suit  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shape, shapes, day, at, local, delay, clock, ident_, either, maybe, counts, node, raw, two, some, price, cents, total, few, small, tags, first, pair, suit, other,) = _coconut.data_field_getters(25)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    def __new__(cls,  #60 (line in Coconut source)
        shape: Shape,  #61 (line in Coconut source)
        shapes: _coconut.typing.Sequence[Shape],  #62 (line in Coconut source)
        day: Day,  #63 (line in Coconut source)
        at: UTCTime,  #64 (line in Coconut source)
        local: LocalTime,  #65 (line in Coconut source)
        delay: DiffTime,  #66 (line in Coconut source)
        clock: TimeOfDay,  #67 (line in Coconut source)
        ident_: U.UUID,  #68 (line in Coconut source)
        either: Either[int, str],  #69 (line in Coconut source)
        maybe: Maybe[int],  #70 (line in Coconut source)
        counts: T.Dict[str, int],  #71 (line in Coconut source)
        node: Node,  #72 (line in Coconut source)
        raw: bytes,  #73 (line in Coconut source)
        two: Two,  #74 (line in Coconut source)
        some: _coconut.typing.Union[int, str, None],  #75 (line in Coconut source)
        price: Price,  #76 (line in Coconut source)
        cents: Centi,  #77 (line in Coconut source)
        total: Sum[int],  #78 (line in Coconut source)
        few: Int8,  #79 (line in Coconut source)
        small: Small,  #80 (line in Coconut source)
        tags: T.FrozenSet[str],  #81 (line in Coconut source)
        first: NonEmpty[int],  #82 (line in Coconut source)
        pair: Pair[int, str],  #83 (line in Coconut source)
        suit: Suit,  #84 (line in Coconut source)
        other: Suit=Hearts()):  #85 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (shape, shapes, day, at, local, delay, clock, ident_, either, maybe, counts, node, raw, two, some, price, cents, total, few, small, tags, first, pair, suit, other))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_data_defaults = {24: __new__.__defaults__[0]}  #60 (line in Coconut source)
        _field_defaults = {"other": __new__.__defaults__[0]}  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shape', 'shapes', 'day', 'at', 'local', 'delay', 'clock', 'ident_', 'either', 'maybe', 'counts', 'node', 'raw', 'two', 'some', 'price', 'cents', 'total', 'few', 'small', 'tags', 'first', 'pair', 'suit', 'other'))  #60 (line in Coconut source)


ada = Person("Ada", 36)  #89 (line in Coconut source)
today = fromGregorian(2027, 1, 1)  #90 (line in Coconut source)
everything = Everything(  #91 (line in Coconut source)
    Circle(1.5),  #92 (line in Coconut source)
    [Square(2.0), Circle(3.0)],  #93 (line in Coconut source)
    today,  #94 (line in Coconut source)
    UTCTime(today, secondsToDiffTime(5)),  #95 (line in Coconut source)
    LocalTime(today, TimeOfDay(12, 30, 5)),  #96 (line in Coconut source)
    secondsToDiffTime(7),  #97 (line in Coconut source)
    TimeOfDay(1, 2, 3),  #98 (line in Coconut source)
    U.fromWords64(1, 2),  #99 (line in Coconut source)
    Right("x"),  #100 (line in Coconut source)
    Just(3),  #101 (line in Coconut source)
    {"a": 1},  #102 (line in Coconut source)
    Node(1, Node(2, None)),  #103 (line in Coconut source)
    b"raw",  #104 (line in Coconut source)
    b"ab",  #105 (line in Coconut source)
    "u",  #106 (line in Coconut source)
    Dec("12.34"),  #107 (line in Coconut source)
    Centi(5),  #108 (line in Coconut source)
    Sum(4),  #109 (line in Coconut source)
    Int8(-3), 70000,  #110 (line in Coconut source)
    _coconut.frozenset(["a", "b"]),  #112 (line in Coconut source)
    NonEmpty(1, [2,]),  #113 (line in Coconut source)
    Pair(1, "b"),  #114 (line in Coconut source)
    Hearts())  #115 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def parsed(x: T.Any) -> Schema:  #119 (line in Coconut source)
    return _coconut_tail_call_of(makeSchemaFromText)(json.dumps(x))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #119 (line in Coconut source)


def rec(name: str, /, **fields: T.Any) -> T.Dict[str, T.Any]:  #122 (line in Coconut source)
    """A record's schema as JSON."""  #123 (line in Coconut source)
    return {  #124 (line in Coconut source)
        "type": "record", "name": name,  #125 (line in Coconut source)
        "fields": [{  #126 (line in Coconut source)
                "name": key,  #128 (line in Coconut source)
                **(x if (isinstance)(x, dict) and "default" in x else {"type": x})}  #129 (line in Coconut source)
            for key, x in fields.items()]}  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rec)  #122 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def through(tp: T.Any, writer: Schema, reader: Schema, x: T.Any) -> T.Any:  #136 (line in Coconut source)
    """Something written with one schema, and read with another."""  #137 (line in Coconut source)
    _coconut_case_match_to_0 = deconflict(writer, reader)  #138 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #139 (line in Coconut source)
        _coconut_match_set_name_schema = _coconut.unmatched  #139 (line in Coconut source)
        schema = _coconut.unmatched  #139 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #139 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #139 (line in Coconut source)
            _coconut_match_set_name_schema = _coconut_match_temp_0[0]  #139 (line in Coconut source)
            _coconut_case_match_check_0 = True  #139 (line in Coconut source)
    if _coconut_case_match_check_0:  #139 (line in Coconut source)
        schema = _coconut_match_set_name_schema  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
        return _coconut_tail_call_of(decodeValueWithSchema)(tp, schema, encodeValueWithSchema(writer, x))  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            problem = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #141 (line in Coconut source)
        problem = _coconut_case_match_to_0  #141 (line in Coconut source)
        return problem  #142 (line in Coconut source)


# Bytes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #136 (line in Coconut source)


def test_numbers() -> None:  #148 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[int, bytes])] = [  #149 (line in Coconut source)
        (0, b"\0"),  #150 (line in Coconut source)
        (-1, b"\1"),  #151 (line in Coconut source)
        (1, b"\2"),  #152 (line in Coconut source)
        (-64, b"\x7f"),  #153 (line in Coconut source)
        (64, b"\x80\1"),  #154 (line in Coconut source)
        (-65, b"\x81\1"),  #155 (line in Coconut source)
        (2**63 - 1, b"\xfe" + b"\xff" * 8 + b"\1"), (-2**63, b"\xff" * 9 + b"\1")]  #156 (line in Coconut source)
    assert [put_long(n) for n, _ in cases] == [bs for _, bs in cases]  #158 (line in Coconut source)
    assert [decodeValue(int, bs) for _, bs in cases] == [Right(n) for n, _ in cases]  #159 (line in Coconut source)
    assert encodeValueWithSchema(Float(), 1.5) == b"\0\0\xc0?"  #160 (line in Coconut source)
    assert encodeValueWithSchema(Double(), 2) == b"\0\0\0\0\0\0\0@"  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #148 (line in Coconut source)


def test_simple_values() -> None:  #164 (line in Coconut source)
    assert encodeValue("foo") == b"\x06foo"  #165 (line in Coconut source)
    assert encodeValue(True) == b"\1"  #166 (line in Coconut source)
    assert encodeValue(None) == b""  #167 (line in Coconut source)
    assert encodeValue([3, 27]) == b"\x04\x06\x36\0"  #168 (line in Coconut source)
    assert encodeValueWithSchema(Map(Long()), {"a": 1}) == b"\x02\x02a\x02\0"  #169 (line in Coconut source)
    # (the specification's example of a record)
    schema = parsed(rec("test", a="long", b="string"))  #171 (line in Coconut source)
    assert encodeValueWithSchema(schema, {"a": 27, "b": "foo"}) == b"\x36\x06foo"  #172 (line in Coconut source)
    assert record(schema, [("a", 27), ("b", "foo")]) == b"\x36\x06foo"  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simple_values)  #164 (line in Coconut source)


def test_data_types() -> None:  #176 (line in Coconut source)
    assert encodeValue(ada) == b"\x06AdaH\0"  #177 (line in Coconut source)
    assert decodeValue(Person, encodeValue(ada)) == Right(ada)  #178 (line in Coconut source)
    assert decodeValue(Everything, encodeValue(everything)) == Right(everything)  #179 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Shape]  #180 (line in Coconut source)
    assert decodeValue(_coconut.Annotated['_coconut.typing.Sequence[Shape]', _coconut_type_expr_0], encodeValue([Square(1.0, Hearts()),])) == Right(  #180 (line in Coconut source)
        [Square(1.0, Hearts()),])  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_data_types)  #176 (line in Coconut source)


def test_random_people() -> None:  #185 (line in Coconut source)
    def round_trips(x: Person) -> bool:  #186 (line in Coconut source)
        return decodeValue(Person, encodeValue(x)) == Right(x)  #186 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(round_trips, None, lambda: {"Person": lambda: Person, "bool": lambda: bool})  #186 (line in Coconut source)


    def shapes(x: Shape) -> bool:  #188 (line in Coconut source)
        return decodeValueWithSchema(  #189 (line in Coconut source)
            Shape,  #190 (line in Coconut source)
            readSchemaFromSchema(schemaFor(Shape)),  #191 (line in Coconut source)
            encodeValueWithSchema(schemaFor(Shape), x)  #192 (line in Coconut source)
            ) == Right(x)  #193 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shapes, None, lambda: {"Shape": lambda: Shape, "bool": lambda: bool})  #188 (line in Coconut source)


    assert isSuccess(unIO(quickCheckResult(round_trips)))  #195 (line in Coconut source)
    assert isSuccess(unIO(quickCheckResult(shapes)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_random_people)  #185 (line in Coconut source)


def test_blocks_with_sizes() -> None:  #199 (line in Coconut source)
    # (a block whose count is negative has its size in bytes after it)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #201 (line in Coconut source)
    assert decodeValue(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_1], b"\x03\x04\x06\x36\x02\x02\0") == Right([3, 27, 1])  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocks_with_sizes)  #199 (line in Coconut source)


def test_what_cant_be_written() -> None:  #204 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[Schema, T.Any])] = [  #205 (line in Coconut source)
        (Int(), 2**31), (Int(), "a"), (Int(), True), (Long(), 2**63), (Null(), 1),  #206 (line in Coconut source)
        (String(), 1), (Boolean(), 1), (Array(Int()), {}), (Map(Int()), []),  #207 (line in Coconut source)
        (Fixed(TypeName("F", ()), 2), b"abc"), (parsed(rec("R", a="int")), {"b": 1}),  #208 (line in Coconut source)
        (Union((Null(), Int())), "a"), (Bytes(Decimal(3, 1)), Dec("1.23")),  #209 (line in Coconut source)
        (Bytes(Decimal(3, 1)), Dec("123")), (schemaFor(Suit), "Clubs"), (Double(), "a")]  #210 (line in Coconut source)
    assert [type(raised(lambda: encodeValueWithSchema(s, x))) for s, x in cases] == (  #212 (line in Coconut source)
        [SchemaError,] * len(cases))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_cant_be_written)  #204 (line in Coconut source)


def test_what_cant_be_read() -> None:  #217 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #218 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[T.Any, bytes])] = [  #218 (line in Coconut source)
        (int, b""),  #219 (line in Coconut source)
        (int, b"\xff" * 11),  #220 (line in Coconut source)
        (str, b"\x06ab"),  #221 (line in Coconut source)
        (str, b"\x02\xff"),  #222 (line in Coconut source)
        (str, b"\x01"),  #223 (line in Coconut source)
        (Person, b"\x06Ada"), (_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_2], b"\x04\x02")]  #224 (line in Coconut source)
    assert all([(isinstance)(decodeValue(tp, bs), Left) for tp, bs in cases])  #226 (line in Coconut source)
    assert decodeValueWithSchema(str, R.Int(), b"\2") == Left(  #227 (line in Coconut source)
        "expected str, but got the int 1")  #228 (line in Coconut source)
    assert decodeValueWithSchema(Int8, R.Int(), b"\x80\2") == Left(  #230 (line in Coconut source)
        "128 doesn't fit into Int8")  #231 (line in Coconut source)


# Schemas:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_cant_be_read)  #217 (line in Coconut source)


def test_schemas_of_types() -> None:  #238 (line in Coconut source)
    assert json.loads(encode(schemaFor(Person))) == {  #239 (line in Coconut source)
        "type": "record", "name": "Person", "fields": [  #240 (line in Coconut source)
            {"name": "name", "type": "string"}, {"name": "age", "type": "long"},  #241 (line in Coconut source)
            {"name": "email", "type": ["null", "string"], "default": None}]}  #242 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #245 (line in Coconut source)
    assert schemaFor(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_3]) == Array(Long())  #245 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and T.Dict[str, Int32]  #246 (line in Coconut source)
    assert schemaFor(_coconut.Annotated['T.Dict[str, Int32]', _coconut_type_expr_4]) == Map(Int())  #246 (line in Coconut source)
    assert schemaFor(Node) == parsed(rec("Node", value="long", next=["null", "Node"]))  #247 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and Pair[int, str]  #248 (line in Coconut source)
    assert typeName(schemaFor(_coconut.Annotated['Pair[int, str]', _coconut_type_expr_5])) == "Pair_int_str"  #248 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and Either[int, str]  #249 (line in Coconut source)
    assert schemaFor(_coconut.Annotated['Either[int, str]', _coconut_type_expr_6]) == Union((Long(), String()))  #249 (line in Coconut source)
    assert schemaOf([ada,]) == Array(schemaFor(Person))  #250 (line in Coconut source)
    assert schemaOf(Hearts()) == schemaFor(Suit)  #251 (line in Coconut source)
    assert makeSchemaFromText(encode(schemaFor(Everything))) == schemaFor(Everything)  #252 (line in Coconut source)
    assert validateSchema(schemaFor(Everything)) == Right(schemaFor(Everything))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_schemas_of_types)  #238 (line in Coconut source)


@avroNamed("com.example.Human", aliases=["Person", "org.Man"], doc="Someone.")  #256 (line in Coconut source)
class Human(_coconut.NamedTuple("Human", [("fullName", '_coconut.typing.Union[T.Annotated[str, FieldInfo("full-name", aliases=("name",), doc="Both of them.")]]'), ("at", '_coconut.typing.Union[T.Annotated[int, FieldInfo(order="ignore")]]')])):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('fullName', 'at')  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        fullName: T.Annotated[str, FieldInfo("full-name", aliases=("name",), doc="Both of them.")]  #257 (line in Coconut source)
        at: T.Annotated[int, FieldInfo(order="ignore")]  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fullName, at,) = _coconut.data_field_getters(2)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    def __new__(cls,  #257 (line in Coconut source)
        fullName: T.Annotated[  #258 (line in Coconut source)
            str, FieldInfo("full-name", aliases=("name",), doc="Both of them.")],  #259 (line in Coconut source)
        at: T.Annotated[int, FieldInfo(order="ignore")]=3):  #261 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fullName, at))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #257 (line in Coconut source)
        _field_defaults = {"at": __new__.__defaults__[0]}  #257 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fullName', 'at'))  #257 (line in Coconut source)


@avroNamed("com.example.Answer", symbols=["YES", "NO"])  #265 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Answer'))  #266 (line in Coconut source)
class _coconut_union_Answer(_coconut.union_base):  #266 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    if TYPE_CHECKING:  #266 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Yes], _coconut.typing.Type[No]], ...]]'  #266 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Answer]]'  #266 (line in Coconut source)
    else:  #266 (line in Coconut source)
        _coconut_union_variants = ('Yes', 'No')  #266 (line in Coconut source)
class Yes(_coconut_union_Answer, _coconut.collections.namedtuple("Yes", ()), _coconut.union_variant):  #267 (line in Coconut source)
    __slots__ = ()  #267 (line in Coconut source)
    _coconut_is_data = True  #267 (line in Coconut source)
    __match_args__ = ()  #267 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #267 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #267 (line in Coconut source)
    def __eq__(self, other):  #267 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #267 (line in Coconut source)
    def __hash__(self):  #267 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #267 (line in Coconut source)
    if not TYPE_CHECKING:  #267 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #267 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #267 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #267 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #267 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #267 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #267 (line in Coconut source)

class No(_coconut_union_Answer, _coconut.collections.namedtuple("No", ()), _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ()  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)



if TYPE_CHECKING:  #266 (line in Coconut source)
    Answer: _coconut.typing.TypeAlias = Yes | No  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    _coconut_union_Answer.__union_variants__ = (Yes, No)  #266 (line in Coconut source)
    _coconut_union_Answer.__union__ = _coconut_union_Answer  #266 (line in Coconut source)
    Answer = _coconut_union_Answer  #266 (line in Coconut source)

def test_names() -> None:  #271 (line in Coconut source)
    assert json.loads(encode(schemaFor(Human))) == {  #272 (line in Coconut source)
        "type": "record", "name": "com.example.Human", "doc": "Someone.",  #273 (line in Coconut source)
        "aliases": ["Person", "org.Man"],  #274 (line in Coconut source)
        "fields": [{  #275 (line in Coconut source)
                "name": "full-name",  #277 (line in Coconut source)
                "aliases": ["name",],  #278 (line in Coconut source)
                "doc": "Both of them.",  #279 (line in Coconut source)
                "type": "string"},  #280 (line in Coconut source)
            {"name": "at", "order": "ignore", "type": "long", "default": 3}]}  #282 (line in Coconut source)
    assert decodeValue(Human, encodeValue(Human("Ada", 1))) == Right(Human("Ada", 1))  #285 (line in Coconut source)
    assert schemaFor(Answer) == Enum(  #286 (line in Coconut source)
        TypeName("Answer", ("com", "example")), ("YES", "NO"))  #287 (line in Coconut source)
    assert decodeValue(Answer, encodeValue(No())) == Right(No())  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #271 (line in Coconut source)


class Celsius(_coconut.NamedTuple("Celsius", [("degrees", 'float')])):  #292 (line in Coconut source)
    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('degrees',)  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        degrees: float  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (degrees,) = _coconut.data_field_getters(1)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)

    @staticmethod  #293 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    def __avroSchema__() -> Schema:  #294 (line in Coconut source)
        return _coconut_tail_call_of(Int)()  #294 (line in Coconut source)

    @_coconut_tco  #295 (line in Coconut source)
    def __toAvro__(self, _schema: Schema) -> int:  #295 (line in Coconut source)
        return _coconut_tail_call_of(round)(self.degrees * 10)  #295 (line in Coconut source)

    @staticmethod  #296 (line in Coconut source)
    def __fromAvro__(value: Value) -> Celsius:  #297 (line in Coconut source)
        return Celsius(readAvro(int, value) / 10)  #297 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('degrees',))  #297 (line in Coconut source)

def test_own_instances() -> None:  #300 (line in Coconut source)
    assert encodeValue(Celsius(21.5)) == encodeValueWithSchema(Int(), 215)  #301 (line in Coconut source)
    assert decodeValue(Celsius, encodeValue(Celsius(21.5))) == Right(Celsius(21.5))  #302 (line in Coconut source)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[Celsius]  #303 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[Celsius]  #303 (line in Coconut source)
    assert decodeValue(_coconut.Annotated['_coconut.typing.Optional[Celsius]', _coconut_type_expr_7], encodeValueWithSchema(  #303 (line in Coconut source)
        schemaFor(_coconut.Annotated['_coconut.typing.Optional[Celsius]', _coconut_type_expr_8]), Celsius(1.0)  #304 (line in Coconut source)
        )) == Right(Celsius(1.0))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_own_instances)  #300 (line in Coconut source)


_NAMESPACED: T.Dict[str, T.Any] = {  #308 (line in Coconut source)
    "type": "record",  #309 (line in Coconut source)
    "name": "com.example.Foo",  #310 (line in Coconut source)
    "aliases": ["FooBar", "com.example.not.Bar"],  #311 (line in Coconut source)
    "fields": [  #312 (line in Coconut source)
        {"name": "bar", "type": {  #313 (line in Coconut source)
            "type": "record", "name": "Bar", "aliases": ["Bar2", "com.example.not.Foo"],  #314 (line in Coconut source)
            "fields": [  #315 (line in Coconut source)
                {"name": "baz", "type": {  #316 (line in Coconut source)
                    "type": "record", "name": "com.example.baz.Baz",  #317 (line in Coconut source)
                    "aliases": ["com.example.Bazzy",],  #318 (line in Coconut source)
                    "fields": [  #319 (line in Coconut source)
                        {"name": "baz", "type": "Baz"},  #320 (line in Coconut source)
                        {"name": "bazzy", "type": "com.example.Bazzy"}]}},  #321 (line in Coconut source)
                {"name": "bazzy", "type": "Bazzy"}]}},  #324 (line in Coconut source)
        {"name": "baz", "type": "com.example.baz.Baz"}]}  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #308 (line in Coconut source)


def test_namespaces() -> None:  #332 (line in Coconut source)
    schema = parsed(_NAMESPACED)  #333 (line in Coconut source)
    same = parsed({**_NAMESPACED, "name": "Foo", "namespace": "com.example"})  #334 (line in Coconut source)
    ignored = parsed({**_NAMESPACED, "namespace": "should.be.ignored"})  #335 (line in Coconut source)
    assert [same, ignored] == [schema, schema]  #336 (line in Coconut source)
    assert sorted(map(renderFullname, extractBindings(schema))) == [  #337 (line in Coconut source)
        "com.example.Bar", "com.example.Bar2", "com.example.Bazzy", "com.example.Foo",  #338 (line in Coconut source)
        "com.example.FooBar", "com.example.baz.Baz", "com.example.not.Bar",  #339 (line in Coconut source)
        "com.example.not.Foo"]  #340 (line in Coconut source)
    assert parsed(json.loads(encode(schema))) == schema  #342 (line in Coconut source)
    assert renderFullname(TypeName("FooType", ())) == "FooType"  #343 (line in Coconut source)
    assert parseFullname("a.b.C") == TypeName("C", ("a", "b"))  #344 (line in Coconut source)
    null_namespace = parsed(  #345 (line in Coconut source)
        {**rec("Foo", bar="Bar", baz="com.example.Baz"), "namespace": ""})  #346 (line in Coconut source)
    assert json.loads(encode(null_namespace))["fields"][1]["type"] == "com.example.Baz"  #348 (line in Coconut source)
    assert typeName(null_namespace) == "Foo"  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_namespaces)  #332 (line in Coconut source)


def test_defaults() -> None:  #352 (line in Coconut source)
    fixed = {"type": "fixed", "name": "FixedTag", "size": 3}  #353 (line in Coconut source)
    schema: T.Any = parsed(rec(  #354 (line in Coconut source)
        "MaybeTest",  #355 (line in Coconut source)
        tag={"type": ["null", "string"], "default": None},  #356 (line in Coconut source)
        fixedTag={"type": fixed, "default": "\0\x2a\xff"},  #357 (line in Coconut source)
        bytesTag={"type": "bytes", "default": "\0\x25\xff"}))  #358 (line in Coconut source)
    assert [field.fldDefault for field in schema.fields] == [  #360 (line in Coconut source)
        DUnion((Null(), String()), Null(), DNull()),  #361 (line in Coconut source)
        DFixed(parsed(fixed), b"\0\x2a\xff"),  #362 (line in Coconut source)
        DBytes(Bytes(), b"\0\x25\xff")]  #363 (line in Coconut source)
    written = json.loads(encode(schema))  #365 (line in Coconut source)
    assert [field["default"] for field in written["fields"]] == [  #366 (line in Coconut source)
        None,  #367 (line in Coconut source)
        "\0\x2a\xff",  #368 (line in Coconut source)
        "\0\x25\xff"]  #369 (line in Coconut source)
    # (defaults are written for what isn't there)
    assert decodeValueWithSchema(  #372 (line in Coconut source)
        T.Any, readSchemaFromSchema(schema), encodeValueWithSchema(schema, {})  #373 (line in Coconut source)
        ) == Right({"tag": None, "fixedTag": b"\0\x2a\xff", "bytesTag": b"\0\x25\xff"})  #374 (line in Coconut source)
    assert (isinstance)(parseSchema(json.dumps(  #375 (line in Coconut source)
        rec("R", a={"type": "int", "default": "a"}))),  #376 (line in Coconut source)
        Left)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_defaults)  #352 (line in Coconut source)


def test_overlay() -> None:  #380 (line in Coconut source)
    primitives = parsed(rec("p.foo", a=rec("bar", x="int"), b={  #381 (line in Coconut source)
        "type": "enum", "name": "kind", "symbols": ["A",]}))  #382 (line in Coconut source)
    composite = parsed(  #384 (line in Coconut source)
        rec("composite", one="p.bar", many={"type": "array", "items": "p.kind"}))  #385 (line in Coconut source)
    expected = parsed(rec(  #387 (line in Coconut source)
        "composite", one=rec("p.bar", x="int"),  #388 (line in Coconut source)
        many={  #389 (line in Coconut source)
            "type": "array",  #390 (line in Coconut source)
            "items": {"type": "enum", "name": "p.kind", "symbols": ["A",]}}))  #391 (line in Coconut source)
    assert matches(overlay(composite, primitives), expected)  #394 (line in Coconut source)
    assert not matches(composite, primitives)  #395 (line in Coconut source)
    assert subdefinition(primitives, "p.bar") == Just(parsed(rec("p.bar", x="int")))  #396 (line in Coconut source)
    assert subdefinition(primitives, "p.nothing") == nothing  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overlay)  #380 (line in Coconut source)


def test_validation() -> None:  #400 (line in Coconut source)
    def problems(x: T.Any) -> str:  #401 (line in Coconut source)
        _coconut_case_match_to_1 = validateSchema(parsed(x))  #402 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #403 (line in Coconut source)
        if TYPE_CHECKING:  #403 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #403 (line in Coconut source)
            problem = _coconut.unmatched  #403 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #403 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #403 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_1[0]  #403 (line in Coconut source)
                _coconut_case_match_check_1 = True  #403 (line in Coconut source)
        if _coconut_case_match_check_1:  #403 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #403 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #403 (line in Coconut source)
            return problem  #403 (line in Coconut source)
        return ""  #404 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problems, None, lambda: {"T": lambda: T, "str": lambda: str})  #401 (line in Coconut source)


    enum = {"type": "enum", "name": "E", "symbols": ["A",]}  #406 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[T.Any, str])] = [  #407 (line in Coconut source)
        (rec("foo-bar"), "foo-bar isn't a name"),  #408 (line in Coconut source)
        (rec("R", **{"a-b": "int"}), "'a-b' isn't a name (in R)"),  #409 (line in Coconut source)
        (rec("R", a=rec("S"), b=rec("S")), "S is defined 2 times"),  #410 (line in Coconut source)
        (rec("R", a="S"), "there's no type called S"),  #411 (line in Coconut source)
        (["int", "int"], "a union has the type int twice"),  #412 (line in Coconut source)
        ([enum, "null"], ""),  #413 (line in Coconut source)
        ({**enum, "default": "B"}, "E's default, 'B', isn't one of its symbols"), (  #414 (line in Coconut source)
            {"type": "bytes", "logicalType": "decimal", "precision": 2, "scale": 3},  #416 (line in Coconut source)
            "decimal(2,3) isn't possible"), ({  #417 (line in Coconut source)
                "type": "fixed",  #421 (line in Coconut source)
                "name": "F",  #422 (line in Coconut source)
                "size": 1,  #423 (line in Coconut source)
                "logicalType": "decimal",  #424 (line in Coconut source)
                "precision": 3},  #425 (line in Coconut source)
            "F's 1 bytes are too few for 3 digits")]  #427 (line in Coconut source)
    assert [problems(x) for x, _ in cases] == [problem for _, problem in cases]  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validation)  #400 (line in Coconut source)


def test_what_isnt_a_schema() -> None:  #433 (line in Coconut source)
    cases: _coconut.typing.Sequence[T.Any] = [  #434 (line in Coconut source)
        3, {"type": "record"}, {"type": "enum", "name": "E"}, {"type": "array"},  #435 (line in Coconut source)
        {"type": "fixed", "name": "F", "size": "a"}, {}]  #436 (line in Coconut source)
    assert all([(isinstance)(parseSchema(json.dumps(x)), Left) for x in cases])  #438 (line in Coconut source)
    assert (isinstance)(parseSchema("{"), Left)  #439 (line in Coconut source)


# Reading with another schema:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_isnt_a_schema)  #433 (line in Coconut source)


def test_numbers_become_larger() -> None:  #445 (line in Coconut source)
    kinds: T.List[Schema] = [Int(), Long(), Float(), Double()]  #446 (line in Coconut source)
    assert [  #447 (line in Coconut source)
        [through(T.Any, w, r, 3) for r in kinds[i:]] for i, w in enumerate(kinds)  #448 (line in Coconut source)
        ] == [[Right(3),] * (4 - i) for i in range(4)]  #449 (line in Coconut source)
    assert all([  #450 (line in Coconut source)
        (isinstance)(deconflict(w, r), Left)  #451 (line in Coconut source)
        for i, w in enumerate(kinds)  #452 (line in Coconut source)
        for r in kinds[:i]])  #453 (line in Coconut source)
    assert through(str, Bytes(), String(), b"a") == Right("a")  #455 (line in Coconut source)
    assert through(bytes, String(), Bytes(), "a") == Right(b"a")  #456 (line in Coconut source)
    assert through(UTCTime, Int(), Long(TimestampMillis()), 5000) == Right(  #457 (line in Coconut source)
        UTCTime(fromGregorian(1970, 1, 1), secondsToDiffTime(5)))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers_become_larger)  #445 (line in Coconut source)


def test_records_change() -> None:  #462 (line in Coconut source)
    old = parsed(  #463 (line in Coconut source)
        rec(  #464 (line in Coconut source)
            "Foo",  #465 (line in Coconut source)
            name="string",  #466 (line in Coconut source)
            gone=["null", {"type": "array", "items": "int"}],  #467 (line in Coconut source)
            n="int"))  #468 (line in Coconut source)
    new = parsed(rec(  #471 (line in Coconut source)
        "Foo",  #472 (line in Coconut source)
        n="long",  #473 (line in Coconut source)
        more={"type": rec("Moo", a="int", b="long"), "default": {"b": 2, "a": 42}},  #474 (line in Coconut source)
        label={"type": "string", "aliases": ["name",], "default": "?"},  #475 (line in Coconut source)
        rate={"type": "double", "default": 42.2}))  #476 (line in Coconut source)
    assert through(T.Any, old, new, {"name": "x", "gone": [1, 2], "n": 5}) == Right(  #478 (line in Coconut source)
        {"n": 5, "more": {"a": 42, "b": 2}, "label": "x", "rate": 42.2})  #479 (line in Coconut source)
    assert through(T.Any, old, parsed(rec("Foo", other="int")), {}) == Left(  #481 (line in Coconut source)
        "the field 'other' wasn't written, and has no default")  #482 (line in Coconut source)
    assert (isinstance)(deconflict(old, parsed(rec("Bar", n="int"))), Left)  #484 (line in Coconut source)
    renamed = parsed({**rec("Bar", n="int"), "aliases": ["Foo",]})  #485 (line in Coconut source)
    assert through(T.Any, old, renamed, {"name": "x", "gone": None, "n": 5}) == Right(  #486 (line in Coconut source)
        {"n": 5})  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_records_change)  #462 (line in Coconut source)


def test_unions_change() -> None:  #491 (line in Coconut source)
    assert through(T.Any, Int(), Union((Null(), Int())), 3) == Right(3)  #492 (line in Coconut source)
    assert through(T.Any, Int(), Union((Null(), Long())), 3) == Right(3)  #493 (line in Coconut source)
    options = Union((Int(), String(), Null()))  #494 (line in Coconut source)
    other = Union((String(), Null(), Double()))  #495 (line in Coconut source)
    assert [through(T.Any, options, other, x) for x in (1, "a", None)] == [  #496 (line in Coconut source)
        Right(1.0), Right("a"), Right(None)]  #497 (line in Coconut source)
    assert (isinstance)(deconflict(options, Union((Null(), Int()))), Left)  #499 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and Either[int, str]  #500 (line in Coconut source)
    assert through(_coconut.Annotated['Either[int, str]', _coconut_type_expr_9], String(), Union((Int(), String())), "a") == Right(  #500 (line in Coconut source)
        Right("a"))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unions_change)  #491 (line in Coconut source)


def test_enums_change() -> None:  #505 (line in Coconut source)
    old = parsed({"type": "enum", "name": "E", "symbols": ["A", "B", "C"]})  #506 (line in Coconut source)
    new = {"type": "enum", "name": "E", "symbols": ["C", "A", "X"]}  #507 (line in Coconut source)
    assert (isinstance)(deconflict(old, parsed(new)), Left)  #508 (line in Coconut source)
    with_default = parsed({**new, "default": "X"})  #509 (line in Coconut source)
    assert [through(str, old, with_default, x) for x in "ABC"] == [  #510 (line in Coconut source)
        Right("A"), Right("X"), Right("C")]  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_enums_change)  #505 (line in Coconut source)


def test_names_inside_of_themselves_change() -> None:  #515 (line in Coconut source)
    @_coconut_tco  #516 (line in Coconut source)
    def tree(**more: T.Any) -> Schema:  #516 (line in Coconut source)
        return _coconut_tail_call_of(parsed)(rec("Foo", **{"in": [rec("Bar", a="int", **more), rec("Baz", c="Foo")]}))  #517 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree, None, lambda: {"T": lambda: T, "Schema": lambda: Schema})  #516 (line in Coconut source)


    old = tree()  #519 (line in Coconut source)
    new = tree(b={"type": ["null", "string"], "default": None})  #520 (line in Coconut source)
    value = {"in": {"c": {"in": {"c": {"in": {"a": 12}}}}}}  #521 (line in Coconut source)
    assert through(T.Any, old, new, value) == Right(  #522 (line in Coconut source)
        {"in": {"c": {"in": {"c": {"in": {"a": 12, "b": None}}}}}})  #523 (line in Coconut source)
    assert through(T.Any, new, old, value) == Right(value)  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_inside_of_themselves_change)  #515 (line in Coconut source)


def test_names_that_are_used_again_change() -> None:  #528 (line in Coconut source)
    @_coconut_tco  #529 (line in Coconut source)
    def outer(**more: T.Any) -> Schema:  #529 (line in Coconut source)
        return _coconut_tail_call_of(parsed)(  #530 (line in Coconut source)
            rec(  #531 (line in Coconut source)
                "Outer",  #532 (line in Coconut source)
                name="string",  #533 (line in Coconut source)
                inner=rec("Inner", id="int", **more),  #534 (line in Coconut source)
                other="Inner"))  #535 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(outer, None, lambda: {"T": lambda: T, "Schema": lambda: Schema})  #529 (line in Coconut source)


    new = outer(smell={"type": ["null", "string"], "default": None})  #539 (line in Coconut source)
    assert through(T.Any, outer(), new, {  #540 (line in Coconut source)
        "name": "Peone", "inner": {"id": 3}, "other": {"id": 5}  #541 (line in Coconut source)
        }) == Right({  #542 (line in Coconut source)
        "name": "Peone",  #543 (line in Coconut source)
        "inner": {"id": 3, "smell": None},  #544 (line in Coconut source)
        "other": {"id": 5, "smell": None}})  #545 (line in Coconut source)


# Unions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_that_are_used_again_change)  #528 (line in Coconut source)


def test_options() -> None:  #552 (line in Coconut source)
    schema = Union((Int(), Long(), String(), Float(), Array(Int()), Map(Int())))  #553 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[T.Any, int])] = [  #554 (line in Coconut source)
        (1, 0),  #555 (line in Coconut source)
        (2**40, 1),  #556 (line in Coconut source)
        ("a", 2),  #557 (line in Coconut source)
        (1.5, 3),  #558 (line in Coconut source)
        ([1,], 4),  #559 (line in Coconut source)
        ({"a": 1}, 5),  #560 (line in Coconut source)
        (InOption(1, 1), 1),  #561 (line in Coconut source)
        (InOption(3, 1), 3)]  #562 (line in Coconut source)
    assert [encodeValueWithSchema(schema, x)[0] // 2 for x, _ in cases] == [  #564 (line in Coconut source)
        i for _, i in cases]  #565 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and Either[str, str]  #567 (line in Coconut source)
    same = schemaFor(_coconut.Annotated['Either[str, str]', _coconut_type_expr_10])  #567 (line in Coconut source)
    assert same == Union((String(),))  #568 (line in Coconut source)
    dates = Union((Long(), Int(Date())))  #569 (line in Coconut source)
    assert encodeValueWithSchema(dates, fromGregorian(1970, 1, 2)) == b"\x02\x02"  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #552 (line in Coconut source)


def test_records_of_a_union() -> None:  #573 (line in Coconut source)
    schema = parsed(  #574 (line in Coconut source)
        [rec("Foo", stuff="string"), rec("NotFoo", stuff="string"), rec("Bar", x="int")])  #575 (line in Coconut source)
    data = [{"x": 1}, {"stuff": "a"}]  #577 (line in Coconut source)
    assert [encodeValueWithSchema(schema, x)[0] // 2 for x in data] == [2, 0]  #578 (line in Coconut source)


# JSON:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_records_of_a_union)  #573 (line in Coconut source)


def test_json() -> None:  #584 (line in Coconut source)
    schema = parsed(rec(  #585 (line in Coconut source)
        "a.R",  #586 (line in Coconut source)
        n=["null", "int", "string"],  #587 (line in Coconut source)
        r=["null", rec("S", x="bytes")],  #588 (line in Coconut source)
        xs={"type": "array", "items": "S"}))  #589 (line in Coconut source)
    given = {"n": {"string": "a"}, "r": {"a.S": {"x": "\xff"}}, "xs": [{"x": ""},]}  #591 (line in Coconut source)
    _coconut_case_match_to_2 = decodeAvroJSON(schema, toJSON(given))  #592 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #593 (line in Coconut source)
    if TYPE_CHECKING:  #593 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #593 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #593 (line in Coconut source)
        value = _coconut.unmatched  #593 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #593 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #593 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #593 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_2[0]  #593 (line in Coconut source)
            _coconut_case_match_check_2 = True  #593 (line in Coconut source)
    if _coconut_case_match_check_2:  #593 (line in Coconut source)
        value = _coconut_match_set_name_value  #593 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #593 (line in Coconut source)
        assert json.loads(encode(value)) == given  #594 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #595 (line in Coconut source)
        if TYPE_CHECKING:  #595 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #595 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #595 (line in Coconut source)
            problem = _coconut.unmatched  #595 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #595 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #595 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #595 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #595 (line in Coconut source)
                _coconut_case_match_check_2 = True  #595 (line in Coconut source)
        if _coconut_case_match_check_2:  #595 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #595 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #595 (line in Coconut source)
            pytest.fail(problem)  #596 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #592 (line in Coconut source)
        if TYPE_CHECKING:  #592 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #592 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #592 (line in Coconut source)
                _coconut.match_already_handled()  #592 (line in Coconut source)
            else:  #592 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #592 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #592 (line in Coconut source)

    assert (isinstance)(decodeAvroJSON(schema, toJSON({**given, "n": "a"})), Left)  #597 (line in Coconut source)
    assert (isinstance)(decodeAvroJSON(schema, toJSON({**given, "n": {"float": 1}})), Left)  #598 (line in Coconut source)
    assert (isinstance)(decodeAvroJSON(schema, toJSON({"n": None})), Left)  #599 (line in Coconut source)


# Containers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #584 (line in Coconut source)


@pytest.mark.parametrize(  #605 (line in Coconut source)
    "codec", [nullCodec, deflateCodec, bzip2Codec, xzCodec], ids=((lambda _coconut_obj: _coconut_obj.codecName) if TYPE_CHECKING else _coconut.operator.attrgetter("codecName")))  #606 (line in Coconut source)
@_coconut_lazy_annotated  #608 (line in Coconut source)
def test_containers(codec: Codec) -> None:  #608 (line in Coconut source)
    people = [Person(str(i), i, None if i % 2 else "a@b") for i in range(50)]  #609 (line in Coconut source)
    contents = unIO(encodeContainer(codec, [people[:20], people[20:]]))  #610 (line in Coconut source)
    assert list(decodeContainer(Person, contents)) == [*map(Right, people),]  #611 (line in Coconut source)
    assert list(decodeContainerWithEmbeddedSchema(T.Any, contents))[1] == Right(  #612 (line in Coconut source)
        {"name": "1", "age": 1, "email": None})  #613 (line in Coconut source)
    schema, blocks = T.cast(T.Any, decodeRawBlocks(contents)).x  #615 (line in Coconut source)
    assert schema == schemaFor(Person)  #616 (line in Coconut source)
    assert [(type(x), T.cast(T.Any, x).x[0]) for x in blocks] == [  #617 (line in Coconut source)
        (Right, 20),  #618 (line in Coconut source)
        (Right, 30)]  #619 (line in Coconut source)
    _, values = T.cast(  #621 (line in Coconut source)
        T.Any, decodeContainerValuesBytes(Person, schemaFor(Person), contents)  #622 (line in Coconut source)
        ).x  #623 (line in Coconut source)
    assert next(values) == Right((people[0], encodeValue(people[0])))  #624 (line in Coconut source)



def test_containers_with_mistakes() -> None:  #627 (line in Coconut source)
    contents = encodeContainerWithSync(nullCodec, Long(), b"s" * 16, [[1, 2], [3,]])  #628 (line in Coconut source)
    assert list(decodeContainer(int, contents)) == [Right(1), Right(2), Right(3)]  #629 (line in Coconut source)
    *good, bad = decodeContainer(int, contents[:-1] + b"!")  #630 (line in Coconut source)
    assert (good, bad) == (  #631 (line in Coconut source)
        [Right(1), Right(2)], Left("a block doesn't end with the container's sync bytes"))  #632 (line in Coconut source)
    assert list(decodeContainer(int, b"abc")) == [  #634 (line in Coconut source)
        Left("this isn't a container of Avro's"),]  #635 (line in Coconut source)
    assert list(decodeContainer(str, contents)) == [Left("long can't be read as string"),]  #637 (line in Coconut source)
    assert list(decodeContainer(int, encodeContainerWithSync(  #638 (line in Coconut source)
        nullCodec, Long(), b"s" * 16, []  #639 (line in Coconut source)
        ))) == []  #640 (line in Coconut source)
    assert (isinstance)(raised(lambda: encodeContainer(nullCodec, [])), SchemaError)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_containers_with_mistakes)  #627 (line in Coconut source)


def test_reading_a_container_as_something_else() -> None:  #644 (line in Coconut source)
    contents = encodeContainerWithSync(  #645 (line in Coconut source)
        deflateCodec, schemaFor(Person), b"s" * 16, [[ada,],])  #646 (line in Coconut source)
    reader = parsed(  #648 (line in Coconut source)
        rec("Person", age="double", tall={"type": "boolean", "default": False}))  #649 (line in Coconut source)
    assert list(decodeContainerWithReaderSchema(T.Any, reader, contents)) == [  #651 (line in Coconut source)
        Right({"age": 36.0, "tall": False}),]  #652 (line in Coconut source)


# Deriving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_a_container_as_something_else)  #644 (line in Coconut source)


_SHOP: T.Dict[str, T.Any] = {  #659 (line in Coconut source)
    "namespace": "com.shop",  #660 (line in Coconut source)
    "doc": "What someone \"wants\".",  #661 (line in Coconut source)
    **rec(  #662 (line in Coconut source)
        "Order",  #663 (line in Coconut source)
        id={"type": "string", "logicalType": "uuid"},  #664 (line in Coconut source)
        count="int",  #665 (line in Coconut source)
        color={"type": "enum", "name": "Color", "symbols": ["red", "blue"]},  #666 (line in Coconut source)
        price={"type": "bytes", "logicalType": "decimal", "precision": 9, "scale": 2},  #667 (line in Coconut source)
        at={"type": "long", "logicalType": "timestamp-millis"},  #668 (line in Coconut source)
        code={"type": "fixed", "name": "Code", "size": 2},  #669 (line in Coconut source)
        lines={  #670 (line in Coconut source)
            "type": "array",  #671 (line in Coconut source)
            "items": ["null", rec("Line", item="string", part_of=["null", "Line"])]},  #672 (line in Coconut source)
        second={"type": "Color", "default": "blue"},  #674 (line in Coconut source)
        note={"type": ["null", "string"], "default": None},  #675 (line in Coconut source)
        lambda_={"type": "double", "default": 1.5})}  #676 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #659 (line in Coconut source)


def test_deriving(monkeypatch) -> None:  #681 (line in Coconut source)
    schema = parsed(_SHOP)  #682 (line in Coconut source)
    code = deriveAvro_(schema)  #683 (line in Coconut source)
    assert """
@avroNamed("com.shop.Order", schema=schema_)
data Order(
    \\id: UUID,
    \\count: int,
    color: Color,
    price: Decimal,
    at: UTCTime,
    code: Code,
    lines: Line?[],
    second: Color = ColorBlue(),
    note: str? = None,
    lambda_: float = 1.5,
):
    \"\"\"What someone \\"wants\\".\"\"\"
""" in code, TYPE_CHECKING or _coconut_assert_msg('"""\n@avroNamed("com.shop.Order", schema=schema_)\ndata Order(\n    \\\\id: UUID,\n    \\\\count: int,\n    color: Color,\n    price: Decimal,\n    at: UTCTime,\n    code: Code,\n    lines: Line?[],\n    second: Color = ColorBlue(),\n    note: str? = None,\n    lambda_: float = 1.5,\n):\n    \\"\\"\\"What someone \\\\"wants\\\\".\\"\\"\\"\n""" in code', 'code', code)  #699 (line in Coconut source)
    made = compiled(monkeypatch, code)  #700 (line in Coconut source)
    Order, Line = made["Order"], made["Line"]  #701 (line in Coconut source)
    order = Order(  #702 (line in Coconut source)
        U.fromWords64(1, 2), 3, made["ColorRed"](), Dec("1.50"),  #703 (line in Coconut source)
        UTCTime(today, secondsToDiffTime(0)), b"ab", [Line("a", Line("b", None)), None])  #704 (line in Coconut source)
    assert schemaFor(Order) == schema  #706 (line in Coconut source)
    assert decodeValue(Order, encodeValue(order)) == Right(order)  #707 (line in Coconut source)
    assert encodeValue(order) == encodeValueWithSchema(schema, order)  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deriving)  #681 (line in Coconut source)


def test_derive_options(monkeypatch, tmp_path) -> None:  #711 (line in Coconut source)
    schema = parsed(rec("a.b.person", firstName="string"))  #712 (line in Coconut source)
    prefixed = deriveAvroWithOptions_(  #713 (line in Coconut source)
        DeriveOptions(mkPrefixedFieldName, HandleNamespaces()), schema)  #714 (line in Coconut source)
    assert 'data A_B_Person(\n    a_B_PersonFirstName: T.Annotated[str, FieldInfo("firstName")],' in (  #716 (line in Coconut source)
        prefixed)  #717 (line in Coconut source)
    made = compiled(monkeypatch, prefixed)["A_B_Person"]("Ada")  #719 (line in Coconut source)
    assert decodeValue(type(made), encodeValue(made)) == Right(made)  #720 (line in Coconut source)
    custom = deriveAvroWithOptions_(  #721 (line in Coconut source)
        DeriveOptions(  #722 (line in Coconut source)
            namespaceBehavior=Custom(lambda name, namespace: name.title() + namespace[0])),  #723 (line in Coconut source)
        schema)  #725 (line in Coconut source)
    assert "data Persona(" in custom, TYPE_CHECKING or _coconut_assert_msg('"data Persona(" in custom', 'custom', custom)  #727 (line in Coconut source)
    path = str(tmp_path / "person.avsc")  #728 (line in Coconut source)
    (tmp_path / "person.avsc").write_text(  #729 (line in Coconut source)
        json.dumps(rec("R", a=rec("S", x="int"), b="S")))  #730 (line in Coconut source)
    assert "data S(" in unIO(deriveAvro(path))  #732 (line in Coconut source)
    assert unIO(makeSchemaFrom(path, "S")) == parsed(rec("S", x="int"))  #733 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_derive_options)  #711 (line in Coconut source)
