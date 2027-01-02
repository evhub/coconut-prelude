#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f12c256

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Internal/Document.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Internal.Document: whether a schema makes sense.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Nothing  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import ArgumentsDefinition  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataEnum  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInputObject  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataInterface  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataObject  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataScalar  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DataUnion  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DefaultInputValue  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DirectiveDefinition  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldArgs  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldContent  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldDefinition  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldsDefinition  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeContent  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinition  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeRef  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import fieldArguments  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import isValidName  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import mergeSchema  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import render  #8 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import quoted  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Config  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Context  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import Scope  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import SourceInputField  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import defaultConfig  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import renderField  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import validateByRef  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import validateDirectives  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Parser import parseSchemaWithoutValidation  #36 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import eachValue  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import sortErrors  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.System import internalSchema  #40 (line in Coconut source)


class _Place(_coconut.NamedTuple("_Place", [("typeName", 'str'), ("fieldName", 'str'), ("argument", 'Maybe[str]'), ("interface", 'str')])):  #43 (line in Coconut source)
    """What's being looked at."""  #49 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('typeName', 'fieldName', 'argument', 'interface')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        typeName: str  #43 (line in Coconut source)
        fieldName: str  #43 (line in Coconut source)
        argument: Maybe[str]  #43 (line in Coconut source)
        interface: str  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (typeName, fieldName, argument, interface,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    def __new__(cls,  #43 (line in Coconut source)
        typeName: str,  #44 (line in Coconut source)
        fieldName: str="",  #45 (line in Coconut source)
        argument: Maybe[str]=nothing,  #46 (line in Coconut source)
        interface: str=""):  #47 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (typeName, fieldName, argument, interface))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #43 (line in Coconut source)
        _field_defaults = {"fieldName": __new__.__defaults__[0], "argument": __new__.__defaults__[1], "interface": __new__.__defaults__[2]}  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('typeName', 'fieldName', 'argument', 'interface'))  #43 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def _inside(ctx: Context, name: str, **changes: T.Any) -> Context:  #52 (line in Coconut source)
    return _coconut_tail_call_of(ctx.inScope(path=[*ctx.scope.path, name])._replace)(  #53 (line in Coconut source)
        local=ctx.local._replace(**changes))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #52 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def validateSchema(  #58 (line in Coconut source)
    withSystem: bool,  #59 (line in Coconut source)
    config: Config,  #60 (line in Coconut source)
    schema: Schema  #61 (line in Coconut source)
    ) -> GQLResult[Schema]:  #62 (line in Coconut source)
    """
    validateSchema :: Bool -> Config -> Schema CONST -> GQLResult (Schema VALID)
    -- withSystem is whether it can use what's in every schema
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of((mergeSchema(internalSchema(), schema) if withSystem else Success(schema)).__bind__)(  #67 (line in Coconut source)
        lambda whole: _check(  #68 (line in Coconut source)
            Context(  #69 (line in Coconut source)
                whole, config, Scope(nothing, kind="TYPE"), _Place(""), checked=False),  #70 (line in Coconut source)
            schema))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateSchema)  #58 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def parseSchema(text: bytes) -> GQLResult[Schema]:  #77 (line in Coconut source)
    """
    parseSchema :: ByteString -> GQLResult (Schema VALID)
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(sortErrors)(  #81 (line in Coconut source)
        parseSchemaWithoutValidation(text).__bind__(_coconut_partial(validateSchema, True, defaultConfig)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSchema)  #77 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def _maybe_type(ctx: Context, tp: Maybe[TypeDefinition]) -> GQLResult[Maybe[TypeDefinition]]:  #86 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #86 (line in Coconut source)
            if _coconut.isinstance(tp, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(tp, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #86 (line in Coconut source)
                pass  #86 (line in Coconut source)
            else:  #86 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #86 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        if _coconut.isinstance(tp, Just):  #88 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(tp))[0]  #88 (line in Coconut source)
            return _check_type(ctx, _coconut_case_tp_0).__fmap__(Just)  #88 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #89 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_0):  #89 (line in Coconut source)
            return Success(nothing)  #89 (line in Coconut source)


        raise _coconut.NotImplementedError  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('2 ctx, tp', {"ctx": 'Context', "tp": 'Maybe[TypeDefinition]', "return": 'GQLResult[Maybe[TypeDefinition]]'})  #86 (line in Coconut source)
    def _maybe_type(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #88 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_1[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #88 (line in Coconut source)
                        _coconut_match_check_0 = None  #88 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #88 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #88 (line in Coconut source)

                return _coconut_tail_call_of(_check_type(ctx, tp).__fmap__)(Just)  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #89 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #89 (line in Coconut source)
                        _coconut_match_check_0 = None  #89 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)

                return _coconut_tail_call_of(Success)(nothing)  #89 (line in Coconut source)



        if not _coconut_match_check_0:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _maybe_type', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #86 (line in Coconut source)




@_coconut_tco  #92 (line in Coconut source)
def _check(ctx: Context, schema: Schema) -> GQLResult[Schema]:  #92 (line in Coconut source)
    _coconut_where_parts_0: _coconut.typing.Sequence[T.Any] = [  #94 (line in Coconut source)
        eachValue(_coconut_partial(_check_type, ctx), schema.types),  #95 (line in Coconut source)
        _check_type(ctx, schema.query),  #96 (line in Coconut source)
        _maybe_type(ctx, schema.mutation),  #97 (line in Coconut source)
        _maybe_type(ctx, schema.subscription),  #98 (line in Coconut source)
        eachValue(_coconut_partial(_check_directive, ctx), schema.directiveDefinitions)]  #99 (line in Coconut source)


    return _coconut_tail_call_of(each(ident, _coconut_where_parts_0).__fmap__)(lambda found: Schema(*found))  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #92 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _check_directive(  #103 (line in Coconut source)
    ctx: Context,  #104 (line in Coconut source)
    definition: DirectiveDefinition  #105 (line in Coconut source)
    ) -> GQLResult[DirectiveDefinition]:  #106 (line in Coconut source)
    _coconut_where_name_0 = definition.directiveDefinitionName  #110 (line in Coconut source)
    _coconut_where_inside_0 = _inside(  #111 (line in Coconut source)
        _inside(ctx, "Directive", typeName="Directive"), _coconut_where_name_0, fieldName=_coconut_where_name_0)  #112 (line in Coconut source)


    return _coconut_tail_call_of(eachValue(_coconut_partial(_check_argument, _coconut_where_inside_0), definition.directiveDefinitionArgs).__fmap__)(  #107 (line in Coconut source)
        lambda args: definition._replace(directiveDefinitionArgs=args))  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_directive)  #103 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _check_type(outer: Context, tp: TypeDefinition) -> GQLResult[TypeDefinition]:  #116 (line in Coconut source)
    _coconut_where_ctx_0 = _inside(outer, tp.typeName, typeName=tp.typeName)  #124 (line in Coconut source)
    _coconut_where_named_0: GQLResult[T.Any] = (  #125 (line in Coconut source)
        Success(())  #126 (line in Coconut source)
        if isValidName(tp.typeName)  #127 (line in Coconut source)
        else _coconut_where_ctx_0.fail("Invalid Name:" + quoted(tp.typeName)))  #128 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_named_0.__fmap__(lambda _: lambda directives: lambda content: tp._replace(  #118 (line in Coconut source)
            typeDirectives=directives, typeContent=content))  #119 (line in Coconut source)
        .__ap__(validateDirectives(_coconut_where_ctx_0, _location(tp.typeContent), tp.typeDirectives))  #121 (line in Coconut source)
        .__ap__)(_check_content(_coconut_where_ctx_0, tp.typeContent))  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_type)  #116 (line in Coconut source)


