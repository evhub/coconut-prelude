#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f24e82a

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Data/Avro/Internal/Names.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Avro.Internal.Names (the avro package): what data types, their fields, and
their constructors are called in a schema.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.Avro.Schema.Schema import Enum  #8 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Order  #8 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Schema  #8 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import SchemaError  #8 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TypeName  #8 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import extractBindings  #8 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import normNamedTypes  #8 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import parseFullname  #8 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import typeName  #8 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #19 (line in Coconut source)
from prelude.Data.Sequence import Seq  #20 (line in Coconut source)
from prelude.util import _union_of  #21 (line in Coconut source)
from prelude.util import _union_variants  #21 (line in Coconut source)
from prelude.util import field_names  #21 (line in Coconut source)
from prelude.util import field_types  #21 (line in Coconut source)
from prelude.util import type_parts  #21 (line in Coconut source)
from prelude.util import unalias  #21 (line in Coconut source)


class FieldInfo(_coconut.NamedTuple("FieldInfo", [("name", '_coconut.typing.Optional[str]'), ("aliases", 'T.Tuple[str, ...]'), ("doc", '_coconut.typing.Optional[str]'), ("order", 'Order')])):  #27 (line in Coconut source)
    """
    What a field is called in a schema, if it's not what it's called here, and what else
    a schema says of it:

        data Person(fullName: T.Annotated[str, FieldInfo("full-name", aliases=("name",))])
    """  #38 (line in Coconut source)


    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('name', 'aliases', 'doc', 'order')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        name: _coconut.typing.Optional[str]  #27 (line in Coconut source)
        aliases: T.Tuple[str, ...]  #27 (line in Coconut source)
        doc: _coconut.typing.Optional[str]  #27 (line in Coconut source)
        order: Order  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, aliases, doc, order,) = _coconut.data_field_getters(4)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    def __new__(cls,  #27 (line in Coconut source)
        name: _coconut.typing.Optional[str]=None,  #28 (line in Coconut source)
        aliases: T.Tuple[str, ...]=(),  #29 (line in Coconut source)
        doc: _coconut.typing.Optional[str]=None,  #30 (line in Coconut source)
        order: Order="ascending"):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, aliases, doc, order))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #27 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0], "aliases": __new__.__defaults__[1], "doc": __new__.__defaults__[2], "order": __new__.__defaults__[3]}  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'aliases', 'doc', 'order'))  #27 (line in Coconut source)

class _Naming(_coconut.NamedTuple("_Naming", [("name", '_coconut.typing.Optional[TypeName]'), ("aliases", 'T.Tuple[str, ...]'), ("doc", '_coconut.typing.Optional[str]'), ("symbols", '_coconut.typing.Optional[T.Tuple[str, ...]]'), ("schema", '_coconut.typing.Optional[Schema]')])):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('name', 'aliases', 'doc', 'symbols', 'schema')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        name: _coconut.typing.Optional[TypeName]  #41 (line in Coconut source)
        aliases: T.Tuple[str, ...]  #41 (line in Coconut source)
        doc: _coconut.typing.Optional[str]  #41 (line in Coconut source)
        symbols: _coconut.typing.Optional[T.Tuple[str, ...]]  #41 (line in Coconut source)
        schema: _coconut.typing.Optional[Schema]  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, aliases, doc, symbols, schema,) = _coconut.data_field_getters(5)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    def __new__(cls,  #41 (line in Coconut source)
        name: _coconut.typing.Optional[TypeName],  #42 (line in Coconut source)
        aliases: T.Tuple[str, ...],  #43 (line in Coconut source)
        doc: _coconut.typing.Optional[str],  #44 (line in Coconut source)
        symbols: _coconut.typing.Optional[T.Tuple[str, ...]],  #45 (line in Coconut source)
        schema: _coconut.typing.Optional[Schema]=None):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, aliases, doc, symbols, schema))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0]}  #41 (line in Coconut source)
        _field_defaults = {"schema": __new__.__defaults__[0]}  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'aliases', 'doc', 'symbols', 'schema'))  #41 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #50 (line in Coconut source)

