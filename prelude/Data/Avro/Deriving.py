#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb38e0241

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Avro/Deriving.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Avro.Deriving (the avro package): data types from schemas. Haskell makes them
while it compiles; here, deriveAvro writes their code, for a file of their own:

    putStr =<<< deriveAvro("person.avsc")

For a schema of a person with a name, an age, and maybe an email address, that's

    import typing as T

    from prelude.Data.Avro import avroNamed
    from prelude.Data.Avro.Deriving import makeSchemaFromText

    schema_: T.Any = makeSchemaFromText(r\'\'\'{"type": "record", ...}\'\'\')


    @avroNamed("com.example.Person", schema=schema_)
    data Person(
        name: str,
        age: int,
        email: str? = None,
    )

which can be read and written as is, with the same schema.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import re as _re  #27 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)

from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.base.io import readFile  #30 (line in Coconut source)
from prelude.base.source import declared  #31 (line in Coconut source)
from prelude.base.source import safe_name  #31 (line in Coconut source)
from prelude.Data.Aeson import encode  #32 (line in Coconut source)
from prelude.Data.Avro.Internal.Container import right  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import definition_in  #34 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Array  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Boolean  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DArray  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DBoolean  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DEnum  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DNull  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DString  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DUnion  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Date  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Decimal  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DefaultValue  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Double  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Enum  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Field  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Fixed  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Float  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Int  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import LocalTimestampMicros  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import LocalTimestampMillis  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Long  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Map  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import NamedType  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Null  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Record  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Schema  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import String  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimeMicros  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimeMillis  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimestampMicros  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimestampMillis  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TypeName  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import UUID  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Union  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import logicalTypeOf  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import parseSchema  #35 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import renderFullname  #35 (line in Coconut source)


class _coconut_union_NamespaceBehavior(_coconut.union_base):  #44 (line in Coconut source)
    """
    data NamespaceBehavior
    -- what a type called com.example.Foo is called here: Foo, or Com_example_Foo,
    --  or what a function makes of its name and its namespace
    """  #49 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[IgnoreNamespaces], _coconut.typing.Type[HandleNamespaces], _coconut.typing.Type[Custom]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NamespaceBehavior]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('IgnoreNamespaces', 'HandleNamespaces', 'Custom')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NamespaceBehavior = _coconut.class_named(_coconut_py_str('NamespaceBehavior'))(_coconut_union_NamespaceBehavior)  #44 (line in Coconut source)
class IgnoreNamespaces(_coconut_union_NamespaceBehavior, _coconut.collections.namedtuple("IgnoreNamespaces", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class HandleNamespaces(_coconut_union_NamespaceBehavior, _coconut.collections.namedtuple("HandleNamespaces", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class Custom(_coconut_union_NamespaceBehavior, _coconut.NamedTuple("Custom", [("func", '_coconut.typing.Callable[[str, _coconut.typing.Sequence[str]], str]')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('func',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        func: _coconut.typing.Callable[[str, _coconut.typing.Sequence[str]], str]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #52 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    NamespaceBehavior: _coconut.typing.TypeAlias = IgnoreNamespaces | HandleNamespaces | Custom  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_NamespaceBehavior.__union_variants__ = (IgnoreNamespaces, HandleNamespaces, Custom)  #44 (line in Coconut source)
    _coconut_union_NamespaceBehavior.__union__ = _coconut_union_NamespaceBehavior  #44 (line in Coconut source)
    NamespaceBehavior = _coconut_union_NamespaceBehavior  #44 (line in Coconut source)

def mkPrefixedFieldName(prefix: str, field: Field) -> str:  #55 (line in Coconut source)
    """
    mkPrefixedFieldName :: Text -> Field -> Text
    -- with its type's name, as personName. (Haskell needs that, since fields are
    --  functions there)
    """  #60 (line in Coconut source)
    return prefix[:1].lower() + prefix[1:] + field.fldName[:1].upper() + field.fldName[1:]  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPrefixedFieldName)  #55 (line in Coconut source)


def mkAsIsFieldName(_prefix: str, field: Field) -> str:  #64 (line in Coconut source)
    """
    mkAsIsFieldName :: Text -> Field -> Text
    """  #67 (line in Coconut source)
    return field.fldName  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkAsIsFieldName)  #64 (line in Coconut source)


class DeriveOptions(_coconut.NamedTuple("DeriveOptions", [("fieldNameBuilder", '_coconut.typing.Callable[[str, Field], str]'), ("namespaceBehavior", 'NamespaceBehavior')])):  #71 (line in Coconut source)
    """
    data DeriveOptions
    """  #77 (line in Coconut source)


    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('fieldNameBuilder', 'namespaceBehavior')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        fieldNameBuilder: _coconut.typing.Callable[[str, Field], str]  #71 (line in Coconut source)
        namespaceBehavior: NamespaceBehavior  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldNameBuilder, namespaceBehavior,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    def __new__(cls,  #71 (line in Coconut source)
        fieldNameBuilder: _coconut.typing.Callable[[str, Field], str]=mkAsIsFieldName,  #72 (line in Coconut source)
        namespaceBehavior: NamespaceBehavior=IgnoreNamespaces()):  #73 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldNameBuilder, namespaceBehavior))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #71 (line in Coconut source)
        _field_defaults = {"fieldNameBuilder": __new__.__defaults__[0], "namespaceBehavior": __new__.__defaults__[1]}  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldNameBuilder', 'namespaceBehavior'))  #71 (line in Coconut source)

defaultDeriveOptions: DeriveOptions = DeriveOptions()  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


# Schemas:


@_coconut_tco  #86 (line in Coconut source)
def makeSchemaFromText(text: _coconut.typing.Union[str, bytes]) -> Schema:  #86 (line in Coconut source)
    """
    makeSchemaFromByteString :: ByteString -> Q Exp
    -- raises a SchemaError if it's not a schema
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(right)(parseSchema(text))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSchemaFromText)  #86 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def makeSchema(path: str) -> IO[Schema]:  #94 (line in Coconut source)
    """
    makeSchema :: FilePath -> Q Exp
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(readFile(path).__fmap__)(makeSchemaFromText)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSchema)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def makeSchemaFrom(path: str, name: str) -> IO[Schema]:  #101 (line in Coconut source)
    """
    makeSchemaFrom :: FilePath -> Text -> Q Exp
    -- something that's inside of a file's schema, by its name
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(makeSchema(path).__fmap__)(_coconut_complex_partial(definition_in, {1: name}, 2, ()))  #106 (line in Coconut source)


# Code:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeSchemaFrom)  #101 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def deriveAvro(path: str) -> IO[str]:  #112 (line in Coconut source)
    """
    deriveAvro :: FilePath -> Q [Dec]
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(deriveAvroWithOptions)(defaultDeriveOptions, path)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveAvro)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def deriveAvroWithOptions(options: DeriveOptions, path: str) -> IO[str]:  #119 (line in Coconut source)
    """
    deriveAvroWithOptions :: DeriveOptions -> FilePath -> Q [Dec]
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(makeSchema(path).__fmap__)(_coconut_partial(deriveAvroWithOptions_, options))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveAvroWithOptions)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def deriveAvro_(schema: Schema) -> str:  #126 (line in Coconut source)
    """
    deriveAvro' :: Schema -> Q [Dec]
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(deriveAvroWithOptions_)(defaultDeriveOptions, schema)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveAvro_)  #126 (line in Coconut source)


def deriveAvroWithOptions_(options: DeriveOptions, schema: Schema) -> str:  #133 (line in Coconut source)
    """
    deriveAvroWithOptions' :: DeriveOptions -> Schema -> Q [Dec]
    """  #136 (line in Coconut source)
    _coconut_where_definitions_0 = [_definition(options, x) for x in _in_order(schema)]  #142 (line in Coconut source)
    _coconut_where_body_0 = "\n".join(_coconut_where_definitions_0)  #143 (line in Coconut source)


    return "\n\n\n".join([  #137 (line in Coconut source)
        "\n".join(['"""Types from an Avro schema."""', "", *_imports(_coconut_where_body_0)]).rstrip(),  #138 (line in Coconut source)
        f"schema_: T.Any = makeSchemaFromText(r'''{_raw(encode(schema).decode('utf-8'))}''')", *  #139 (line in Coconut source)
        _coconut_where_definitions_0]) + "\n"  #141 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveAvroWithOptions_)  #133 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _raw(text: str) -> str:  #146 (line in Coconut source)
    """JSON that can be between three single quotes."""  #147 (line in Coconut source)
    return _coconut_tail_call_of(text.replace)("'", "\\u0027")  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #146 (line in Coconut source)


def _imports(body: str) -> T.List[str]:  #151 (line in Coconut source)
    _coconut_where__is_used_0 = lambda name: _re.search(fr"\b{name}\b", body) is not None  #169 (line in Coconut source)
    _coconut_where_clock_0 = [*filter(_coconut_where__is_used_0, ("DiffTime", "UTCTime")),]  #170 (line in Coconut source)


    return [  #152 (line in Coconut source)
        *(["from decimal import Decimal",] if _coconut_where__is_used_0("Decimal") else []),  #153 (line in Coconut source)
        "import typing as T",  #154 (line in Coconut source)
        "",  #155 (line in Coconut source)
        "from prelude.Data.Avro import " + ", ".join(  #156 (line in Coconut source)
            [*(["FieldInfo",] if _coconut_where__is_used_0("FieldInfo") else []), "avroNamed"]),  #157 (line in Coconut source)
        "from prelude.Data.Avro.Deriving import makeSchemaFromText",  #159 (line in Coconut source)
        *(["from prelude.Data.Time.Calendar import Day",] if _coconut_where__is_used_0("Day") else []),  #160 (line in Coconut source)
        *([f"from prelude.Data.Time.Clock import {', '.join(_coconut_where_clock_0)}",] if _coconut_where_clock_0 else []), *(  #161 (line in Coconut source)
            ["from prelude.Data.Time.LocalTime import LocalTime",] if  #163 (line in Coconut source)
            _coconut_where__is_used_0("LocalTime")  #164 (line in Coconut source)
            else []),  #165 (line in Coconut source)
        *(["from prelude.Data.UUID import UUID",] if _coconut_where__is_used_0("UUID") else [])]  #167 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imports)  #151 (line in Coconut source)


def _inside(schema: Schema) -> T.Tuple[Schema, ...]:  #173 (line in Coconut source)
    _coconut_case_match_to_0 = schema  #174 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #175 (line in Coconut source)
        _coconut_match_set_name_item = _coconut.unmatched  #175 (line in Coconut source)
        item = _coconut.unmatched  #175 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #175 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Array, 'Array', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #175 (line in Coconut source)
            _coconut_match_set_name_item = _coconut_match_temp_0[0]  #175 (line in Coconut source)
            _coconut_case_match_check_0 = True  #175 (line in Coconut source)
    if _coconut_case_match_check_0:  #175 (line in Coconut source)
        item = _coconut_match_set_name_item  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
        return (item,)  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #176 (line in Coconut source)
            _coconut_match_set_name_values = _coconut.unmatched  #176 (line in Coconut source)
            values = _coconut.unmatched  #176 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Map if TYPE_CHECKING or _coconut_type(Map) is _coconut_type else _coconut_checkable(Map)):  #176 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Map, 'Map', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #176 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_temp_1[0]  #176 (line in Coconut source)
                _coconut_case_match_check_0 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_0:  #176 (line in Coconut source)
            values = _coconut_match_set_name_values  #176 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #176 (line in Coconut source)
            return (values,)  #176 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #177 (line in Coconut source)
            _coconut_match_set_name_options = _coconut.unmatched  #177 (line in Coconut source)
            options = _coconut.unmatched  #177 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #177 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Union, 'Union', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #177 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_2[0]  #177 (line in Coconut source)
                _coconut_case_match_check_0 = True  #177 (line in Coconut source)
        if _coconut_case_match_check_0:  #177 (line in Coconut source)
            options = _coconut_match_set_name_options  #177 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
            return options  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #178 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #178 (line in Coconut source)
            fields = _coconut.unmatched  #178 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Record if TYPE_CHECKING or _coconut_type(Record) is _coconut_type else _coconut_checkable(Record)):  #178 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Record, 'Record', 4)  # type: _coconut_matched_fields  #178 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #178 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_3[1]  #178 (line in Coconut source)
                _coconut_case_match_check_0 = True  #178 (line in Coconut source)
        if _coconut_case_match_check_0:  #178 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #178 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #178 (line in Coconut source)
            return tuple((field.fldType for field in fields))  #178 (line in Coconut source)
    return ()  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #173 (line in Coconut source)


def _in_order(schema: Schema) -> T.List[T.Any]:  #182 (line in Coconut source)
    """Everything with a name, after what it needs as far as that's possible."""  #183 (line in Coconut source)
    return [  #184 (line in Coconut source)
        *flatten(map(_in_order, _inside(schema))),  #185 (line in Coconut source)
        *([schema,] if (isinstance)(schema, (Record, Enum, Fixed)) else [])]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _type_name(options: DeriveOptions, name: TypeName) -> str:  #190 (line in Coconut source)
    _coconut_case_match_to_1 = options.namespaceBehavior  #191 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #192 (line in Coconut source)
    if TYPE_CHECKING:  #192 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #192 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, IgnoreNamespaces):  #192 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is IgnoreNamespaces and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, IgnoreNamespaces, 'IgnoreNamespaces', 0)  #192 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #192 (line in Coconut source)
            _coconut_case_match_check_1 = True  #192 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #192 (line in Coconut source)
        return _coconut_tail_call_of(_capital)(name.baseName)  #192 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #193 (line in Coconut source)
        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #193 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, HandleNamespaces):  #193 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is HandleNamespaces and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, HandleNamespaces, 'HandleNamespaces', 0)  #193 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #193 (line in Coconut source)
                _coconut_case_match_check_1 = True  #193 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #193 (line in Coconut source)
            return ("_".join(map(_capital, (*name.namespace, name.baseName))))  #194 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #196 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #196 (line in Coconut source)
            func = _coconut.unmatched  #196 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Custom):  #196 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Custom and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Custom, 'Custom', 1)  #196 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #196 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6[0]  #196 (line in Coconut source)
                _coconut_case_match_check_1 = True  #196 (line in Coconut source)
        if _coconut_case_match_check_1:  #196 (line in Coconut source)
            func = _coconut_match_set_name_func  #196 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #196 (line in Coconut source)
            return _coconut_tail_call_of(func)(name.baseName, name.namespace)  #196 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #191 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, IgnoreNamespaces) or _coconut.isinstance(_coconut_case_match_to_1, HandleNamespaces) or _coconut.isinstance(_coconut_case_match_to_1, Custom):  #191 (line in Coconut source)
                _coconut.match_already_handled()  #191 (line in Coconut source)
            else:  #191 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #191 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #191 (line in Coconut source)

    raise _coconut_MatchError('match options.namespaceBehavior:', _coconut_case_match_to_1)  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #190 (line in Coconut source)


def _capital(name: str) -> str:  #199 (line in Coconut source)
    return name[:1].upper() + name[1:]  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_capital)  #199 (line in Coconut source)


def _definition(options: DeriveOptions, schema: _coconut.typing.Union[Record, Enum, Fixed]) -> str:  #202 (line in Coconut source)
    name = _type_name(options, schema.name)  #203 (line in Coconut source)
    named = f'@avroNamed("{renderFullname(schema.name)}", schema=schema_)'  #204 (line in Coconut source)
    _coconut_case_match_to_2 = schema  #205 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #206 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #206 (line in Coconut source)
        _coconut_match_set_name_size = _coconut.unmatched  #206 (line in Coconut source)
        size = _coconut.unmatched  #206 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Fixed if TYPE_CHECKING or _coconut_type(Fixed) is _coconut_type else _coconut_checkable(Fixed)):  #206 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, Fixed, 'Fixed', 4)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #206 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_match_temp_7[1]  #206 (line in Coconut source)
            _coconut_case_match_check_2 = True  #206 (line in Coconut source)
    if _coconut_case_match_check_2:  #206 (line in Coconut source)
        size = _coconut_match_set_name_size  #206 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #206 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            assert _coconut.isinstance(schema, Fixed)  #206 (line in Coconut source)
        return f"type {name} = {_type(options, None, schema)}  # ({size} bytes)"  #207 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #208 (line in Coconut source)
            _coconut_match_set_name_symbols = _coconut.unmatched  #208 (line in Coconut source)
            _coconut_match_set_name_doc = _coconut.unmatched  #208 (line in Coconut source)
            symbols = _coconut.unmatched  #208 (line in Coconut source)
            doc = _coconut.unmatched  #208 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Enum if TYPE_CHECKING or _coconut_type(Enum) is _coconut_type else _coconut_checkable(Enum)):  #208 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, Enum, 'Enum', 5)  # type: _coconut_matched_fields  #208 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #208 (line in Coconut source)
                _coconut_match_set_name_symbols = _coconut_match_temp_8[1]  #208 (line in Coconut source)
                _coconut_match_set_name_doc = _coconut_match_temp_8[3]  #208 (line in Coconut source)
                _coconut_case_match_check_2 = True  #208 (line in Coconut source)
        if _coconut_case_match_check_2:  #208 (line in Coconut source)
            symbols = _coconut_match_set_name_symbols  #208 (line in Coconut source)
            doc = _coconut_match_set_name_doc  #208 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #208 (line in Coconut source)
            return "\n".join([  #209 (line in Coconut source)
                named,  #210 (line in Coconut source)
                f"union {name}:",  #211 (line in Coconut source)
                *_docstring(doc),  #212 (line in Coconut source)
                *(f"    data {name}{_capital(symbol)}()" for symbol in symbols)])  #213 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #215 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #215 (line in Coconut source)
            _coconut_match_set_name_doc = _coconut.unmatched  #215 (line in Coconut source)
            fields = _coconut.unmatched  #215 (line in Coconut source)
            doc = _coconut.unmatched  #215 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Record if TYPE_CHECKING or _coconut_type(Record) is _coconut_type else _coconut_checkable(Record)):  #215 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_2, Record, 'Record', 4)  # type: _coconut_matched_fields  #215 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #215 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_9[1]  #215 (line in Coconut source)
                _coconut_match_set_name_doc = _coconut_match_temp_9[3]  #215 (line in Coconut source)
                _coconut_case_match_check_2 = True  #215 (line in Coconut source)
        if _coconut_case_match_check_2:  #215 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #215 (line in Coconut source)
            doc = _coconut_match_set_name_doc  #215 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #215 (line in Coconut source)
            return "\n".join([  #216 (line in Coconut source)
                named,  #217 (line in Coconut source)
                f"data {name}(" + ("" if fields else ")") + (  #218 (line in Coconut source)
                    ":" if doc and not fields else ""),  #219 (line in Coconut source)
                *_fields(options, name, fields),  #221 (line in Coconut source)
                *([")" + (":" if doc else ""),] if fields else []),  #222 (line in Coconut source)
                *_docstring(doc)])  #223 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #205 (line in Coconut source)
        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #205 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Fixed, 4)[0] or Fixed) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Enum, 5)[0] or Enum) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Record, 4)[0] or Record):  #205 (line in Coconut source)
                _coconut.match_already_handled()  #205 (line in Coconut source)
            else:  #205 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #205 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #205 (line in Coconut source)
            assert not _coconut.isinstance(schema, (_coconut.unhandled_data_type(Fixed, 4)[0] or Fixed, _coconut.unhandled_data_type(Enum, 5)[0] or Enum, _coconut.unhandled_data_type(Record, 4)[0] or Record))  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_definition)  #202 (line in Coconut source)


def _docstring(doc: _coconut.typing.Optional[str]) -> T.List[str]:  #227 (line in Coconut source)
    return [f'    """{_escaped(doc)}"""',] if doc else []  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_docstring)  #227 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _escaped(doc: str) -> str:  #231 (line in Coconut source)
    return _coconut_tail_call_of(doc.replace("\\", "\\\\").replace)('"', '\\"')  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #231 (line in Coconut source)


def _fields(options: DeriveOptions, prefix: str, fields: _coconut.typing.Sequence[Field]) -> T.List[str]:  #235 (line in Coconut source)
    """A record's fields, of which only the last ones can have defaults."""  #236 (line in Coconut source)
    _coconut_where_names_0 = [safe_name(options.fieldNameBuilder(prefix, field)) for field in fields]  #242 (line in Coconut source)
    _coconut_where_defaults_0 = [  #243 (line in Coconut source)
        None if field.fldDefault is None else _literal(options, field.fldDefault)  #244 (line in Coconut source)
        for field in fields]  #245 (line in Coconut source)
    _coconut_where_first_0 = max((i + 1 for i, x in enumerate(_coconut_where_defaults_0) if x is None), default=0)  #247 (line in Coconut source)


    return [  #237 (line in Coconut source)
        f"    {declared(name)}: {_field_type(options, name, field)}"  #238 (line in Coconut source)
        + (f" = {default}," if i >= _coconut_where_first_0 else ",")  #239 (line in Coconut source)
        for i, (name, field, default) in enumerate(zip(_coconut_where_names_0, fields, _coconut_where_defaults_0))]  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields)  #235 (line in Coconut source)


