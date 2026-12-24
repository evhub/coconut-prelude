#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa05d984b

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Data/OpenApi/Schema/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.OpenApi.Schema: the schemas of types, which say what their JSON looks like.

A data type's or a union's schema comes from its fields, and from the options
that deriveJSON was given for it. Give anything that has a __toJSON__ of its own
a schema too:

    data Celsius(degrees: float):
        def __toJSON__(self) = self.degrees

        @staticmethod
        def __declareNamedSchema__() = NamedSchema("Celsius", Schema(OpenApiNumber(), description="In degrees"))

__declareNamedSchema__ is a static or class method, or in an @instance, that's
given the type's arguments, if there are any. It can also be an action of the
Declare monad, to refer to the schemas of other types with declareSchemaRef.

A field that's a Maybe, or that has a default, isn't required.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



import re as _re  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)
from collections import abc as _abc  #23 (line in Coconut source)

from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.deriving import _union_variants as _variants  #26 (line in Coconut source)
from prelude.base.do_notation import do  #27 (line in Coconut source)
from prelude.base.enum import enumFromTo  #28 (line in Coconut source)
from prelude.base.enum import maxBound  #28 (line in Coconut source)
from prelude.base.enum import minBound  #28 (line in Coconut source)
from prelude.base.foldable import mapM  #29 (line in Coconut source)
from prelude.base.instances import defines  #30 (line in Coconut source)
from prelude.base.instances import method  #30 (line in Coconut source)
from prelude.base.instances import noInstance  #30 (line in Coconut source)
from prelude.base.newtype import Wrapper  #31 (line in Coconut source)
from prelude.base.types import Either  #32 (line in Coconut source)
from prelude.base.types import either  #32 (line in Coconut source)
from prelude.base.types import Just  #32 (line in Coconut source)
from prelude.base.types import Maybe  #32 (line in Coconut source)
from prelude.base.types import Nothing  #32 (line in Coconut source)
from prelude.Control.Monad.State import State  #33 (line in Coconut source)
from prelude.Data.Aeson import Array  #34 (line in Coconut source)
from prelude.Data.Aeson import Bool  #34 (line in Coconut source)
from prelude.Data.Aeson import encode  #34 (line in Coconut source)
from prelude.Data.Aeson import Null  #34 (line in Coconut source)
from prelude.Data.Aeson import Number  #34 (line in Coconut source)
from prelude.Data.Aeson import Object  #34 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #34 (line in Coconut source)
from prelude.Data.Aeson import ObjectWithSingleField  #34 (line in Coconut source)
from prelude.Data.Aeson import String  #34 (line in Coconut source)
from prelude.Data.Aeson import SumEncoding  #34 (line in Coconut source)
from prelude.Data.Aeson import TaggedObject  #34 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #34 (line in Coconut source)
from prelude.Data.Aeson import toJSONKey  #34 (line in Coconut source)
from prelude.Data.Aeson import TwoElemArray  #34 (line in Coconut source)
from prelude.Data.Aeson import UntaggedValue  #34 (line in Coconut source)
from prelude.Data.Aeson import Value  #34 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #52 (line in Coconut source)
from prelude.Data.OpenApi.Declare import Declare  #53 (line in Coconut source)
from prelude.Data.OpenApi.Declare import declare  #53 (line in Coconut source)
from prelude.Data.OpenApi.Declare import evalDeclare  #53 (line in Coconut source)
from prelude.Data.OpenApi.Declare import looks  #53 (line in Coconut source)
from prelude.Data.OpenApi.Declare import Note  #53 (line in Coconut source)
from prelude.Data.OpenApi.Declare import runDeclare  #53 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Definitions  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import NamedSchema  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiArray  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiBoolean  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiNull  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiNumber  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiObject  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiString  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Ref  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Referenced  #61 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Schema  #61 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import _LISTS  #74 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import _SETS  #74 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import binarySchema  #74 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import byteSchema  #74 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import is_basic  #74 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import is_subtype  #74 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import passwordSchema  #74 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import toParamSchema  #74 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import toSchemaBoundedIntegral  #74 (line in Coconut source)
from prelude.Data.OpenApi.ParamSchema import wrapped_type  #74 (line in Coconut source)
from prelude.Data.OpenApi.SchemaOptions import defaultSchemaOptions  #86 (line in Coconut source)
from prelude.Data.OpenApi.SchemaOptions import optionsOf  #86 (line in Coconut source)
from prelude.Data.OpenApi.SchemaOptions import SchemaOptions  #86 (line in Coconut source)
from prelude.Data.Time import Day  #91 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #91 (line in Coconut source)
from prelude.Data.Time import hoursToTimeZone  #91 (line in Coconut source)
from prelude.Data.Time import LocalTime  #91 (line in Coconut source)
from prelude.Data.Time import localTimeToUTC  #91 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #91 (line in Coconut source)
from prelude.Data.Time import utc  #91 (line in Coconut source)
from prelude.Data.Time import UTCTime  #91 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #91 (line in Coconut source)
from prelude.Data.UUID import nil  #102 (line in Coconut source)
from prelude.Data.UUID import UUID  #102 (line in Coconut source)
from prelude.util import field_types  #103 (line in Coconut source)
from prelude.util import type_parts  #103 (line in Coconut source)

# How to find a type's schema:


@_coconut_tco  #108 (line in Coconut source)
def declareNamedSchema(tp: T.Any) -> Declare[NamedSchema]:  #108 (line in Coconut source)
    """
    declareNamedSchema :: ToSchema a => Proxy a -> Declare (Definitions Schema) NamedSchema
    -- a type's schema, and its name if it has one, declaring those that it
    --  refers to
    """  #113 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #115 (line in Coconut source)


    return _coconut_tail_call_of(_declared)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(declareNamedSchema)  #108 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def declareSchema(tp: T.Any) -> Declare[Schema]:  #118 (line in Coconut source)
    """
    declareSchema :: ToSchema a => Proxy a -> Declare (Definitions Schema) Schema
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(((lambda _coconut_obj: _coconut_obj.schema) if TYPE_CHECKING else _coconut.operator.attrgetter("schema")), declareNamedSchema(tp))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(declareSchema)  #118 (line in Coconut source)


@do  #125 (line in Coconut source)
async def declareSchemaRef(tp: T.Any) -> Declare[Referenced[Schema]]:  #126 (line in Coconut source)
    """
    declareSchemaRef :: ToSchema a => Proxy a -> Declare (Definitions Schema) (Referenced Schema)
    -- a Ref, after declaring the schema that it refers to, if it has a name
    """  #130 (line in Coconut source)
    note = Note(_same_schema_as(tp))  #131 (line in Coconut source)
    before = await looks(ident)  #132 (line in Coconut source)
    if note in before:  #133 (line in Coconut source)
        if before[note] is None:  #134 (line in Coconut source)
            _needs_itself(note)  #135 (line in Coconut source)
# (if it isn't finished yet, there'll be something else there when it is)
        await declare({before[note]: _UNFINISHED})  #137 (line in Coconut source)
        return pure(Ref(before[note]))  #138 (line in Coconut source)
    name, schema = await declareNamedSchema(note.tp)  #139 (line in Coconut source)
    if name is None:  #140 (line in Coconut source)
        return pure(schema)  #141 (line in Coconut source)
# (what's outermost comes first)
    await State(lambda after: ((), frozendict({  #143 (line in Coconut source)
        **before,  #144 (line in Coconut source)
        name: before.get(name, schema),  #145 (line in Coconut source)
        **{key: x for key, x in after.items() if key != name},  #146 (line in Coconut source)
        note: name})))  #147 (line in Coconut source)
    return pure(Ref(name))  #149 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(declareSchemaRef)  #125 (line in Coconut source)


def _needs_itself(note: Note) -> T.NoReturn:  #152 (line in Coconut source)
    raise TypeError(  #153 (line in Coconut source)
        f"the schema of {_label(note.tp)} is needed to work itself out:"  #154 (line in Coconut source)
        + " use genericDeclareNamedSchema in it, or Ref for its own name")  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needs_itself)  #152 (line in Coconut source)


_UNFINISHED = Schema(title="?")  #159 (line in Coconut source)


@do  #162 (line in Coconut source)
async def _noting(  #163 (line in Coconut source)
    note: Note,  #164 (line in Coconut source)
    name: _coconut.typing.Optional[str],  #165 (line in Coconut source)
    m: _coconut.typing.Callable[[], Declare[NamedSchema]]  #166 (line in Coconut source)
    ) -> Declare[NamedSchema]:  #167 (line in Coconut source)
    """m, which refers to what it's of by its name (or fails to, if that isn't known)."""  #168 (line in Coconut source)
    before = await looks(ident)  #169 (line in Coconut source)
    if name is None and note in before:  #170 (line in Coconut source)
        _needs_itself(note)  #171 (line in Coconut source)
    await State(lambda known: ((), frozendict({**known, note: name})))  #172 (line in Coconut source)
    named = await m()  #173 (line in Coconut source)
    await State(lambda after: ((), frozendict({  #174 (line in Coconut source)
        key: named.schema if x is _UNFINISHED and key == name else x  #175 (line in Coconut source)
        for key, x in after.items()  #176 (line in Coconut source)
        if key != note or note in before})))  #177 (line in Coconut source)
    return pure(named)  #179 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noting)  #162 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _unnamed(schema: Schema) -> NamedSchema:  #182 (line in Coconut source)
    return _coconut_tail_call_of(NamedSchema)(None, schema)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unnamed)  #182 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _same_schema_as(tp: T.Any) -> T.Any:  #185 (line in Coconut source)
        """tp, or a type that has the same schema and doesn't have one of its own."""  #185 (line in Coconut source)

        _coconut_case_tp_0 = tp  #188 (line in Coconut source)
        if _transparent(*type_parts(_coconut_case_tp_0)):  #188 (line in Coconut source)
            return _same_schema_as(_inside(*type_parts(_coconut_case_tp_0)))  #188 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #189 (line in Coconut source)
        return _coconut_case_tp_1  #189 (line in Coconut source)


else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'T.Any'})  #186 (line in Coconut source)
    def _same_schema_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """tp, or a type that has the same schema and doesn't have one of its own."""  #185 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #185 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #185 (line in Coconut source)
        while True:  #185 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #185 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
            if not _coconut_match_check_0:  #188 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #188 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_0  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_0 = True  #188 (line in Coconut source)
                if _coconut_match_check_0:  #188 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #188 (line in Coconut source)
                    if _transparent(*type_parts(tp)):  #188 (line in Coconut source)

                        try:  #188 (line in Coconut source)
                            _coconut_tre_check_0 = _same_schema_as is _coconut_recursive_func_0  #188 (line in Coconut source)
                        except _coconut.NameError:  #188 (line in Coconut source)
                            _coconut_tre_check_0 = False  #188 (line in Coconut source)
                        if _coconut_tre_check_0:  #188 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_inside(*type_parts(tp)))  #188 (line in Coconut source)
                            continue  #188 (line in Coconut source)
                        else:  #188 (line in Coconut source)
                            return _coconut_tail_call_of(_same_schema_as)(_inside(*type_parts(tp)))  #188 (line in Coconut source)

                    else:  #188 (line in Coconut source)
                        _coconut_match_check_0 = False  #188 (line in Coconut source)

            if not _coconut_match_check_0:  #189 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #189 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #189 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_1  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_0 = True  #189 (line in Coconut source)
                if _coconut_match_check_0:  #189 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #189 (line in Coconut source)

                    return tp  #189 (line in Coconut source)



            if _coconut_match_check_0 is False:  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _same_schema_as:', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            return None  #185 (line in Coconut source)

    _coconut_recursive_func_0 = _same_schema_as  #185 (line in Coconut source)



