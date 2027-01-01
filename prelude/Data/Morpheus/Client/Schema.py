#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xea6cc6db

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Client/Schema.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Client.Schema: a server's schema, as its own text, or as what
it answers about itself (the JSON of an introspection query).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.types import maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #7 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #8 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import ClientObject  #9 (line in Coconut source)
from prelude.Data.Morpheus.Client.Types import JSONResponse  #9 (line in Coconut source)
from prelude.Data.Morpheus.Core import parseFullSchema  #10 (line in Coconut source)
from prelude.Data.Morpheus.Core import validateSchema  #10 (line in Coconut source)
import prelude.Data.Morpheus.Internal.AST as _AST  #11 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import defaultConfig  #12 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #13 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #13 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #13 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #13 (line in Coconut source)


class NamedType(_coconut.NamedTuple("NamedType", [("name", 'str')]), ClientObject):  #16 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('name',)  #16 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        name: str  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #16 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #16 (line in Coconut source)
        __iter_getitem__ = None  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #16 (line in Coconut source)


class JsonEnum(_coconut.NamedTuple("JsonEnum", [("name", 'str')]), ClientObject):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('name',)  #19 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        name: str  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #19 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #19 (line in Coconut source)
        __iter_getitem__ = None  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #19 (line in Coconut source)


class JsonInput(_coconut.NamedTuple("JsonInput", [("name", 'str'), ("type_", 'JsonType')]), ClientObject):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('name', 'type_')  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        name: str  #22 (line in Coconut source)
        type_: JsonType  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, type_,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)
    __names__ = {"type_": "type"}  #23 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'type_'))  #23 (line in Coconut source)

class JsonField(_coconut.NamedTuple("JsonField", [("name", 'str'), ("args", '_coconut.typing.Sequence[JsonInput]'), ("type_", 'JsonType')]), ClientObject):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('name', 'args', 'type_')  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        name: str  #26 (line in Coconut source)
        args: _coconut.typing.Sequence[JsonInput]  #26 (line in Coconut source)
        type_: JsonType  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, args, type_,) = _coconut.data_field_getters(3)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #26 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #26 (line in Coconut source)
        __iter_getitem__ = None  #26 (line in Coconut source)
    __names__ = {"type_": "type"}  #27 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'args', 'type_'))  #27 (line in Coconut source)

class JsonType(_coconut.NamedTuple("JsonType", [("kind", 'str'), ("name", 'Maybe[str]'), ("fields", 'Maybe[_coconut.typing.Sequence[JsonField]]'), ("interfaces", 'Maybe[_coconut.typing.Sequence[JsonType]]'), ("possibleTypes", 'Maybe[_coconut.typing.Sequence[JsonType]]'), ("enumValues", 'Maybe[_coconut.typing.Sequence[JsonEnum]]'), ("inputFields", 'Maybe[_coconut.typing.Sequence[JsonInput]]'), ("ofType", 'Maybe[JsonType]')]),  #30 (line in Coconut source)
    ClientObject):  #39 (line in Coconut source)
    """
    data Type = Type
      { kind :: TypeKind, name :: Maybe TypeName, fields :: Maybe [Field]
      , interfaces :: Maybe [Type], possibleTypes :: Maybe [Type]
      , enumValues :: Maybe [EnumValue], inputFields :: Maybe [InputValue]
      , ofType :: Maybe Type }
    """  #46 (line in Coconut source)


    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('kind', 'name', 'fields', 'interfaces', 'possibleTypes', 'enumValues', 'inputFields', 'ofType')  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        kind: str  #30 (line in Coconut source)
        name: Maybe[str]  #30 (line in Coconut source)
        fields: Maybe[_coconut.typing.Sequence[JsonField]]  #30 (line in Coconut source)
        interfaces: Maybe[_coconut.typing.Sequence[JsonType]]  #30 (line in Coconut source)
        possibleTypes: Maybe[_coconut.typing.Sequence[JsonType]]  #30 (line in Coconut source)
        enumValues: Maybe[_coconut.typing.Sequence[JsonEnum]]  #30 (line in Coconut source)
        inputFields: Maybe[_coconut.typing.Sequence[JsonInput]]  #30 (line in Coconut source)
        ofType: Maybe[JsonType]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, name, fields, interfaces, possibleTypes, enumValues, inputFields, ofType,) = _coconut.data_field_getters(8)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #30 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #30 (line in Coconut source)
        __iter_getitem__ = None  #30 (line in Coconut source)
    def __new__(cls,  #30 (line in Coconut source)
        kind: str,  #31 (line in Coconut source)
        name: Maybe[str]=nothing,  #32 (line in Coconut source)
        fields: Maybe[_coconut.typing.Sequence[JsonField]]=nothing,  #33 (line in Coconut source)
        interfaces: Maybe[_coconut.typing.Sequence[JsonType]]=nothing,  #34 (line in Coconut source)
        possibleTypes: Maybe[_coconut.typing.Sequence[JsonType]]=nothing,  #35 (line in Coconut source)
        enumValues: Maybe[_coconut.typing.Sequence[JsonEnum]]=nothing,  #36 (line in Coconut source)
        inputFields: Maybe[_coconut.typing.Sequence[JsonInput]]=nothing,  #37 (line in Coconut source)
        ofType: Maybe[JsonType]=nothing):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (kind, name, fields, interfaces, possibleTypes, enumValues, inputFields, ofType))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6]}  #30 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0], "fields": __new__.__defaults__[1], "interfaces": __new__.__defaults__[2], "possibleTypes": __new__.__defaults__[3], "enumValues": __new__.__defaults__[4], "inputFields": __new__.__defaults__[5], "ofType": __new__.__defaults__[6]}  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'name', 'fields', 'interfaces', 'possibleTypes', 'enumValues', 'inputFields', 'ofType'))  #30 (line in Coconut source)