def _field_type(options: DeriveOptions, name: str, field: Field) -> str:  #250 (line in Coconut source)
    _coconut_where_tp_0 = _type(options, field.fldType, field.fldType)  #255 (line in Coconut source)


    return (_coconut_where_tp_0 if name == field.fldName  #252 (line in Coconut source)
        else f'T.Annotated[{_coconut_where_tp_0}, FieldInfo("{field.fldName}")]')  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_type)  #250 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def _type(options: DeriveOptions, _whole: T.Any, schema: Schema) -> str:  #258 (line in Coconut source)
    """A schema's type."""  #259 (line in Coconut source)
    _coconut_case_match_to_3 = schema  #260 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #261 (line in Coconut source)
    if TYPE_CHECKING:  #261 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #261 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #261 (line in Coconut source)
        name = _coconut.unmatched  #261 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, NamedType if TYPE_CHECKING or _coconut_type(NamedType) is _coconut_type else _coconut_checkable(NamedType)):  #261 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_3, NamedType, 'NamedType', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #261 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_10[0]  #261 (line in Coconut source)
            _coconut_case_match_check_3 = True  #261 (line in Coconut source)
    if _coconut_case_match_check_3:  #261 (line in Coconut source)
        name = _coconut_match_set_name_name  #261 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #261 (line in Coconut source)
        return _coconut_tail_call_of(_type_name)(options, name)  #261 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #262 (line in Coconut source)
        if TYPE_CHECKING:  #262 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #262 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #262 (line in Coconut source)
            name = _coconut.unmatched  #262 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Record if TYPE_CHECKING or _coconut_type(Record) is _coconut_type else _coconut_checkable(Record)):  #262 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_3, Record, 'Record', 4)  # type: _coconut_matched_fields  #262 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #262 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_11[0]  #262 (line in Coconut source)
                _coconut_case_match_check_3 = True  #262 (line in Coconut source)
        if _coconut_case_match_check_3:  #262 (line in Coconut source)
            name = _coconut_match_set_name_name  #262 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #262 (line in Coconut source)
            return _coconut_tail_call_of(_type_name)(options, name)  #262 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #263 (line in Coconut source)
        if TYPE_CHECKING:  #263 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #263 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #263 (line in Coconut source)
            name = _coconut.unmatched  #263 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Enum if TYPE_CHECKING or _coconut_type(Enum) is _coconut_type else _coconut_checkable(Enum)):  #263 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_3, Enum, 'Enum', 5)  # type: _coconut_matched_fields  #263 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #263 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_12[0]  #263 (line in Coconut source)
                _coconut_case_match_check_3 = True  #263 (line in Coconut source)
        if _coconut_case_match_check_3:  #263 (line in Coconut source)
            name = _coconut_match_set_name_name  #263 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #263 (line in Coconut source)
            return _coconut_tail_call_of(_type_name)(options, name)  #263 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #264 (line in Coconut source)
        if TYPE_CHECKING:  #264 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #264 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #264 (line in Coconut source)
            name = _coconut.unmatched  #264 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Fixed if TYPE_CHECKING or _coconut_type(Fixed) is _coconut_type else _coconut_checkable(Fixed)):  #264 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_3, Fixed, 'Fixed', 4)  # type: _coconut_matched_fields  #264 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #264 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_13[0]  #264 (line in Coconut source)
                _coconut_case_match_check_3 = True  #264 (line in Coconut source)
        if _coconut_case_match_check_3:  #264 (line in Coconut source)
            name = _coconut_match_set_name_name  #264 (line in Coconut source)
        if _coconut_case_match_check_3 and not (_whole is not None):  #264 (line in Coconut source)
            _coconut_case_match_check_3 = False  #264 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                assert _whole is not None  #264 (line in Coconut source)
            return _coconut_tail_call_of(_type_name)(options, name)  #264 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #265 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #265 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_3, Null, 'Null', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #265 (line in Coconut source)
                _coconut_case_match_check_3 = True  #265 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #265 (line in Coconut source)
            return "None"  #265 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #266 (line in Coconut source)
        if TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #266 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Boolean if TYPE_CHECKING or _coconut_type(Boolean) is _coconut_type else _coconut_checkable(Boolean)):  #266 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_3, Boolean, 'Boolean', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #266 (line in Coconut source)
                _coconut_case_match_check_3 = True  #266 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #266 (line in Coconut source)
            return "bool"  #266 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #267 (line in Coconut source)
        _coconut_case_match_check_3 = True  #267 (line in Coconut source)
        if _coconut_case_match_check_3:  #267 (line in Coconut source)
            _coconut_case_match_check_3 = False  #267 (line in Coconut source)
            if not _coconut_case_match_check_3:  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Float if TYPE_CHECKING or _coconut_type(Float) is _coconut_type else _coconut_checkable(Float)):  #267 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_3, Float, 'Float', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #267 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #267 (line in Coconut source)

            if not _coconut_case_match_check_3:  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Double if TYPE_CHECKING or _coconut_type(Double) is _coconut_type else _coconut_checkable(Double)):  #267 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_3, Double, 'Double', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #267 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #267 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #267 (line in Coconut source)
            return "float"  #267 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #268 (line in Coconut source)
            _coconut_match_set_name_item = _coconut.unmatched  #268 (line in Coconut source)
            item = _coconut.unmatched  #268 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #268 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, Array, 'Array', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #268 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_18[0]  #268 (line in Coconut source)
                _coconut_case_match_check_3 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_3:  #268 (line in Coconut source)
            item = _coconut_match_set_name_item  #268 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #268 (line in Coconut source)
            return f"{_bracketed(_type(options, item, item))}[]"  #268 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #269 (line in Coconut source)
        if TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #269 (line in Coconut source)
            _coconut_match_set_name_values = _coconut.unmatched  #269 (line in Coconut source)
            values = _coconut.unmatched  #269 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Map if TYPE_CHECKING or _coconut_type(Map) is _coconut_type else _coconut_checkable(Map)):  #269 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, Map, 'Map', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #269 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_temp_19[0]  #269 (line in Coconut source)
                _coconut_case_match_check_3 = True  #269 (line in Coconut source)
        if _coconut_case_match_check_3:  #269 (line in Coconut source)
            values = _coconut_match_set_name_values  #269 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #269 (line in Coconut source)
            return f"T.Mapping[str, {_type(options, values, values)}]"  #269 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #270 (line in Coconut source)
        if TYPE_CHECKING:  #270 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #270 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #270 (line in Coconut source)
            inner = _coconut.unmatched  #270 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #270 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_3, Union, 'Union', 1)  # type: _coconut_matched_fields  #270 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #270 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_20[0]  #270 (line in Coconut source)
                _coconut_case_match_check_3 = True  #270 (line in Coconut source)
        if _coconut_case_match_check_3:  #270 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #270 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #270 (line in Coconut source)
            return _coconut_tail_call_of(_one_of)(list(dict.fromkeys(  #270 (line in Coconut source)
                (_type(options, option, option) for option in _null_last(inner)))))  #271 (line in Coconut source)
    if TYPE_CHECKING:  #273 (line in Coconut source)
        assert not _coconut.isinstance(schema, (_coconut.unhandled_data_type(NamedType, 1)[0] or NamedType, _coconut.unhandled_data_type(Record, 4)[0] or Record, _coconut.unhandled_data_type(Enum, 5)[0] or Enum, _coconut.unhandled_data_type(Null, 0)[0] or Null, _coconut.unhandled_data_type(Boolean, 0)[0] or Boolean, _coconut.unhandled_data_type(Float, 0)[0] or Float, _coconut.unhandled_data_type(Double, 0)[0] or Double, _coconut.unhandled_data_type(Array, 1)[0] or Array, _coconut.unhandled_data_type(Map, 1)[0] or Map, _coconut.unhandled_data_type(Union, 1)[0] or Union))  #273 (line in Coconut source)
    return _LOGICAL.get(type(logicalTypeOf(schema)), "") or (  #273 (line in Coconut source)
        "int" if (isinstance)(schema, (Int, Long))  #274 (line in Coconut source)
        else "str" if (isinstance)(schema, String)  #275 (line in Coconut source)
        else "bytes")  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type)  #258 (line in Coconut source)