def _transparent(origin: T.Any, args: T.Tuple[T.Any, ...]) -> bool:  #192 (line in Coconut source)
# (a newtype that has an argument, such as Sum[int], doesn't have a name)
    return len(args) == 1 and not (defines)(origin, "__declareNamedSchema__") and (  #194 (line in Coconut source)
        origin is Maybe or origin is Just or (is_subtype)(origin, Wrapper)  #195 (line in Coconut source)
        ) or origin is T.Union and len(_not_none(args)) == 1  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transparent)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _inside(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #199 (line in Coconut source)
    if (is_subtype)(origin, Wrapper):  #200 (line in Coconut source)
        return _coconut_tail_call_of(wrapped_type)(origin, args)  #200 (line in Coconut source)
    return _not_none(args)[0]  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #199 (line in Coconut source)


def _not_none(args: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #203 (line in Coconut source)
    return [arg for arg in args if arg is not type(None)]  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_none)  #203 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _declared(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Declare[NamedSchema]:  #208 (line in Coconut source)

        _coconut_case_origin_0 = origin  #210 (line in Coconut source)
        _coconut_case_tp_2 = tp  #210 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__declareNamedSchema__"):  #210 (line in Coconut source)
            return _noting(  #210 (line in Coconut source)
                Note(_coconut_case_tp_2), None, lambda: _as_action(method(_coconut_case_origin_0, "__declareNamedSchema__")(*args)))  #211 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #213 (line in Coconut source)
        if _transparent(_coconut_case_origin_1, args):  #216 (line in Coconut source)
            return declareNamedSchema(_inside(_coconut_case_origin_1, args))  #217 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #218 (line in Coconut source)
        if _coconut_case_origin_2 in _EXAMPLES:  #218 (line in Coconut source)
            return pure(NamedSchema(  #218 (line in Coconut source)
                _coconut_case_origin_2.__name__,  #219 (line in Coconut source)
                toParamSchema(_coconut_case_origin_2)._replace(example=_in_json(_EXAMPLES[_coconut_case_origin_2]))))  #220 (line in Coconut source)
        _coconut_case_item_0 = origin  #222 (line in Coconut source)
        if _coconut.bool():  #222 (line in Coconut source)
            _coconut_case_origin_3 = _coconut_sentinel  #222 (line in Coconut source)
            return pure(_unnamed(toParamSchema(_coconut_case_origin_3)))  #222 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #223 (line in Coconut source)
        if _coconut_case_origin_4 is T.Any or _coconut_case_origin_4 is object or _coconut_case_origin_4 is Value:  #226 (line in Coconut source)
            return pure(_unnamed(Schema()))  #227 (line in Coconut source)
        _coconut_case_item_1 = origin  #228 (line in Coconut source)
        if _coconut.bool():  #228 (line in Coconut source)
            _coconut_case_origin_5 = _coconut_sentinel  #228 (line in Coconut source)
            return pure(_VALUES[_coconut_case_origin_5])  #228 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #229 (line in Coconut source)
        if _coconut_case_origin_6 is None or _coconut_case_origin_6 is type(None):  #232 (line in Coconut source)
            return pure(_unnamed(Schema(OpenApiNull())))  #233 (line in Coconut source)
        if _coconut.bool():  #234 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #234 (line in Coconut source)
            return (fmap)(  #234 (line in Coconut source)
                lambda found: _unnamed(Schema(anyOf=found)),  #235 (line in Coconut source)
                mapM(declareSchemaRef, _coconut_case_args_0))  #234 (line in Coconut source)
        _coconut_case_item_2 = origin  #237 (line in Coconut source)
        if _coconut.bool():  #237 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #237 (line in Coconut source)
            return _of_type(  #237 (line in Coconut source)
                _label(tp),  #238 (line in Coconut source)
                tp,  #239 (line in Coconut source)
                _of_variants(  #240 (line in Coconut source)
                    defaultSchemaOptions._replace(sumEncoding=ObjectWithSingleField()), [  #241 (line in Coconut source)
                        (side, declareSchema(arg))  #243 (line in Coconut source)
                        for side, arg in zip(("Left", "Right"), _coconut_case_args_1 or (T.Any, T.Any))]))  #244 (line in Coconut source)
        _coconut_case_item_3 = origin  #248 (line in Coconut source)
        if _coconut.bool():  #248 (line in Coconut source)
            _coconut_case_args_2 = _coconut_sentinel  #248 (line in Coconut source)
            if Ellipsis not in _coconut_case_args_2:  #248 (line in Coconut source)
                return (fmap)(_coconut_base_compose(_array_of, (_unnamed, 0, False)), mapM(declareSchemaRef, _coconut_case_args_2))  #249 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_3 = _coconut_sentinel  #250 (line in Coconut source)
        if _coconut_case_origin_7 in _LISTS or _coconut_case_origin_7 is tuple:  #250 (line in Coconut source)
            return _elements_of(_coconut_case_args_3)(minItems=1 if _coconut_case_origin_7 is NonEmpty else None)  #251 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_4 = _coconut_sentinel  #252 (line in Coconut source)
        if _coconut_case_origin_8 in _SETS:  #252 (line in Coconut source)
            return _elements_of(_coconut_case_args_4)(uniqueItems=True)  #252 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_5 = _coconut_sentinel  #253 (line in Coconut source)
        if _coconut_case_origin_9 in _MAPPINGS:  #253 (line in Coconut source)
            return _mapping(*(_coconut_case_args_5 or (str, T.Any)))  #253 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_sentinel  #254 (line in Coconut source)
        _coconut_case_tp_3 = tp  #254 (line in Coconut source)
        if (defines)(_coconut_case_origin_10, "__toJSON__") and not any(  #254 (line in Coconut source)
            ((defines)(_coconut_case_origin_10, name) for name in ("__jsonOptions__", "__schemaOptions__"))):  #255 (line in Coconut source)
            raise TypeError(  #257 (line in Coconut source)
                f"{_label(_coconut_case_tp_3)} has a __toJSON__, so it needs a __declareNamedSchema__ that says what that makes")  #258 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_sentinel  #260 (line in Coconut source)
        return genericDeclareNamedSchema(optionsOf(_coconut_case_origin_11), tp)  #260 (line in Coconut source)


else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Declare[NamedSchema]'})  #209 (line in Coconut source)
    def _declared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #210 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #210 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #210 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_2  #210 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_3  #210 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #210 (line in Coconut source)
                args = _coconut_match_set_name_args  #210 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #210 (line in Coconut source)
                if (defines)(origin, "__declareNamedSchema__"):  #210 (line in Coconut source)

                    return _coconut_tail_call_of(_noting)(  #210 (line in Coconut source)
                        Note(tp), None, lambda: _as_action(method(origin, "__declareNamedSchema__")(*args)))  #211 (line in Coconut source)
                else:  #210 (line in Coconut source)
                    _coconut_match_check_1 = False  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #213 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_1 = True  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #213 (line in Coconut source)
                args = _coconut_match_set_name_args  #213 (line in Coconut source)
                if _transparent(origin, args):  #216 (line in Coconut source)

                    return _coconut_tail_call_of(declareNamedSchema)(_inside(origin, args))  #217 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut_match_check_1 = False  #213 (line in Coconut source)

        if not _coconut_match_check_1:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #218 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_1 = True  #218 (line in Coconut source)
            if _coconut_match_check_1:  #218 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #218 (line in Coconut source)
                if origin in _EXAMPLES:  #218 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(NamedSchema(  #218 (line in Coconut source)
                        origin.__name__,  #219 (line in Coconut source)
                        toParamSchema(origin)._replace(example=_in_json(_EXAMPLES[origin]))))  #220 (line in Coconut source)
                else:  #218 (line in Coconut source)
                    _coconut_match_check_1 = False  #218 (line in Coconut source)

        if not _coconut_match_check_1:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #222 (line in Coconut source)
                if (is_basic)(_coconut_match_args[0]):  #222 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #222 (line in Coconut source)
                    if not _coconut_match_kwargs:  #222 (line in Coconut source)
                        _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #222 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_unnamed(toParamSchema(origin)))  #222 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_1 = True  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #223 (line in Coconut source)
                if origin is T.Any or origin is object or origin is Value:  #226 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(_unnamed(Schema()))  #227 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_1 = False  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #228 (line in Coconut source)
                if (is_subtype)(_coconut_match_args[0], Value):  #228 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #228 (line in Coconut source)
                    if not _coconut_match_kwargs:  #228 (line in Coconut source)
                        _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #228 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_VALUES[origin])  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #229 (line in Coconut source)
                if origin is None or origin is type(None):  #232 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(_unnamed(Schema(OpenApiNull())))  #233 (line in Coconut source)
                else:  #232 (line in Coconut source)
                    _coconut_match_check_1 = False  #229 (line in Coconut source)

        if not _coconut_match_check_1:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #234 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #234 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                args = _coconut_match_set_name_args  #234 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #234 (line in Coconut source)
                    lambda found: _unnamed(Schema(anyOf=found)),  #235 (line in Coconut source)
                    mapM(declareSchemaRef, args))  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #237 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #237 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #237 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_5  #237 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_6  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_1 = True  #237 (line in Coconut source)
            if _coconut_match_check_1:  #237 (line in Coconut source)
                args = _coconut_match_set_name_args  #237 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #237 (line in Coconut source)

                return _coconut_tail_call_of(_of_type)(  #237 (line in Coconut source)
                    _label(tp),  #238 (line in Coconut source)
                    tp,  #239 (line in Coconut source)
                    _of_variants(  #240 (line in Coconut source)
                        defaultSchemaOptions._replace(sumEncoding=ObjectWithSingleField()), [  #241 (line in Coconut source)
                            (side, declareSchema(arg))  #243 (line in Coconut source)
                            for side, arg in zip(("Left", "Right"), args or (T.Any, T.Any))]))  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #248 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                args = _coconut_match_set_name_args  #248 (line in Coconut source)
                if Ellipsis not in args:  #248 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(_coconut_base_compose(_array_of, (_unnamed, 0, False)), mapM(declareSchemaRef, args))  #249 (line in Coconut source)
                else:  #248 (line in Coconut source)
                    _coconut_match_check_1 = False  #248 (line in Coconut source)

        if not _coconut_match_check_1:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #250 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_1 = True  #250 (line in Coconut source)
            if _coconut_match_check_1:  #250 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #250 (line in Coconut source)
                args = _coconut_match_set_name_args  #250 (line in Coconut source)
                if origin in _LISTS or origin is tuple:  #250 (line in Coconut source)

                    return _coconut_tail_call_of(_elements_of(args))(minItems=1 if origin is NonEmpty else None)  #251 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    _coconut_match_check_1 = False  #250 (line in Coconut source)

        if not _coconut_match_check_1:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #252 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #252 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_1 = True  #252 (line in Coconut source)
            if _coconut_match_check_1:  #252 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #252 (line in Coconut source)
                args = _coconut_match_set_name_args  #252 (line in Coconut source)
                if origin in _SETS:  #252 (line in Coconut source)

                    return _coconut_tail_call_of(_elements_of(args))(uniqueItems=True)  #252 (line in Coconut source)
                else:  #252 (line in Coconut source)
                    _coconut_match_check_1 = False  #252 (line in Coconut source)

        if not _coconut_match_check_1:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #253 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_1 = True  #253 (line in Coconut source)
            if _coconut_match_check_1:  #253 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #253 (line in Coconut source)
                args = _coconut_match_set_name_args  #253 (line in Coconut source)
                if origin in _MAPPINGS:  #253 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping)(*(args or (str, T.Any)))  #253 (line in Coconut source)
                else:  #253 (line in Coconut source)
                    _coconut_match_check_1 = False  #253 (line in Coconut source)

        if not _coconut_match_check_1:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #254 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #254 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_1 = True  #254 (line in Coconut source)
            if _coconut_match_check_1:  #254 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #254 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #254 (line in Coconut source)
                if (defines)(origin, "__toJSON__") and not any(  #254 (line in Coconut source)
                    ((defines)(origin, name) for name in ("__jsonOptions__", "__schemaOptions__"))):  #255 (line in Coconut source)

                    raise TypeError(  #257 (line in Coconut source)
                        f"{_label(tp)} has a __toJSON__, so it needs a __declareNamedSchema__ that says what that makes")  #258 (line in Coconut source)
                else:  #254 (line in Coconut source)
                    _coconut_match_check_1 = False  #254 (line in Coconut source)

        if not _coconut_match_check_1:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #260 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #260 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_8  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_1 = True  #260 (line in Coconut source)
            if _coconut_match_check_1:  #260 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #260 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #260 (line in Coconut source)

                return _coconut_tail_call_of(genericDeclareNamedSchema)(optionsOf(origin), tp)  #260 (line in Coconut source)



        if _coconut_match_check_1 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _declared:', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




_MAPPINGS = (dict, _abc.Mapping, frozendict)  #263 (line in Coconut source)

_VALUES = frozendict({  #265 (line in Coconut source)
    Object: NamedSchema("Object", Schema(  #266 (line in Coconut source)
        OpenApiObject(), description="Arbitrary JSON object.", additionalProperties=True)),  #267 (line in Coconut source)
    Array: _unnamed(Schema(OpenApiArray(), items=Schema())),  #269 (line in Coconut source)
    String: _unnamed(Schema(OpenApiString())),  #270 (line in Coconut source)
    Number: _unnamed(Schema(OpenApiNumber())),  #271 (line in Coconut source)
    Bool: _unnamed(Schema(OpenApiBoolean())),  #272 (line in Coconut source)
    Null: _unnamed(Schema(OpenApiNull()))})  #273 (line in Coconut source)

