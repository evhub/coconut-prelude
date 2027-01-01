#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x62148f8b

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Avro/HasAvroSchema.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Avro.HasAvroSchema (the avro package): the schemas of types. A data type is a
record, a union whose constructors have no fields is an enum, and any other union is
a union of records:

    data Person(name: str, age: int, email: str? = None)

    schemaFor(Person)
    # {"type": "record", "name": "Person", "fields": [
    #     {"name": "name", "type": "string"}, {"name": "age", "type": "long"},
    #     {"name": "email", "type": ["null", "string"], "default": null}]}

Fields can have another schema than their type's, if it's with it in T.Annotated:

    data Pixel(x: T.Annotated[int, Int()], color: T.Annotated[bytes, Fixed(name, 4)])

and avroNamed and FieldInfo say what else a schema has in it, such as a namespace. A
type that isn't a data type can give its schema as a static method, __avroSchema__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import collections.abc as _abc  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.do_notation import do  #24 (line in Coconut source)
from prelude.base.foldable import toList  #25 (line in Coconut source)
from prelude.base.instances import defines  #26 (line in Coconut source)
from prelude.base.instances import method  #26 (line in Coconut source)
from prelude.base.instances import noInstance  #26 (line in Coconut source)
from prelude.base.newtype import Wrapper  #27 (line in Coconut source)
from prelude.base.types import Either  #28 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import Nothing  #28 (line in Coconut source)
from prelude.base.types import Left  #28 (line in Coconut source)
from prelude.base.types import Right  #28 (line in Coconut source)
from prelude.Control.Monad import mapM  #29 (line in Coconut source)
from prelude.Control.Monad.State import State  #30 (line in Coconut source)
from prelude.Control.Monad.State import evalState  #30 (line in Coconut source)
from prelude.Control.Monad.State import get  #30 (line in Coconut source)
from prelude.Control.Monad.State import modify  #30 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import option_for  #31 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import symbol_of  #31 (line in Coconut source)
from prelude.Data.Avro.Encoding.ToAvro import values_of  #31 (line in Coconut source)
from prelude.Data.Avro.Internal.Logical import to_bytes  #32 (line in Coconut source)
from prelude.Data.Avro.Internal.Logical import to_raw  #32 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import FieldOf  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import extras_of  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import fields_of  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import has_fields  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import is_enum  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import name_of  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import naming_of  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import owner_of  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import plain  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import symbols_of  #33 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import variants_of  #33 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Array  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Boolean  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Bytes  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DArray  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DBoolean  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DBytes  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DDouble  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DEnum  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DFixed  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DFloat  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DInt  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DLong  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DMap  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DNull  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DRecord  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DString  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DUnion  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Date  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Decimal  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DefaultValue  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Double  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Enum  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Field  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Fixed  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Float  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Int  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import LocalTimestampMicros  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Long  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Map  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import NamedType  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Null  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Record  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Resolve  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Schema  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import SchemaError  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import String  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimeMicros  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimestampMicros  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TypeName  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import UUID  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Union  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import extractBindings  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import in_namespace_of  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import map_fields  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import parseFullname  #46 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import resolved  #46 (line in Coconut source)
import prelude.Data.Fixed as _Fixed  #94 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #95 (line in Coconut source)
from prelude.Data.Int import FixedInt  #96 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #97 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #98 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #98 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #99 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #99 (line in Coconut source)
import prelude.Data.UUID as _UUID  #100 (line in Coconut source)
from prelude.util import field_defaults  #101 (line in Coconut source)
from prelude.util import type_parts  #101 (line in Coconut source)


class HasAvroSchema(T.Protocol):  #104 (line in Coconut source)
    """
    class HasAvroSchema a where schema :: Tagged a Schema
    -- overridden by __avroSchema__
    """  #108 (line in Coconut source)
    @staticmethod  #109 (line in Coconut source)
    def __avroSchema__() -> Schema:  #110 (line in Coconut source)
        ...  #110 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #110 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #110 (line in Coconut source)

@memoize(None)  #113 (line in Coconut source)
@_coconut_tco  #114 (line in Coconut source)
@_coconut_lazy_annotated  #114 (line in Coconut source)
def schemaFor(tp: T.Any) -> Schema:  #114 (line in Coconut source)
    """
    schema :: HasAvroSchema a => Tagged a Schema
    -- the schema of a type
    """  #118 (line in Coconut source)
    schema = evalState(_schema(tp), frozenset())  #119 (line in Coconut source)
    return _coconut_tail_call_of(_with_defaults)(_coconut_partial(resolved, extractBindings(schema)), schema)  #120 (line in Coconut source)



if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def schemaOf(x: T.Any) -> Schema:  #123 (line in Coconut source)
        """
    schemaOf :: HasAvroSchema a => a -> Schema
    -- the schema of a value's type. A list's is found out from its first element, so
    --  use schemaFor for one that can be empty
    """  #123 (line in Coconut source)

        if x is None:  #130 (line in Coconut source)
            return Null()  #130 (line in Coconut source)
        if _coconut.isinstance(x, str):  #131 (line in Coconut source)
            _coconut_case_x_0 = x  #131 (line in Coconut source)
            return String()  #131 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #132 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #132 (line in Coconut source)
            _coconut_case_x_1 = x  #132 (line in Coconut source)
            return Map(_schema_of_first(_coconut_case_x_1.values()))  #132 (line in Coconut source)
        _coconut_case_item_0 = x  #133 (line in Coconut source)
        if _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #133 (line in Coconut source)
            return noInstance("HasAvroSchema", _coconut_case_x_2)  #134 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #135 (line in Coconut source)
        if not has_fields(type(_coconut_case_x_3)) and (isinstance)(_coconut_case_x_3, _abc.Iterable) and (  #135 (line in Coconut source)
            not (isinstance)(_coconut_case_x_3, (bytes, Wrapper))):  #136 (line in Coconut source)
            return Array(_schema_of_first(_coconut_case_x_3))  #138 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #139 (line in Coconut source)
        if variants_of(type(_coconut_case_x_4)):  #139 (line in Coconut source)
            return schemaFor(owner_of(type(_coconut_case_x_4)))  #139 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #140 (line in Coconut source)
        return schemaFor(type(_coconut_case_x_5))  #140 (line in Coconut source)