_LOGICAL: T.Dict[T.Any, str] = {  #280 (line in Coconut source)
    Decimal: "Decimal",  #281 (line in Coconut source)
    Date: "Day",  #282 (line in Coconut source)
    TimeMillis: "DiffTime",  #283 (line in Coconut source)
    TimeMicros: "DiffTime",  #284 (line in Coconut source)
    TimestampMillis: "UTCTime",  #285 (line in Coconut source)
    TimestampMicros: "UTCTime",  #286 (line in Coconut source)
    LocalTimestampMillis: "LocalTime",  #287 (line in Coconut source)
    LocalTimestampMicros: "LocalTime",  #288 (line in Coconut source)
    UUID: "UUID"}  #289 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)


def _null_last(options: _coconut.typing.Sequence[Schema]) -> T.List[Schema]:  #293 (line in Coconut source)
    return sorted(options, key=((lambda _coconut_obj: _coconut_obj.__eq__(Null())) if TYPE_CHECKING else _coconut.operator.methodcaller("__eq__", Null())))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_null_last)  #293 (line in Coconut source)


if TYPE_CHECKING:  #297 (line in Coconut source)
    def _one_of(tps: T.List[str]) -> str:  #297 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((tps,)))  #299 (line in Coconut source)
        if _coconut.isinstance(tps, _coconut.abc.Sequence) and _coconut.len(tps) == 2 and _coconut.bool():  #299 (line in Coconut source)
            _coconut_case_item_0 = tps[1]  # pyright: ignore[reportGeneralTypeIssues]  #299 (line in Coconut source)
            assert _coconut_case_item_0 == "None"  #299 (line in Coconut source)
            tp = tps[0]  # pyright: ignore[reportGeneralTypeIssues]  #299 (line in Coconut source)
            return f"{tp}?"  #299 (line in Coconut source)
        return " | ".join(tps)  #300 (line in Coconut source)