def avroNamed(  #50 (line in Coconut source)
    name: _coconut.typing.Optional[str]=None,  #51 (line in Coconut source)
    aliases: _coconut.typing.Iterable[str]=(),  #52 (line in Coconut source)
    doc: _coconut.typing.Optional[str]=None,  #53 (line in Coconut source)
    symbols: _coconut.typing.Optional[_coconut.typing.Iterable[str]]=None,  #54 (line in Coconut source)
    schema: _coconut.typing.Optional[Schema]=None) -> _coconut.typing.Callable[[_coconut_typevar_C_0], _coconut_typevar_C_0]:  #55 (line in Coconut source)
    """
    A decorator that says what a data type or a union is called in its schema. That's
    its own name if it doesn't say, without a namespace:

        @avroNamed("com.example.Person", aliases=["Human"], doc="Someone.")
        data Person(name: str)

    An enum's symbols are the names of its union's constructors, unless they're given.
    If there's a schema, the type has the one that has its name in that, instead of one
    from its annotations.
    """  #67 (line in Coconut source)
    found = None if schema is None else definition_in(schema, (typeName(schema) if name is None else name))  #68 (line in Coconut source)
    naming = _Naming(  #69 (line in Coconut source)
        None if name is None else parseFullname(name),  #70 (line in Coconut source)
        tuple(aliases),  #71 (line in Coconut source)
        doc, (  #72 (line in Coconut source)
            tuple(symbols) if symbols is not None  #74 (line in Coconut source)
            else found.symbols if (isinstance)(found, Enum)  #75 (line in Coconut source)
            else None),  #76 (line in Coconut source)
        found)  #78 (line in Coconut source)

    def decorate(cls: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #81 (line in Coconut source)
        T.cast(T.Any, cls).__avroNaming__ = naming  # NOQA (as a decorator does)  #82 (line in Coconut source)
        return cls  #83 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorate, None, lambda: {"_coconut_typevar_C_0": lambda: _coconut_typevar_C_0})  #81 (line in Coconut source)


    return decorate  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(avroNamed)  #50 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def definition_in(schema: Schema, name: str) -> Schema:  #88 (line in Coconut source)
    """What something with a name is, with whatever that needs inside of it."""  #89 (line in Coconut source)
    _coconut_where_known_0 = extractBindings(schema)  #91 (line in Coconut source)
    _coconut_where_key_0 = parseFullname(name)  #92 (line in Coconut source)


    if _coconut_where_key_0 in _coconut_where_known_0:  #90 (line in Coconut source)
        return _coconut_tail_call_of(normNamedTypes)(_coconut_where_known_0, _coconut_where_known_0[_coconut_where_key_0])  #90 (line in Coconut source)
    return _coconut_tail_call_of(_no_definition)(name)  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(definition_in)  #88 (line in Coconut source)


def _no_definition(name: str) -> T.NoReturn:  #95 (line in Coconut source)
    raise SchemaError(f"there's nothing called {name} in the schema")  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_definition)  #95 (line in Coconut source)


def naming_of(cls: T.Any) -> _Naming:  #99 (line in Coconut source)
    """What's been said of a class itself (and not of the union that it's in)."""  #100 (line in Coconut source)
    return (_Naming(None, (), None, None) if (__coconut_none_coalesce_0__ := vars(cls).get("__avroNaming__")) is None else __coconut_none_coalesce_0__)  #101 (line in Coconut source)


# what has fields, but is a list anyway:
if not TYPE_CHECKING: _coconut_lazy_annotate_def(naming_of)  #99 (line in Coconut source)


LISTS: T.Tuple[type, ...] = (NonEmpty, Seq)  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


def has_fields(tp: T.Any) -> bool:  #108 (line in Coconut source)
    """Whether something's a data type (or a dataclass), and not a list."""  #109 (line in Coconut source)
    return (  #110 (line in Coconut source)
        ((hasattr)(tp, "_fields") or (hasattr)(tp, "__dataclass_fields__")) and  #111 (line in Coconut source)
        not (issubclass)(tp, LISTS))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(has_fields)  #108 (line in Coconut source)


def owner_of(cls: T.Any) -> T.Any:  #116 (line in Coconut source)
    """The union that a constructor is in, or else the type itself."""  #117 (line in Coconut source)
    return (cls if (__coconut_none_coalesce_1__ := _union_of(cls)) is None else __coconut_none_coalesce_1__)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(owner_of)  #116 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def variants_of(cls: T.Any) -> T.Tuple[T.Any, ...]:  #121 (line in Coconut source)
    """A union's constructors, given it or one of them."""  #122 (line in Coconut source)
    return _coconut_tail_call_of(_union_variants)(owner_of(cls))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variants_of)  #121 (line in Coconut source)


def is_enum(cls: T.Any) -> bool:  #126 (line in Coconut source)
    """Whether it's a union (or in one) whose constructors have no fields."""  #127 (line in Coconut source)
    _coconut_where_variants_0 = variants_of(cls)  #129 (line in Coconut source)


    return bool(_coconut_where_variants_0) and not any((x._fields for x in _coconut_where_variants_0))  #128 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_enum)  #126 (line in Coconut source)