if TYPE_CHECKING:  #132 (line in Coconut source)
    def _location(content: TypeContent) -> str:  #132 (line in Coconut source)
        """Where a type's directives are."""  #132 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, DataScalar, 'DataScalar', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, DataEnum, 'DataEnum', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, DataInputObject, 'DataInputObject', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, DataUnion, 'DataUnion', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        if _coconut.isinstance(content, DataScalar):  #135 (line in Coconut source)
            return "SCALAR"  #135 (line in Coconut source)
        if _coconut.isinstance(content, DataEnum):  #136 (line in Coconut source)
            return "ENUM"  #136 (line in Coconut source)
        if _coconut.isinstance(content, DataInputObject):  #137 (line in Coconut source)
            return "INPUT_OBJECT"  #137 (line in Coconut source)
        if _coconut.isinstance(content, DataUnion):  #138 (line in Coconut source)
            return "UNION"  #138 (line in Coconut source)
        if _coconut.isinstance(content, DataInterface):  #139 (line in Coconut source)
            return "INTERFACE"  #139 (line in Coconut source)
        return "OBJECT"  #140 (line in Coconut source)


else:  #132 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'TypeContent', "return": 'str'})  #132 (line in Coconut source)
    def _location(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)
        """Where a type's directives are."""  #132 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        if not _coconut_match_check_1:  #135 (line in Coconut source)
            if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, DataScalar if TYPE_CHECKING or _coconut_type(DataScalar) is _coconut_type else _coconut_checkable(DataScalar)):  #135 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, DataScalar, 'DataScalar', 1)  # type: _coconut_matched_fields  #135 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_1 = True  #135 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #135 (line in Coconut source)
                        _coconut_match_check_1 = None  #135 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, DataScalar, 'DataScalar', 1, ())  #135 (line in Coconut source)
            if _coconut_match_check_1:  #135 (line in Coconut source)

                return "SCALAR"  #135 (line in Coconut source)

        if not _coconut_match_check_1:  #136 (line in Coconut source)
            if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, DataEnum if TYPE_CHECKING or _coconut_type(DataEnum) is _coconut_type else _coconut_checkable(DataEnum)):  #136 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, DataEnum, 'DataEnum', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_1 = True  #136 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #136 (line in Coconut source)
                        _coconut_match_check_1 = None  #136 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, DataEnum, 'DataEnum', 1, ())  #136 (line in Coconut source)
            if _coconut_match_check_1:  #136 (line in Coconut source)

                return "ENUM"  #136 (line in Coconut source)

        if not _coconut_match_check_1:  #137 (line in Coconut source)
            if _coconut_match_args_len == 1:  #137 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, DataInputObject if TYPE_CHECKING or _coconut_type(DataInputObject) is _coconut_type else _coconut_checkable(DataInputObject)):  #137 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, DataInputObject, 'DataInputObject', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_1 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #137 (line in Coconut source)
                        _coconut_match_check_1 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, DataInputObject, 'DataInputObject', 1, ())  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)

                return "INPUT_OBJECT"  #137 (line in Coconut source)

        if not _coconut_match_check_1:  #138 (line in Coconut source)
            if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, DataUnion if TYPE_CHECKING or _coconut_type(DataUnion) is _coconut_type else _coconut_checkable(DataUnion)):  #138 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, DataUnion, 'DataUnion', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_1 = True  #138 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #138 (line in Coconut source)
                        _coconut_match_check_1 = None  #138 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, DataUnion, 'DataUnion', 1, ())  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)

                return "UNION"  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, DataInterface if TYPE_CHECKING or _coconut_type(DataInterface) is _coconut_type else _coconut_checkable(DataInterface)):  #139 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_1 = True  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #139 (line in Coconut source)
                        _coconut_match_check_1 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, DataInterface, 'DataInterface', 1, ())  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)

                return "INTERFACE"  #139 (line in Coconut source)

        if not _coconut_match_check_1:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)

                return "OBJECT"  #140 (line in Coconut source)



        if not _coconut_match_check_1:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _location', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #132 (line in Coconut source)