class JsonSchema(_coconut.NamedTuple("JsonSchema", [("types", '_coconut.typing.Sequence[JsonType]'), ("queryType", 'NamedType'), ("mutationType", 'Maybe[NamedType]'), ("subscriptionType", 'Maybe[NamedType]')]),  #49 (line in Coconut source)
    ClientObject):  #54 (line in Coconut source)
    """
    data Schema = Schema
      { types :: [Type], queryType :: TypeRef, mutationType :: Maybe TypeRef
      , subscriptionType :: Maybe TypeRef }
    """  #59 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('types', 'queryType', 'mutationType', 'subscriptionType')  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        types: _coconut.typing.Sequence[JsonType]  #49 (line in Coconut source)
        queryType: NamedType  #49 (line in Coconut source)
        mutationType: Maybe[NamedType]  #49 (line in Coconut source)
        subscriptionType: Maybe[NamedType]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (types, queryType, mutationType, subscriptionType,) = _coconut.data_field_getters(4)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)
    def __new__(cls,  #49 (line in Coconut source)
        types: _coconut.typing.Sequence[JsonType],  #50 (line in Coconut source)
        queryType: NamedType,  #51 (line in Coconut source)
        mutationType: Maybe[NamedType]=nothing,  #52 (line in Coconut source)
        subscriptionType: Maybe[NamedType]=nothing):  #53 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (types, queryType, mutationType, subscriptionType))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #49 (line in Coconut source)
        _field_defaults = {"mutationType": __new__.__defaults__[0], "subscriptionType": __new__.__defaults__[1]}  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('types', 'queryType', 'mutationType', 'subscriptionType'))  #49 (line in Coconut source)