_time_of_day = TimeOfDay(7, 40, 0)  #276 (line in Coconut source)
_day = fromGregorian(2016, 7, 22)  #277 (line in Coconut source)
_EXAMPLES = frozendict({  #278 (line in Coconut source)
    Day: _day,  #279 (line in Coconut source)
    TimeOfDay: TimeOfDay(12, 33, 15),  #280 (line in Coconut source)
    LocalTime: LocalTime(_day, _time_of_day),  #281 (line in Coconut source)
    ZonedTime: ZonedTime(LocalTime(_day, _time_of_day), hoursToTimeZone(3)),  #282 (line in Coconut source)
    UTCTime: localTimeToUTC(utc, LocalTime(_day, TimeOfDay(0, 0, 0))),  #283 (line in Coconut source)
    UUID: nil})  #284 (line in Coconut source)


if TYPE_CHECKING:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    def _as_action(found: T.Any) -> Declare[NamedSchema]:  #288 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(NamedSchema, _coconut.typing.cast(NamedSchema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #290 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #290 (line in Coconut source)
            _coconut_case_found_0 = found  #290 (line in Coconut source)
            return pure(_coconut_case_found_0)  #290 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Schema, _coconut.typing.cast(Schema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #291 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #291 (line in Coconut source)
            _coconut_case_found_1 = found  #291 (line in Coconut source)
            return pure(_unnamed(_coconut_case_found_1))  #291 (line in Coconut source)
        action = found  #292 (line in Coconut source)
        return action  #292 (line in Coconut source)


else:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    @_coconut_match_params('0 found', {"found": 'T.Any', "return": 'Declare[NamedSchema]'})  #289 (line in Coconut source)
    def _as_action(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #288 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #288 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #288 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #288 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #288 (line in Coconut source)
        if not _coconut_match_check_2:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #290 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, NamedSchema):  #290 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_9  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_2 = True  #290 (line in Coconut source)
            if _coconut_match_check_2:  #290 (line in Coconut source)
                found = _coconut_match_set_name_found  #290 (line in Coconut source)

                return _coconut_tail_call_of(pure)(found)  #290 (line in Coconut source)

        if not _coconut_match_check_2:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #291 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_10, Schema):  #291 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_10  #291 (line in Coconut source)
                    if not _coconut_match_kwargs:  #291 (line in Coconut source)
                        _coconut_match_check_2 = True  #291 (line in Coconut source)
            if _coconut_match_check_2:  #291 (line in Coconut source)
                found = _coconut_match_set_name_found  #291 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_unnamed(found))  #291 (line in Coconut source)

        if not _coconut_match_check_2:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #292 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("action" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("action")  #292 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_11  #292 (line in Coconut source)
                if not _coconut_match_kwargs:  #292 (line in Coconut source)
                    _coconut_match_check_2 = True  #292 (line in Coconut source)
            if _coconut_match_check_2:  #292 (line in Coconut source)
                action = _coconut_match_set_name_action  #292 (line in Coconut source)

                return action  #292 (line in Coconut source)



        if _coconut_match_check_2 is False:  #288 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_action:', _coconut_match_args, _coconut_match_kwargs)  #288 (line in Coconut source)




@_coconut_tco  #295 (line in Coconut source)
def _in_json(x: T.Any) -> T.Any:  #295 (line in Coconut source)
    """What x would be if it was parsed from a document."""  #296 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(None), ident, parseJSON(T.Any, toJSON(x)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_json)  #295 (line in Coconut source)


def _elements_of(args: T.Tuple[T.Any, ...]) -> _coconut.typing.Callable[..., Declare[NamedSchema]]:  #300 (line in Coconut source)
    return lambda **limits: (fmap)(  #301 (line in Coconut source)
        lambda found: _unnamed(Schema(OpenApiArray(), items=found, **limits)),  #302 (line in Coconut source)
        declareSchemaRef(args[0] if args else T.Any))  #301 (line in Coconut source)


#: nullarySchema :: Schema
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements_of)  #300 (line in Coconut source)


nullarySchema: Schema = Schema(OpenApiArray(), items=[])  #307 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #307 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _array_of(elements: _coconut.typing.Sequence[Referenced[Schema]]) -> Schema:  #310 (line in Coconut source)
    """An array that has exactly these."""  #311 (line in Coconut source)
    if elements:  #319 (line in Coconut source)
        return _coconut_tail_call_of(Schema)(  #313 (line in Coconut source)
                OpenApiArray(),  #314 (line in Coconut source)
                items=elements,  #315 (line in Coconut source)
                minItems=len(elements),  #316 (line in Coconut source)
                maxItems=len(elements))  #317 (line in Coconut source)
    return nullarySchema  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array_of)  #310 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _mapping(key: T.Any, value: T.Any) -> Declare[NamedSchema]:  #324 (line in Coconut source)
    if (_is_text(key)):  #326 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda found: _unnamed(Schema(OpenApiObject(), additionalProperties=found)), declareSchemaRef(value))  #325 (line in Coconut source)
    return _coconut_tail_call_of(declareNamedSchema)(T.List[T.Tuple[key, value]])  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping)  #324 (line in Coconut source)


if TYPE_CHECKING:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    def _is_text(key: T.Any) -> bool:  #330 (line in Coconut source)
        """Whether a mapping with keys of this type is written as an Object."""  #330 (line in Coconut source)

        _coconut_case_key_0 = key  #333 (line in Coconut source)
        if (defines)(type_parts(_coconut_case_key_0)[0], "__toJSONKey__"):  #333 (line in Coconut source)
            return True  #333 (line in Coconut source)
        _coconut_case_item_4 = key  #334 (line in Coconut source)
        if _coconut.bool():  #334 (line in Coconut source)
            _coconut_case_key_1 = _coconut_sentinel  #334 (line in Coconut source)
            return True  #334 (line in Coconut source)
        _coconut_case_key_2 = _coconut_sentinel  #335 (line in Coconut source)
        if (is_subtype)(type_parts(_coconut_case_key_2)[0], Wrapper):  #336 (line in Coconut source)
            return _is_text(wrapped_type(*type_parts(_coconut_case_key_2)))  #337 (line in Coconut source)
        _coconut_case_key_3 = _coconut_sentinel  #338 (line in Coconut source)
        return bool(_variants(_coconut_case_key_3)) and not any((con._fields for con in _variants(_coconut_case_key_3)))  #338 (line in Coconut source)


else:  #330 (line in Coconut source)
    @_coconut_tco  #330 (line in Coconut source)
    @_coconut_match_params('0 key', {"key": 'T.Any', "return": 'bool'})  #331 (line in Coconut source)
    def _is_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #330 (line in Coconut source)
        """Whether a mapping with keys of this type is written as an Object."""  #330 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #330 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #330 (line in Coconut source)
        while True:  #330 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #330 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #330 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #330 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #330 (line in Coconut source)
            if not _coconut_match_check_3:  #333 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #333 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_12  #333 (line in Coconut source)
                    if not _coconut_match_kwargs:  #333 (line in Coconut source)
                        _coconut_match_check_3 = True  #333 (line in Coconut source)
                if _coconut_match_check_3:  #333 (line in Coconut source)
                    key = _coconut_match_set_name_key  #333 (line in Coconut source)
                    if (defines)(type_parts(key)[0], "__toJSONKey__"):  #333 (line in Coconut source)

                        return True  #333 (line in Coconut source)
                    else:  #333 (line in Coconut source)
                        _coconut_match_check_3 = False  #333 (line in Coconut source)

            if not _coconut_match_check_3:  #334 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #334 (line in Coconut source)
                    if (is_subtype)(_coconut_match_temp_13, (int, float, str)):  #334 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_13  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_3 = True  #334 (line in Coconut source)
                if _coconut_match_check_3:  #334 (line in Coconut source)
                    key = _coconut_match_set_name_key  #334 (line in Coconut source)

                    return True  #334 (line in Coconut source)

            if not _coconut_match_check_3:  #335 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #335 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #335 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #335 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_14  #335 (line in Coconut source)
                    if not _coconut_match_kwargs:  #335 (line in Coconut source)
                        _coconut_match_check_3 = True  #335 (line in Coconut source)
                if _coconut_match_check_3:  #335 (line in Coconut source)
                    key = _coconut_match_set_name_key  #335 (line in Coconut source)
                    if (is_subtype)(type_parts(key)[0], Wrapper):  #336 (line in Coconut source)

                        try:  #337 (line in Coconut source)
                            _coconut_tre_check_0 = _is_text is _coconut_recursive_func_1  #337 (line in Coconut source)
                        except _coconut.NameError:  #337 (line in Coconut source)
                            _coconut_tre_check_0 = False  #337 (line in Coconut source)
                        if _coconut_tre_check_0:  #337 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(wrapped_type(*type_parts(key)))  #335 (line in Coconut source)
                            continue  #335 (line in Coconut source)
                        else:  #337 (line in Coconut source)
                            return _coconut_tail_call_of(_is_text)(wrapped_type(*type_parts(key)))  #337 (line in Coconut source)

                    else:  #336 (line in Coconut source)
                        _coconut_match_check_3 = False  #335 (line in Coconut source)

            if not _coconut_match_check_3:  #338 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #338 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #338 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #338 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_15  #338 (line in Coconut source)
                    if not _coconut_match_kwargs:  #338 (line in Coconut source)
                        _coconut_match_check_3 = True  #338 (line in Coconut source)
                if _coconut_match_check_3:  #338 (line in Coconut source)
                    key = _coconut_match_set_name_key  #338 (line in Coconut source)

                    return bool(_variants(key)) and not any((con._fields for con in _variants(key)))  #338 (line in Coconut source)



            if _coconut_match_check_3 is False:  #330 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _is_text:', _coconut_match_args, _coconut_match_kwargs)  #330 (line in Coconut source)
            return None  #330 (line in Coconut source)

    _coconut_recursive_func_1 = _is_text  #330 (line in Coconut source)



@_coconut_tco  #341 (line in Coconut source)
def _label(tp: T.Any) -> str:  #341 (line in Coconut source)
    """What to call a type: its own name and those of its arguments."""  #342 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #346 (line in Coconut source)