if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _check_content(ctx: Context, content: TypeContent) -> GQLResult[TypeContent]:  #143 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, DataInputObject, 'DataInputObject', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, DataEnum, 'DataEnum', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        if _coconut.isinstance(content, DataObject):  #146 (line in Coconut source)
            implements = _coconut.data_fields_tuple(_coconut.fields_of(DataObject)(content))[0]  #146 (line in Coconut source)
            _coconut_case_fields_11 = _coconut.data_fields_tuple(_coconut.fields_of(DataObject)(content))[1]  #146 (line in Coconut source)
            return (each(_coconut_partial(_check_implements, ctx, _coconut_case_fields_11), implements)  #146 (line in Coconut source)
                .__fmap__(lambda _: _coconut_partial(DataObject, implements))  #147 (line in Coconut source)
                .__ap__(eachValue(_coconut_partial(_check_field, ctx, "FIELD_DEFINITION"), _coconut_case_fields_11)))  #148 (line in Coconut source)
        if _coconut.isinstance(content, DataInterface):  #150 (line in Coconut source)
            _coconut_case_fields_12 = _coconut.data_fields_tuple(_coconut.fields_of(DataInterface)(content))[0]  #150 (line in Coconut source)
            return eachValue(_coconut_partial(_check_field, ctx, "FIELD_DEFINITION"), _coconut_case_fields_12).__fmap__(DataInterface)  #151 (line in Coconut source)
        if _coconut.isinstance(content, DataInputObject):  #152 (line in Coconut source)
            _coconut_case_fields_13 = _coconut.data_fields_tuple(_coconut.fields_of(DataInputObject)(content))[0]  #152 (line in Coconut source)
            return eachValue(_coconut_partial(_check_field, ctx, "INPUT_FIELD_DEFINITION"), _coconut_case_fields_13).__fmap__(  #153 (line in Coconut source)
                DataInputObject)  #154 (line in Coconut source)
        if _coconut.isinstance(content, DataEnum):  #156 (line in Coconut source)
            tags = _coconut.data_fields_tuple(_coconut.fields_of(DataEnum)(content))[0]  #156 (line in Coconut source)
            return each(  #156 (line in Coconut source)
                lambda tag: validateDirectives(ctx, "ENUM_VALUE", tag.enumDirectives).__fmap__(  #157 (line in Coconut source)
                    lambda directives: tag._replace(enumDirectives=directives)),  #158 (line in Coconut source)
                tags  #160 (line in Coconut source)
                ).__fmap__(DataEnum)  #161 (line in Coconut source)
        return Success(content)  #162 (line in Coconut source)