class Introspection(_coconut.NamedTuple("Introspection", [("schema", 'JsonSchema')]), ClientObject):  #62 (line in Coconut source)
    """
    newtype Introspection = Introspection {__schema :: Schema}
    """  #65 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('schema',)  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        schema: JsonSchema  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schema,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #62 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #62 (line in Coconut source)
        __iter_getitem__ = None  #62 (line in Coconut source)
    __names__ = {"schema": "__schema"}  #66 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schema',))  #66 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def decodeIntrospection(text: bytes) -> GQLResult[_AST.Schema]:  #69 (line in Coconut source)
    """
    decodeIntrospection :: ByteString -> GQLResult (Schema VALID)
    """  #72 (line in Coconut source)
    _coconut_case_match_to_0 = eitherDecode(JSONResponse[Introspection], text)  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #74 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #74 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #74 (line in Coconut source)
        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #74 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #74 (line in Coconut source)
            found = _coconut.unmatched  #74 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #74 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, JSONResponse if TYPE_CHECKING or _coconut_type(JSONResponse) is _coconut_type else _coconut_checkable(JSONResponse)):  #74 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, JSONResponse, 'JSONResponse', 2)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #74 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #74 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #74 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #74 (line in Coconut source)
                                _coconut_match_set_name_found = _coconut_match_temp_4[0]  #74 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
        if _coconut_case_match_check_0:  #74 (line in Coconut source)
            found = _coconut_match_set_name_found  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
        return _coconut_tail_call_of(_schema(found.schema).__bind__)(_coconut_partial(validateSchema, False, defaultConfig))  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #77 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #77 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #77 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #77 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
            return _coconut_tail_call_of(failed)("there's no schema in the response")  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #78 (line in Coconut source)
            message = _coconut.unmatched  #78 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #78 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #78 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_6[0]  #78 (line in Coconut source)
                _coconut_case_match_check_0 = True  #78 (line in Coconut source)
        if _coconut_case_match_check_0:  #78 (line in Coconut source)
            message = _coconut_match_set_name_message  #78 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
            return _coconut_tail_call_of(failed)(message)  #78 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #73 (line in Coconut source)
                _coconut.match_already_handled()  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #73 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #73 (line in Coconut source)

    raise _coconut_MatchError('match eitherDecode(JSONResponse[Introspection], text):', _coconut_case_match_to_0)  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeIntrospection)  #69 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def _schema(schema: JsonSchema) -> GQLResult[_AST.Schema]:  #81 (line in Coconut source)
    _coconut_where_roots_0 = {  #89 (line in Coconut source)
        op: _AST.RootOperation(op, name)  #90 (line in Coconut source)
        for op, found in (  #91 (line in Coconut source)
            (_AST.OPERATION_QUERY, Just(schema.queryType)),  #92 (line in Coconut source)
            (_AST.OPERATION_MUTATION, schema.mutationType),  #93 (line in Coconut source)
            (_AST.OPERATION_SUBSCRIPTION, schema.subscriptionType))  #94 (line in Coconut source)
        for name in maybe([], lambda x: [x.name,], found)}  #96 (line in Coconut source)


    return _coconut_tail_call_of(each(_type, schema.types).__bind__)(  #82 (line in Coconut source)
        lambda types: _AST.buildSchema(  #83 (line in Coconut source)
            Just(_AST.SchemaDefinition({}, _coconut_where_roots_0)),  #84 (line in Coconut source)
            [tp for found in types for tp in found], {}))  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schema)  #81 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _type(tp: JsonType) -> GQLResult[_coconut.typing.Sequence[_AST.TypeDefinition]]:  #100 (line in Coconut source)
    _coconut_case_match_to_1 = tp.name  #101 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #102 (line in Coconut source)
        name = _coconut.unmatched  #102 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #102 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #102 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_7[0]  #102 (line in Coconut source)
            _coconut_case_match_check_1 = True  #102 (line in Coconut source)
    if _coconut_case_match_check_1:  #102 (line in Coconut source)
        name = _coconut_match_set_name_name  #102 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_content(tp).__fmap__)(_coconut_lambda_partial(  #102 (line in Coconut source)
            maybe, [], lambda content: [_AST.TypeDefinition(name, content),]))  #103 (line in Coconut source)
    return _coconut_tail_call_of(Success)([])  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type)  #100 (line in Coconut source)


