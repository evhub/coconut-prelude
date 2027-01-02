#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f482c11

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Hasql/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Internal: what encoders and decoders share: the types that there are,
by their names, which the server numbers.

The numbers of its own types are always the same. Others are looked up when
a statement with them first runs on a connection: what needs them is a
function of a Resolver, next to the names that it'll ask for.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)


#: a type's name, with its schema if it isn't wherever the server looks first
if TYPE_CHECKING:  #16 (line in Coconut source)
    TypeName = _coconut.TypeAliasType("TypeName", '(_coconut.typing.Tuple[Maybe[str], str])')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    TypeName = _coconut_type_alias('TypeName', '(_coconut.typing.Tuple[Maybe[str], str])', _coconut.globals())  #16 (line in Coconut source)


#: a type's number, and that of arrays of it
if TYPE_CHECKING:  #19 (line in Coconut source)
    TypeInfo = _coconut.TypeAliasType("TypeInfo", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    TypeInfo = _coconut_type_alias('TypeInfo', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #19 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    Resolver = _coconut.TypeAliasType("Resolver", '_coconut.typing.Callable[[TypeName], TypeInfo]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Resolver = _coconut_type_alias('Resolver', '_coconut.typing.Callable[[TypeName], TypeInfo]', _coconut.globals())  #21 (line in Coconut source)



#: the types that every server has
TYPES: T.Mapping[str, TypeInfo] = _coconut_frozendict({"bool": (16, 1000),  #25 (line in Coconut source)
    "bpchar": (1042, 1014),  #27 (line in Coconut source)
    "bytea": (17, 1001),  #28 (line in Coconut source)
    "char": (18, 1002),  #29 (line in Coconut source)
    "date": (1082, 1182),  #30 (line in Coconut source)
    "daterange": (3912, 3913),  #31 (line in Coconut source)
    "datemultirange": (4535, 6155),  #32 (line in Coconut source)
    "float4": (700, 1021),  #33 (line in Coconut source)
    "float8": (701, 1022),  #34 (line in Coconut source)
    "inet": (869, 1041),  #35 (line in Coconut source)
    "int2": (21, 1005),  #36 (line in Coconut source)
    "int4": (23, 1007),  #37 (line in Coconut source)
    "int4range": (3904, 3905),  #38 (line in Coconut source)
    "int4multirange": (4451, 6150),  #39 (line in Coconut source)
    "int8": (20, 1016),  #40 (line in Coconut source)
    "int8range": (3926, 3927),  #41 (line in Coconut source)
    "int8multirange": (4536, 6157),  #42 (line in Coconut source)
    "interval": (1186, 1187),  #43 (line in Coconut source)
    "json": (114, 199),  #44 (line in Coconut source)
    "jsonb": (3802, 3807),  #45 (line in Coconut source)
    "macaddr": (829, 1040),  #46 (line in Coconut source)
    "name": (19, 1003),  #47 (line in Coconut source)
    "numeric": (1700, 1231),  #48 (line in Coconut source)
    "numrange": (3906, 3907),  #49 (line in Coconut source)
    "nummultirange": (4532, 6151),  #50 (line in Coconut source)
    "record": (2249, 2287),  #51 (line in Coconut source)
    "text": (25, 1009),  #52 (line in Coconut source)
    "time": (1083, 1183),  #53 (line in Coconut source)
    "timestamp": (1114, 1115),  #54 (line in Coconut source)
    "timestamptz": (1184, 1185),  #55 (line in Coconut source)
    "timetz": (1266, 1270),  #56 (line in Coconut source)
    "tsrange": (3908, 3909),  #57 (line in Coconut source)
    "tsmultirange": (4533, 6152),  #58 (line in Coconut source)
    "tstzrange": (3910, 3911),  #59 (line in Coconut source)
    "tstzmultirange": (4534, 6153),  #60 (line in Coconut source)
    "unknown": (705, 705),  #61 (line in Coconut source)
    "uuid": (2950, 2951),  #62 (line in Coconut source)
    "varchar": (1043, 1015)})  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


class Typed(_coconut.NamedTuple("Typed", [("schema", 'Maybe[str]'), ("name", 'str'), ("info", '_coconut.typing.Optional[TypeInfo]'), ("dimensions", 'int')])):  #67 (line in Coconut source)
    """A type: its name, its numbers if they're known, and how many dimensions of arrays of it."""  #68 (line in Coconut source)

    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('schema', 'name', 'info', 'dimensions')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        schema: Maybe[str]  #67 (line in Coconut source)
        name: str  #67 (line in Coconut source)
        info: _coconut.typing.Optional[TypeInfo]  #67 (line in Coconut source)
        dimensions: int  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schema, name, info, dimensions,) = _coconut.data_field_getters(4)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    def __new__(cls, schema: Maybe[str], name: str, info: _coconut.typing.Optional[TypeInfo], dimensions: int=0):  #67 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (schema, name, info, dimensions))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #67 (line in Coconut source)
        _field_defaults = {"dimensions": __new__.__defaults__[0]}  #67 (line in Coconut source)

    @staticmethod  #70 (line in Coconut source)
    def known(name: str) -> Typed:  #71 (line in Coconut source)
        return Typed(nothing, name, TYPES[name])  #71 (line in Coconut source)


    @property  #73 (line in Coconut source)
    def key(self) -> TypeName:  #74 (line in Coconut source)
        return (self.schema, self.name)  #74 (line in Coconut source)


    @property  #76 (line in Coconut source)
    def needs(self) -> T.Tuple[TypeName, ...]:  #77 (line in Coconut source)
        return (self.key,) if self.info is None else ()  #77 (line in Coconut source)


    def element_oid(self, resolve: Resolver) -> int:  #79 (line in Coconut source)
        return self._numbers(resolve)[0]  #79 (line in Coconut source)


    def oid(self, resolve: Resolver) -> int:  #81 (line in Coconut source)
        """Its own number, or that of arrays of it."""  #82 (line in Coconut source)
        return self._numbers(resolve)[1 if self.dimensions else 0]  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def _numbers(self, resolve: Resolver) -> TypeInfo:  #85 (line in Coconut source)
        if self.info is None:  #86 (line in Coconut source)
            return _coconut_tail_call_of(resolve)(self.key)  #86 (line in Coconut source)
        return self.info  #86 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schema', 'name', 'info', 'dimensions'))  #86 (line in Coconut source)

_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #89 (line in Coconut source)
class _coconut_union_NullableOrNot(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_V_0]):  #89 (line in Coconut source)
    """
    data NullableOrNot value a
    -- an encoder or decoder of something, and whether it can be NULL
    """  #93 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_NullableOrNot[_coconut.typing.Any]], ...]]'  #89 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NullableOrNot[_coconut.typing.Any]]]'  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        _coconut_union_variants = ('NonNullable', 'Nullable')  #89 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NullableOrNot = _coconut.class_named(_coconut_py_str('NullableOrNot'))(_coconut_union_NullableOrNot)  #89 (line in Coconut source)