else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('0 ctx, content', {"ctx": 'Context', "content": 'TypeContent', "return": 'GQLResult[TypeContent]'})  #143 (line in Coconut source)
    def _check_content(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #143 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
        if not _coconut_match_check_2:  #145 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, DataObject if TYPE_CHECKING or _coconut_type(DataObject) is _coconut_type else _coconut_checkable(DataObject)):  #145 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, DataObject, 'DataObject', 2)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_implements = _coconut_match_temp_15[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_15[1]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_2 = True  #145 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #145 (line in Coconut source)
                        _coconut_match_check_2 = None  #145 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, DataObject, 'DataObject', 2, ())  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #145 (line in Coconut source)
                implements = _coconut_match_set_name_implements  #145 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #145 (line in Coconut source)

                return _coconut_tail_call_of(each(_coconut_partial(_check_implements, ctx, fields), implements)  #146 (line in Coconut source)
                    .__fmap__(lambda _: _coconut_partial(DataObject, implements))  #147 (line in Coconut source)
                    .__ap__)(eachValue(_coconut_partial(_check_field, ctx, "FIELD_DEFINITION"), fields))  #148 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, DataInterface if TYPE_CHECKING or _coconut_type(DataInterface) is _coconut_type else _coconut_checkable(DataInterface)):  #150 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_17[0]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #150 (line in Coconut source)
                        _coconut_match_check_2 = None  #150 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, DataInterface, 'DataInterface', 1, ())  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #150 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #150 (line in Coconut source)

                return _coconut_tail_call_of(eachValue(_coconut_partial(_check_field, ctx, "FIELD_DEFINITION"), fields).__fmap__)(DataInterface)  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #152 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, DataInputObject if TYPE_CHECKING or _coconut_type(DataInputObject) is _coconut_type else _coconut_checkable(DataInputObject)):  #152 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, DataInputObject, 'DataInputObject', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_19[0]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_2 = True  #152 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #152 (line in Coconut source)
                        _coconut_match_check_2 = None  #152 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, DataInputObject, 'DataInputObject', 1, ())  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #152 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #152 (line in Coconut source)

                return _coconut_tail_call_of(eachValue(_coconut_partial(_check_field, ctx, "INPUT_FIELD_DEFINITION"), fields).__fmap__)(  #153 (line in Coconut source)
                    DataInputObject)  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("ctx" not in _coconut_match_kwargs):  #156 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[0]  #156 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1]  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, DataEnum if TYPE_CHECKING or _coconut_type(DataEnum) is _coconut_type else _coconut_checkable(DataEnum)):  #156 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, DataEnum, 'DataEnum', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #156 (line in Coconut source)
                        _coconut_match_set_name_tags = _coconut_match_temp_21[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #156 (line in Coconut source)
                        _coconut_match_check_2 = None  #156 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_20, DataEnum, 'DataEnum', 1, ())  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #156 (line in Coconut source)
                tags = _coconut_match_set_name_tags  #156 (line in Coconut source)

                return _coconut_tail_call_of(each(  #156 (line in Coconut source)
                    lambda tag: validateDirectives(ctx, "ENUM_VALUE", tag.enumDirectives).__fmap__(  #157 (line in Coconut source)
                        lambda directives: tag._replace(enumDirectives=directives)),  #158 (line in Coconut source)
                    tags  #160 (line in Coconut source)
                    ).__fmap__)(DataEnum)  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("content" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("content")  #162 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_22  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                content = _coconut_match_set_name_content  #162 (line in Coconut source)

                return _coconut_tail_call_of(Success)(content)  #162 (line in Coconut source)



        if not _coconut_match_check_2:  #143 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _check_content', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #143 (line in Coconut source)




@_coconut_tco  #165 (line in Coconut source)
def _check_field(  #165 (line in Coconut source)
    outer: Context,  #166 (line in Coconut source)
    location: str,  #167 (line in Coconut source)
    field: FieldDefinition  #168 (line in Coconut source)
    ) -> GQLResult[FieldDefinition]:  #169 (line in Coconut source)
    _coconut_where_ctx_1 = _inside(outer, field.fieldName, fieldName=field.fieldName)  #177 (line in Coconut source)
    _coconut_where_content_0: GQLResult[Maybe[FieldContent]] = (  #178 (line in Coconut source)
        eachValue(  #179 (line in Coconut source)
            _coconut_partial(_check_argument, _coconut_where_ctx_1), field.fieldContent.x.fieldArgsDef  #180 (line in Coconut source)
        ).__fmap__(_coconut_base_compose(FieldArgs, (Just, 0, False))) if  #181 (line in Coconut source)
        (isinstance)(field.fieldContent, Just) and  #182 (line in Coconut source)
        (isinstance)(field.fieldContent.x, FieldArgs)  #183 (line in Coconut source)
        else _check_default(_coconut_where_ctx_1, field))  #184 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_content_0.__fmap__(lambda found: lambda directives: field._replace(  #170 (line in Coconut source)
            fieldContent=found, fieldDirectives=directives))  #173 (line in Coconut source)
        .__ap__)(validateDirectives(_coconut_where_ctx_1, location, field.fieldDirectives))  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_field)  #165 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _check_argument(ctx: Context, arg: FieldDefinition) -> GQLResult[FieldDefinition]:  #188 (line in Coconut source)
    return _coconut_tail_call_of(_check_default(  #189 (line in Coconut source)
            ctx._replace(local=ctx.local._replace(argument=Just(arg.fieldName))), arg)  #190 (line in Coconut source)
        .__fmap__(lambda found: lambda directives: arg._replace(  #192 (line in Coconut source)
            fieldContent=found, fieldDirectives=directives))  #193 (line in Coconut source)
        .__ap__)(validateDirectives(ctx, "ARGUMENT_DEFINITION", arg.fieldDirectives))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_argument)  #188 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _check_default(  #199 (line in Coconut source)
    ctx: Context,  #200 (line in Coconut source)
    field: FieldDefinition  #201 (line in Coconut source)
    ) -> GQLResult[Maybe[FieldContent]]:  #202 (line in Coconut source)
    """
    validateDefaultValue :: TypeRef -> Maybe FieldName -> Value CONST -> SchemaValidator (Field ON_TYPE) (Value VALID)
    """  #205 (line in Coconut source)
    _coconut_case_match_to_0 = field.fieldContent  #206 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #207 (line in Coconut source)
    if TYPE_CHECKING:  #207 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #207 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #207 (line in Coconut source)
        value = _coconut.unmatched  #207 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #207 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #207 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #207 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_24, DefaultInputValue if TYPE_CHECKING or _coconut_type(DefaultInputValue) is _coconut_type else _coconut_checkable(DefaultInputValue)):  #207 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, DefaultInputValue, 'DefaultInputValue', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                if _coconut_match_temp_25 is not None:  #207 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_25[0]  #207 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #207 (line in Coconut source)
    if _coconut_case_match_check_0:  #207 (line in Coconut source)
        value = _coconut_match_set_name_value  #207 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #207 (line in Coconut source)
        return _coconut_tail_call_of(validateByRef(  #207 (line in Coconut source)
            ctx._replace(  #208 (line in Coconut source)
                source=SourceInputField(  #209 (line in Coconut source)
                    ctx.local.typeName, ctx.local.fieldName, ctx.local.argument)),  #210 (line in Coconut source)
            field.fieldType,  #213 (line in Coconut source)
            value  #214 (line in Coconut source)
            ).__fmap__)(_coconut_base_compose(DefaultInputValue, (Just, 0, False)))  #215 (line in Coconut source)
    if TYPE_CHECKING:  #216 (line in Coconut source)
        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #216 (line in Coconut source)
    content = _coconut_case_match_to_0  #216 (line in Coconut source)
    return _coconut_tail_call_of(Success)(content)  #216 (line in Coconut source)