else:  #297 (line in Coconut source)
    @_coconut_match_params('0 tps', {"tps": 'T.List[str]', "return": 'str'})  #297 (line in Coconut source)
    def _one_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        if not _coconut_match_check_0:  #299 (line in Coconut source)
            if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #299 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2) and (_coconut_match_temp_21[1] == "None"):  #299 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_21[0]  #299 (line in Coconut source)
                    if not _coconut_match_kwargs:  #299 (line in Coconut source)
                        _coconut_match_check_0 = True  #299 (line in Coconut source)
            if _coconut_match_check_0:  #299 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #299 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #299 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([tp, "None"])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #299 (line in Coconut source)

                return f"{tp}?"  #299 (line in Coconut source)

        if not _coconut_match_check_0:  #300 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tps" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tps")  #300 (line in Coconut source)
                _coconut_match_set_name_tps = _coconut_match_temp_22  #300 (line in Coconut source)
                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                    _coconut_match_check_0 = True  #300 (line in Coconut source)
            if _coconut_match_check_0:  #300 (line in Coconut source)
                tps = _coconut_match_set_name_tps  #300 (line in Coconut source)

                return " | ".join(tps)  #300 (line in Coconut source)



        if _coconut_match_check_0 is False:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _one_of', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)




def _bracketed(tp: str) -> str:  #303 (line in Coconut source)
    return f"({tp})" if "|" in tp else tp  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #303 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _literal(options: DeriveOptions, default: DefaultValue) -> _coconut.typing.Optional[str]:  #306 (line in Coconut source)
    """A default as code, if it's something simple."""  #307 (line in Coconut source)
    while True:  #306 (line in Coconut source)
        _coconut_case_match_to_4 = default  #307 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #309 (line in Coconut source)
        if TYPE_CHECKING:  #309 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #309 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, DNull if TYPE_CHECKING or _coconut_type(DNull) is _coconut_type else _coconut_checkable(DNull)):  #309 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_4, DNull, 'DNull', 0)  # type: _coconut_matched_fields  #309 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #309 (line in Coconut source)
                _coconut_case_match_check_4 = True  #309 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #309 (line in Coconut source)
            return "None"  #309 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #310 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #310 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #310 (line in Coconut source)
                x = _coconut.unmatched  #310 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, DBoolean if TYPE_CHECKING or _coconut_type(DBoolean) is _coconut_type else _coconut_checkable(DBoolean)):  #310 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_4, DBoolean, 'DBoolean', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                if _coconut_match_temp_24 is not None:  #310 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24[0]  #310 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #310 (line in Coconut source)
            if _coconut_case_match_check_4:  #310 (line in Coconut source)
                x = _coconut_match_set_name_x  #310 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #310 (line in Coconut source)
                return repr(x)  #310 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #311 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #311 (line in Coconut source)
                x = _coconut.unmatched  #311 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, DString if TYPE_CHECKING or _coconut_type(DString) is _coconut_type else _coconut_checkable(DString)):  #311 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_4, DString, 'DString', 2)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                if _coconut_match_temp_25 is not None:  #311 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25[0]  #311 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25[1]  #311 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #311 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, String, 'String', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                        if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[0] is None):  #311 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #311 (line in Coconut source)
            if _coconut_case_match_check_4:  #311 (line in Coconut source)
                x = _coconut_match_set_name_x  #311 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #311 (line in Coconut source)
                return repr(x)  #311 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #312 (line in Coconut source)
            if TYPE_CHECKING:  #312 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #312 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut.unmatched  #312 (line in Coconut source)
                _coconut_match_set_name_symbol = _coconut.unmatched  #312 (line in Coconut source)
                schema = _coconut.unmatched  #312 (line in Coconut source)
                symbol = _coconut.unmatched  #312 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, DEnum if TYPE_CHECKING or _coconut_type(DEnum) is _coconut_type else _coconut_checkable(DEnum)):  #312 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_4, DEnum, 'DEnum', 3)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                if _coconut_match_temp_28 is not None:  #312 (line in Coconut source)
                    _coconut_match_set_name_schema = _coconut_match_temp_28[0]  #312 (line in Coconut source)
                    _coconut_match_set_name_symbol = _coconut_match_temp_28[2]  #312 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #312 (line in Coconut source)
            if _coconut_case_match_check_4:  #312 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #312 (line in Coconut source)
                symbol = _coconut_match_set_name_symbol  #312 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #312 (line in Coconut source)
                return (f"{_type_name(options, T.cast(T.Any, schema).name)}{_capital(symbol)}()")  #313 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #315 (line in Coconut source)
            if TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #315 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, DArray if TYPE_CHECKING or _coconut_type(DArray) is _coconut_type else _coconut_checkable(DArray)):  #315 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_4, DArray, 'DArray', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #315 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29[0]  #315 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_30, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_30) == 0):  #315 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #315 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #315 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case DArray(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #315 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #315 (line in Coconut source)
                return "()"  #315 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #316 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #316 (line in Coconut source)
                x = _coconut.unmatched  #316 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, DUnion if TYPE_CHECKING or _coconut_type(DUnion) is _coconut_type else _coconut_checkable(DUnion)):  #316 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_4, DUnion, 'DUnion', 3)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                if _coconut_match_temp_31 is not None:  #316 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31[2]  #316 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #316 (line in Coconut source)
            if _coconut_case_match_check_4:  #316 (line in Coconut source)
                x = _coconut_match_set_name_x  #316 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #316 (line in Coconut source)
                try:  #316 (line in Coconut source)
                    _coconut_tre_check_0 = _literal is _coconut_recursive_func_0  #316 (line in Coconut source)
                except _coconut.NameError:  #316 (line in Coconut source)
                    _coconut_tre_check_0 = False  #316 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #316 (line in Coconut source)
                    (options, default,) = (options, x,)  #316 (line in Coconut source)
                    continue  #316 (line in Coconut source)
                else:  #316 (line in Coconut source)
                    return _coconut_tail_call_of(_literal)(options, x)  #316 (line in Coconut source)

        if TYPE_CHECKING:  #317 (line in Coconut source)
            assert not _coconut.isinstance(default, (_coconut.unhandled_data_type(DNull, 0)[0] or DNull, _coconut.unhandled_data_type(DBoolean, 1)[0] or DBoolean, _coconut.unhandled_data_type(DEnum, 3)[0] or DEnum, _coconut.unhandled_data_type(DUnion, 3)[0] or DUnion))  #317 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(T.Any, default))  #317 (line in Coconut source)
        return None  #306 (line in Coconut source)