def symbols_of(cls: T.Any) -> T.Tuple[str, ...]:  #132 (line in Coconut source)
    """The symbols of a union's constructors, in their order."""  #133 (line in Coconut source)
    return (tuple(  #134 (line in Coconut source)
        (x.__name__ for x in variants_of(cls))) if  #135 (line in Coconut source)
        (__coconut_none_coalesce_2__ := naming_of(owner_of(cls)).symbols) is None else __coconut_none_coalesce_2__)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbols_of)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def name_of(cls: T.Any, args: _coconut.typing.Sequence[T.Any]=()) -> TypeName:  #139 (line in Coconut source)
    """
    What a data type is called. One that's in a union is in the same namespace, and
    a generic one's arguments are in its name.
    """  #143 (line in Coconut source)
    given = naming_of(cls).name  #144 (line in Coconut source)
    union_of = _union_of(cls)  #145 (line in Coconut source)
    name = (  #146 (line in Coconut source)
        given if given is not None  #147 (line in Coconut source)
        else TypeName(  #148 (line in Coconut source)
            cls.__name__, () if union_of in (None, cls) else name_of(union_of).namespace))  #149 (line in Coconut source)
    return _coconut_tail_call_of(name._replace)(  #152 (line in Coconut source)
        baseName="_".join((name.baseName, *map(_argument_name, args))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(name_of)  #139 (line in Coconut source)


def _argument_name(tp: T.Any) -> str:  #157 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #159 (line in Coconut source)


    return "_".join((getattr(_coconut_where_origin_0, "__name__", "any"), *map(_argument_name, _coconut_where_args_0)))  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argument_name)  #157 (line in Coconut source)


class FieldOf(_coconut.NamedTuple("FieldOf", [("attribute", 'str'), ("name", 'str'), ("tp", 'T.Any'), ("info", 'FieldInfo')])):  #162 (line in Coconut source)
    """One of a data type's fields: what it's called here and in the schema, and its type."""  #163 (line in Coconut source)


    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('attribute', 'name', 'tp', 'info')  #162 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        attribute: str  #162 (line in Coconut source)
        name: str  #162 (line in Coconut source)
        tp: T.Any  #162 (line in Coconut source)
        info: FieldInfo  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attribute, name, tp, info,) = _coconut.data_field_getters(4)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attribute', 'name', 'tp', 'info'))  #162 (line in Coconut source)

@memoize(None)  #166 (line in Coconut source)
@_coconut_lazy_annotated  #167 (line in Coconut source)
def fields_of(  #167 (line in Coconut source)
    cls: T.Any,  #168 (line in Coconut source)
    args: T.Tuple[T.Any, ...]=(),  #169 (line in Coconut source)
    owner: T.Any=None  #170 (line in Coconut source)
    ) -> T.List[FieldOf]:  #171 (line in Coconut source)
    """A data type's fields."""  #172 (line in Coconut source)

    def field(attribute: str, tp: T.Any) -> FieldOf:  #174 (line in Coconut source)
        _coconut_where_info_0 = (  #176 (line in Coconut source)
            [x for x in extras_of(tp) if (_coconut.isinstance)(x, FieldInfo)] or [FieldInfo(),]  #177 (line in Coconut source)
            )[0]  #178 (line in Coconut source)

        return FieldOf(attribute, (attribute if (__coconut_none_coalesce_3__ := _coconut_where_info_0.name) is None else __coconut_none_coalesce_3__), tp, _coconut_where_info_0)  #175 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(field, None, lambda: {"str": lambda: str, "T": lambda: T, "FieldOf": lambda: FieldOf})  #174 (line in Coconut source)


    return [*map(field, *zip(*field_types(cls, args, owner, annotated=True).items())),] if (  #180 (line in Coconut source)
        field_names(cls)  #181 (line in Coconut source)
        ) else []  #182 (line in Coconut source)



@_coconut_tco  #185 (line in Coconut source)
def extras_of(tp: T.Any) -> T.Tuple[T.Any, ...]:  #185 (line in Coconut source)
    """What T.Annotated adds to a type."""  #186 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(unalias(tp, True), "__metadata__", ())  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extras_of)  #185 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def plain(tp: T.Any) -> T.Any:  #190 (line in Coconut source)
    """A type without what T.Annotated adds."""  #191 (line in Coconut source)
    if extras_of(tp):  #192 (line in Coconut source)
        return _coconut_tail_call_of(unalias)(tp)  #192 (line in Coconut source)
    return tp  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #190 (line in Coconut source)


__all__ = [  #195 (line in Coconut source)
    "FieldInfo",  #196 (line in Coconut source)
    "avroNamed",  #197 (line in Coconut source)
    "naming_of",  #198 (line in Coconut source)
    "owner_of",  #199 (line in Coconut source)
    "variants_of",  #200 (line in Coconut source)
    "is_enum",  #201 (line in Coconut source)
    "symbols_of",  #202 (line in Coconut source)
    "name_of",  #203 (line in Coconut source)
    "FieldOf",  #204 (line in Coconut source)
    "fields_of",  #205 (line in Coconut source)
    "extras_of",  #206 (line in Coconut source)
    "plain"]  #207 (line in Coconut source)