# Interfaces:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_default)  #199 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _check_implements(  #222 (line in Coconut source)
    ctx: Context,  #223 (line in Coconut source)
    fields: FieldsDefinition,  #224 (line in Coconut source)
    name: str  #225 (line in Coconut source)
    ) -> GQLResult[T.Any]:  #226 (line in Coconut source)
    """That an object has all of an interface's fields."""  #227 (line in Coconut source)
    _coconut_case_match_to_1 = ctx.schema.lookupType(name)  #228 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #229 (line in Coconut source)
    if TYPE_CHECKING:  #229 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #229 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #229 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #229 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #229 (line in Coconut source)
            _coconut_case_match_check_1 = True  #229 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #229 (line in Coconut source)
        return _coconut_tail_call_of(ctx.fail)(f"Unknown Type {quoted(name)}.")  #229 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #230 (line in Coconut source)
            _coconut_match_set_name_wanted = _coconut.unmatched  #230 (line in Coconut source)
            wanted = _coconut.unmatched  #230 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #230 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #230 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_temp_27[0]  #230 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, TypeDefinition if TYPE_CHECKING or _coconut_type(TypeDefinition) is _coconut_type else _coconut_checkable(TypeDefinition)):  #230 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, TypeDefinition, 'TypeDefinition', 2, star=True)  #230 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #230 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29[1]  #230 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_30, DataInterface if TYPE_CHECKING or _coconut_type(DataInterface) is _coconut_type else _coconut_checkable(DataInterface)):  #230 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, DataInterface, 'DataInterface', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #230 (line in Coconut source)
                                _coconut_match_set_name_wanted = _coconut_match_temp_31[0]  #230 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #230 (line in Coconut source)
        if _coconut_case_match_check_1:  #230 (line in Coconut source)
            wanted = _coconut_match_set_name_wanted  #230 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #230 (line in Coconut source)
            return _coconut_tail_call_of(each)(_coconut_partial(  #231 (line in Coconut source)
                _check_has, _inside(ctx, name, interface=name), fields), wanted.values())  #232 (line in Coconut source)
    return _coconut_tail_call_of(ctx.fail)(f"type {quoted(name)} must be an interface")  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_implements)  #222 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _check_has(  #237 (line in Coconut source)
    outer: Context,  #238 (line in Coconut source)
    fields: FieldsDefinition,  #239 (line in Coconut source)
    wanted: FieldDefinition  #240 (line in Coconut source)
    ) -> GQLResult[T.Any]:  #241 (line in Coconut source)
    _coconut_where_ctx_2 = _inside(outer, wanted.fieldName, fieldName=wanted.fieldName)  #253 (line in Coconut source)


    _coconut_case_match_to_2 = fields.get(wanted.fieldName)  #242 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #243 (line in Coconut source)
    if _coconut_case_match_to_2 is None:  #243 (line in Coconut source)
        _coconut_case_match_check_2 = True  #243 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #243 (line in Coconut source)
        return _coconut_tail_call_of(_missing)(_coconut_where_ctx_2)  #243 (line in Coconut source)
    if TYPE_CHECKING:  #244 (line in Coconut source)
        found = _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #244 (line in Coconut source)
        assert _coconut_case_match_to_2 is not None  #244 (line in Coconut source)
    found = _coconut_case_match_to_2  #244 (line in Coconut source)
    return _coconut_tail_call_of(_check_type_of(_coconut_where_ctx_2, found.fieldType, wanted.fieldType)  #245 (line in Coconut source)
        .__fmap__(const(ident))  #246 (line in Coconut source)
        .__ap__)(each(  #247 (line in Coconut source)
            _coconut_partial(_check_has_argument, _coconut_where_ctx_2, fieldArguments(found)),  #248 (line in Coconut source)
            fieldArguments(wanted).values()))  #249 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_has)  #237 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _check_has_argument(  #256 (line in Coconut source)
    outer: Context,  #257 (line in Coconut source)
    args: ArgumentsDefinition,  #258 (line in Coconut source)
    wanted: FieldDefinition  #259 (line in Coconut source)
    ) -> GQLResult[T.Any]:  #260 (line in Coconut source)
    _coconut_where_ctx_3 = _inside(outer, wanted.fieldName, argument=Just(wanted.fieldName))  #265 (line in Coconut source)


    _coconut_case_match_to_3 = args.get(wanted.fieldName)  #261 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #262 (line in Coconut source)
    if TYPE_CHECKING:  #262 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #262 (line in Coconut source)
    if _coconut_case_match_to_3 is None:  #262 (line in Coconut source)
        _coconut_case_match_check_3 = True  #262 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #262 (line in Coconut source)
        return _coconut_tail_call_of(_missing)(_coconut_where_ctx_3)  #262 (line in Coconut source)
    if TYPE_CHECKING:  #263 (line in Coconut source)
        found = _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #263 (line in Coconut source)
        assert _coconut_case_match_to_3 is not None  #263 (line in Coconut source)
    found = _coconut_case_match_to_3  #263 (line in Coconut source)
    return _coconut_tail_call_of(_check_type_of)(_coconut_where_ctx_3, found.fieldType, wanted.fieldType)  #263 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_has_argument)  #256 (line in Coconut source)