if TYPE_CHECKING:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def _content(tp: JsonType) -> GQLResult[Maybe[_AST.TypeContent]]:  #108 (line in Coconut source)

        if tp.kind == "SCALAR":  #110 (line in Coconut source)
            return Success(Just(_AST.mkScalar("").typeContent))  #110 (line in Coconut source)
        if tp.kind == "ENUM":  #111 (line in Coconut source)
            return Success(Just(_AST.DataEnum([  #111 (line in Coconut source)
                _AST.EnumValue(x.name) for x in fromMaybe([], tp.enumValues)])))  #112 (line in Coconut source)
        if tp.kind == "UNION":  #114 (line in Coconut source)
            return _AST.toUnionMembers(  #114 (line in Coconut source)
                (_AST.UnionMember(name) for name in _names(tp.possibleTypes))  #115 (line in Coconut source)
                ).__fmap__(_coconut_base_compose(_AST.DataUnion, (Just, 0, False)))  #116 (line in Coconut source)
        if tp.kind == "INPUT_OBJECT":  #117 (line in Coconut source)
            return _inputs(fromMaybe([], tp.inputFields)).__fmap__(_coconut_base_compose(_AST.DataInputObject, (Just, 0, False)))  #118 (line in Coconut source)
        if tp.kind == "INTERFACE":  #119 (line in Coconut source)
            return (_outputs(tp).__fmap__(_coconut_base_compose(_AST.DataInterface, (Just, 0, False))))  #120 (line in Coconut source)
        if tp.kind == "OBJECT":  #122 (line in Coconut source)
            return _outputs(tp).__fmap__(_coconut_base_compose(_coconut_partial(_AST.DataObject, _names(tp.interfaces)), (Just, 0, False)))  #123 (line in Coconut source)
        return Success(nothing)  #124 (line in Coconut source)


else:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'JsonType', "return": 'GQLResult[Maybe[_AST.TypeContent]]'})  #108 (line in Coconut source)
    def _content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #108 (line in Coconut source)
        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #110 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_8  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #110 (line in Coconut source)
                if tp.kind == "SCALAR":  #110 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(Just(_AST.mkScalar("").typeContent))  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_0 = False  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #111 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #111 (line in Coconut source)
                if tp.kind == "ENUM":  #111 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(Just(_AST.DataEnum([  #111 (line in Coconut source)
                        _AST.EnumValue(x.name) for x in fromMaybe([], tp.enumValues)])))  #112 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut_match_check_0 = False  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #114 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_10  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #114 (line in Coconut source)
                if tp.kind == "UNION":  #114 (line in Coconut source)

                    return _coconut_tail_call_of(_AST.toUnionMembers(  #114 (line in Coconut source)
                        (_AST.UnionMember(name) for name in _names(tp.possibleTypes))  #115 (line in Coconut source)
                        ).__fmap__)(_coconut_base_compose(_AST.DataUnion, (Just, 0, False)))  #116 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_0 = False  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #117 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_11  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #117 (line in Coconut source)
                if tp.kind == "INPUT_OBJECT":  #117 (line in Coconut source)

                    return _coconut_tail_call_of(_inputs(fromMaybe([], tp.inputFields)).__fmap__)(_coconut_base_compose(_AST.DataInputObject, (Just, 0, False)))  #118 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_0 = False  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #119 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_12  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #119 (line in Coconut source)
                if tp.kind == "INTERFACE":  #119 (line in Coconut source)

                    return _coconut_tail_call_of(_outputs(tp).__fmap__)(_coconut_base_compose(_AST.DataInterface, (Just, 0, False)))  #120 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_0 = False  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #122 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_13  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #122 (line in Coconut source)
                if tp.kind == "OBJECT":  #122 (line in Coconut source)

                    return _coconut_tail_call_of(_outputs(tp).__fmap__)(_coconut_base_compose(_coconut_partial(_AST.DataObject, _names(tp.interfaces)), (Just, 0, False)))  #123 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_0 = False  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)

                return _coconut_tail_call_of(Success)(nothing)  #124 (line in Coconut source)



        if _coconut_match_check_0 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