_coconut_recursive_func_0 = _literal  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #306 (line in Coconut source)


def _number(default: T.Any) -> _coconut.typing.Optional[str]:  #320 (line in Coconut source)
    return repr(default.value) if (  #321 (line in Coconut source)
        (hasattr)(type(default), "value")  #322 (line in Coconut source)
        and (_coconut.isinstance)(default.value, (int, float))  #323 (line in Coconut source)
        and logicalTypeOf(default.schema) is None  #324 (line in Coconut source)
        ) else None  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #320 (line in Coconut source)


__all__ = [  #328 (line in Coconut source)
    "NamespaceBehavior",  #329 (line in Coconut source)
    "IgnoreNamespaces",  #330 (line in Coconut source)
    "HandleNamespaces",  #331 (line in Coconut source)
    "Custom",  #332 (line in Coconut source)
    "mkPrefixedFieldName",  #333 (line in Coconut source)
    "mkAsIsFieldName",  #334 (line in Coconut source)
    "DeriveOptions",  #335 (line in Coconut source)
    "defaultDeriveOptions",  #336 (line in Coconut source)
    "makeSchemaFromText",  #337 (line in Coconut source)
    "makeSchema",  #338 (line in Coconut source)
    "makeSchemaFrom",  #339 (line in Coconut source)
    "deriveAvro",  #340 (line in Coconut source)
    "deriveAvroWithOptions",  #341 (line in Coconut source)
    "deriveAvro_",  #342 (line in Coconut source)
    "deriveAvroWithOptions_"]  #343 (line in Coconut source)
