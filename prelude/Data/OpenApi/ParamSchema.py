#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcb5d18b7

# Compiled with Coconut version 3.4.0-post_dev117
# This file was compiled from ../../../prelude-source/Data/OpenApi/ParamSchema.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.OpenApi.ParamSchema: the schemas of types that are written as plain text,
which parameters and headers are, and which don't refer to any others.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from collections import abc as _abc  #7 (line in Coconut source)
from fractions import Fraction as _Fraction  #8 (line in Coconut source)

from prelude.base.deriving import constructors_of  #10 (line in Coconut source)
from prelude.base.enum import maxBound  #11 (line in Coconut source)
from prelude.base.enum import minBound  #11 (line in Coconut source)
from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.instances import noInstance  #12 (line in Coconut source)
from prelude.base.newtype import Wrapper  #13 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #15 (line in Coconut source)
from prelude.Data.Fixed import resolution  #15 (line in Coconut source)
from prelude.Data.Int import FixedInt  #16 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #17 (line in Coconut source)
from prelude.Data.Monoid import All  #18 (line in Coconut source)
from prelude.Data.Monoid import Any  #18 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiArray  #19 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiBoolean  #19 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiInteger  #19 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiNumber  #19 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiString  #19 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Schema  #19 (line in Coconut source)
from prelude.Data.OpenApi.SchemaOptions import optionsOf  #27 (line in Coconut source)
from prelude.Data.OpenApi.SchemaOptions import SchemaOptions  #27 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #28 (line in Coconut source)
from prelude.Data.Sequence import Seq  #29 (line in Coconut source)
from prelude.Data.Time import Day  #30 (line in Coconut source)
from prelude.Data.Time import DiffTime  #30 (line in Coconut source)
from prelude.Data.Time import LocalTime  #30 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #30 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #30 (line in Coconut source)
from prelude.Data.Time import UTCTime  #30 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #30 (line in Coconut source)
from prelude.Data.UUID import UUID  #39 (line in Coconut source)
from prelude.Data.Version import Version  #40 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #41 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #42 (line in Coconut source)
from prelude.util import field_types  #43 (line in Coconut source)
from prelude.util import type_parts  #43 (line in Coconut source)