if TYPE_CHECKING:  #94 (line in Coconut source)
    class _coconut_data_fields_NonNullable(_coconut.typing.Tuple['_coconut_typevar_V_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0]):  #94 (line in Coconut source)
        __match_args__ = ('value',)  #94 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_V_0'):  #94 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #94 (line in Coconut source)
        @_coconut.property  #94 (line in Coconut source)
        def value(self) -> '_coconut_typevar_V_0':  #94 (line in Coconut source)
            raise _coconut.NotImplementedError()  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    class _coconut_data_fields_NonNullable(_coconut.NamedTuple("NonNullable", [("value", '_coconut_typevar_V_0')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #94 (line in Coconut source)
        __slots__ = ()  #94 (line in Coconut source)
class NonNullable(_coconut_union_NullableOrNot[_coconut_typevar_V_0], _coconut_data_fields_NonNullable[_coconut_typevar_V_0], _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('value',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        value: _coconut_typevar_V_0  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #94 (line in Coconut source)
if TYPE_CHECKING:  #95 (line in Coconut source)
    class _coconut_data_fields_Nullable(_coconut.typing.Tuple['_coconut_typevar_V_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0]):  #95 (line in Coconut source)
        __match_args__ = ('value',)  #95 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_V_0'):  #95 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #95 (line in Coconut source)
        @_coconut.property  #95 (line in Coconut source)
        def value(self) -> '_coconut_typevar_V_0':  #95 (line in Coconut source)
            raise _coconut.NotImplementedError()  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    class _coconut_data_fields_Nullable(_coconut.NamedTuple("Nullable", [("value", '_coconut_typevar_V_0')]), _coconut.typing.Generic[_coconut_typevar_V_0]):  #95 (line in Coconut source)
        __slots__ = ()  #95 (line in Coconut source)
class Nullable(_coconut_union_NullableOrNot[_coconut_typevar_V_0], _coconut_data_fields_Nullable[_coconut_typevar_V_0], _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('value',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        value: _coconut_typevar_V_0  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #95 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    NullableOrNot: _coconut.typing.TypeAlias = _coconut.typing.Union[NonNullable[_coconut_typevar_V_0], Nullable[_coconut_typevar_V_0]]  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _coconut_union_NullableOrNot.__union_variants__ = (NonNullable, Nullable)  #89 (line in Coconut source)
    _coconut_union_NullableOrNot.__union__ = _coconut_union_NullableOrNot  #89 (line in Coconut source)
    NullableOrNot = _coconut_union_NullableOrNot  #89 (line in Coconut source)

__all__ = [  #98 (line in Coconut source)
    "TypeName",  #99 (line in Coconut source)
    "TypeInfo",  #100 (line in Coconut source)
    "Resolver",  #101 (line in Coconut source)
    "TYPES",  #102 (line in Coconut source)
    "Typed",  #103 (line in Coconut source)
    "NullableOrNot",  #104 (line in Coconut source)
    "NonNullable",  #105 (line in Coconut source)
    "Nullable"]  #106 (line in Coconut source)