else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Schema'})  #123 (line in Coconut source)
    def schemaOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """
    schemaOf :: HasAvroSchema a => a -> Schema
    -- the schema of a value's type. A list's is found out from its first element, so
    --  use schemaFor for one that can be empty
    """  #123 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #123 (line in Coconut source)
        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                if _coconut_match_args[0] is None:  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)

                return _coconut_tail_call_of(Null)()  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return _coconut_tail_call_of(String)()  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #132 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, _abc.Mapping):  #132 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                x = _coconut_match_set_name_x  #132 (line in Coconut source)

                return _coconut_tail_call_of(Map)(_schema_of_first(x.values()))  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, (Just, Nothing, Left, Right)):  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasAvroSchema", x)  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #135 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                x = _coconut_match_set_name_x  #135 (line in Coconut source)
                if not has_fields(type(x)) and (isinstance)(x, _abc.Iterable) and (  #135 (line in Coconut source)
                    not (isinstance)(x, (bytes, Wrapper))):  #136 (line in Coconut source)

                    return _coconut_tail_call_of(Array)(_schema_of_first(x))  #138 (line in Coconut source)
                else:  #135 (line in Coconut source)
                    _coconut_match_check_0 = False  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #139 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)
                if variants_of(type(x)):  #139 (line in Coconut source)

                    return _coconut_tail_call_of(schemaFor)(owner_of(type(x)))  #139 (line in Coconut source)
                else:  #139 (line in Coconut source)
                    _coconut_match_check_0 = False  #139 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #140 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)

                return _coconut_tail_call_of(schemaFor)(type(x))  #140 (line in Coconut source)



        if _coconut_match_check_0 is False:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def schemaOf', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)




@_coconut_tco  #143 (line in Coconut source)
def _schema_of_first(xs: _coconut.typing.Iterable[T.Any]) -> Schema:  #143 (line in Coconut source)
    _coconut_case_match_to_0 = list(toList(xs))[:1]  #144 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #145 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #145 (line in Coconut source)
        x = _coconut.unmatched  #145 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #145 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_0[0]  #145 (line in Coconut source)
        _coconut_case_match_check_0 = True  #145 (line in Coconut source)
    if _coconut_case_match_check_0:  #145 (line in Coconut source)
        x = _coconut_match_set_name_x  #145 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #145 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [x]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
        return _coconut_tail_call_of(schemaOf)(x)  #146 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
        raise SchemaError("the schema of something empty isn't known; use schemaFor")  #148 (line in Coconut source)