#: binarySchema :: Schema
binarySchema: Schema = Schema(OpenApiString(), "binary")  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
#: byteSchema :: Schema
byteSchema: Schema = Schema(OpenApiString(), "byte")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
#: passwordSchema :: Schema
passwordSchema: Schema = Schema(OpenApiString(), "password")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def toParamSchema(tp: T.Any) -> Schema:  #53 (line in Coconut source)
    """
    toParamSchema :: ToParamSchema a => Proxy a -> Schema
    -- define a __toParamSchema__, a static or class method that's given the
    --  type's arguments, for other ones. A data type that has one field has the
    --  field's, and a union without any is one of its variants' names.
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(genericToParamSchema)(optionsOf(type_parts(tp)[0]), tp)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toParamSchema)  #53 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def genericToParamSchema(opts: SchemaOptions, tp: T.Any) -> Schema:  #63 (line in Coconut source)
    """
    genericToParamSchema :: (Generic a, GToParamSchema (Rep a)) => SchemaOptions -> Proxy a -> Schema
    """  #66 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #68 (line in Coconut source)


    # (their formats are only the size of what they have to be stored in)
    return _coconut_tail_call_of(_param)(_coconut_where_origin_0, _coconut_where_args_0, tp, opts)  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToParamSchema)  #63 (line in Coconut source)


_FORMATS = frozendict(  #72 (line in Coconut source)
    {"Int32": "int32", "Word32": "int32", "Int64": "int64", "Word64": "int64"})  #73 (line in Coconut source)
_LISTS = (list, _abc.Sequence, _abc.Iterable, Seq, NonEmpty)  #75 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #76 (line in Coconut source)
_TIMES = frozendict({  #77 (line in Coconut source)
    Day: "date",  #78 (line in Coconut source)
    TimeOfDay: "hh:MM:ss",  #79 (line in Coconut source)
    LocalTime: "yyyy-mm-ddThh:MM:ss",  #80 (line in Coconut source)
    ZonedTime: "date-time",  #81 (line in Coconut source)
    UTCTime: "yyyy-mm-ddThh:MM:ssZ"})  #82 (line in Coconut source)


def is_basic(origin: T.Any) -> bool:  #86 (line in Coconut source)
    """Whether a type's JSON is a single value too, which has the same schema."""  #87 (line in Coconut source)
    return origin in (bytes, str, bool, All, Any, int, float, Scientific, NominalDiffTime, DiffTime, UUID, Version, *_TIMES) or any(  #88 (line in Coconut source)
        ((is_subtype)(origin, tp) for tp in (Natural, FixedInt, Fixed)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_basic)  #86 (line in Coconut source)


def is_subtype(origin: T.Any, tp: type) -> bool:  #93 (line in Coconut source)
    return ((isinstance)(origin, type) and (issubclass)(origin, tp))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_subtype)  #93 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _param(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, opts: SchemaOptions) -> Schema:  #98 (line in Coconut source)

        _coconut_case_origin_0 = origin  #105 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__toParamSchema__"):  #109 (line in Coconut source)
            return method(_coconut_case_origin_0, "__toParamSchema__")(*args)  #110 (line in Coconut source)
        _coconut_case_item_0 = origin  #111 (line in Coconut source)
        if _coconut.bool():  #111 (line in Coconut source)
            return Schema(OpenApiString())  #111 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #112 (line in Coconut source)
        if _coconut_case_origin_1 in (bool, All, Any):  #112 (line in Coconut source)
            return Schema(OpenApiBoolean())  #112 (line in Coconut source)
        _coconut_case_item_1 = origin  #113 (line in Coconut source)
        if _coconut.bool():  #113 (line in Coconut source)
            return Schema(OpenApiInteger())  #113 (line in Coconut source)
        _coconut_case_item_2 = origin  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            return Schema(OpenApiNumber(), "double")  #114 (line in Coconut source)
        _coconut_case_item_3 = origin  #115 (line in Coconut source)
        if _coconut.bool():  #115 (line in Coconut source)
            return Schema(  #115 (line in Coconut source)
                OpenApiInteger(), minimum_=0, exclusiveMinimum=False)  #116 (line in Coconut source)
        _coconut_case_item_4 = origin  #118 (line in Coconut source)
        if _coconut.bool():  #118 (line in Coconut source)
            _coconut_case_origin_2 = _coconut_sentinel  #118 (line in Coconut source)
            return toParamSchemaBoundedIntegral(_coconut_case_origin_2)._replace(  #119 (line in Coconut source)
                format=_FORMATS.get(_coconut_case_origin_2.__name__))  #120 (line in Coconut source)
        _coconut_case_item_5 = origin  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            return Schema(OpenApiNumber())  #122 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #123 (line in Coconut source)
        if _coconut_case_origin_3 in (NominalDiffTime, DiffTime):  #127 (line in Coconut source)
            return Schema(OpenApiNumber(), multipleOf=1e-12)  #128 (line in Coconut source)
        _coconut_case_item_6 = origin  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            _coconut_case_origin_4 = _coconut_sentinel  #129 (line in Coconut source)
            return Schema(  #129 (line in Coconut source)
                OpenApiNumber(), multipleOf=1 / resolution(_coconut_case_origin_4))  #130 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #132 (line in Coconut source)
        if _coconut_case_origin_5 in _TIMES:  #132 (line in Coconut source)
            return Schema(OpenApiString(), _TIMES[_coconut_case_origin_5])  #132 (line in Coconut source)
        _coconut_case_item_7 = origin  #133 (line in Coconut source)
        if _coconut.bool():  #133 (line in Coconut source)
            return Schema(OpenApiString(), "uuid")  #133 (line in Coconut source)
        _coconut_case_item_8 = origin  #134 (line in Coconut source)
        if _coconut.bool():  #134 (line in Coconut source)
            return Schema(OpenApiString(), pattern=r"^\d+(\.\d+)*$")  #134 (line in Coconut source)
        _coconut_case_item_9 = origin  #135 (line in Coconut source)
        if _coconut.bool():  #135 (line in Coconut source)
            return Schema(OpenApiString())  #135 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #136 (line in Coconut source)
        _coconut_case_item_10 = args  #136 (line in Coconut source)
        if _coconut.bool():  #136 (line in Coconut source)
            _coconut_case_origin_6 = _coconut_sentinel  #136 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence)  #136 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 1  #136 (line in Coconut source)
            _coconut_case_elem_0 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #136 (line in Coconut source)
            if _coconut_case_origin_6 in _LISTS:  #136 (line in Coconut source)
                return Schema(  #136 (line in Coconut source)
                    OpenApiArray(), items=toParamSchema(_coconut_case_elem_0))  #137 (line in Coconut source)
        _coconut_case_item_11 = origin  #139 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #139 (line in Coconut source)
        _coconut_case_item_12 = args  #139 (line in Coconut source)
        if _coconut.bool():  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence)  #139 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 2  #139 (line in Coconut source)
            _coconut_case_item_13 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            _coconut_case_elem_1 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            return Schema(  #139 (line in Coconut source)
                OpenApiArray(), items=toParamSchema(_coconut_case_elem_1))  #140 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #142 (line in Coconut source)
        _coconut_case_item_14 = args  #142 (line in Coconut source)
        if _coconut.bool():  #142 (line in Coconut source)
            _coconut_case_origin_7 = _coconut_sentinel  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence)  #142 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 1  #142 (line in Coconut source)
            _coconut_case_elem_2 = _coconut_case_item_14[0]  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
            if _coconut_case_origin_7 in _SETS:  #142 (line in Coconut source)
                return Schema(OpenApiArray(), items=toParamSchema(_coconut_case_elem_2), uniqueItems=True)  #143 (line in Coconut source)
        _coconut_case_item_15 = origin  #144 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #144 (line in Coconut source)
        _coconut_case_item_16 = args  #144 (line in Coconut source)
        if _coconut.bool():  #144 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence)  #144 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 0  #144 (line in Coconut source)
            return Schema(OpenApiString(), enum_=["_",])  #144 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #145 (line in Coconut source)
        _coconut_case_item_17 = args  #145 (line in Coconut source)
        if _coconut.bool():  #145 (line in Coconut source)
            _coconut_case_origin_8 = _coconut_sentinel  #145 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #145 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 1  #145 (line in Coconut source)
            inner = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #145 (line in Coconut source)
            if _coconut_case_origin_8 is Maybe:  #145 (line in Coconut source)
                return toParamSchema(inner)  #145 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_sentinel  #146 (line in Coconut source)
        _coconut_case_tp_0 = tp  #146 (line in Coconut source)
        if _coconut_case_origin_9 in (bytes, _Fraction):  #146 (line in Coconut source)
            raise TypeError(  #147 (line in Coconut source)
                f"there's no schema for {_coconut_case_tp_0.__name__}: make a type of its own for what it means,"  #148 (line in Coconut source)
                + " whose schema can be binarySchema or byteSchema")  #149 (line in Coconut source)
        _coconut_case_item_18 = origin  #151 (line in Coconut source)
        if _coconut.bool():  #151 (line in Coconut source)
            _coconut_case_origin_10 = _coconut_case_args_0 = _coconut_sentinel  #151 (line in Coconut source)
            return toParamSchema(  #151 (line in Coconut source)
                wrapped_type(_coconut_case_origin_10, _coconut_case_args_0))  #152 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_case_args_1 = _coconut_sentinel  #154 (line in Coconut source)
        if _is_unary(_coconut_case_origin_11):  #154 (line in Coconut source)
            return toParamSchema(  #154 (line in Coconut source)
                wrapped_type(_coconut_case_origin_11, _coconut_case_args_1))  #155 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #157 (line in Coconut source)
        if constructors_of(_coconut_case_origin_12) and not any((con._fields for con in constructors_of(_coconut_case_origin_12))):  #162 (line in Coconut source)
            return Schema(OpenApiString(), enum_=[  #165 (line in Coconut source)
                opts.constructorTagModifier(con.__name__) for con in constructors_of(_coconut_case_origin_12)])  #166 (line in Coconut source)
        return noInstance("ToParamSchema", tp)  #168 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, opts', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "opts": 'SchemaOptions', "return": 'Schema'})  #98 (line in Coconut source)
    def _param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #105 (line in Coconut source)
                args = _coconut_match_set_name_args  #105 (line in Coconut source)
                if (defines)(origin, "__toParamSchema__"):  #109 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__toParamSchema__"))(*args)  #110 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_0 = False  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 4:  #111 (line in Coconut source)
                if _coconut_match_args[0] == str:  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiString())  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #112 (line in Coconut source)
                if origin in (bool, All, Any):  #112 (line in Coconut source)

                    return _coconut_tail_call_of(Schema)(OpenApiBoolean())  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_0 = False  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 4:  #113 (line in Coconut source)
                if _coconut_match_args[0] == int:  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiInteger())  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 4:  #114 (line in Coconut source)
                if _coconut_match_args[0] == float:  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiNumber(), "double")  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 4:  #115 (line in Coconut source)
                if _coconut_match_args[0] == Natural:  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(  #115 (line in Coconut source)
                    OpenApiInteger(), minimum_=0, exclusiveMinimum=False)  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #118 (line in Coconut source)
                if (is_subtype)(_coconut_match_args[0], FixedInt):  #118 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #118 (line in Coconut source)

                return _coconut_tail_call_of(toParamSchemaBoundedIntegral(origin)._replace)(  #119 (line in Coconut source)
                    format=_FORMATS.get(origin.__name__))  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            if _coconut_match_args_len == 4:  #122 (line in Coconut source)
                if _coconut_match_args[0] == Scientific:  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiNumber())  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #123 (line in Coconut source)
                if origin in (NominalDiffTime, DiffTime):  #127 (line in Coconut source)

                    return _coconut_tail_call_of(Schema)(OpenApiNumber(), multipleOf=1e-12)  #128 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut_match_check_0 = False  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #129 (line in Coconut source)
                if (is_subtype)(_coconut_match_args[0], Fixed):  #129 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #129 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(  #129 (line in Coconut source)
                    OpenApiNumber(), multipleOf=1 / resolution(origin))  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #132 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #132 (line in Coconut source)
                if origin in _TIMES:  #132 (line in Coconut source)

                    return _coconut_tail_call_of(Schema)(OpenApiString(), _TIMES[origin])  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_0 = False  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if _coconut_match_args_len == 4:  #133 (line in Coconut source)
                if _coconut_match_args[0] == UUID:  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiString(), "uuid")  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            if _coconut_match_args_len == 4:  #134 (line in Coconut source)
                if _coconut_match_args[0] == Version:  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiString(), pattern=r"^\d+(\.\d+)*$")  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            if _coconut_match_args_len == 4:  #135 (line in Coconut source)
                if _coconut_match_args[0] == SetCookie:  #135 (line in Coconut source)
                    if not _coconut_match_kwargs:  #135 (line in Coconut source)
                        _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiString())  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #136 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #136 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1):  #136 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_0[0]  #136 (line in Coconut source)
                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                        _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #136 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #136 (line in Coconut source)
                if origin in _LISTS:  #136 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #136 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (elem,), _, _ if origin in _LISTS)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)

                    return _coconut_tail_call_of(Schema)(  #136 (line in Coconut source)
                        OpenApiArray(), items=toParamSchema(elem))  #137 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut_match_check_0 = False  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            if _coconut_match_args_len == 4:  #139 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #139 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #139 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2) and (_coconut_match_temp_1[1] == Ellipsis):  #139 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_1[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #139 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #139 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (elem, ==Ellipsis), _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(  #139 (line in Coconut source)
                    OpenApiArray(), items=toParamSchema(elem))  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #142 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 1):  #142 (line in Coconut source)
                    _coconut_match_set_name_elem = _coconut_match_temp_2[0]  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #142 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #142 (line in Coconut source)
                if origin in _SETS:  #142 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #142 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (elem,), _, _ if origin in _SETS)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #142 (line in Coconut source)

                    return _coconut_tail_call_of(Schema)(OpenApiArray(), items=toParamSchema(elem), uniqueItems=True)  #143 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut_match_check_0 = False  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            if _coconut_match_args_len == 4:  #144 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #144 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #144 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 0):  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #144 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (), _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)

                return _coconut_tail_call_of(Schema)(OpenApiString(), enum_=["_",])  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #145 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #145 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_4[0]  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #145 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #145 (line in Coconut source)
                if origin is Maybe:  #145 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #145 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (inner,), _, _ if origin is Maybe)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)

                    return _coconut_tail_call_of(toParamSchema)(inner)  #145 (line in Coconut source)
                else:  #145 (line in Coconut source)
                    _coconut_match_check_0 = False  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #146 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #146 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #146 (line in Coconut source)
                if origin in (bytes, _Fraction):  #146 (line in Coconut source)

                    raise TypeError(  #147 (line in Coconut source)
                        f"there's no schema for {tp.__name__}: make a type of its own for what it means,"  #148 (line in Coconut source)
                        + " whose schema can be binarySchema or byteSchema")  #149 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    _coconut_match_check_0 = False  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #151 (line in Coconut source)
                if (is_subtype)(_coconut_match_args[0], Wrapper):  #151 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #151 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #151 (line in Coconut source)
                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                        _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #151 (line in Coconut source)
                args = _coconut_match_set_name_args  #151 (line in Coconut source)

                return _coconut_tail_call_of(toParamSchema)(  #151 (line in Coconut source)
                    wrapped_type(origin, args))  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #154 (line in Coconut source)
                args = _coconut_match_set_name_args  #154 (line in Coconut source)
                if _is_unary(origin):  #154 (line in Coconut source)

                    return _coconut_tail_call_of(toParamSchema)(  #154 (line in Coconut source)
                        wrapped_type(origin, args))  #155 (line in Coconut source)
                else:  #154 (line in Coconut source)
                    _coconut_match_check_0 = False  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("opts" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("opts")  #157 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_5  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_0 = True  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #157 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #157 (line in Coconut source)
                if constructors_of(origin) and not any((con._fields for con in constructors_of(origin))):  #162 (line in Coconut source)

                    return _coconut_tail_call_of(Schema)(OpenApiString(), enum_=[  #165 (line in Coconut source)
                        opts.constructorTagModifier(con.__name__) for con in constructors_of(origin)])  #166 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_0 = False  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #168 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToParamSchema", tp)  #168 (line in Coconut source)



        if _coconut_match_check_0 is False:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _param', _coconut_match_args, _coconut_match_kwargs)  #98 (line in Coconut source)




def _is_unary(origin: T.Any) -> bool:  #171 (line in Coconut source)
    return ((hasattr)(origin, "_fields") and len(origin._fields) == 1)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unary)  #171 (line in Coconut source)