# From a type's fields:


    return _coconut_tail_call_of(((_coconut_partial(_re.sub, r"[^\w.\-]+", "_", flags=_re.ASCII))))("_".join([(str(_coconut_where_origin_1) if (__coconut_none_coalesce_0__ := getattr(_coconut_where_origin_1, "__name__", None)) is None else __coconut_none_coalesce_0__), *map(_label, _coconut_where_args_1)]))  #343 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #341 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def genericDeclareNamedSchema(opts: SchemaOptions, tp: T.Any) -> Declare[NamedSchema]:  #352 (line in Coconut source)
    """
    genericDeclareNamedSchema :: (Generic a, GToSchema (Rep a), Typeable a) => SchemaOptions -> Proxy a -> Declare (Definitions Schema) NamedSchema
    -- of a data type or a union
    """  #356 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #358 (line in Coconut source)


    return _coconut_tail_call_of(_of_type)(opts.datatypeNameModifier(_label(tp)), tp, _of_constructors(opts, _coconut_where_origin_2, _coconut_where_args_2, tp))  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericDeclareNamedSchema)  #352 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def genericDeclareSchema(opts: SchemaOptions, tp: T.Any) -> Declare[Schema]:  #361 (line in Coconut source)
    """
    genericDeclareSchema :: (Generic a, GToSchema (Rep a), Typeable a) => SchemaOptions -> Proxy a -> Declare (Definitions Schema) Schema
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(((lambda _coconut_obj: _coconut_obj.schema) if TYPE_CHECKING else _coconut.operator.attrgetter("schema")), genericDeclareNamedSchema(opts, tp))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericDeclareSchema)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def _of_type(name: str, tp: T.Any, schema: Declare[Schema]) -> Declare[NamedSchema]:  #368 (line in Coconut source)
    return _coconut_tail_call_of(_noting)(Note(tp), name, lambda: (fmap)(_coconut_partial(NamedSchema, name), schema))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_type)  #368 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def _of_constructors(opts: SchemaOptions, origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> Declare[Schema]:  #372 (line in Coconut source)

        _coconut_case_origin_12 = origin  #379 (line in Coconut source)
        if _variants(_coconut_case_origin_12):  #379 (line in Coconut source)
            return _of_variants(opts, [  #379 (line in Coconut source)
                (con.__name__, _of_fields(opts, con, args, _coconut_case_origin_12) if con._fields else None)  #380 (line in Coconut source)
                for con in _variants(_coconut_case_origin_12)])  #381 (line in Coconut source)
        _coconut_case_item_5 = origin  #383 (line in Coconut source)
        if _coconut.bool():  #383 (line in Coconut source)
            _coconut_case_origin_13 = _coconut_sentinel  #383 (line in Coconut source)
            return declareSchema(  #383 (line in Coconut source)
                wrapped_type(_coconut_case_origin_13, args))  #384 (line in Coconut source)
        _coconut_case_origin_14 = _coconut_sentinel  #386 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_14, "_fields") and len(_coconut_case_origin_14._fields) == 1 and opts.unwrapUnaryRecords:  #391 (line in Coconut source)
            return declareSchema(wrapped_type(_coconut_case_origin_14, args))  #395 (line in Coconut source)
        _coconut_case_origin_15 = _coconut_sentinel  #396 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_15, "_fields"):  #400 (line in Coconut source)
            return _of_fields(opts, _coconut_case_origin_15, args, _coconut_case_origin_15)  #401 (line in Coconut source)
        return noInstance("ToSchema", tp)  #402 (line in Coconut source)


else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('0 opts, origin, args, tp', {"opts": 'SchemaOptions', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'Declare[Schema]'})  #373 (line in Coconut source)
    def _of_constructors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not _coconut_match_check_4:  #379 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("opts" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #379 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #379 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #379 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #379 (line in Coconut source)
                if not _coconut_match_kwargs:  #379 (line in Coconut source)
                    _coconut_match_check_4 = True  #379 (line in Coconut source)
            if _coconut_match_check_4:  #379 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #379 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #379 (line in Coconut source)
                args = _coconut_match_set_name_args  #379 (line in Coconut source)
                if _variants(origin):  #379 (line in Coconut source)

                    return _coconut_tail_call_of(_of_variants)(opts, [  #379 (line in Coconut source)
                        (con.__name__, _of_fields(opts, con, args, origin) if con._fields else None)  #380 (line in Coconut source)
                        for con in _variants(origin)])  #381 (line in Coconut source)
                else:  #379 (line in Coconut source)
                    _coconut_match_check_4 = False  #379 (line in Coconut source)

        if not _coconut_match_check_4:  #383 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #383 (line in Coconut source)
                if (is_subtype)(_coconut_match_args[1], Wrapper):  #383 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[1]  #383 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_4 = True  #383 (line in Coconut source)
            if _coconut_match_check_4:  #383 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #383 (line in Coconut source)
                args = _coconut_match_set_name_args  #383 (line in Coconut source)

                return _coconut_tail_call_of(declareSchema)(  #383 (line in Coconut source)
                    wrapped_type(origin, args))  #384 (line in Coconut source)

        if not _coconut_match_check_4:  #386 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("opts" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #386 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #386 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #386 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_4 = True  #386 (line in Coconut source)
            if _coconut_match_check_4:  #386 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #386 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #386 (line in Coconut source)
                args = _coconut_match_set_name_args  #386 (line in Coconut source)
                if (hasattr)(origin, "_fields") and len(origin._fields) == 1 and opts.unwrapUnaryRecords:  #391 (line in Coconut source)

                    return _coconut_tail_call_of(declareSchema)(wrapped_type(origin, args))  #395 (line in Coconut source)
                else:  #391 (line in Coconut source)
                    _coconut_match_check_4 = False  #386 (line in Coconut source)

        if not _coconut_match_check_4:  #396 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("opts" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #396 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #396 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #396 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #396 (line in Coconut source)
                if not _coconut_match_kwargs:  #396 (line in Coconut source)
                    _coconut_match_check_4 = True  #396 (line in Coconut source)
            if _coconut_match_check_4:  #396 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #396 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #396 (line in Coconut source)
                args = _coconut_match_set_name_args  #396 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #400 (line in Coconut source)

                    return _coconut_tail_call_of(_of_fields)(opts, origin, args, origin)  #401 (line in Coconut source)
                else:  #400 (line in Coconut source)
                    _coconut_match_check_4 = False  #396 (line in Coconut source)

        if not _coconut_match_check_4:  #402 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("tp" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tp")  #402 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_16  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_4 = True  #402 (line in Coconut source)
            if _coconut_match_check_4:  #402 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #402 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToSchema", tp)  #402 (line in Coconut source)



        if _coconut_match_check_4 is False:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_constructors:', _coconut_match_args, _coconut_match_kwargs)  #372 (line in Coconut source)




@do  #405 (line in Coconut source)
async def _of_fields(  #406 (line in Coconut source)
    opts: SchemaOptions,  #407 (line in Coconut source)
    con: T.Any,  #408 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #409 (line in Coconut source)
    owner: T.Any  #410 (line in Coconut source)
    ) -> Declare[Schema]:  #411 (line in Coconut source)
    types = field_types(con, args, owner)  #412 (line in Coconut source)
    refs = await mapM(declareSchemaRef, list(types.values()))  #413 (line in Coconut source)
    return pure(Schema(  #414 (line in Coconut source)
        OpenApiObject(),  #415 (line in Coconut source)
        properties=frozendict({  #416 (line in Coconut source)
            opts.fieldLabelModifier(name): _with_default(  #417 (line in Coconut source)
                ref, con._field_defaults.get(name))  #418 (line in Coconut source)
            for name, ref in zip(types, refs)}),  #420 (line in Coconut source)
        required=[  #422 (line in Coconut source)
            opts.fieldLabelModifier(name) for name, tp in types.items()  #423 (line in Coconut source)
            if not _is_optional(tp) and name not in con._field_defaults]))  #424 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_fields)  #405 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #429 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_3 = type_parts(tp)  #430 (line in Coconut source)


    return _coconut_where_origin_3 is Maybe or _coconut_where_origin_3 is Just or _coconut_where_origin_3 is T.Union and type(None) in _coconut_where_args_3  #429 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #429 (line in Coconut source)


if TYPE_CHECKING:  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    def _with_default(ref: Referenced[Schema], default: T.Any) -> Referenced[Schema]:  #433 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #435 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #435 (line in Coconut source)
        if (default is None or _coconut.is_instance(default, _coconut_case_instance_2)):  #435 (line in Coconut source)
            return ref  #435 (line in Coconut source)
# (nothing can go beside a Ref)
        _coconut_case_instance_3 = _coconut.instance_of(Ref, _coconut.typing.cast(Ref, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #437 (line in Coconut source)
        if _coconut.is_instance(ref, _coconut_case_instance_3):  #437 (line in Coconut source)
            _coconut_case_ref_0 = ref  #437 (line in Coconut source)
            return _coconut_case_ref_0  #437 (line in Coconut source)
        schema = ref  #438 (line in Coconut source)
        return schema._replace(  #438 (line in Coconut source)
            default_=safe_call(_in_json, default).result_or(None))  #439 (line in Coconut source)


else:  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    @_coconut_match_params('0 ref, default', {"ref": 'Referenced[Schema]', "default": 'T.Any', "return": 'Referenced[Schema]'})  #434 (line in Coconut source)
    def _with_default(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #433 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #433 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #433 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #433 (line in Coconut source)
        if not _coconut_match_check_5:  #435 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ref" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_args[0]  #435 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #435 (line in Coconut source)
                if not _coconut_match_kwargs:  #435 (line in Coconut source)
                    _coconut_match_check_5 = True  #435 (line in Coconut source)
            if _coconut_match_check_5:  #435 (line in Coconut source)
                _coconut_match_check_5 = False  #435 (line in Coconut source)
                if not _coconut_match_check_5:  #435 (line in Coconut source)
                    if _coconut_match_temp_17 is None:  #435 (line in Coconut source)
                        _coconut_match_check_5 = True  #435 (line in Coconut source)

                if not _coconut_match_check_5:  #435 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Nothing):  #435 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #435 (line in Coconut source)
                            _coconut_match_check_5 = True  #435 (line in Coconut source)


            if _coconut_match_check_5:  #435 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #435 (line in Coconut source)

                return ref  #435 (line in Coconut source)


        if not _coconut_match_check_5:  #437 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ref" not in _coconut_match_kwargs):  #437 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], Ref):  #437 (line in Coconut source)
                    _coconut_match_set_name_ref = _coconut_match_args[0]  #437 (line in Coconut source)
                    if not _coconut_match_kwargs:  #437 (line in Coconut source)
                        _coconut_match_check_5 = True  #437 (line in Coconut source)
            if _coconut_match_check_5:  #437 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #437 (line in Coconut source)

                return ref  #437 (line in Coconut source)

        if not _coconut_match_check_5:  #438 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("schema" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("default" in _coconut_match_kwargs)):  #438 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("schema")  #438 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("default")  #438 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_temp_19  #438 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_20  #438 (line in Coconut source)
                if not _coconut_match_kwargs:  #438 (line in Coconut source)
                    _coconut_match_check_5 = True  #438 (line in Coconut source)
            if _coconut_match_check_5:  #438 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #438 (line in Coconut source)
                default = _coconut_match_set_name_default  #438 (line in Coconut source)

                return _coconut_tail_call_of(schema._replace)(  #438 (line in Coconut source)
                    default_=safe_call(_in_json, default).result_or(None))  #439 (line in Coconut source)



        if _coconut_match_check_5 is False:  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_default:', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)




@do  #443 (line in Coconut source)
async def _of_variants(opts: SchemaOptions, variants: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Optional[Declare[Schema]]])]) -> Declare[Schema]:  #444 (line in Coconut source)
    """A union, from its variants' names and the schemas of those that have fields."""  #445 (line in Coconut source)
    names = [opts.constructorTagModifier(name) for name, _ in variants]  #446 (line in Coconut source)
    if opts.allNullaryToStringTag and all((fields is None for _, fields in variants)):  #447 (line in Coconut source)
        return pure(Schema(OpenApiString(), enum_=names))  #448 (line in Coconut source)
    if TYPE_CHECKING:  #449 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(pure(None) if fields is None else fields) for [_coconut_wildcard, fields] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #449 (line in Coconut source)
    else:  #449 (line in Coconut source)
        @_coconut_tco  #449 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #449 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #449 (line in Coconut source)
            _coconut_match_check_6 = False  #449 (line in Coconut source)
            if TYPE_CHECKING:  #449 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #449 (line in Coconut source)
                fields = _coconut_sentinel  #449 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #449 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #449 (line in Coconut source)
            if _coconut_match_args_len == 1:  #449 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #449 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #449 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_21[1]  #449 (line in Coconut source)
                    if not _coconut_match_kwargs:  #449 (line in Coconut source)
                        _coconut_match_check_6 = True  #449 (line in Coconut source)
            if _coconut_match_check_6:  #449 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #449 (line in Coconut source)
            if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #449 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'found = await mapM((def ((_, fields)) => pure(None) if fields is None else fields), variants)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #449 (line in Coconut source)
            if _coconut_match_check_6 is False:  #449 (line in Coconut source)
                raise _coconut_FunctionMatchError('found = await mapM((def ((_, fields)) => pure(None) if fields is None else fields), variants)', _coconut_match_args, _coconut_match_kwargs)  #449 (line in Coconut source)
            if fields is None:  #449 (line in Coconut source)
                return _coconut_tail_call_of(pure)(None)  #449 (line in Coconut source)
            return fields  #449 (line in Coconut source)

    found = await mapM((((lambda _coconut_lambda_arg_0: ([(pure(None) if fields is None else fields) for [_coconut_wildcard, fields] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), variants)  #449 (line in Coconut source)
    return pure(Schema(oneOf=[  #450 (line in Coconut source)
        _variant(opts.sumEncoding, tag, fields)._replace(title=name)  #451 (line in Coconut source)
        for tag, (name, _), fields in zip(names, variants, found)]))  #452 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_variants)  #443 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _only(tag: str) -> Schema:  #456 (line in Coconut source)
    return _coconut_tail_call_of(Schema)(OpenApiString(), enum_=[tag,])  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #456 (line in Coconut source)


if TYPE_CHECKING:  #459 (line in Coconut source)
    @_coconut_tco  #459 (line in Coconut source)
    def _variant(encoding: SumEncoding, tag: str, fields: _coconut.typing.Optional[Schema]) -> Schema:  #459 (line in Coconut source)
        """One variant, as it's encoded, from the schema of its fields, if it has some."""  #459 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #459 (line in Coconut source)
            if _coconut.isinstance(encoding, _coconut.unhandled_data_type(TaggedObject, 2)[0] or TaggedObject) or _coconut.isinstance(encoding, _coconut.unhandled_data_type(ObjectWithSingleField, 0)[0] or ObjectWithSingleField) or _coconut.isinstance(encoding, _coconut.unhandled_data_type(UntaggedValue, 0)[0] or UntaggedValue) or _coconut.isinstance(encoding, _coconut.unhandled_data_type(TwoElemArray, 0)[0] or TwoElemArray):  #459 (line in Coconut source)
                pass  #459 (line in Coconut source)
            else:  #459 (line in Coconut source)
                _coconut.match_must_be_total(encoding)  #459 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TaggedObject, 'TaggedObject', 2)  # type: _coconut_matched_fields  #462 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TaggedObject, 'TaggedObject', 2)  # type: _coconut_matched_fields  #465 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ObjectWithSingleField, 'ObjectWithSingleField', 0)  # type: _coconut_matched_fields  #469 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, UntaggedValue, 'UntaggedValue', 0)  # type: _coconut_matched_fields  #473 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TwoElemArray, 'TwoElemArray', 0)  # type: _coconut_matched_fields  #474 (line in Coconut source)
        if _coconut.isinstance(encoding, TaggedObject) and fields is None:  #462 (line in Coconut source)
            _coconut_case_key_4 = _coconut.fields_of(TaggedObject)(encoding)[0]  #462 (line in Coconut source)
            return Schema(  #462 (line in Coconut source)
                OpenApiObject(), properties=_coconut_frozendict({_coconut_case_key_4: _only(tag)}), required=[_coconut_case_key_4,])  #463 (line in Coconut source)
        if _coconut.isinstance(encoding, TaggedObject):  #465 (line in Coconut source)
            _coconut_case_fields_6 = _coconut_sentinel  #465 (line in Coconut source)
            _coconut_case_key_5 = _coconut.fields_of(TaggedObject)(encoding)[0]  #465 (line in Coconut source)
            return _coconut_case_fields_6._replace(  #465 (line in Coconut source)
                properties=frozendict({**_coconut_case_fields_6.properties, _coconut_case_key_5: _only(tag)}),  #466 (line in Coconut source)
                required=[*_coconut_case_fields_6.required, _coconut_case_key_5])  #467 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(ObjectWithSingleField, _coconut.typing.cast(ObjectWithSingleField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #469 (line in Coconut source)
        if _coconut.is_instance(encoding, _coconut_case_instance_4):  #469 (line in Coconut source)
            _coconut_case_fields_7 = _coconut_sentinel  #469 (line in Coconut source)
            return Schema(  #470 (line in Coconut source)
                OpenApiObject(), properties=_coconut_frozendict({tag: (nullarySchema if _coconut_case_fields_7 is None else _coconut_case_fields_7)}), required=[tag,])  #471 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(UntaggedValue, _coconut.typing.cast(UntaggedValue, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #473 (line in Coconut source)
        if _coconut.is_instance(encoding, _coconut_case_instance_5):  #473 (line in Coconut source)
            _coconut_case_fields_8 = _coconut_sentinel  #473 (line in Coconut source)
            return (_only(tag) if _coconut_case_fields_8 is None else _coconut_case_fields_8)  #473 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(TwoElemArray, _coconut.typing.cast(TwoElemArray, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #474 (line in Coconut source)
        if _coconut.is_instance(encoding, _coconut_case_instance_6):  #474 (line in Coconut source)
            _coconut_case_fields_9 = _coconut_sentinel  #474 (line in Coconut source)
            return _array_of([_only(tag), (nullarySchema if _coconut_case_fields_9 is None else _coconut_case_fields_9)])  #474 (line in Coconut source)


        raise _coconut.NotImplementedError  #459 (line in Coconut source)
else:  #459 (line in Coconut source)
    @_coconut_tco  #459 (line in Coconut source)
    @_coconut_match_params('1 encoding, tag, fields', {"encoding": 'SumEncoding', "tag": 'str', "fields": '_coconut.typing.Optional[Schema]', "return": 'Schema'})  #460 (line in Coconut source)
    def _variant(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #459 (line in Coconut source)
        """One variant, as it's encoded, from the schema of its fields, if it has some."""  #459 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #459 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #459 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #459 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #459 (line in Coconut source)
        if not _coconut_match_check_7:  #462 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tag" not in _coconut_match_kwargs):  #462 (line in Coconut source)
                if _coconut_match_args[2] is None:  #462 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #462 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_args[1]  #462 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, TaggedObject):  #462 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, TaggedObject, 'TaggedObject', 2)  # type: _coconut_matched_fields  #462 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #462 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_23[0]  #462 (line in Coconut source)
                            if not _coconut_match_kwargs:  #462 (line in Coconut source)
                                _coconut_match_check_7 = True  #462 (line in Coconut source)
            if _coconut_match_check_7:  #462 (line in Coconut source)
                key = _coconut_match_set_name_key  #462 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #462 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(  #462 (line in Coconut source)
                    OpenApiObject(), properties=_coconut_frozendict({key: _only(tag)}), required=[key,])  #463 (line in Coconut source)

        if not _coconut_match_check_7:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("fields" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #465 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #465 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("fields")  #465 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, TaggedObject):  #465 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_24, TaggedObject, 'TaggedObject', 2)  # type: _coconut_matched_fields  #465 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_25  #465 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_26  #465 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #465 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_27[0]  #465 (line in Coconut source)
                        if not _coconut_match_kwargs:  #465 (line in Coconut source)
                            _coconut_match_check_7 = True  #465 (line in Coconut source)
            if _coconut_match_check_7:  #465 (line in Coconut source)
                key = _coconut_match_set_name_key  #465 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #465 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #465 (line in Coconut source)

                return _coconut_tail_call_of(fields._replace)(  #465 (line in Coconut source)
                    properties=frozendict({**fields.properties, key: _only(tag)}),  #466 (line in Coconut source)
                    required=[*fields.required, key])  #467 (line in Coconut source)

        if not _coconut_match_check_7:  #469 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #469 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("fields" in _coconut_match_kwargs)):  #469 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #469 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #469 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("fields")  #469 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, ObjectWithSingleField):  #469 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_28, ObjectWithSingleField, 'ObjectWithSingleField', 0)  # type: _coconut_matched_fields  #469 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_29  #469 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_30  #469 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #469 (line in Coconut source)
                        if not _coconut_match_kwargs:  #469 (line in Coconut source)
                            _coconut_match_check_7 = True  #469 (line in Coconut source)
            if _coconut_match_check_7:  #469 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #469 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #469 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(  #470 (line in Coconut source)
                    OpenApiObject(), properties=_coconut_frozendict({tag: (nullarySchema if fields is None else fields)}), required=[tag,])  #471 (line in Coconut source)

        if not _coconut_match_check_7:  #473 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #473 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("fields" in _coconut_match_kwargs)):  #473 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #473 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #473 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("fields")  #473 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, UntaggedValue):  #473 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_32, UntaggedValue, 'UntaggedValue', 0)  # type: _coconut_matched_fields  #473 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_33  #473 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_34  #473 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #473 (line in Coconut source)
                        if not _coconut_match_kwargs:  #473 (line in Coconut source)
                            _coconut_match_check_7 = True  #473 (line in Coconut source)
            if _coconut_match_check_7:  #473 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #473 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #473 (line in Coconut source)

                if fields is None:  #473 (line in Coconut source)
                    return _coconut_tail_call_of(_only)(tag)  #473 (line in Coconut source)
                return fields  #473 (line in Coconut source)

        if not _coconut_match_check_7:  #474 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #474 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("fields" in _coconut_match_kwargs)):  #474 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #474 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #474 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("fields")  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, TwoElemArray):  #474 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_36, TwoElemArray, 'TwoElemArray', 0)  # type: _coconut_matched_fields  #474 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_37  #474 (line in Coconut source)
                    _coconut_match_set_name_fields = _coconut_match_temp_38  #474 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_7 = True  #474 (line in Coconut source)
            if _coconut_match_check_7:  #474 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #474 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #474 (line in Coconut source)

                return _coconut_tail_call_of(_array_of)([_only(tag), (nullarySchema if fields is None else fields)])  #474 (line in Coconut source)



        if _coconut_match_check_7 is False:  #459 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _variant:', _coconut_match_args, _coconut_match_kwargs)  #459 (line in Coconut source)




@_coconut_tco  #477 (line in Coconut source)
def genericNameSchema(opts: SchemaOptions, tp: T.Any, schema: Schema) -> NamedSchema:  #477 (line in Coconut source)
    """
    genericNameSchema :: (Generic a, Rep a ~ D1 d f, Datatype d) => SchemaOptions -> Proxy a -> Schema -> NamedSchema
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(NamedSchema)(opts.datatypeNameModifier(_label(tp)), schema)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericNameSchema)  #477 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def genericToNamedSchemaBoundedIntegral(opts: SchemaOptions, tp: T.Any) -> NamedSchema:  #484 (line in Coconut source)
    """
    genericToNamedSchemaBoundedIntegral :: (Bounded a, Integral a, Generic a, Rep a ~ D1 d f, Datatype d) => SchemaOptions -> Proxy a -> NamedSchema
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(genericNameSchema)(opts, tp, toSchemaBoundedIntegral(tp))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToNamedSchemaBoundedIntegral)  #484 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def genericDeclareNamedSchemaNewtype(  #491 (line in Coconut source)
    opts: SchemaOptions,  #492 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Declare[Schema]],  #493 (line in Coconut source)
    tp: T.Any  #494 (line in Coconut source)
    ) -> Declare[NamedSchema]:  #495 (line in Coconut source)
    """
    genericDeclareNamedSchemaNewtype :: (Generic a, Datatype d, ...) => SchemaOptions -> (Proxy inner -> Declare (Definitions Schema) Schema) -> Proxy a -> Declare (Definitions Schema) NamedSchema
    -- with the schema that func makes of the type inside
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(genericNameSchema, opts, tp), func(wrapped_type(*type_parts(tp))))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericDeclareNamedSchemaNewtype)  #491 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def paramSchemaToNamedSchema(opts: SchemaOptions, tp: T.Any) -> NamedSchema:  #503 (line in Coconut source)
    """
    paramSchemaToNamedSchema :: (ToParamSchema a, Generic a, Rep a ~ D1 d f, Datatype d) => SchemaOptions -> Proxy a -> NamedSchema
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(genericNameSchema)(opts, tp, toParamSchema(tp))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paramSchemaToNamedSchema)  #503 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def paramSchemaToSchema(tp: T.Any) -> Schema:  #510 (line in Coconut source)
    """
    paramSchemaToSchema :: ToParamSchema a => Proxy a -> Schema
    """  #513 (line in Coconut source)
    return _coconut_tail_call_of(toParamSchema)(tp)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paramSchemaToSchema)  #510 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def declareSchemaBoundedEnumKeyMapping(tp: T.Any) -> Declare[Schema]:  #517 (line in Coconut source)
    """
    declareSchemaBoundedEnumKeyMapping :: (Bounded key, Enum key, ToJSONKey key, ToSchema key, ToSchema value) => Proxy (map key value) -> Declare (Definitions Schema) Schema
    -- of a mapping, naming all of the keys that it can have
    """  #521 (line in Coconut source)
    _coconut_where_key_0, _coconut_where_value_0 = type_parts(tp)[1]  #525 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda found: Schema(OpenApiObject(), properties=frozendict({  #522 (line in Coconut source)
        name.x: found for name in map(toJSONKey, enumFromTo(minBound(_coconut_where_key_0), maxBound(_coconut_where_key_0))) if (isinstance)(name, Just)})),  #523 (line in Coconut source)
        declareSchemaRef(_coconut_where_value_0))  #522 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(declareSchemaBoundedEnumKeyMapping)  #517 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def toSchemaBoundedEnumKeyMapping(tp: T.Any) -> Schema:  #528 (line in Coconut source)
    """
    toSchemaBoundedEnumKeyMapping :: (Bounded key, Enum key, ToJSONKey key, ToSchema key, ToSchema value) => Proxy (map key value) -> Schema
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(evalDeclare)(declareSchemaBoundedEnumKeyMapping(tp))  #532 (line in Coconut source)


# What they make:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSchemaBoundedEnumKeyMapping)  #528 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def toNamedSchema(tp: T.Any) -> NamedSchema:  #538 (line in Coconut source)
    """
    toNamedSchema :: ToSchema a => Proxy a -> NamedSchema
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(evalDeclare)(declareNamedSchema(tp))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNamedSchema)  #538 (line in Coconut source)