# From types, where what's been named before is only a name:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schema_of_first)  #143 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #154 (line in Coconut source)
if TYPE_CHECKING:  #154 (line in Coconut source)
    Naming = _coconut.TypeAliasType("Naming", 'State[T.AbstractSet[TypeName], _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    Naming = _coconut_type_alias('Naming', 'State[T.AbstractSet[TypeName], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #154 (line in Coconut source)



@_coconut_tco  #157 (line in Coconut source)
def _simple(schema: Schema) -> Naming[Schema]:  #157 (line in Coconut source)
    return _coconut_tail_call_of(State.__pure__)(schema)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #157 (line in Coconut source)


_KNOWN: T.Dict[T.Any, Schema] = {  #160 (line in Coconut source)
    None: Null(),  #161 (line in Coconut source)
    type(None): Null(),  #162 (line in Coconut source)
    bool: Boolean(),  #163 (line in Coconut source)
    int: Long(),  #164 (line in Coconut source)
    float: Double(),  #165 (line in Coconut source)
    str: String(),  #166 (line in Coconut source)
    bytes: Bytes(),  #167 (line in Coconut source)
    Day: Int(Date()),  #168 (line in Coconut source)
    DiffTime: Long(TimeMicros()),  #169 (line in Coconut source)
    TimeOfDay: Long(TimeMicros()),  #170 (line in Coconut source)
    UTCTime: Long(TimestampMicros()),  #171 (line in Coconut source)
    LocalTime: Long(LocalTimestampMicros()),  #172 (line in Coconut source)
    _UUID.UUID: String(UUID())}  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _schema(tp: T.Any) -> Naming[Schema]:  #177 (line in Coconut source)
    """A type's schema, with fields' defaults as they are."""  #178 (line in Coconut source)
    given = [x for x in extras_of(tp) if (isinstance)(x, Schema)]  #179 (line in Coconut source)
    if given:  #180 (line in Coconut source)
        return _coconut_tail_call_of(_named_once)(given[0])  #181 (line in Coconut source)
    return _coconut_tail_call_of(_schema_from)(*type_parts(plain(tp)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_schema)  #177 (line in Coconut source)


def _is_class(origin: T.Any, classes: T.Any) -> bool:  #185 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and (issubclass)(origin, classes)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_class)  #185 (line in Coconut source)


def _arg(args: _coconut.typing.Sequence[T.Any], i: int) -> T.Any:  #189 (line in Coconut source)
    return args[i] if i < len(args) else T.Any  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #189 (line in Coconut source)


if TYPE_CHECKING:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    def _schema_from(origin: T.Any, args: T.Tuple[T.Any, ...]) -> Naming[Schema]:  #192 (line in Coconut source)

        _coconut_case_origin_0 = origin  #194 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__avroSchema__"):  #194 (line in Coconut source)
            return _named_once(method(_coconut_case_origin_0, "__avroSchema__")())  #195 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #196 (line in Coconut source)
        if _given_schema(_coconut_case_origin_1) is not None:  #196 (line in Coconut source)
            return _named_once(  #196 (line in Coconut source)
                _given_schema(_coconut_case_origin_1))  #197 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #199 (line in Coconut source)
        if (_is_known_in)(_coconut_case_origin_2, _KNOWN):  #199 (line in Coconut source)
            return _simple(_KNOWN[_coconut_case_origin_2])  #199 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #200 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_3, FixedInt):  #200 (line in Coconut source)
            return _simple(  #200 (line in Coconut source)
                Int() if _fits_int(_coconut_case_origin_3) else Long())  #201 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #203 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_4, _Fixed.Fixed):  #203 (line in Coconut source)
            return _simple(  #203 (line in Coconut source)
                Long(Decimal(18, len(str(_coconut_case_origin_4.__resolution__)) - 1)))  #204 (line in Coconut source)
        _coconut_case_item_1 = origin  #206 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #206 (line in Coconut source)
        _coconut_case_item_2 = args  #206 (line in Coconut source)
        if _coconut.bool():  #206 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #206 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #206 (line in Coconut source)
            return _simple(Null())  #206 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_0 = _coconut_sentinel  #207 (line in Coconut source)
        if _coconut_case_origin_5 in (Maybe, Just):  #207 (line in Coconut source)
            return _schema(_arg(_coconut_case_args_0, 0)).__fmap__(lambda s: _union([Null(), s]))  #208 (line in Coconut source)
        _coconut_case_item_3 = origin  #209 (line in Coconut source)
        if _coconut.bool():  #209 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #209 (line in Coconut source)
            return _schema(_arg(_coconut_case_args_1, 0)).__fmap__(lambda s: _union([s,]))  #209 (line in Coconut source)
        _coconut_case_item_4 = origin  #210 (line in Coconut source)
        if _coconut.bool():  #210 (line in Coconut source)
            _coconut_case_args_2 = _coconut_sentinel  #210 (line in Coconut source)
            return _union_of_types(_coconut_case_args_2)  #210 (line in Coconut source)
        if _coconut.bool():  #211 (line in Coconut source)
            _coconut_case_args_3 = _coconut_sentinel  #211 (line in Coconut source)
            return _union_of_types(_coconut_case_args_3)  #211 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_args_4 = _coconut_sentinel  #212 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_6, _abc.Mapping):  #212 (line in Coconut source)
            return _schema(_arg(_coconut_case_args_4, 1)).__fmap__(Map)  #213 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  #214 (line in Coconut source)
        if is_enum(_coconut_case_origin_7):  #214 (line in Coconut source)
            return _once(name_of(owner_of(_coconut_case_origin_7)), lambda: _simple(Enum(  #215 (line in Coconut source)
                name_of(owner_of(_coconut_case_origin_7)),  #216 (line in Coconut source)
                symbols_of(_coconut_case_origin_7),  #217 (line in Coconut source)
                tuple(map(parseFullname, naming_of(owner_of(_coconut_case_origin_7)).aliases)),  #218 (line in Coconut source)
                naming_of(owner_of(_coconut_case_origin_7)).doc)))  #219 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_5 = _coconut_sentinel  #221 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_8, Wrapper):  #221 (line in Coconut source)
            return _schema(fields_of(_coconut_case_origin_8, _coconut_case_args_5)[0].tp)  #222 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_6 = _coconut_sentinel  #223 (line in Coconut source)
        if variants_of(_coconut_case_origin_9) == () and (_coconut.isinstance)(_coconut_case_origin_9, type) and has_fields(_coconut_case_origin_9):  #226 (line in Coconut source)
            return _record(_coconut_case_origin_9, _coconut_case_args_6, _coconut_case_origin_9)  #228 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_case_args_7 = _coconut_sentinel  #229 (line in Coconut source)
        if _coconut_case_origin_10 in variants_of(_coconut_case_origin_10):  #229 (line in Coconut source)
            return _record(_coconut_case_origin_10, _coconut_case_args_7, owner_of(_coconut_case_origin_10))  #230 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_case_args_8 = _coconut_sentinel  #231 (line in Coconut source)
        if variants_of(_coconut_case_origin_11):  #231 (line in Coconut source)
            return mapM(lambda con: _record(con, _coconut_case_args_8, _coconut_case_origin_11), variants_of(_coconut_case_origin_11)).__fmap__(_union)  #232 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_case_args_9 = _coconut_sentinel  #233 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_12, _abc.Iterable):  #233 (line in Coconut source)
            return _schema(_arg(_coconut_case_args_9, 0)).__fmap__(Array)  #234 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_sentinel  #235 (line in Coconut source)
        return noInstance("HasAvroSchema", _coconut_case_origin_13)  #235 (line in Coconut source)


else:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Naming[Schema]'})  #192 (line in Coconut source)
    def _schema_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #192 (line in Coconut source)
        if not _coconut_match_check_1:  #194 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #194 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #194 (line in Coconut source)
                if (defines)(origin, "__avroSchema__"):  #194 (line in Coconut source)

                    return _coconut_tail_call_of(_named_once)(method(origin, "__avroSchema__")())  #195 (line in Coconut source)
                else:  #194 (line in Coconut source)
                    _coconut_match_check_1 = False  #194 (line in Coconut source)

        if not _coconut_match_check_1:  #196 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #196 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_1 = True  #196 (line in Coconut source)
            if _coconut_match_check_1:  #196 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #196 (line in Coconut source)
                if _given_schema(origin) is not None:  #196 (line in Coconut source)

                    return _coconut_tail_call_of(_named_once)(_given_schema(origin))  #196 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_1 = False  #196 (line in Coconut source)

        if not _coconut_match_check_1:  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_1 = True  #199 (line in Coconut source)
            if _coconut_match_check_1:  #199 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #199 (line in Coconut source)
                if (_is_known_in)(origin, _KNOWN):  #199 (line in Coconut source)

                    return _coconut_tail_call_of(_simple)(_KNOWN[origin])  #199 (line in Coconut source)
                else:  #199 (line in Coconut source)
                    _coconut_match_check_1 = False  #199 (line in Coconut source)

        if not _coconut_match_check_1:  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #200 (line in Coconut source)
                if (_is_class)(origin, FixedInt):  #200 (line in Coconut source)

                    return _coconut_tail_call_of(_simple)(  #200 (line in Coconut source)
                        Int() if _fits_int(origin) else Long())  #201 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_1 = False  #200 (line in Coconut source)

        if not _coconut_match_check_1:  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #203 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #203 (line in Coconut source)
                if (_is_class)(origin, _Fixed.Fixed):  #203 (line in Coconut source)

                    return _coconut_tail_call_of(_simple)(  #203 (line in Coconut source)
                        Long(Decimal(18, len(str(origin.__resolution__)) - 1)))  #204 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut_match_check_1 = False  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #206 (line in Coconut source)
            if _coconut_match_args_len == 2:  #206 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #206 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #206 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_1 = True  #206 (line in Coconut source)
            if _coconut_match_check_1:  #206 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #206 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(Null())  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #207 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #207 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_7  #207 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_8  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_1 = True  #207 (line in Coconut source)
            if _coconut_match_check_1:  #207 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #207 (line in Coconut source)
                args = _coconut_match_set_name_args  #207 (line in Coconut source)
                if origin in (Maybe, Just):  #207 (line in Coconut source)

                    return _coconut_tail_call_of(_schema(_arg(args, 0)).__fmap__)(lambda s: _union([Null(), s]))  #208 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_1 = False  #207 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                if _coconut_match_args[0] == Identity:  #209 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #209 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_9  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                args = _coconut_match_set_name_args  #209 (line in Coconut source)

                return _coconut_tail_call_of(_schema(_arg(args, 0)).__fmap__)(lambda s: _union([s,]))  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #210 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #210 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_10  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                args = _coconut_match_set_name_args  #210 (line in Coconut source)

                return _coconut_tail_call_of(_union_of_types)(args)  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #211 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #211 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_11  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                args = _coconut_match_set_name_args  #211 (line in Coconut source)

                return _coconut_tail_call_of(_union_of_types)(args)  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #212 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #212 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_12  #212 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_13  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_1 = True  #212 (line in Coconut source)
            if _coconut_match_check_1:  #212 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #212 (line in Coconut source)
                args = _coconut_match_set_name_args  #212 (line in Coconut source)
                if (_is_class)(origin, _abc.Mapping):  #212 (line in Coconut source)

                    return _coconut_tail_call_of(_schema(_arg(args, 1)).__fmap__)(Map)  #213 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut_match_check_1 = False  #212 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #214 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #214 (line in Coconut source)
                if is_enum(origin):  #214 (line in Coconut source)

                    return _coconut_tail_call_of(_once)(name_of(owner_of(origin)), lambda: _simple(Enum(  #215 (line in Coconut source)
                        name_of(owner_of(origin)),  #216 (line in Coconut source)
                        symbols_of(origin),  #217 (line in Coconut source)
                        tuple(map(parseFullname, naming_of(owner_of(origin)).aliases)),  #218 (line in Coconut source)
                        naming_of(owner_of(origin)).doc)))  #219 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_1 = False  #214 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #221 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #221 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_14  #221 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_15  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #221 (line in Coconut source)
                args = _coconut_match_set_name_args  #221 (line in Coconut source)
                if (_is_class)(origin, Wrapper):  #221 (line in Coconut source)

                    return _coconut_tail_call_of(_schema)(fields_of(origin, args)[0].tp)  #222 (line in Coconut source)
                else:  #221 (line in Coconut source)
                    _coconut_match_check_1 = False  #221 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #223 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #223 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_16  #223 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_17  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #223 (line in Coconut source)
                args = _coconut_match_set_name_args  #223 (line in Coconut source)
                if variants_of(origin) == () and (_coconut.isinstance)(origin, type) and has_fields(origin):  #226 (line in Coconut source)

                    return _coconut_tail_call_of(_record)(origin, args, origin)  #228 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_1 = False  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #229 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #229 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_18  #229 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_19  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #229 (line in Coconut source)
                args = _coconut_match_set_name_args  #229 (line in Coconut source)
                if origin in variants_of(origin):  #229 (line in Coconut source)

                    return _coconut_tail_call_of(_record)(origin, args, owner_of(origin))  #230 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut_match_check_1 = False  #229 (line in Coconut source)

        if not _coconut_match_check_1:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #231 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #231 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_20  #231 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_21  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_1 = True  #231 (line in Coconut source)
            if _coconut_match_check_1:  #231 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #231 (line in Coconut source)
                args = _coconut_match_set_name_args  #231 (line in Coconut source)
                if variants_of(origin):  #231 (line in Coconut source)

                    return _coconut_tail_call_of(mapM(lambda con: _record(con, args, origin), variants_of(origin)).__fmap__)(_union)  #232 (line in Coconut source)
                else:  #231 (line in Coconut source)
                    _coconut_match_check_1 = False  #231 (line in Coconut source)

        if not _coconut_match_check_1:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #233 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #233 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_22  #233 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_23  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_1 = True  #233 (line in Coconut source)
            if _coconut_match_check_1:  #233 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #233 (line in Coconut source)
                args = _coconut_match_set_name_args  #233 (line in Coconut source)
                if (_is_class)(origin, _abc.Iterable):  #233 (line in Coconut source)

                    return _coconut_tail_call_of(_schema(_arg(args, 0)).__fmap__)(Array)  #234 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut_match_check_1 = False  #233 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #235 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasAvroSchema", origin)  #235 (line in Coconut source)



        if _coconut_match_check_1 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _schema_from', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




def _given_schema(tp: T.Any) -> T.Any:  #238 (line in Coconut source)
    """The schema that avroNamed gave a type."""  #239 (line in Coconut source)
    return naming_of(tp).schema if (_coconut.isinstance)(tp, type) else None  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_given_schema)  #238 (line in Coconut source)


def _is_known_in(x: T.Any, table: T.Dict[T.Any, T.Any]) -> bool:  #243 (line in Coconut source)
    return (isinstance)(x, _abc.Hashable) and x in table  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_known_in)  #243 (line in Coconut source)


def _fits_int(tp: T.Any) -> bool:  #247 (line in Coconut source)
    return int(tp.__maxBound__()) < 2**31  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits_int)  #247 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _union(options: _coconut.typing.Iterable[Schema]) -> Schema:  #250 (line in Coconut source)
    """A union, which can't have another one in it, or the same type twice."""  #251 (line in Coconut source)
    flat = [  #252 (line in Coconut source)
        inner for option in options  #253 (line in Coconut source)
        for inner in (option.options if (isinstance)(option, Union) else (option,))]  #254 (line in Coconut source)
    once = [*dict.fromkeys(flat),]  #256 (line in Coconut source)
    return _coconut_tail_call_of(Union)(tuple(once))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union)  #250 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _union_of_types(tps: _coconut.typing.Sequence[T.Any]) -> Naming[Schema]:  #260 (line in Coconut source)
    return _coconut_tail_call_of(mapM(_schema, _null_first(tps)).__fmap__)(_union)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union_of_types)  #260 (line in Coconut source)