def wrapped_type(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #176 (line in Coconut source)
    """The type of the only field that a type has."""  #177 (line in Coconut source)
    return (  #178 (line in Coconut source)
        (next)(  #181 (line in Coconut source)
        (iter)(  #180 (line in Coconut source)
        field_types(origin, args).values())))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapped_type)  #176 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def toParamSchemaBoundedIntegral(tp: T.Any) -> Schema:  #185 (line in Coconut source)
    """
    toParamSchemaBoundedIntegral :: (Bounded a, Integral a) => Proxy a -> Schema
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(Schema)(OpenApiInteger(), minimum_=int(minBound(tp)), maximum_=int(maxBound(tp)))  #189 (line in Coconut source)


#: toSchemaBoundedIntegral :: (Bounded a, Integral a) => Proxy a -> Schema
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toParamSchemaBoundedIntegral)  #185 (line in Coconut source)


toSchemaBoundedIntegral = toParamSchemaBoundedIntegral  #193 (line in Coconut source)


__all__ = [  #196 (line in Coconut source)
    "toParamSchemaBoundedIntegral",  #197 (line in Coconut source)
    "toParamSchema",  #198 (line in Coconut source)
    "genericToParamSchema",  #199 (line in Coconut source)
    "toSchemaBoundedIntegral",  #200 (line in Coconut source)
    "binarySchema",  #201 (line in Coconut source)
    "byteSchema",  #202 (line in Coconut source)
    "passwordSchema"]  #203 (line in Coconut source)