def schemaName(tp: T.Any) -> _coconut.typing.Optional[str]:  #545 (line in Coconut source)
    """
    schemaName :: ToSchema a => Proxy a -> Maybe Text
    """  #548 (line in Coconut source)
    return toNamedSchema(tp).name  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(schemaName)  #545 (line in Coconut source)


def toSchema(tp: T.Any) -> Schema:  #552 (line in Coconut source)
    """
    toSchema :: ToSchema a => Proxy a -> Schema
    -- without the ones it refers to: runDeclare(declareSchema(tp)) has both
    """  #556 (line in Coconut source)
    return toNamedSchema(tp).schema  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSchema)  #552 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def toSchemaRef(tp: T.Any) -> Referenced[Schema]:  #560 (line in Coconut source)
    """
    toSchemaRef :: ToSchema a => Proxy a -> Referenced Schema
    """  #563 (line in Coconut source)
    return _coconut_tail_call_of(evalDeclare)(declareSchemaRef(tp))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSchemaRef)  #560 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def toInlinedSchema(tp: T.Any) -> Schema:  #567 (line in Coconut source)
    """
    toInlinedSchema :: ToSchema a => Proxy a -> Schema
    -- with every other schema inside of it, which is only for types that aren't
    --  inside of themselves
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(inlineAllSchemas)(*runDeclare(declareSchema(tp)))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInlinedSchema)  #567 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def _over_refs(  #576 (line in Coconut source)
    func: _coconut.typing.Callable[[Referenced[Schema]], Referenced[Schema]],  #577 (line in Coconut source)
    schema: Schema  #578 (line in Coconut source)
    ) -> Schema:  #579 (line in Coconut source)
    """func applied to each of the schemas that are inside one."""  #580 (line in Coconut source)
    return _coconut_tail_call_of(schema._replace)(**{name: _over(func, getattr(schema, name)) for name in (  #581 (line in Coconut source)
        "allOf", "oneOf", "anyOf", "not_", "items", "properties", "additionalProperties")})  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_over_refs)  #576 (line in Coconut source)


if TYPE_CHECKING:  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    def _over(func: _coconut.typing.Callable[[Referenced[Schema]], Referenced[Schema]], x: T.Any) -> T.Any:  #586 (line in Coconut source)

        _coconut_case_item_6 = x  #588 (line in Coconut source)
        if _coconut.bool():  #588 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #588 (line in Coconut source)
            return func(_coconut_case_x_0)  #588 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #589 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #589 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #589 (line in Coconut source)
            return frozendict(  #589 (line in Coconut source)
                {key: func(inner) for key, inner in _coconut_case_x_1.items()})  #590 (line in Coconut source)
        _coconut_case_item_7 = x  #592 (line in Coconut source)
        if _coconut.bool():  #592 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #592 (line in Coconut source)
            return [func(inner) for inner in _coconut_case_x_2]  #592 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #593 (line in Coconut source)
        return _coconut_case_x_3  #593 (line in Coconut source)


else:  #586 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[Referenced[Schema]], Referenced[Schema]]', "x": 'T.Any', "return": 'T.Any'})  #587 (line in Coconut source)
    def _over(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #586 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #586 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #586 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #586 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #586 (line in Coconut source)
        if not _coconut_match_check_8:  #588 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #588 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #588 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #588 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #588 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_40  #588 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_41, (Schema, Ref)):  #588 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_41  #588 (line in Coconut source)
                    if not _coconut_match_kwargs:  #588 (line in Coconut source)
                        _coconut_match_check_8 = True  #588 (line in Coconut source)
            if _coconut_match_check_8:  #588 (line in Coconut source)
                func = _coconut_match_set_name_func  #588 (line in Coconut source)
                x = _coconut_match_set_name_x  #588 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #588 (line in Coconut source)

        if not _coconut_match_check_8:  #589 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #589 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #589 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #589 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #589 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_42  #589 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, _abc.Mapping):  #589 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_43  #589 (line in Coconut source)
                    if not _coconut_match_kwargs:  #589 (line in Coconut source)
                        _coconut_match_check_8 = True  #589 (line in Coconut source)
            if _coconut_match_check_8:  #589 (line in Coconut source)
                func = _coconut_match_set_name_func  #589 (line in Coconut source)
                x = _coconut_match_set_name_x  #589 (line in Coconut source)

                return _coconut_tail_call_of(frozendict)(  #589 (line in Coconut source)
                    {key: func(inner) for key, inner in x.items()})  #590 (line in Coconut source)

        if not _coconut_match_check_8:  #592 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #592 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #592 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #592 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #592 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_44  #592 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_45, (list, tuple)):  #592 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_45  #592 (line in Coconut source)
                    if not _coconut_match_kwargs:  #592 (line in Coconut source)
                        _coconut_match_check_8 = True  #592 (line in Coconut source)
            if _coconut_match_check_8:  #592 (line in Coconut source)
                func = _coconut_match_set_name_func  #592 (line in Coconut source)
                x = _coconut_match_set_name_x  #592 (line in Coconut source)

                return [func(inner) for inner in x]  #592 (line in Coconut source)

        if not _coconut_match_check_8:  #593 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #593 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #593 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #593 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_46  #593 (line in Coconut source)
                if not _coconut_match_kwargs:  #593 (line in Coconut source)
                    _coconut_match_check_8 = True  #593 (line in Coconut source)
            if _coconut_match_check_8:  #593 (line in Coconut source)
                x = _coconut_match_set_name_x  #593 (line in Coconut source)

                return x  #593 (line in Coconut source)



        if _coconut_match_check_8 is False:  #586 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over:', _coconut_match_args, _coconut_match_kwargs)  #586 (line in Coconut source)




@_coconut_tco  #596 (line in Coconut source)
def inlineSchemasWhen(  #596 (line in Coconut source)
    pred: _coconut.typing.Callable[[str], bool],  #597 (line in Coconut source)
    definitions: Definitions[Schema],  #598 (line in Coconut source)
    schema: Schema  #599 (line in Coconut source)
    ) -> Schema:  #600 (line in Coconut source)
    """
    inlineSchemasWhen :: Data s => (T.Text -> Bool) -> Definitions Schema -> s -> s
    """  #603 (line in Coconut source)
    return _coconut_tail_call_of(_over_refs)(_coconut_partial(_inlined, pred, definitions), schema)  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inlineSchemasWhen)  #596 (line in Coconut source)


if TYPE_CHECKING:  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    def _inlined(pred: _coconut.typing.Callable[[str], bool], definitions: Definitions[Schema], x: Referenced[Schema]) -> Referenced[Schema]:  #607 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #613 (line in Coconut source)
        if _coconut.isinstance(x, Ref) and _coconut.bool():  #613 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(Ref)(x)[1]  #613 (line in Coconut source)
            assert _coconut_case_item_8 == "schemas"  #613 (line in Coconut source)
            name = _coconut.fields_of(Ref)(x)[0]  #613 (line in Coconut source)
            if name in definitions and pred(name):  #613 (line in Coconut source)
                return inlineSchemasWhen(pred, definitions, definitions[name])  #614 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Ref, _coconut.typing.cast(Ref, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #615 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #615 (line in Coconut source)
            _coconut_case_x_4 = x  #615 (line in Coconut source)
            return _coconut_case_x_4  #615 (line in Coconut source)
        return inlineSchemasWhen(pred, definitions, T.cast(Schema, x))  #616 (line in Coconut source)


else:  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    @_coconut_match_params('0 pred, definitions, x', {"pred": '_coconut.typing.Callable[[str], bool]', "definitions": 'Definitions[Schema]', "x": 'Referenced[Schema]', "return": 'Referenced[Schema]'})  #608 (line in Coconut source)
    def _inlined(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #607 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #607 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #607 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #607 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #607 (line in Coconut source)
        if not _coconut_match_check_9:  #613 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pred" not in _coconut_match_kwargs) and ("definitions" not in _coconut_match_kwargs):  #613 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_args[0]  #613 (line in Coconut source)
                _coconut_match_set_name_definitions = _coconut_match_args[1]  #613 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #613 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Ref):  #613 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #613 (line in Coconut source)
                    if (_coconut_match_temp_48 is not None) and (_coconut_match_temp_48[1] == "schemas"):  #613 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_48[0]  #613 (line in Coconut source)
                        if not _coconut_match_kwargs:  #613 (line in Coconut source)
                            _coconut_match_check_9 = True  #613 (line in Coconut source)
            if _coconut_match_check_9:  #613 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #613 (line in Coconut source)
                definitions = _coconut_match_set_name_definitions  #613 (line in Coconut source)
                name = _coconut_match_set_name_name  #613 (line in Coconut source)
                if name in definitions and pred(name):  #613 (line in Coconut source)

                    return _coconut_tail_call_of(inlineSchemasWhen)(pred, definitions, definitions[name])  #614 (line in Coconut source)
                else:  #613 (line in Coconut source)
                    _coconut_match_check_9 = False  #613 (line in Coconut source)

        if not _coconut_match_check_9:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #615 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #615 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_49, Ref):  #615 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_49  #615 (line in Coconut source)
                    if not _coconut_match_kwargs:  #615 (line in Coconut source)
                        _coconut_match_check_9 = True  #615 (line in Coconut source)
            if _coconut_match_check_9:  #615 (line in Coconut source)
                x = _coconut_match_set_name_x  #615 (line in Coconut source)

                return x  #615 (line in Coconut source)

        if not _coconut_match_check_9:  #616 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #616 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("definitions" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #616 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #616 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("definitions")  #616 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #616 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_50  #616 (line in Coconut source)
                _coconut_match_set_name_definitions = _coconut_match_temp_51  #616 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_52  #616 (line in Coconut source)
                if not _coconut_match_kwargs:  #616 (line in Coconut source)
                    _coconut_match_check_9 = True  #616 (line in Coconut source)
            if _coconut_match_check_9:  #616 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #616 (line in Coconut source)
                definitions = _coconut_match_set_name_definitions  #616 (line in Coconut source)
                x = _coconut_match_set_name_x  #616 (line in Coconut source)

                return _coconut_tail_call_of(inlineSchemasWhen)(pred, definitions, T.cast(Schema, x))  #616 (line in Coconut source)



        if _coconut_match_check_9 is False:  #607 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _inlined:', _coconut_match_args, _coconut_match_kwargs)  #607 (line in Coconut source)




@_coconut_tco  #619 (line in Coconut source)
def inlineSchemas(  #619 (line in Coconut source)
    names: _coconut.typing.Sequence[str],  #620 (line in Coconut source)
    definitions: Definitions[Schema],  #621 (line in Coconut source)
    schema: Schema  #622 (line in Coconut source)
    ) -> Schema:  #623 (line in Coconut source)
    """
    inlineSchemas :: Data s => [T.Text] -> Definitions Schema -> s -> s
    -- puts only the schemas that have these names in place of their Refs
    """  #627 (line in Coconut source)
    return _coconut_tail_call_of(inlineSchemasWhen)(_coconut_complex_partial((_coconut_in), {1: names}, 2, ()), definitions, schema)  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inlineSchemas)  #619 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def inlineAllSchemas(definitions: Definitions[Schema], schema: Schema) -> Schema:  #631 (line in Coconut source)
    """
    inlineAllSchemas :: Data s => Definitions Schema -> s -> s
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(inlineSchemasWhen)(const(True), definitions, schema)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inlineAllSchemas)  #631 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def inlineNonRecursiveSchemas(  #638 (line in Coconut source)
    definitions: Definitions[Schema],  #639 (line in Coconut source)
    schema: Schema  #640 (line in Coconut source)
    ) -> Schema:  #641 (line in Coconut source)
    """
    inlineNonRecursiveSchemas :: Data s => Definitions Schema -> s -> s
    -- all but those that are inside of themselves
    """  #645 (line in Coconut source)
    return _coconut_tail_call_of(inlineSchemasWhen)(  #646 (line in Coconut source)
        lambda name: name not in _reachable(  #647 (line in Coconut source)
            definitions, _names_in(definitions[name]), frozenset()),  #648 (line in Coconut source)
        definitions,  #650 (line in Coconut source)
        schema)  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inlineNonRecursiveSchemas)  #638 (line in Coconut source)