def _null_first(tps: _coconut.typing.Sequence[T.Any]) -> T.List[T.Any]:  #264 (line in Coconut source)
    """Python's Optional[A] ends with None, but Avro's unions usually start with it."""  #265 (line in Coconut source)
    return [  #266 (line in Coconut source)
        *filter(_coconut_complex_partial((_coconut_in), {1: (None, type(None))}, 2, ()), tps),  #267 (line in Coconut source)
        *filter(_coconut_complex_partial((_coconut_not_in), {1: (None, type(None))}, 2, ()), tps)]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_null_first)  #264 (line in Coconut source)


@do  #272 (line in Coconut source)
@_coconut_lazy_annotated  #273 (line in Coconut source)
async def _once(name: TypeName, schema: _coconut.typing.Callable[[], Naming[Schema]]) -> Naming[Schema]:  #273 (line in Coconut source)
    """Something with a name, or just its name if it's been there before."""  #274 (line in Coconut source)
    seen: T.AbstractSet[TypeName] = await get  #275 (line in Coconut source)
    if name in seen:  #276 (line in Coconut source)
        return _simple(NamedType(name))  #277 (line in Coconut source)
    await modify(_coconut_complex_partial(_coconut.operator.or_, {1: {name}}, 2, ()))  #278 (line in Coconut source)
    return schema()  #279 (line in Coconut source)



