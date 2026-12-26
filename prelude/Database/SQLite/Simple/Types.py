#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e840c21

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/SQLite/Simple/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.SQLite.Simple.Types: SQLite's values, and the types that go in
queries.

Haskell's (a :. b), for a row that's made of one after another, is a tuple
of rows here: (User; Address), or (int; User).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.Data.Tuple.Only import Only  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Tuple.Only import fromOnly  # NOQA (re-exported)  #11 (line in Coconut source)


class _coconut_union_SQLData(_coconut.union_base):  #14 (line in Coconut source)
    """
    data SQLData = SQLInteger Int64 | SQLFloat Double | SQLText Text | SQLBlob ByteString | SQLNull
    """  #17 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SQLInteger], _coconut.typing.Type[SQLFloat], _coconut.typing.Type[SQLText], _coconut.typing.Type[SQLBlob], _coconut.typing.Type[SQLNull]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SQLData]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('SQLInteger', 'SQLFloat', 'SQLText', 'SQLBlob', 'SQLNull')  #14 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SQLData = _coconut.class_named(_coconut_py_str('SQLData'))(_coconut_union_SQLData)  #14 (line in Coconut source)
class SQLInteger(_coconut_union_SQLData, _coconut.NamedTuple("SQLInteger", [("value", 'int')]), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('value',)  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        value: int  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #18 (line in Coconut source)
class SQLFloat(_coconut_union_SQLData, _coconut.NamedTuple("SQLFloat", [("value", 'float')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('value',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        value: float  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #19 (line in Coconut source)
class SQLText(_coconut_union_SQLData, _coconut.NamedTuple("SQLText", [("value", 'str')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('value',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        value: str  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #20 (line in Coconut source)
class SQLBlob(_coconut_union_SQLData, _coconut.NamedTuple("SQLBlob", [("value", 'bytes')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('value',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        value: bytes  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #21 (line in Coconut source)
class SQLNull(_coconut_union_SQLData, _coconut.collections.namedtuple("SQLNull", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)



if TYPE_CHECKING:  #14 (line in Coconut source)
    SQLData = SQLInteger | SQLFloat | SQLText | SQLBlob | SQLNull  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_SQLData.__union_variants__ = (SQLInteger, SQLFloat, SQLText, SQLBlob, SQLNull)  #14 (line in Coconut source)
    _coconut_union_SQLData.__union__ = _coconut_union_SQLData  #14 (line in Coconut source)
    SQLData = _coconut_union_SQLData  #14 (line in Coconut source)

class Null(_coconut.collections.namedtuple("Null", ())):  #25 (line in Coconut source)
    """
    data Null = Null
    -- a column that's always NULL
    """  #29 (line in Coconut source)


    #: newtype Query = Query { fromQuery :: Text }
    #: -- never put values in a query yourself: give them as its parameters
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

if TYPE_CHECKING:  #34 (line in Coconut source)
    Query = _coconut.TypeAliasType("Query", 'str')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Query = _coconut_type_alias('Query', 'str', _coconut.globals())  #34 (line in Coconut source)



class NamedParam(_coconut.NamedTuple("NamedParam", [("name", 'str'), ("value", 'T.Any')])):  #37 (line in Coconut source)
    """
    data NamedParam where (:=) :: ToField v => Text -> v -> NamedParam
    -- the value of the parameter with a name, such as ":id"
    """  #41 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('name', 'value')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        name: str  #37 (line in Coconut source)
        value: T.Any  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value'))  #37 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    def fromSQLData(value: SQLData) -> T.Any:  #44 (line in Coconut source)
        """
    The Python value of some SQLData, with None for SQLNull.
    """  #44 (line in Coconut source)

        if _coconut.isinstance(value, SQLNull):  #49 (line in Coconut source)
            return None  #49 (line in Coconut source)
        x = value  #50 (line in Coconut source)
        return x.value  #50 (line in Coconut source)


else:  #44 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'SQLData', "return": 'T.Any'})  #44 (line in Coconut source)
    def fromSQLData(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    The Python value of some SQLData, with None for SQLNull.
    """  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SQLNull):  #49 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is SQLNull and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, SQLNull, 'SQLNull', 0)  #49 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)

                return None  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)

                return x.value  #50 (line in Coconut source)



        if _coconut_match_check_0 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromSQLData', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




if TYPE_CHECKING:  #53 (line in Coconut source)
    def _sql_data(x: T.Any) -> SQLData:  #53 (line in Coconut source)
        """The SQLData that a value from sqlite3 is."""  #53 (line in Coconut source)

        if x is None:  #56 (line in Coconut source)
            return SQLNull()  #56 (line in Coconut source)
        if _coconut.isinstance(x, int):  #57 (line in Coconut source)
            _coconut_case_x_0 = x  #57 (line in Coconut source)
            return SQLInteger(_coconut_case_x_0)  #57 (line in Coconut source)
        if _coconut.isinstance(x, float):  #58 (line in Coconut source)
            _coconut_case_x_1 = x  #58 (line in Coconut source)
            return SQLFloat(_coconut_case_x_1)  #58 (line in Coconut source)
        if _coconut.isinstance(x, str):  #59 (line in Coconut source)
            _coconut_case_x_2 = x  #59 (line in Coconut source)
            return SQLText(_coconut_case_x_2)  #59 (line in Coconut source)
        return SQLBlob(x)  #60 (line in Coconut source)


else:  #53 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'SQLData'})  #53 (line in Coconut source)
    def _sql_data(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """The SQLData that a value from sqlite3 is."""  #53 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #53 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not _coconut_match_check_1:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                if _coconut_match_args[0] is None:  #56 (line in Coconut source)
                    if not _coconut_match_kwargs:  #56 (line in Coconut source)
                        _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)

                return SQLNull()  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, int):  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                x = _coconut_match_set_name_x  #57 (line in Coconut source)

                return SQLInteger(x)  #57 (line in Coconut source)

        if not _coconut_match_check_1:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, float):  #58 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_1 = True  #58 (line in Coconut source)
            if _coconut_match_check_1:  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)

                return SQLFloat(x)  #58 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, str):  #59 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_1 = True  #59 (line in Coconut source)
            if _coconut_match_check_1:  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)

                return SQLText(x)  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #60 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_1 = True  #60 (line in Coconut source)
            if _coconut_match_check_1:  #60 (line in Coconut source)
                x = _coconut_match_set_name_x  #60 (line in Coconut source)

                return SQLBlob(x)  #60 (line in Coconut source)



        if _coconut_match_check_1 is False:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sql_data', _coconut_match_args, _coconut_match_kwargs)  #53 (line in Coconut source)




if TYPE_CHECKING:  #63 (line in Coconut source)
    def _type_name_of(value: SQLData) -> str:  #63 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #63 (line in Coconut source)
            if _coconut.isinstance(value, SQLInteger) or _coconut.isinstance(value, SQLFloat) or _coconut.isinstance(value, SQLText) or _coconut.isinstance(value, SQLBlob) or _coconut.isinstance(value, SQLNull):  #63 (line in Coconut source)
                pass  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                _coconut.match_must_be_total(value)  #63 (line in Coconut source)
        if _coconut.isinstance(value, SQLInteger):  #65 (line in Coconut source)
            return "INTEGER"  #65 (line in Coconut source)
        if _coconut.isinstance(value, SQLFloat):  #66 (line in Coconut source)
            return "FLOAT"  #66 (line in Coconut source)
        if _coconut.isinstance(value, SQLText):  #67 (line in Coconut source)
            return "TEXT"  #67 (line in Coconut source)
        if _coconut.isinstance(value, SQLBlob):  #68 (line in Coconut source)
            return "BLOB"  #68 (line in Coconut source)
        if _coconut.isinstance(value, SQLNull):  #69 (line in Coconut source)
            return "NULL"  #69 (line in Coconut source)


        raise _coconut.NotImplementedError  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_match_params('1 value', {"value": 'SQLData', "return": 'str'})  #63 (line in Coconut source)
    def _type_name_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if not _coconut_match_check_2:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, SQLInteger):  #65 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is SQLInteger and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, SQLInteger, 'SQLInteger', 1)  #65 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_2 = True  #65 (line in Coconut source)
            if _coconut_match_check_2:  #65 (line in Coconut source)

                return "INTEGER"  #65 (line in Coconut source)

        if not _coconut_match_check_2:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SQLFloat):  #66 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is SQLFloat and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, SQLFloat, 'SQLFloat', 1)  #66 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_2 = True  #66 (line in Coconut source)
            if _coconut_match_check_2:  #66 (line in Coconut source)

                return "FLOAT"  #66 (line in Coconut source)

        if not _coconut_match_check_2:  #67 (line in Coconut source)
            if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, SQLText):  #67 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is SQLText and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, SQLText, 'SQLText', 1)  #67 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_2 = True  #67 (line in Coconut source)
            if _coconut_match_check_2:  #67 (line in Coconut source)

                return "TEXT"  #67 (line in Coconut source)

        if not _coconut_match_check_2:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, SQLBlob):  #68 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is SQLBlob and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, SQLBlob, 'SQLBlob', 1)  #68 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_2 = True  #68 (line in Coconut source)
            if _coconut_match_check_2:  #68 (line in Coconut source)

                return "BLOB"  #68 (line in Coconut source)

        if not _coconut_match_check_2:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, SQLNull):  #69 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is SQLNull and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, SQLNull, 'SQLNull', 0)  #69 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_2 = True  #69 (line in Coconut source)
            if _coconut_match_check_2:  #69 (line in Coconut source)

                return "NULL"  #69 (line in Coconut source)



        if _coconut_match_check_2 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_name_of', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




__all__ = [  #72 (line in Coconut source)
    "SQLInteger",  #73 (line in Coconut source)
    "SQLFloat",  #74 (line in Coconut source)
    "SQLText",  #75 (line in Coconut source)
    "SQLBlob",  #76 (line in Coconut source)
    "SQLNull",  #77 (line in Coconut source)
    "Query",  #78 (line in Coconut source)
    "SQLData",  #79 (line in Coconut source)
    "Null",  #80 (line in Coconut source)
    "Only",  #81 (line in Coconut source)
    "fromOnly",  #82 (line in Coconut source)
    "NamedParam",  #83 (line in Coconut source)
    "fromSQLData"]  #84 (line in Coconut source)