if TYPE_CHECKING:  #655 (line in Coconut source)
    @_coconut_tco  #655 (line in Coconut source)
    def _names_in(x: T.Any) -> frozenset[str]:  #655 (line in Coconut source)
        """The schemas that something refers to."""  #655 (line in Coconut source)

        _coconut_case_fields_11 = _coconut_match_fields(None, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #658 (line in Coconut source)
        if _coconut.isinstance(x, Ref):  #658 (line in Coconut source)
            name = _coconut.fields_of(Ref)(x)[0]  #658 (line in Coconut source)
            return frozenset({name})  #658 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(Schema, _coconut.typing.cast(Schema, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #659 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_9):  #659 (line in Coconut source)
            _coconut_case_x_5 = x  #659 (line in Coconut source)
            return frozenset().union(*map(_names_in, (  #659 (line in Coconut source)
                _coconut_case_x_5.allOf, _coconut_case_x_5.oneOf, _coconut_case_x_5.anyOf, _coconut_case_x_5.not_, _coconut_case_x_5.items, _coconut_case_x_5.properties, _coconut_case_x_5.additionalProperties)))  #660 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #662 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_10):  #662 (line in Coconut source)
            _coconut_case_x_6 = x  #662 (line in Coconut source)
            return frozenset().union(*map(_names_in, _coconut_case_x_6.values()))  #662 (line in Coconut source)
        _coconut_case_item_9 = x  #663 (line in Coconut source)
        if _coconut.bool():  #663 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #663 (line in Coconut source)
            return frozenset().union(*map(_names_in, _coconut_case_x_7))  #663 (line in Coconut source)
        return frozenset()  #664 (line in Coconut source)


else:  #655 (line in Coconut source)
    @_coconut_tco  #655 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'frozenset[str]'})  #656 (line in Coconut source)
    def _names_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #655 (line in Coconut source)
        """The schemas that something refers to."""  #655 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #655 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #655 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #655 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #655 (line in Coconut source)
        if not _coconut_match_check_10:  #658 (line in Coconut source)
            if _coconut_match_args_len == 1:  #658 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #658 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Ref):  #658 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #658 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #658 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_54[0]  #658 (line in Coconut source)
                        if not _coconut_match_kwargs:  #658 (line in Coconut source)
                            _coconut_match_check_10 = True  #658 (line in Coconut source)
            if _coconut_match_check_10:  #658 (line in Coconut source)
                name = _coconut_match_set_name_name  #658 (line in Coconut source)

                return frozenset({name})  #658 (line in Coconut source)

        if not _coconut_match_check_10:  #659 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #659 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #659 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #659 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_55, Schema):  #659 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_55  #659 (line in Coconut source)
                    if not _coconut_match_kwargs:  #659 (line in Coconut source)
                        _coconut_match_check_10 = True  #659 (line in Coconut source)
            if _coconut_match_check_10:  #659 (line in Coconut source)
                x = _coconut_match_set_name_x  #659 (line in Coconut source)

                return _coconut_tail_call_of(frozenset().union)(*map(_names_in, (  #659 (line in Coconut source)
                    x.allOf, x.oneOf, x.anyOf, x.not_, x.items, x.properties, x.additionalProperties)))  #660 (line in Coconut source)

        if not _coconut_match_check_10:  #662 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #662 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #662 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #662 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_56, _abc.Mapping):  #662 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_56  #662 (line in Coconut source)
                    if not _coconut_match_kwargs:  #662 (line in Coconut source)
                        _coconut_match_check_10 = True  #662 (line in Coconut source)
            if _coconut_match_check_10:  #662 (line in Coconut source)
                x = _coconut_match_set_name_x  #662 (line in Coconut source)

                return _coconut_tail_call_of(frozenset().union)(*map(_names_in, x.values()))  #662 (line in Coconut source)

        if not _coconut_match_check_10:  #663 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #663 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #663 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #663 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, (list, tuple)):  #663 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  #663 (line in Coconut source)
                    if not _coconut_match_kwargs:  #663 (line in Coconut source)
                        _coconut_match_check_10 = True  #663 (line in Coconut source)
            if _coconut_match_check_10:  #663 (line in Coconut source)
                x = _coconut_match_set_name_x  #663 (line in Coconut source)

                return _coconut_tail_call_of(frozenset().union)(*map(_names_in, x))  #663 (line in Coconut source)

        if not _coconut_match_check_10:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #664 (line in Coconut source)
            if _coconut_match_args_len == 1:  #664 (line in Coconut source)
                if not _coconut_match_kwargs:  #664 (line in Coconut source)
                    _coconut_match_check_10 = True  #664 (line in Coconut source)
            if _coconut_match_check_10:  #664 (line in Coconut source)

                return frozenset()  #664 (line in Coconut source)



        if _coconut_match_check_10 is False:  #655 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _names_in:', _coconut_match_args, _coconut_match_kwargs)  #655 (line in Coconut source)




if TYPE_CHECKING:  #667 (line in Coconut source)
    @_coconut_tco  #667 (line in Coconut source)
    def _reachable(definitions: Definitions[Schema], names: frozenset[str], seen: frozenset[str]) -> frozenset[str]:  #667 (line in Coconut source)

        if names <= seen:  #673 (line in Coconut source)
            return seen  #673 (line in Coconut source)
        return _reachable(  #674 (line in Coconut source)
            definitions,  #675 (line in Coconut source)
            frozenset().union(*(  #676 (line in Coconut source)
                    _names_in(definitions[name])  #678 (line in Coconut source)
                    for name in names - seen  #679 (line in Coconut source)
                    if name in definitions)),  #680 (line in Coconut source)
            seen | names)  #683 (line in Coconut source)


# From an example:


else:  #667 (line in Coconut source)
    @_coconut_tco  #667 (line in Coconut source)
    @_coconut_match_params('0 definitions, names, seen', {"definitions": 'Definitions[Schema]', "names": 'frozenset[str]', "seen": 'frozenset[str]', "return": 'frozenset[str]'})  #668 (line in Coconut source)
    def _reachable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #667 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #667 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #667 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #667 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #667 (line in Coconut source)
        if not _coconut_match_check_11:  #673 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #673 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #673 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #673 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #673 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_58  #673 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_59  #673 (line in Coconut source)
                if not _coconut_match_kwargs:  #673 (line in Coconut source)
                    _coconut_match_check_11 = True  #673 (line in Coconut source)
            if _coconut_match_check_11:  #673 (line in Coconut source)
                names = _coconut_match_set_name_names  #673 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #673 (line in Coconut source)
                if names <= seen:  #673 (line in Coconut source)

                    return seen  #673 (line in Coconut source)
                else:  #673 (line in Coconut source)
                    _coconut_match_check_11 = False  #673 (line in Coconut source)

        if not _coconut_match_check_11:  #674 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #674 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("definitions" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("seen" in _coconut_match_kwargs)):  #674 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("definitions")  #674 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("names")  #674 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("seen")  #674 (line in Coconut source)
                _coconut_match_set_name_definitions = _coconut_match_temp_60  #674 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_61  #674 (line in Coconut source)
                _coconut_match_set_name_seen = _coconut_match_temp_62  #674 (line in Coconut source)
                if not _coconut_match_kwargs:  #674 (line in Coconut source)
                    _coconut_match_check_11 = True  #674 (line in Coconut source)
            if _coconut_match_check_11:  #674 (line in Coconut source)
                definitions = _coconut_match_set_name_definitions  #674 (line in Coconut source)
                names = _coconut_match_set_name_names  #674 (line in Coconut source)
                seen = _coconut_match_set_name_seen  #674 (line in Coconut source)

                return _coconut_tail_call_of(_reachable)(  #674 (line in Coconut source)
                    definitions,  #675 (line in Coconut source)
                    frozenset().union(*(  #676 (line in Coconut source)
                            _names_in(definitions[name])  #678 (line in Coconut source)
                            for name in names - seen  #679 (line in Coconut source)
                            if name in definitions)),  #680 (line in Coconut source)
                    seen | names)  #683 (line in Coconut source)






        if _coconut_match_check_11 is False:  #667 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reachable:', _coconut_match_args, _coconut_match_kwargs)  #667 (line in Coconut source)




@_coconut_tco  #690 (line in Coconut source)
def sketchSchema(x: T.Any) -> Schema:  #690 (line in Coconut source)
    """
    sketchSchema :: ToJSON a => a -> Schema
    -- a schema that x fits, for when there's something to start from
    """  #694 (line in Coconut source)
    _coconut_where_json_0 = toJSON(x)  #696 (line in Coconut source)


    if _coconut_where_json_0 == Null():  #695 (line in Coconut source)
        return _coconut_tail_call_of(_sketched)(_coconut_where_json_0)  #695 (line in Coconut source)
    return _coconut_tail_call_of(_sketched(_coconut_where_json_0)._replace)(example=_coconut_where_json_0)  #695 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sketchSchema)  #690 (line in Coconut source)


if TYPE_CHECKING:  #699 (line in Coconut source)
    @_coconut_tco  #699 (line in Coconut source)
    def _sketched(json: Value) -> Schema:  #699 (line in Coconut source)

        _coconut_case_fields_12 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #701 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #705 (line in Coconut source)
        if _coconut.isinstance(json, Array):  #701 (line in Coconut source)
            elements = _coconut.fields_of(Array)(json)[0]  #701 (line in Coconut source)
            _coconut_where_sketches_0 = list(map(_sketched, elements))  #704 (line in Coconut source)
            return Schema(OpenApiArray(), items=(  #701 (line in Coconut source)
                _coconut_where_sketches_0[0] if _coconut_where_sketches_0 and _coconut_where_sketches_0.count(_coconut_where_sketches_0[0]) == len(_coconut_where_sketches_0) else _coconut_where_sketches_0))  #702 (line in Coconut source)

        if _coconut.isinstance(json, Object):  #705 (line in Coconut source)
            _coconut_case_items_0 = _coconut.fields_of(Object)(json)[0]  #705 (line in Coconut source)
            return Schema(  #705 (line in Coconut source)
                OpenApiObject(),  #706 (line in Coconut source)
                required=sorted(_coconut_case_items_0),  #707 (line in Coconut source)
                properties=frozendict({key: _sketched(item) for key, item in _coconut_case_items_0.items()}))  #708 (line in Coconut source)
        return _VALUES[type(json)].schema  #710 (line in Coconut source)


else:  #699 (line in Coconut source)
    @_coconut_tco  #699 (line in Coconut source)
    @_coconut_match_params('0 json', {"json": 'Value', "return": 'Schema'})  #700 (line in Coconut source)
    def _sketched(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #699 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #699 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #699 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #699 (line in Coconut source)
        if not _coconut_match_check_12:  #701 (line in Coconut source)
            if _coconut_match_args_len == 1:  #701 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #701 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Array):  #701 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, Array, 'Array', 1)  # type: _coconut_matched_fields  #701 (line in Coconut source)
                    if _coconut_match_temp_64 is not None:  #701 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_64[0]  #701 (line in Coconut source)
                        if not _coconut_match_kwargs:  #701 (line in Coconut source)
                            _coconut_match_check_12 = True  #701 (line in Coconut source)
            if _coconut_match_check_12:  #701 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #701 (line in Coconut source)

                _coconut_where_sketches_0 = list(map(_sketched, elements))  #704 (line in Coconut source)
                return _coconut_tail_call_of(Schema)(OpenApiArray(), items=(  #701 (line in Coconut source)
                    _coconut_where_sketches_0[0] if _coconut_where_sketches_0 and _coconut_where_sketches_0.count(_coconut_where_sketches_0[0]) == len(_coconut_where_sketches_0) else _coconut_where_sketches_0))  #702 (line in Coconut source)


        if not _coconut_match_check_12:  #705 (line in Coconut source)
            if _coconut_match_args_len == 1:  #705 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #705 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Object):  #705 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, Object, 'Object', 1)  # type: _coconut_matched_fields  #705 (line in Coconut source)
                    if _coconut_match_temp_66 is not None:  #705 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_66[0]  #705 (line in Coconut source)
                        if not _coconut_match_kwargs:  #705 (line in Coconut source)
                            _coconut_match_check_12 = True  #705 (line in Coconut source)
            if _coconut_match_check_12:  #705 (line in Coconut source)
                items = _coconut_match_set_name_items  #705 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(  #705 (line in Coconut source)
                    OpenApiObject(),  #706 (line in Coconut source)
                    required=sorted(items),  #707 (line in Coconut source)
                    properties=frozendict({key: _sketched(item) for key, item in items.items()}))  #708 (line in Coconut source)

        if not _coconut_match_check_12:  #710 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("json" in _coconut_match_kwargs)):  #710 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("json")  #710 (line in Coconut source)
                _coconut_match_set_name_json = _coconut_match_temp_67  #710 (line in Coconut source)
                if not _coconut_match_kwargs:  #710 (line in Coconut source)
                    _coconut_match_check_12 = True  #710 (line in Coconut source)
            if _coconut_match_check_12:  #710 (line in Coconut source)
                json = _coconut_match_set_name_json  #710 (line in Coconut source)

                return _VALUES[type(json)].schema  #710 (line in Coconut source)



        if _coconut_match_check_12 is False:  #699 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sketched:', _coconut_match_args, _coconut_match_kwargs)  #699 (line in Coconut source)




@_coconut_tco  #713 (line in Coconut source)
def sketchStrictSchema(x: T.Any) -> Schema:  #713 (line in Coconut source)
    """
    sketchStrictSchema :: ToJSON a => a -> Schema
    -- a schema that nothing but x fits
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(_strict)(toJSON(x))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sketchStrictSchema)  #713 (line in Coconut source)


if TYPE_CHECKING:  #721 (line in Coconut source)
    @_coconut_tco  #721 (line in Coconut source)
    def _strict(json: Value) -> Schema:  #721 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #721 (line in Coconut source)
            if _coconut.isinstance(json, _coconut.unhandled_data_type(Null, 0)[0] or Null) or _coconut.isinstance(json, _coconut.unhandled_data_type(Bool, 1)[0] or Bool) or _coconut.isinstance(json, _coconut.unhandled_data_type(String, 1)[0] or String) or _coconut.isinstance(json, _coconut.unhandled_data_type(Number, 1)[0] or Number) or _coconut.isinstance(json, _coconut.unhandled_data_type(Array, 1)[0] or Array) or _coconut.isinstance(json, _coconut.unhandled_data_type(Object, 1)[0] or Object):  #721 (line in Coconut source)
                pass  #721 (line in Coconut source)
            else:  #721 (line in Coconut source)
                _coconut.match_must_be_total(json)  #721 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #723 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #724 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #725 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #728 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #737 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #745 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #723 (line in Coconut source)
        if _coconut.is_instance(json, _coconut_case_instance_11):  #723 (line in Coconut source)
            return Schema(OpenApiNull())  #723 (line in Coconut source)
        if _coconut.isinstance(json, Bool):  #724 (line in Coconut source)
            _coconut_case_json_0 = json  #724 (line in Coconut source)
            return Schema(OpenApiBoolean(), enum_=[_coconut_case_json_0,])  #724 (line in Coconut source)
        if _coconut.isinstance(json, String):  #725 (line in Coconut source)
            s = _coconut.fields_of(String)(json)[0]  #725 (line in Coconut source)
            _coconut_case_json_1 = json  #725 (line in Coconut source)
            return Schema(  #725 (line in Coconut source)
                OpenApiString(), minLength=len(s), maxLength=len(s), pattern=s, enum_=[_coconut_case_json_1,])  #726 (line in Coconut source)
        if _coconut.isinstance(json, Number):  #728 (line in Coconut source)
            n = _coconut.fields_of(Number)(json)[0]  #728 (line in Coconut source)
            _coconut_case_json_2 = json  #728 (line in Coconut source)
            exactly = T.cast(T.Any, n)  #729 (line in Coconut source)
            return Schema(  #730 (line in Coconut source)
                OpenApiNumber(),  #731 (line in Coconut source)
                minimum_=exactly,  #732 (line in Coconut source)
                maximum_=exactly,  #733 (line in Coconut source)
                multipleOf=exactly,  #734 (line in Coconut source)
                enum_=[_coconut_case_json_2,])  #735 (line in Coconut source)
        if _coconut.isinstance(json, Array):  #737 (line in Coconut source)
            elements = _coconut.fields_of(Array)(json)[0]  #737 (line in Coconut source)
            _coconut_case_json_3 = json  #737 (line in Coconut source)
            return Schema(  #737 (line in Coconut source)
                OpenApiArray(),  #738 (line in Coconut source)
                items=list(map(_strict, elements)),  #739 (line in Coconut source)
                minItems=len(elements),  #740 (line in Coconut source)
                maxItems=len(elements),  #741 (line in Coconut source)
                uniqueItems=len(set(map(encode, elements))) == len(elements),  #742 (line in Coconut source)
                enum_=[_coconut_case_json_3,])  #743 (line in Coconut source)
        if _coconut.isinstance(json, Object):  #745 (line in Coconut source)
            _coconut_case_items_1 = _coconut.fields_of(Object)(json)[0]  #745 (line in Coconut source)
            _coconut_case_json_4 = json  #745 (line in Coconut source)
            return Schema(  #745 (line in Coconut source)
                OpenApiObject(),  #746 (line in Coconut source)
                required=sorted(_coconut_case_items_1),  #747 (line in Coconut source)
                properties=frozendict({key: _strict(item) for key, item in _coconut_case_items_1.items()}),  #748 (line in Coconut source)
                minProperties=len(_coconut_case_items_1),  #749 (line in Coconut source)
                maxProperties=len(_coconut_case_items_1),  #750 (line in Coconut source)
                enum_=[_coconut_case_json_4,])  #751 (line in Coconut source)


        raise _coconut.NotImplementedError  #721 (line in Coconut source)
else:  #721 (line in Coconut source)
    @_coconut_tco  #721 (line in Coconut source)
    @_coconut_match_params('0 json', {"json": 'Value', "return": 'Schema'})  #722 (line in Coconut source)
    def _strict(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #721 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #721 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #721 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #721 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #721 (line in Coconut source)
        if not _coconut_match_check_13:  #723 (line in Coconut source)
            if _coconut_match_args_len == 1:  #723 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #723 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Null):  #723 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, Null, 'Null', 0)  # type: _coconut_matched_fields  #723 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #723 (line in Coconut source)
                        if not _coconut_match_kwargs:  #723 (line in Coconut source)
                            _coconut_match_check_13 = True  #723 (line in Coconut source)
            if _coconut_match_check_13:  #723 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiNull())  #723 (line in Coconut source)

        if not _coconut_match_check_13:  #724 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #724 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("json" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("json")  #724 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, Bool):  #724 (line in Coconut source)
                    _coconut_match_set_name_json = _coconut_match_temp_70  #724 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #724 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #724 (line in Coconut source)
                        if not _coconut_match_kwargs:  #724 (line in Coconut source)
                            _coconut_match_check_13 = True  #724 (line in Coconut source)
            if _coconut_match_check_13:  #724 (line in Coconut source)
                json = _coconut_match_set_name_json  #724 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiBoolean(), enum_=[json,])  #724 (line in Coconut source)

        if not _coconut_match_check_13:  #725 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #725 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("json" in _coconut_match_kwargs)):  #725 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("json")  #725 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, String):  #725 (line in Coconut source)
                    _coconut_match_set_name_json = _coconut_match_temp_72  #725 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, String, 'String', 1)  # type: _coconut_matched_fields  #725 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #725 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_73[0]  #725 (line in Coconut source)
                        if not _coconut_match_kwargs:  #725 (line in Coconut source)
                            _coconut_match_check_13 = True  #725 (line in Coconut source)
            if _coconut_match_check_13:  #725 (line in Coconut source)
                json = _coconut_match_set_name_json  #725 (line in Coconut source)
                s = _coconut_match_set_name_s  #725 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(  #725 (line in Coconut source)
                    OpenApiString(), minLength=len(s), maxLength=len(s), pattern=s, enum_=[json,])  #726 (line in Coconut source)

        if not _coconut_match_check_13:  #728 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #728 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("json" in _coconut_match_kwargs)):  #728 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("json")  #728 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, Number):  #728 (line in Coconut source)
                    _coconut_match_set_name_json = _coconut_match_temp_74  #728 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, Number, 'Number', 1)  # type: _coconut_matched_fields  #728 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #728 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_75[0]  #728 (line in Coconut source)
                        if not _coconut_match_kwargs:  #728 (line in Coconut source)
                            _coconut_match_check_13 = True  #728 (line in Coconut source)
            if _coconut_match_check_13:  #728 (line in Coconut source)
                json = _coconut_match_set_name_json  #728 (line in Coconut source)
                n = _coconut_match_set_name_n  #728 (line in Coconut source)

                exactly = T.cast(T.Any, n)  #729 (line in Coconut source)
                return _coconut_tail_call_of(Schema)(  #730 (line in Coconut source)
                    OpenApiNumber(),  #731 (line in Coconut source)
                    minimum_=exactly,  #732 (line in Coconut source)
                    maximum_=exactly,  #733 (line in Coconut source)
                    multipleOf=exactly,  #734 (line in Coconut source)
                    enum_=[json,])  #735 (line in Coconut source)

        if not _coconut_match_check_13:  #737 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #737 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("json" in _coconut_match_kwargs)):  #737 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("json")  #737 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Array):  #737 (line in Coconut source)
                    _coconut_match_set_name_json = _coconut_match_temp_76  #737 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, Array, 'Array', 1)  # type: _coconut_matched_fields  #737 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #737 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_77[0]  #737 (line in Coconut source)
                        if not _coconut_match_kwargs:  #737 (line in Coconut source)
                            _coconut_match_check_13 = True  #737 (line in Coconut source)
            if _coconut_match_check_13:  #737 (line in Coconut source)
                json = _coconut_match_set_name_json  #737 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #737 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(  #737 (line in Coconut source)
                    OpenApiArray(),  #738 (line in Coconut source)
                    items=list(map(_strict, elements)),  #739 (line in Coconut source)
                    minItems=len(elements),  #740 (line in Coconut source)
                    maxItems=len(elements),  #741 (line in Coconut source)
                    uniqueItems=len(set(map(encode, elements))) == len(elements),  #742 (line in Coconut source)
                    enum_=[json,])  #743 (line in Coconut source)

        if not _coconut_match_check_13:  #745 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #745 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("json" in _coconut_match_kwargs)):  #745 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("json")  #745 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, Object):  #745 (line in Coconut source)
                    _coconut_match_set_name_json = _coconut_match_temp_78  #745 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, Object, 'Object', 1)  # type: _coconut_matched_fields  #745 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #745 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_79[0]  #745 (line in Coconut source)
                        if not _coconut_match_kwargs:  #745 (line in Coconut source)
                            _coconut_match_check_13 = True  #745 (line in Coconut source)
            if _coconut_match_check_13:  #745 (line in Coconut source)
                json = _coconut_match_set_name_json  #745 (line in Coconut source)
                items = _coconut_match_set_name_items  #745 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(  #745 (line in Coconut source)
                    OpenApiObject(),  #746 (line in Coconut source)
                    required=sorted(items),  #747 (line in Coconut source)
                    properties=frozendict({key: _strict(item) for key, item in items.items()}),  #748 (line in Coconut source)
                    minProperties=len(items),  #749 (line in Coconut source)
                    maxProperties=len(items),  #750 (line in Coconut source)
                    enum_=[json,])  #751 (line in Coconut source)



        if _coconut_match_check_13 is False:  #721 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _strict:', _coconut_match_args, _coconut_match_kwargs)  #721 (line in Coconut source)




__all__ = [  #755 (line in Coconut source)
    "declareNamedSchema",  #756 (line in Coconut source)
    "declareSchema",  #757 (line in Coconut source)
    "declareSchemaRef",  #758 (line in Coconut source)
    "toNamedSchema",  #759 (line in Coconut source)
    "toSchema",  #760 (line in Coconut source)
    "toSchemaRef",  #761 (line in Coconut source)
    "schemaName",  #762 (line in Coconut source)
    "toInlinedSchema",  #763 (line in Coconut source)
    "genericDeclareNamedSchema",  #764 (line in Coconut source)
    "genericDeclareSchema",  #765 (line in Coconut source)
    "genericDeclareNamedSchemaNewtype",  #766 (line in Coconut source)
    "genericNameSchema",  #767 (line in Coconut source)
    "genericToNamedSchemaBoundedIntegral",  #768 (line in Coconut source)
    "toSchemaBoundedIntegral",  #769 (line in Coconut source)
    "declareSchemaBoundedEnumKeyMapping",  #770 (line in Coconut source)
    "toSchemaBoundedEnumKeyMapping",  #771 (line in Coconut source)
    "paramSchemaToNamedSchema",  #772 (line in Coconut source)
    "paramSchemaToSchema",  #773 (line in Coconut source)
    "nullarySchema",  #774 (line in Coconut source)
    "passwordSchema",  #775 (line in Coconut source)
    "binarySchema",  #776 (line in Coconut source)
    "byteSchema",  #777 (line in Coconut source)
    "sketchSchema",  #778 (line in Coconut source)
    "sketchStrictSchema",  #779 (line in Coconut source)
    "inlineNonRecursiveSchemas",  #780 (line in Coconut source)
    "inlineAllSchemas",  #781 (line in Coconut source)
    "inlineSchemas",  #782 (line in Coconut source)
    "inlineSchemasWhen"]  #783 (line in Coconut source)