def _names(types: Maybe[_coconut.typing.Sequence[JsonType]]) -> _coconut.typing.Sequence[str]:  #127 (line in Coconut source)
    return [name for tp in fromMaybe([], types) for name in maybe([], lambda x: [x,], tp.name)]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #127 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _outputs(tp: JsonType) -> GQLResult[_AST.FieldsDefinition]:  #131 (line in Coconut source)
    return _coconut_tail_call_of(each(_output, fromMaybe([], tp.fields)).__bind__)(_AST.toFields)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outputs)  #131 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _output(field: JsonField) -> GQLResult[_AST.FieldDefinition]:  #135 (line in Coconut source)
    return _coconut_tail_call_of(each(_input, field.args).__bind__(_AST.toArgumentsDefinition).__bind__)(  #136 (line in Coconut source)
        lambda args: _reference(field.type_).__fmap__(  #137 (line in Coconut source)
            lambda tp: _AST.FieldDefinition(  #138 (line in Coconut source)
                field.name, tp, Just(_AST.FieldArgs(args)) if args else nothing)))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output)  #135 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _inputs(fields: _coconut.typing.Sequence[JsonInput]) -> GQLResult[_AST.FieldsDefinition]:  #145 (line in Coconut source)
    return _coconut_tail_call_of(each(_input, fields).__bind__)(_AST.toFields)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inputs)  #145 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _input(field: JsonInput) -> GQLResult[_AST.FieldDefinition]:  #149 (line in Coconut source)
    return _coconut_tail_call_of(_reference(field.type_).__fmap__)(_coconut_partial(_AST.FieldDefinition, field.name))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input)  #149 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _reference(tp: JsonType) -> GQLResult[_AST.TypeRef]:  #153 (line in Coconut source)

        if tp.kind == "NON_NULL" and (isinstance)(tp.ofType, Just):  #155 (line in Coconut source)
            return _reference(tp.ofType.x).__fmap__(  #156 (line in Coconut source)
                lambda ref: _AST.TypeRef(  #157 (line in Coconut source)
                    ref.typeConName, ref.typeWrappers._replace(required=True)))  #158 (line in Coconut source)
        _coconut_case_tp_0 = _coconut_sentinel  #161 (line in Coconut source)
        if _coconut_case_tp_0.kind == "LIST" and (isinstance)(_coconut_case_tp_0.ofType, Just):  #161 (line in Coconut source)
            return _reference(_coconut_case_tp_0.ofType.x).__fmap__(  #162 (line in Coconut source)
                lambda ref: _AST.TypeRef(ref.typeConName, _AST.TypeList(ref.typeWrappers, False)))  #163 (line in Coconut source)
        if (isinstance)(tp.name, Just):  #165 (line in Coconut source)
            return Success(_AST.TypeRef(tp.name.x, _AST.mkMaybeType))  #166 (line in Coconut source)
        return failed(f"Unsupported Field {tp}")  #167 (line in Coconut source)