if TYPE_CHECKING:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def _named_once(schema: Schema) -> Naming[Schema]:  #282 (line in Coconut source)

        if _coconut.bool():  #284 (line in Coconut source)
            _coconut_case_schema_0 = _coconut_sentinel  #284 (line in Coconut source)
            return _once(  #284 (line in Coconut source)
                _coconut_case_schema_0.name, lambda: _simple(_coconut_case_schema_0))  #285 (line in Coconut source)
        _coconut_case_schema_1 = _coconut_sentinel  #287 (line in Coconut source)
        return _simple(_coconut_case_schema_1)  #287 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('0 schema', {"schema": 'Schema', "return": 'Naming[Schema]'})  #282 (line in Coconut source)
    def _named_once(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_2:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("schema" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("schema")  #284 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_24, (Record, Enum, Fixed)):  #284 (line in Coconut source)
                    _coconut_match_set_name_schema = _coconut_match_temp_24  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_2 = True  #284 (line in Coconut source)
            if _coconut_match_check_2:  #284 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #284 (line in Coconut source)

                return _coconut_tail_call_of(_once)(  #284 (line in Coconut source)
                    schema.name, lambda: _simple(schema))  #285 (line in Coconut source)

        if not _coconut_match_check_2:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("schema" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("schema")  #287 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_temp_25  #287 (line in Coconut source)
                if not _coconut_match_kwargs:  #287 (line in Coconut source)
                    _coconut_match_check_2 = True  #287 (line in Coconut source)
            if _coconut_match_check_2:  #287 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #287 (line in Coconut source)

                return _coconut_tail_call_of(_simple)(schema)  #287 (line in Coconut source)



        if _coconut_match_check_2 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _named_once', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




@_coconut_tco  #290 (line in Coconut source)
def _record(cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any) -> Naming[Schema]:  #290 (line in Coconut source)
    _coconut_where_name_0 = name_of(cls, args)  #292 (line in Coconut source)
    _coconut_where_naming_0 = naming_of(cls)  #293 (line in Coconut source)
    _coconut_where_defaults_0 = field_defaults(cls)  #294 (line in Coconut source)

    @_coconut_tco  #296 (line in Coconut source)
    def _coconut_where_field_0(x: FieldOf) -> Naming[Field]:  #296 (line in Coconut source)
        return _coconut_tail_call_of(_schema(x.tp).__fmap__)(lambda schema: Field(  #297 (line in Coconut source)
            x.name,  #298 (line in Coconut source)
            schema,  #299 (line in Coconut source)
            T.cast(  #300 (line in Coconut source)
                T.Any, _Unread(_coconut_where_defaults_0[x.attribute])  #301 (line in Coconut source)
            ) if x.attribute in _coconut_where_defaults_0 else None,  #302 (line in Coconut source)
            x.info.aliases,  #303 (line in Coconut source)
            x.info.doc,  #304 (line in Coconut source)
            x.info.order))  #305 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_field_0, None, lambda: {"FieldOf": lambda: FieldOf, "Naming": lambda: Naming, "Field": lambda: Field})  #296 (line in Coconut source)


    @_coconut_tco  #308 (line in Coconut source)
    def _coconut_where_made_0(fields: _coconut.typing.Iterable[Field]) -> Schema:  #308 (line in Coconut source)
        return _coconut_tail_call_of(Record)(  #308 (line in Coconut source)
            _coconut_where_name_0,  #309 (line in Coconut source)
            tuple(fields),  #310 (line in Coconut source)
            tuple((in_namespace_of(_coconut_where_name_0, alias) for alias in _coconut_where_naming_0.aliases)),  #311 (line in Coconut source)
            _coconut_where_naming_0.doc)  #312 (line in Coconut source)


    # Defaults:


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_made_0, None, lambda: {"_coconut": lambda: _coconut, "Field": lambda: Field, "Schema": lambda: Schema})  #308 (line in Coconut source)


    return _coconut_tail_call_of(_once)(_coconut_where_name_0, lambda: mapM(_coconut_where_field_0, fields_of(cls, args, owner)).__fmap__(_coconut_where_made_0))  #291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #290 (line in Coconut source)


class _Unread(_coconut.NamedTuple("_Unread", [("value", 'T.Any')])):  #319 (line in Coconut source)
    """A default that hasn't been looked at yet."""  #320 (line in Coconut source)


    __slots__ = ()  #319 (line in Coconut source)
    _coconut_is_data = True  #319 (line in Coconut source)
    __match_args__ = ('value',)  #319 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #319 (line in Coconut source)
    def __eq__(self, other):  #319 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #319 (line in Coconut source)
    def __hash__(self):  #319 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #319 (line in Coconut source)
    if not TYPE_CHECKING:  #319 (line in Coconut source)
        value: T.Any  #319 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #319 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #319 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #319 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #319 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #319 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #319 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #319 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #319 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def _with_defaults(env: Resolve, schema: Schema) -> Schema:  #323 (line in Coconut source)
    return _coconut_tail_call_of(map_fields)(  #324 (line in Coconut source)
        lambda field: (  #325 (line in Coconut source)
            _with_default(env, field, field.fldDefault.value)  #326 (line in Coconut source)
            if (_coconut.isinstance)(field.fldDefault, _Unread)  #327 (line in Coconut source)
            else field),  #328 (line in Coconut source)
        schema)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_defaults)  #323 (line in Coconut source)


if TYPE_CHECKING:  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    def _with_default(env: Resolve, field: Field, x: T.Any) -> Field:  #334 (line in Coconut source)
        """A field with its default, whose type comes first if it's a union."""  #334 (line in Coconut source)

        _coconut_case_x_6 = x  #337 (line in Coconut source)
        if (isinstance)(field.fldType, Union):  #337 (line in Coconut source)
            _coconut_where_options_0 = field.fldType.options  #342 (line in Coconut source)
            _coconut_where_i_0, _coconut_where_inner_0 = option_for(env, _coconut_where_options_0, _coconut_case_x_6)  #343 (line in Coconut source)
            _coconut_where_chosen_0 = _coconut_where_options_0[_coconut_where_i_0]  #344 (line in Coconut source)
            _coconut_where_ordered_0 = Union((_coconut_where_chosen_0, *_coconut_where_options_0[:_coconut_where_i_0], *_coconut_where_options_0[_coconut_where_i_0 + 1:]))  #345 (line in Coconut source)
            return field._replace(  #338 (line in Coconut source)
                fldType=_coconut_where_ordered_0,  #339 (line in Coconut source)
                fldDefault=DUnion(_coconut_where_ordered_0.options, _coconut_where_chosen_0, _default(env, _coconut_where_chosen_0, _coconut_where_inner_0)))  #340 (line in Coconut source)

        _coconut_case_field_0 = _coconut_sentinel  #346 (line in Coconut source)
        return _coconut_case_field_0._replace(fldDefault=_default(env, _coconut_case_field_0.fldType, x))  #346 (line in Coconut source)


else:  #334 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    @_coconut_match_params('0 env, field, x', {"env": 'Resolve', "field": 'Field', "x": 'T.Any', "return": 'Field'})  #334 (line in Coconut source)
    def _with_default(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)
        """A field with its default, whose type comes first if it's a union."""  #334 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #334 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #334 (line in Coconut source)
        if not _coconut_match_check_3:  #337 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #337 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #337 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #337 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #337 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #337 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_26  #337 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_27  #337 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #337 (line in Coconut source)
                if not _coconut_match_kwargs:  #337 (line in Coconut source)
                    _coconut_match_check_3 = True  #337 (line in Coconut source)
            if _coconut_match_check_3:  #337 (line in Coconut source)
                env = _coconut_match_set_name_env  #337 (line in Coconut source)
                field = _coconut_match_set_name_field  #337 (line in Coconut source)
                x = _coconut_match_set_name_x  #337 (line in Coconut source)
                if (isinstance)(field.fldType, Union):  #337 (line in Coconut source)

                    _coconut_where_options_0 = field.fldType.options  #342 (line in Coconut source)
                    _coconut_where_i_0, _coconut_where_inner_0 = option_for(env, _coconut_where_options_0, x)  #343 (line in Coconut source)
                    _coconut_where_chosen_0 = _coconut_where_options_0[_coconut_where_i_0]  #344 (line in Coconut source)
                    _coconut_where_ordered_0 = Union((_coconut_where_chosen_0, *_coconut_where_options_0[:_coconut_where_i_0], *_coconut_where_options_0[_coconut_where_i_0 + 1:]))  #345 (line in Coconut source)
                    return _coconut_tail_call_of(field._replace)(  #338 (line in Coconut source)
                        fldType=_coconut_where_ordered_0,  #339 (line in Coconut source)
                        fldDefault=DUnion(_coconut_where_ordered_0.options, _coconut_where_chosen_0, _default(env, _coconut_where_chosen_0, _coconut_where_inner_0)))  #340 (line in Coconut source)

                else:  #337 (line in Coconut source)
                    _coconut_match_check_3 = False  #337 (line in Coconut source)

        if not _coconut_match_check_3:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("field" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #346 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("field")  #346 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_29  #346 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_30  #346 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #346 (line in Coconut source)
                if not _coconut_match_kwargs:  #346 (line in Coconut source)
                    _coconut_match_check_3 = True  #346 (line in Coconut source)
            if _coconut_match_check_3:  #346 (line in Coconut source)
                env = _coconut_match_set_name_env  #346 (line in Coconut source)
                field = _coconut_match_set_name_field  #346 (line in Coconut source)
                x = _coconut_match_set_name_x  #346 (line in Coconut source)

                return _coconut_tail_call_of(field._replace)(fldDefault=_default(env, field.fldType, x))  #346 (line in Coconut source)



        if _coconut_match_check_3 is False:  #334 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_default', _coconut_match_args, _coconut_match_kwargs)  #334 (line in Coconut source)




@_coconut_tco  #349 (line in Coconut source)
def _default(env: Resolve, schema: Schema, x: T.Any) -> DefaultValue:  #349 (line in Coconut source)
    """A value as a default."""  #350 (line in Coconut source)
    while True:  #349 (line in Coconut source)
        _coconut_where_i_1, _coconut_where_inner_1 = (  #384 (line in Coconut source)
            option_for(env, schema.options, x) if (isinstance)(schema, Union) else (0, x))  #385 (line in Coconut source)


        _coconut_case_match_to_1 = schema  #351 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #352 (line in Coconut source)
        if TYPE_CHECKING:  #352 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #352 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #352 (line in Coconut source)
            name = _coconut.unmatched  #352 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, NamedType if TYPE_CHECKING or _coconut_type(NamedType) is _coconut_type else _coconut_checkable(NamedType)):  #352 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_1, NamedType, 'NamedType', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #352 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_32[0]  #352 (line in Coconut source)
                _coconut_case_match_check_1 = True  #352 (line in Coconut source)
        if _coconut_case_match_check_1:  #352 (line in Coconut source)
            name = _coconut_match_set_name_name  #352 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #352 (line in Coconut source)
            try:  #352 (line in Coconut source)
                _coconut_tre_check_0 = _default is _coconut_recursive_func_0  #352 (line in Coconut source)
            except _coconut.NameError:  #352 (line in Coconut source)
                _coconut_tre_check_0 = False  #352 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #352 (line in Coconut source)
                (env, schema, x,) = (env, env(name), x,)  #352 (line in Coconut source)
                continue  #352 (line in Coconut source)
            else:  #352 (line in Coconut source)
                return _coconut_tail_call_of(_default)(env, env(name), x)  #352 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #353 (line in Coconut source)
            if TYPE_CHECKING:  #353 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #353 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #353 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_fields(_coconut_case_match_to_1, Null, 'Null', 0)  # type: _coconut_matched_fields  #353 (line in Coconut source)
                if _coconut_match_temp_33 is not None:  #353 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #353 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #353 (line in Coconut source)
                return _coconut_tail_call_of(DNull)()  #353 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #354 (line in Coconut source)
            if TYPE_CHECKING:  #354 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #354 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Boolean if TYPE_CHECKING or _coconut_type(Boolean) is _coconut_type else _coconut_checkable(Boolean)):  #354 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_1, Boolean, 'Boolean', 0)  # type: _coconut_matched_fields  #354 (line in Coconut source)
                if _coconut_match_temp_34 is not None:  #354 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #354 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #354 (line in Coconut source)
                return _coconut_tail_call_of(DBoolean)(x)  #354 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #355 (line in Coconut source)
            if TYPE_CHECKING:  #355 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #355 (line in Coconut source)
                assert not _coconut.isinstance(schema, (_coconut.unhandled_data_type(NamedType, 1)[0] or NamedType, _coconut.unhandled_data_type(Null, 0)[0] or Null, _coconut.unhandled_data_type(Boolean, 0)[0] or Boolean))  #355 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut.unmatched  #355 (line in Coconut source)
                logical = _coconut.unmatched  #355 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Int if TYPE_CHECKING or _coconut_type(Int) is _coconut_type else _coconut_checkable(Int)):  #355 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_1, Int, 'Int', 1)  # type: _coconut_matched_fields  #355 (line in Coconut source)
                if _coconut_match_temp_35 is not None:  #355 (line in Coconut source)
                    _coconut_match_set_name_logical = _coconut_match_temp_35[0]  #355 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #355 (line in Coconut source)
            if _coconut_case_match_check_1:  #355 (line in Coconut source)
                logical = _coconut_match_set_name_logical  #355 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #355 (line in Coconut source)
                if TYPE_CHECKING:  #355 (line in Coconut source)
                    assert _coconut.isinstance(schema, Int)  #355 (line in Coconut source)
                return _coconut_tail_call_of(DInt)(schema, to_raw(logical, x))  #355 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #356 (line in Coconut source)
            if TYPE_CHECKING:  #356 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #356 (line in Coconut source)
                assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Int, 1)[0] or Int)  #356 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut.unmatched  #356 (line in Coconut source)
                logical = _coconut.unmatched  #356 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Long if TYPE_CHECKING or _coconut_type(Long) is _coconut_type else _coconut_checkable(Long)):  #356 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_fields(_coconut_case_match_to_1, Long, 'Long', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
                if _coconut_match_temp_36 is not None:  #356 (line in Coconut source)
                    _coconut_match_set_name_logical = _coconut_match_temp_36[0]  #356 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #356 (line in Coconut source)
            if _coconut_case_match_check_1:  #356 (line in Coconut source)
                logical = _coconut_match_set_name_logical  #356 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #356 (line in Coconut source)
                if TYPE_CHECKING:  #356 (line in Coconut source)
                    assert _coconut.isinstance(schema, Long)  #356 (line in Coconut source)
                return _coconut_tail_call_of(DLong)(schema, to_raw(logical, x))  #356 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #357 (line in Coconut source)
            if TYPE_CHECKING:  #357 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #357 (line in Coconut source)
                assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Long, 1)[0] or Long)  #357 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Float if TYPE_CHECKING or _coconut_type(Float) is _coconut_type else _coconut_checkable(Float)):  #357 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_fields(_coconut_case_match_to_1, Float, 'Float', 0)  # type: _coconut_matched_fields  #357 (line in Coconut source)
                if _coconut_match_temp_37 is not None:  #357 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #357 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #357 (line in Coconut source)
                if TYPE_CHECKING:  #357 (line in Coconut source)
                    assert _coconut.isinstance(schema, Float)  #357 (line in Coconut source)
                return _coconut_tail_call_of(DFloat)(schema, float(x))  #357 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #358 (line in Coconut source)
                assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Float, 0)[0] or Float)  #358 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Double if TYPE_CHECKING or _coconut_type(Double) is _coconut_type else _coconut_checkable(Double)):  #358 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_fields(_coconut_case_match_to_1, Double, 'Double', 0)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                if _coconut_match_temp_38 is not None:  #358 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #358 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #358 (line in Coconut source)
                if TYPE_CHECKING:  #358 (line in Coconut source)
                    assert _coconut.isinstance(schema, Double)  #358 (line in Coconut source)
                return _coconut_tail_call_of(DDouble)(schema, float(x))  #358 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #359 (line in Coconut source)
            if TYPE_CHECKING:  #359 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #359 (line in Coconut source)
                assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Double, 0)[0] or Double)  #359 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut.unmatched  #359 (line in Coconut source)
                logical = _coconut.unmatched  #359 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #359 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_fields(_coconut_case_match_to_1, String, 'String', 1)  # type: _coconut_matched_fields  #359 (line in Coconut source)
                if _coconut_match_temp_39 is not None:  #359 (line in Coconut source)
                    _coconut_match_set_name_logical = _coconut_match_temp_39[0]  #359 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #359 (line in Coconut source)
            if _coconut_case_match_check_1:  #359 (line in Coconut source)
                logical = _coconut_match_set_name_logical  #359 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #359 (line in Coconut source)
                if TYPE_CHECKING:  #359 (line in Coconut source)
                    assert _coconut.isinstance(schema, String)  #359 (line in Coconut source)
                return _coconut_tail_call_of(DString)(schema, to_raw(logical, x))  #359 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #360 (line in Coconut source)
                assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(String, 1)[0] or String)  #360 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut.unmatched  #360 (line in Coconut source)
                logical = _coconut.unmatched  #360 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Bytes if TYPE_CHECKING or _coconut_type(Bytes) is _coconut_type else _coconut_checkable(Bytes)):  #360 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_1, Bytes, 'Bytes', 1)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                if _coconut_match_temp_40 is not None:  #360 (line in Coconut source)
                    _coconut_match_set_name_logical = _coconut_match_temp_40[0]  #360 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #360 (line in Coconut source)
            if _coconut_case_match_check_1:  #360 (line in Coconut source)
                logical = _coconut_match_set_name_logical  #360 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #360 (line in Coconut source)
                if TYPE_CHECKING:  #360 (line in Coconut source)
                    assert _coconut.isinstance(schema, Bytes)  #360 (line in Coconut source)
                return _coconut_tail_call_of(DBytes)(schema, _as_bytes(to_raw(logical, x), None))  #360 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #362 (line in Coconut source)
                assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Bytes, 1)[0] or Bytes)  #362 (line in Coconut source)
                _coconut_match_set_name_size = _coconut.unmatched  #361 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut.unmatched  #361 (line in Coconut source)
                size = _coconut.unmatched  #361 (line in Coconut source)
                logical = _coconut.unmatched  #361 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Fixed if TYPE_CHECKING or _coconut_type(Fixed) is _coconut_type else _coconut_checkable(Fixed)):  #361 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_1, Fixed, 'Fixed', 4)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                if _coconut_match_temp_41 is not None:  #361 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_41[1]  #361 (line in Coconut source)
                    _coconut_match_set_name_logical = _coconut_match_temp_41[2]  #361 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #361 (line in Coconut source)
            if _coconut_case_match_check_1:  #361 (line in Coconut source)
                size = _coconut_match_set_name_size  #361 (line in Coconut source)
                logical = _coconut_match_set_name_logical  #361 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #361 (line in Coconut source)
                if TYPE_CHECKING:  #361 (line in Coconut source)
                    assert _coconut.isinstance(schema, Fixed)  #362 (line in Coconut source)
                return _coconut_tail_call_of(DFixed)(  #361 (line in Coconut source)
                    schema, _as_bytes(to_raw(logical, x), size))  #362 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #364 (line in Coconut source)
            if TYPE_CHECKING:  #364 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #365 (line in Coconut source)
                assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Fixed, 4)[0] or Fixed)  #365 (line in Coconut source)
                _coconut_match_set_name_symbols = _coconut.unmatched  #364 (line in Coconut source)
                symbols = _coconut.unmatched  #364 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Enum if TYPE_CHECKING or _coconut_type(Enum) is _coconut_type else _coconut_checkable(Enum)):  #364 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_1, Enum, 'Enum', 5)  # type: _coconut_matched_fields  #364 (line in Coconut source)
                if _coconut_match_temp_42 is not None:  #364 (line in Coconut source)
                    _coconut_match_set_name_symbols = _coconut_match_temp_42[1]  #364 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #364 (line in Coconut source)
            if _coconut_case_match_check_1:  #364 (line in Coconut source)
                symbols = _coconut_match_set_name_symbols  #364 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #364 (line in Coconut source)
                if TYPE_CHECKING:  #364 (line in Coconut source)
                    assert _coconut.isinstance(schema, Enum)  #365 (line in Coconut source)
                return _coconut_tail_call_of(DEnum)(  #364 (line in Coconut source)
                    schema, [*symbols,].index(symbol_of(x)), T.cast(str, symbol_of(x)))  #365 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #367 (line in Coconut source)
                _coconut_match_set_name_item = _coconut.unmatched  #367 (line in Coconut source)
                item = _coconut.unmatched  #367 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #367 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_1, Array, 'Array', 1)  # type: _coconut_matched_fields  #367 (line in Coconut source)
                if _coconut_match_temp_43 is not None:  #367 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_43[0]  #367 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #367 (line in Coconut source)
            if _coconut_case_match_check_1:  #367 (line in Coconut source)
                item = _coconut_match_set_name_item  #367 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #367 (line in Coconut source)
                return _coconut_tail_call_of(DArray)(tuple((_default(env, item, y) for y in x)))  #367 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #368 (line in Coconut source)
                _coconut_match_set_name_values = _coconut.unmatched  #368 (line in Coconut source)
                values = _coconut.unmatched  #368 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Map if TYPE_CHECKING or _coconut_type(Map) is _coconut_type else _coconut_checkable(Map)):  #368 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_1, Map, 'Map', 1)  # type: _coconut_matched_fields  #368 (line in Coconut source)
                if _coconut_match_temp_44 is not None:  #368 (line in Coconut source)
                    _coconut_match_set_name_values = _coconut_match_temp_44[0]  #368 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #368 (line in Coconut source)
            if _coconut_case_match_check_1:  #368 (line in Coconut source)
                values = _coconut_match_set_name_values  #368 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #368 (line in Coconut source)
                return _coconut_tail_call_of(DMap)(  #368 (line in Coconut source)
                    _coconut_frozendict({str(key): _default(env, values, y) for key, y in x.items()}))  #369 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #371 (line in Coconut source)
                assert not _coconut.isinstance(schema, (_coconut.unhandled_data_type(Enum, 5)[0] or Enum, _coconut.unhandled_data_type(Array, 1)[0] or Array, _coconut.unhandled_data_type(Map, 1)[0] or Map))  #371 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut.unmatched  #371 (line in Coconut source)
                fields = _coconut.unmatched  #371 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Record if TYPE_CHECKING or _coconut_type(Record) is _coconut_type else _coconut_checkable(Record)):  #371 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_1, Record, 'Record', 4)  # type: _coconut_matched_fields  #371 (line in Coconut source)
                if _coconut_match_temp_45 is not None:  #371 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_45[1]  #371 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #371 (line in Coconut source)
            if _coconut_case_match_check_1:  #371 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #371 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #371 (line in Coconut source)
                if TYPE_CHECKING:  #371 (line in Coconut source)
                    assert _coconut.isinstance(schema, Record)  #371 (line in Coconut source)
                return _coconut_tail_call_of(DRecord)(  #371 (line in Coconut source)
                    schema,  #372 (line in Coconut source)
                        _coconut_frozendict({field.fldName: _default(  #374 (line in Coconut source)
                            env, field.fldType, values_of(schema, x)[field.fldName])  #375 (line in Coconut source)
                        for field in fields}))  #377 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #380 (line in Coconut source)
            if TYPE_CHECKING:  #380 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #380 (line in Coconut source)
                _coconut_match_set_name_options = _coconut.unmatched  #380 (line in Coconut source)
                options = _coconut.unmatched  #380 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #380 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_1, Union, 'Union', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
                if _coconut_match_temp_46 is not None:  #380 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_temp_46[0]  #380 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #380 (line in Coconut source)
            if _coconut_case_match_check_1:  #380 (line in Coconut source)
                options = _coconut_match_set_name_options  #380 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #380 (line in Coconut source)
                return _coconut_tail_call_of(DUnion)(  #380 (line in Coconut source)
                    options, options[_coconut_where_i_1], _default(env, options[_coconut_where_i_1], _coconut_where_inner_1))  #381 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #351 (line in Coconut source)
            if TYPE_CHECKING:  #351 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(NamedType, 1)[0] or NamedType) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Null, 0)[0] or Null) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Boolean, 0)[0] or Boolean) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Int, 1)[0] or Int) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Long, 1)[0] or Long) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Float, 0)[0] or Float) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Double, 0)[0] or Double) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(String, 1)[0] or String) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Bytes, 1)[0] or Bytes) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Fixed, 4)[0] or Fixed) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Enum, 5)[0] or Enum) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Array, 1)[0] or Array) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Map, 1)[0] or Map) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Record, 4)[0] or Record) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Union, 1)[0] or Union):  #351 (line in Coconut source)
                    _coconut.match_already_handled()  #351 (line in Coconut source)
                else:  #351 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #351 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #351 (line in Coconut source)

        raise _coconut_MatchError('match schema:', _coconut_case_match_to_1)  #351 (line in Coconut source)
        return None  #349 (line in Coconut source)


_coconut_recursive_func_0 = _default  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default)  #349 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def _as_bytes(raw: T.Any, size: _coconut.typing.Optional[int]) -> bytes:  #389 (line in Coconut source)
    if (_coconut.isinstance)(raw, bytes):  #390 (line in Coconut source)
        return raw  #390 (line in Coconut source)
    return _coconut_tail_call_of(to_bytes)(raw, size)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_bytes)  #389 (line in Coconut source)


__all__ = [  #393 (line in Coconut source)
    "HasAvroSchema",  #394 (line in Coconut source)
    "schemaFor",  #395 (line in Coconut source)
    "schemaOf",  #396 (line in Coconut source)
    "Naming"]  #397 (line in Coconut source)
