#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x31640140

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_csv.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Data.Csv."""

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



import io  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import Maybe  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import Either  #6 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #6 (line in Coconut source)
from prelude.base.instances import instance  #7 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #8 (line in Coconut source)
import prelude.Data.Csv as C  #9 (line in Coconut source)
import prelude.Data.Csv.Builder as B  #10 (line in Coconut source)
import prelude.Data.Csv.Streaming as S  #11 (line in Coconut source)
from prelude.Data.Monoid import Sum  #12 (line in Coconut source)
from prelude.tests.helpers import raised  #13 (line in Coconut source)

if TYPE_CHECKING:  #15 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", '(_coconut.typing.Tuple[str, int])')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    Row = _coconut_type_alias('Row', '(_coconut.typing.Tuple[str, int])', _coconut.globals())  #15 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'int'), ("email", 'Maybe[str]')])):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('name', 'age', 'email')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        name: str  #17 (line in Coconut source)
        age: int  #17 (line in Coconut source)
        email: Maybe[str]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, email,) = _coconut.data_field_getters(3)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'email'))  #17 (line in Coconut source)

@C.deriveCSV(C.defaultOptions._replace(fieldLabelModifier=str.title))  #19 (line in Coconut source)
class City(_coconut.NamedTuple("City", [("name", 'str'), ("people", 'int')])):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('name', 'people')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        name: str  #20 (line in Coconut source)
        people: int  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, people,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    def __new__(cls, name: str, people: int=0):  #20 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, people))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #20 (line in Coconut source)
        _field_defaults = {"people": __new__.__defaults__[0]}  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'people'))  #20 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('x', 'y')  #22 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: '_coconut_typevar_A_0'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Pair(_coconut.NamedTuple("Pair", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Pair(_coconut_data_fields_Pair[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('x', 'y')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        x: _coconut_typevar_A_0  #22 (line in Coconut source)
        y: _coconut_typevar_A_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #22 (line in Coconut source)


class _coconut_union_Color(_coconut.union_base):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('Red', 'Green')  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Color = _coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #25 (line in Coconut source)
class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)



if TYPE_CHECKING:  #25 (line in Coconut source)
    Color = Red | Green  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Red, Green)  #25 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #25 (line in Coconut source)
    Color = _coconut_union_Color  #25 (line in Coconut source)

class Celsius(_coconut.NamedTuple("Celsius", [("degrees", 'float')])):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('degrees',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        degrees: float  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (degrees,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('degrees',))  #30 (line in Coconut source)


@instance(Celsius)  #33 (line in Coconut source)
class _CelsiusField():  #34 (line in Coconut source)
    def __toField__(self: T.Any) -> str:  #35 (line in Coconut source)
        return f"{self.degrees}C"  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    @_coconut_tco  #38 (line in Coconut source)
    def __parseField__(s: str) -> Either[str, Celsius]:  #38 (line in Coconut source)
        if s.endswith("C"):  #39 (line in Coconut source)
            return _coconut_tail_call_of(Right)(Celsius(float(s[:-1])))  #39 (line in Coconut source)
        return _coconut_tail_call_of(Left)("no unit")  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #39 (line in Coconut source)

people = [Person("Ada", 36, Just("ada@example.com")), Person("Alan", 41, nothing)]  #42 (line in Coconut source)


def test_records() -> None:  #45 (line in Coconut source)
    assert (  #46 (line in Coconut source)
        C.encode([("a", 1), ("b,c", 2), ('say "hi"', 3)])  #47 (line in Coconut source)
        == b'a,1\r\n"b,c",2\r\n"say ""hi""",3\r\n')  #48 (line in Coconut source)
    assert C.decode(Row, C.NoHeader(), "a,1\nb,2\n") == Right([("a", 1), ("b", 2)])  #50 (line in Coconut source)
    assert C.decode(Row, C.HasHeader(), b"name,n\r\na,1\r\n") == Right([("a", 1),])  #51 (line in Coconut source)
    assert C.decode(Row, C.NoHeader(), "a,1\nb,x\n") == Left(  #52 (line in Coconut source)
        'conversion error in record 2: field 2: expected Int, got "x"')  #53 (line in Coconut source)
    assert "3 fields" in C.decode(Row, C.NoHeader(), "a,1,2").x  #55 (line in Coconut source)
    assert C.decode(Person, C.NoHeader(), "Alan,41,") == Right([people[1],])  #56 (line in Coconut source)
    assert C.decode(T.List[float], C.NoHeader(), "1,2.5\n\n3\n") == Right(  #57 (line in Coconut source)
        [[1.0, 2.5], [3.0,]])  #58 (line in Coconut source)
    assert C.decode(T.Tuple[int, ...], C.NoHeader(), "1,2") == Right([(1, 2),])  #60 (line in Coconut source)
    assert C.decode(C.Only[int], C.NoHeader(), "1\n2") == Right([C.Only(1), C.Only(2)])  #61 (line in Coconut source)
    assert (C.decode(T.Any, C.NoHeader(), '"a\nb",c'), C.decode(T.Any, C.NoHeader(), "")) == (  #62 (line in Coconut source)
        Right([["a\nb", "c"],]), Right([]))  #63 (line in Coconut source)
    assert (isinstance)(C.decode(T.Any, C.NoHeader(), '"abc'), Left)  #65 (line in Coconut source)
    assert C.decode(Pair[int], C.NoHeader(), "1,2") == Right([Pair(1, 2),])  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_records)  #45 (line in Coconut source)