else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'JsonType', "return": 'GQLResult[_AST.TypeRef]'})  #153 (line in Coconut source)
    def _reference(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
        if not _coconut_match_check_1:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #155 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_14  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_1 = True  #155 (line in Coconut source)
            if _coconut_match_check_1:  #155 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #155 (line in Coconut source)
                if tp.kind == "NON_NULL" and (isinstance)(tp.ofType, Just):  #155 (line in Coconut source)

                    return _coconut_tail_call_of(_reference(tp.ofType.x).__fmap__)(  #156 (line in Coconut source)
                        lambda ref: _AST.TypeRef(  #157 (line in Coconut source)
                            ref.typeConName, ref.typeWrappers._replace(required=True)))  #158 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut_match_check_1 = False  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #161 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_15  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #161 (line in Coconut source)
                if tp.kind == "LIST" and (isinstance)(tp.ofType, Just):  #161 (line in Coconut source)

                    return _coconut_tail_call_of(_reference(tp.ofType.x).__fmap__)(  #162 (line in Coconut source)
                        lambda ref: _AST.TypeRef(ref.typeConName, _AST.TypeList(ref.typeWrappers, False)))  #163 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_1 = False  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #165 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_16  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  #165 (line in Coconut source)
                    _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #165 (line in Coconut source)
                if (isinstance)(tp.name, Just):  #165 (line in Coconut source)

                    return _coconut_tail_call_of(Success)(_AST.TypeRef(tp.name.x, _AST.mkMaybeType))  #166 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut_match_check_1 = False  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #167 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_17  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #167 (line in Coconut source)

                return _coconut_tail_call_of(failed)(f"Unsupported Field {tp}")  #167 (line in Coconut source)



        if _coconut_match_check_1 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reference', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




class _coconut_union_SchemaSource(_coconut.union_base):  #170 (line in Coconut source)
    """
    data SchemaSource = JSON ByteString | GQL ByteString
    """  #173 (line in Coconut source)
    __slots__ = ()  #170 (line in Coconut source)
    if TYPE_CHECKING:  #170 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[JSON], _coconut.typing.Type[GQL]], ...]]'  #170 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SchemaSource]]'  #170 (line in Coconut source)
    else:  #170 (line in Coconut source)
        _coconut_union_variants = ('JSON', 'GQL')  #170 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SchemaSource = _coconut.class_named(_coconut_py_str('SchemaSource'))(_coconut_union_SchemaSource)  #170 (line in Coconut source)
class JSON(_coconut_union_SchemaSource, _coconut.NamedTuple("JSON", [("source", 'bytes')]), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('source',)  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        source: bytes  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #174 (line in Coconut source)
class GQL(_coconut_union_SchemaSource, _coconut.NamedTuple("GQL", [("source", 'bytes')]), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ('source',)  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        source: bytes  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #175 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    SchemaSource: _coconut.typing.TypeAlias = JSON | GQL  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    _coconut_union_SchemaSource.__union_variants__ = (JSON, GQL)  #170 (line in Coconut source)
    _coconut_union_SchemaSource.__union__ = _coconut_union_SchemaSource  #170 (line in Coconut source)
    SchemaSource = _coconut_union_SchemaSource  #170 (line in Coconut source)

if TYPE_CHECKING:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def parseSchema(source: SchemaSource) -> GQLResult[_AST.Schema]:  #178 (line in Coconut source)
        """
    parseSchema :: SchemaSource -> GQLResult (Schema VALID)
    """  #178 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #178 (line in Coconut source)
            if _coconut.isinstance(source, JSON) or _coconut.isinstance(source, GQL):  #178 (line in Coconut source)
                pass  #178 (line in Coconut source)
            else:  #178 (line in Coconut source)
                _coconut.match_must_be_total(source)  #178 (line in Coconut source)
        if _coconut.isinstance(source, JSON):  #183 (line in Coconut source)
            _coconut_case_text_0 = source.source  #183 (line in Coconut source)
            return decodeIntrospection(_coconut_case_text_0)  #183 (line in Coconut source)
        if _coconut.isinstance(source, GQL):  #184 (line in Coconut source)
            _coconut_case_text_1 = source.source  #184 (line in Coconut source)
            return parseFullSchema(_coconut_case_text_1)  #184 (line in Coconut source)


        raise _coconut.NotImplementedError  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('1 source', {"source": 'SchemaSource', "return": 'GQLResult[_AST.Schema]'})  #178 (line in Coconut source)
    def parseSchema(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        """
    parseSchema :: SchemaSource -> GQLResult (Schema VALID)
    """  #178 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        if not _coconut_match_check_2:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, JSON):  #183 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is JSON and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, JSON, 'JSON', 1)  #183 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #183 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_19[0]  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_2 = True  #183 (line in Coconut source)
            if _coconut_match_check_2:  #183 (line in Coconut source)
                text = _coconut_match_set_name_text  #183 (line in Coconut source)

                return _coconut_tail_call_of(decodeIntrospection)(text)  #183 (line in Coconut source)

        if not _coconut_match_check_2:  #184 (line in Coconut source)
            if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, GQL):  #184 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is GQL and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, GQL, 'GQL', 1)  #184 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_21[0]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_2 = True  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                text = _coconut_match_set_name_text  #184 (line in Coconut source)

                return _coconut_tail_call_of(parseFullSchema)(text)  #184 (line in Coconut source)



        if _coconut_match_check_2 is False:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def parseSchema', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)




def schemaSource(path: str, text: bytes) -> SchemaSource:  #187 (line in Coconut source)
    """What a file holds, by its name."""  #188 (line in Coconut source)
    return JSON(text) if path.endswith(".json") else GQL(text)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(schemaSource)  #187 (line in Coconut source)


__all__ = [  #192 (line in Coconut source)
    "decodeIntrospection",  #193 (line in Coconut source)
    "GQL",  #194 (line in Coconut source)
    "Introspection",  #195 (line in Coconut source)
    "JSON",  #196 (line in Coconut source)
    "JsonEnum",  #197 (line in Coconut source)
    "JsonField",  #198 (line in Coconut source)
    "JsonInput",  #199 (line in Coconut source)
    "JsonSchema",  #200 (line in Coconut source)
    "JsonType",  #201 (line in Coconut source)
    "NamedType",  #202 (line in Coconut source)
    "parseSchema",  #203 (line in Coconut source)
    "SchemaSource",  #204 (line in Coconut source)
    "schemaSource"]  #205 (line in Coconut source)