def _in_interface(place: _Place) -> str:  #268 (line in Coconut source)
    return f'Interface field {"argument " if (isinstance)(place.argument, Just) else ""}' + renderField(  #269 (line in Coconut source)
        place.interface, place.fieldName, place.argument)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_interface)  #268 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _missing(ctx: Context) -> GQLResult[T.Any]:  #274 (line in Coconut source)
    _coconut_where_place_0 = ctx.local  #276 (line in Coconut source)
    _coconut_where_who_0 = (  #277 (line in Coconut source)
        renderField(_coconut_where_place_0.typeName, _coconut_where_place_0.fieldName, nothing)  #278 (line in Coconut source)
        if (isinstance)(_coconut_where_place_0.argument, Just)  #279 (line in Coconut source)
        else quoted(_coconut_where_place_0.typeName))  #280 (line in Coconut source)


    return _coconut_tail_call_of(ctx.fail)(f"{_in_interface(_coconut_where_place_0)} expected but {_coconut_where_who_0} does not provide it.")  #275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing)  #274 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _check_type_of(ctx: Context, found: TypeRef, wanted: TypeRef) -> GQLResult[T.Any]:  #284 (line in Coconut source)
    _coconut_where_place_1 = ctx.local  #293 (line in Coconut source)

    if found.isSubtype(wanted):  #286 (line in Coconut source)
        return _coconut_tail_call_of(Success)(())  #285 (line in Coconut source)
    return _coconut_tail_call_of(ctx.fail)(  #287 (line in Coconut source)
            f"{_in_interface(_coconut_where_place_1)} expects type {quoted(render(wanted))} but"  #288 (line in Coconut source)
            + f" {renderField(_coconut_where_place_1.typeName, _coconut_where_place_1.fieldName, _coconut_where_place_1.argument)}"  #289 (line in Coconut source)
            + f" is type {quoted(render(found))}.")  #290 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_type_of)  #284 (line in Coconut source)