def test_named_records() -> None:  #69 (line in Coconut source)
    text = b"name,age,email\r\nAda,36,ada@example.com\r\nAlan,41,\r\n"  #70 (line in Coconut source)
    assert C.encodeDefaultOrderedByName(people) == text  #71 (line in Coconut source)
    assert C.decodeByName(Person, text) == Right((["name", "age", "email"], people))  #72 (line in Coconut source)
    assert (  #73 (line in Coconut source)
        C.encodeByName(["age", "name"], people) == b"age,name\r\n36,Ada\r\n41,Alan\r\n")  #74 (line in Coconut source)
    assert C.decodeByName(Person, "name,age\nAda,1") == Left(  #76 (line in Coconut source)
        'conversion error in record 1: no field named "email"')  #77 (line in Coconut source)
    assert C.decodeByName(Person, "name,age,email\nAda,x,") == Left(  #79 (line in Coconut source)
        'conversion error in record 1: field "age": expected Int, got "x"')  #80 (line in Coconut source)
    assert C.decodeByName(T.Dict[str, int], "a,b\n1,2") == Right(  #82 (line in Coconut source)
        (["a", "b"], [{"a": 1, "b": 2},]))  #83 (line in Coconut source)
    assert C.encodeByName(["b",], [{"a": 1, "b": 2},]) == b"b\r\n2\r\n"  #85 (line in Coconut source)
    assert (  #86 (line in Coconut source)
        ((isinstance)(C.decodeByName(Person, ""), Left), C.encodeDefaultOrderedByName([]))  #87 (line in Coconut source)
        == (True, b""))  #88 (line in Coconut source)
    assert C.encodeDefaultOrderedByName([], Person) == b"name,age,email\r\n"  #90 (line in Coconut source)
    assert (isinstance)(raised(lambda: C.encodeByName(["z",], people)), KeyError)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_named_records)  #69 (line in Coconut source)


def test_options() -> None:  #94 (line in Coconut source)
    assert (  #95 (line in Coconut source)
        C.encodeDefaultOrderedByName([City("Oslo", 5),]) == b"Name,People\r\nOslo,5\r\n")  #96 (line in Coconut source)
    assert C.decodeByName(City, "Name\nOslo") == Right((["Name",], [City("Oslo", 0),]))  #98 (line in Coconut source)
    assert C.headerOrder(City) == C.headerOrder(City("Oslo")) == ["Name", "People"]  #99 (line in Coconut source)
    tabs = C.defaultEncodeOptions._replace(encDelimiter="\t", encUseCrLf=False)  #100 (line in Coconut source)
    assert C.encodeWith(tabs, [("a,b", "c\td"),]) == b'a,b\t"c\td"\n'  #101 (line in Coconut source)
    assert C.decodeWith(C.DecodeOptions("\t"), T.Any, C.NoHeader(), "a,b\tc") == Right(  #102 (line in Coconut source)
        [["a,b", "c"],])  #103 (line in Coconut source)
    assert (  #105 (line in Coconut source)
        C.encodeWith(tabs._replace(encQuoting=C.QuoteAll()), [("a", 1),]) == b'"a"\t"1"\n')  #106 (line in Coconut source)
    assert (  #108 (line in Coconut source)
        C.encodeWith(tabs._replace(encQuoting=C.QuoteNone()), [('a"', 1),]) == b'a"\t1\n')  #109 (line in Coconut source)
    assert (  #111 (line in Coconut source)
        C.encodeDefaultOrderedByNameWith(  #112 (line in Coconut source)
            tabs._replace(encIncludeHeader=False), [City("Oslo", 5),])  #113 (line in Coconut source)
        == b"Oslo\t5\n")  #115 (line in Coconut source)
    assert C.decode(T.Any, C.NoHeader(), C.encode([["",], ["", ""]])) == Right(  #117 (line in Coconut source)
        [["",], ["", ""]])  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #94 (line in Coconut source)


def test_fields() -> None:  #122 (line in Coconut source)
    values = [  #123 (line in Coconut source)
        "a",  #124 (line in Coconut source)
        b"b",  #125 (line in Coconut source)
        1,  #126 (line in Coconut source)
        2.5,  #127 (line in Coconut source)
        True,  #128 (line in Coconut source)
        nothing,  #129 (line in Coconut source)
        Just(3),  #130 (line in Coconut source)
        Sum(4),  #131 (line in Coconut source)
        Red(),  #132 (line in Coconut source)
        Celsius(5.0),  #133 (line in Coconut source)
        Left("x"),  #134 (line in Coconut source)
        None]  #135 (line in Coconut source)
    types = [  #137 (line in Coconut source)
        str,  #138 (line in Coconut source)
        bytes,  #139 (line in Coconut source)
        int,  #140 (line in Coconut source)
        float,  #141 (line in Coconut source)
        bool,  #142 (line in Coconut source)
        Maybe[int],  #143 (line in Coconut source)
        Maybe[int],  #144 (line in Coconut source)
        Sum[int],  #145 (line in Coconut source)
        Color,  #146 (line in Coconut source)
        Celsius,  #147 (line in Coconut source)
        Either[str, int],  #148 (line in Coconut source)
        T.Optional[int]]  #149 (line in Coconut source)
    fields = list(map(C.toField, values))  #151 (line in Coconut source)
    assert fields == ["a", "b", "1", "2.5", "true", "", "3", "4", "Red", "5.0C", "x", ""]  #152 (line in Coconut source)
    assert [C.parseField(tp, s) for tp, s in zip(types, fields)] == [  #153 (line in Coconut source)
        Right(x) for x in values]  #154 (line in Coconut source)
    assert C.parseField(Either[str, int], "7") == Right(Right(7))  #156 (line in Coconut source)
    assert (C.parseField(Color, "Blue"), C.parseField(Celsius, "5")) == (  #157 (line in Coconut source)
        Left('expected Color, got "Blue"'), Left("no unit"))  #158 (line in Coconut source)
    assert (isinstance)(raised(lambda: C.toField({})), TypeError)  #160 (line in Coconut source)
    assert C.decode(T.Any, C.NoHeader(), b"\xff,1") == Right([["\udcff", "1"],])  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fields)  #122 (line in Coconut source)


def test_manual() -> None:  #164 (line in Coconut source)
    rec = C.namedRecord([C.namedField("x", 1), C.namedField("y", 2)])  #165 (line in Coconut source)
    assert (C.field(rec, "x", int), C.lookup(rec, "z"), C.index(["5",], 0, int), C.index([], 0)) == (  #166 (line in Coconut source)
        Right(1), Left('no field named "z"'), Right(5), Left("invalid field index 0"))  #167 (line in Coconut source)
    assert (  #169 (line in Coconut source)
        C.decodeWithP(  #170 (line in Coconut source)
            lambda rec: C.index(rec, 1, int), C.defaultDecodeOptions, C.NoHeader(), "a,1")  #171 (line in Coconut source)
        == Right([1,]))  #173 (line in Coconut source)
    assert C.decodeByNameWithP(lambda rec: C.field(rec, "b", int), C.defaultDecodeOptions, "a,b\n1,2") == Right(  #175 (line in Coconut source)
        (["a", "b"], [2,]))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_manual)  #164 (line in Coconut source)


def test_streaming_and_building() -> None:  #180 (line in Coconut source)
    lines = ["a,1\n", "b,x\n", "c,3\n"]  #181 (line in Coconut source)
    assert list(S.decode(Row, S.NoHeader(), lines)) == [  #182 (line in Coconut source)
        Right(("a", 1)),  #183 (line in Coconut source)
        Left('conversion error in record 2: field 2: expected Int, got "x"'),  #184 (line in Coconut source)
        Right(("c", 3))]  #185 (line in Coconut source)
    endless = (f"{i},{i}\n" for i in count())  #187 (line in Coconut source)
    assert list(_coconut_iter_getitem(S.decode(Row, S.HasHeader(), endless), _coconut.slice(None, 2))) == [  #188 (line in Coconut source)
        Right(("1", 1)), Right(("2", 2))]  #189 (line in Coconut source)
    names, rows = S.decodeByName(City, io.StringIO("Name,People\nOslo,5\n"))  #191 (line in Coconut source)
    assert (names, list(rows)) == (["Name", "People"], [Right(City("Oslo", 5)),])  #192 (line in Coconut source)
    assert [(isinstance)(r, Left) for r in S.decodeByName(City, [])[1]] == [True,]  #193 (line in Coconut source)
    built = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #194 (line in Coconut source)
        B.encodeHeader(["name", "age"]),  #195 (line in Coconut source)
        B.encodeNamedRecord(["name", "age"], people[0])),  #196 (line in Coconut source)
        B.encodeRecord(("x", 1))))  #197 (line in Coconut source)
    assert toLazyByteString(built) == b"name,age\r\nAda,36\r\nx,1\r\n"  #199 (line in Coconut source)
    assert (  #200 (line in Coconut source)
        toLazyByteString(B.encodeDefaultOrderedNamedRecord(City("Oslo", 5)))  #201 (line in Coconut source)
        == b"Oslo,5\r\n")  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streaming_and_building)  #180 (line in Coconut source)
