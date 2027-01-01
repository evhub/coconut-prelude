#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e556dae

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/OpenApi/Schema/Validation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.OpenApi.Schema.Validation: whether values fit their types' schemas, such as
in tests (see also Servant.OpenApi.Test):

    prop("User", forAll(arbitrary(User), x => validateToJSON(User, x) == []))

Strings aren't checked against a schema's pattern unless a checker is given,
which can be lambda pattern, s -> re.search(pattern, s) is not None.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from fractions import Fraction as _Fraction  #12 (line in Coconut source)

from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.Aeson import Array  #15 (line in Coconut source)
from prelude.Data.Aeson import Bool  #15 (line in Coconut source)
from prelude.Data.Aeson import encode  #15 (line in Coconut source)
from prelude.Data.Aeson import encodePretty  #15 (line in Coconut source)
from prelude.Data.Aeson import Null  #15 (line in Coconut source)
from prelude.Data.Aeson import Number  #15 (line in Coconut source)
from prelude.Data.Aeson import Object  #15 (line in Coconut source)
from prelude.Data.Aeson import String  #15 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #15 (line in Coconut source)
from prelude.Data.Aeson import Value  #15 (line in Coconut source)
from prelude.Data.OpenApi.Declare import runDeclare  #27 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Definitions  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Discriminator  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiArray  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiBoolean  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiInteger  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiNull  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiNumber  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiObject  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiString  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import OpenApiType  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Ref  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Referenced  #28 (line in Coconut source)
from prelude.Data.OpenApi.Internal import Schema  #28 (line in Coconut source)
from prelude.Data.OpenApi.Schema import declareSchema  #43 (line in Coconut source)

#: type ValidationError = String
if TYPE_CHECKING:  #46 (line in Coconut source)
    ValidationError = _coconut.TypeAliasType("ValidationError", 'str')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    ValidationError = _coconut_type_alias('ValidationError', 'str', _coconut.globals())  #46 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    _Checker = _coconut.TypeAliasType("_Checker", '_coconut.typing.Callable[[str, str], bool]')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _Checker = _coconut_type_alias('_Checker', '_coconut.typing.Callable[[str, str], bool]', _coconut.globals())  #47 (line in Coconut source)



@_coconut_tco  #50 (line in Coconut source)
def validateToJSON(tp: T.Any, x: T.Any) -> _coconut.typing.Sequence[ValidationError]:  #50 (line in Coconut source)
    """
    validateToJSON :: (ToJSON a, ToSchema a) => a -> [ValidationError]
    -- what's wrong with x's JSON, for something of type tp
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(validateToJSONWithPatternChecker)(_unchecked, tp, x)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateToJSON)  #50 (line in Coconut source)


def _unchecked(_pattern: str, _s: str) -> bool:  #58 (line in Coconut source)
    return True  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unchecked)  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def validateToJSONWithPatternChecker(  #61 (line in Coconut source)
    checker: _Checker,  #62 (line in Coconut source)
    tp: T.Any,  #63 (line in Coconut source)
    x: T.Any) -> _coconut.typing.Sequence[ValidationError]:  #64 (line in Coconut source)
    """
    validateToJSONWithPatternChecker :: (ToJSON a, ToSchema a) => (Pattern -> Text -> Bool) -> a -> [ValidationError]
    """  #68 (line in Coconut source)
    _coconut_where_definitions_0, _coconut_where_schema_0 = runDeclare(declareSchema(tp))  #70 (line in Coconut source)


    return _coconut_tail_call_of(validateJSONWithPatternChecker)(checker, _coconut_where_definitions_0, _coconut_where_schema_0, toJSON(x))  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateToJSONWithPatternChecker)  #61 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def validatePrettyToJSON(tp: T.Any, x: T.Any) -> Maybe[str]:  #73 (line in Coconut source)
    """
    validatePrettyToJSON :: (ToJSON a, ToSchema a) => a -> Maybe String
    -- an explanation, if there's anything wrong
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(renderValidationErrors)(_coconut_partial(validateToJSON, tp), tp, x)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validatePrettyToJSON)  #73 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def renderValidationErrors(  #81 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[ValidationError]],  #82 (line in Coconut source)
    tp: T.Any,  #83 (line in Coconut source)
    x: T.Any  #84 (line in Coconut source)
    ) -> Maybe[str]:  #85 (line in Coconut source)
    """
    renderValidationErrors :: (ToJSON a, ToSchema a) => (a -> [ValidationError]) -> a -> Maybe String
    """  #88 (line in Coconut source)
    _coconut_where_errors_0 = func(x)  #103 (line in Coconut source)
    _coconut_where_definitions_1, _coconut_where_schema_1 = runDeclare(declareSchema(tp))  #104 (line in Coconut source)


    if _coconut_where_errors_0:  #89 (line in Coconut source)
        return _coconut_tail_call_of(Just)("\n".join([  #89 (line in Coconut source)
            "Validation against the schema fails:",  #90 (line in Coconut source)
            *("  * " + error for error in _coconut_where_errors_0),  #91 (line in Coconut source)
            "",  #92 (line in Coconut source)
            "JSON value:",  #93 (line in Coconut source)
            encodePretty(x).decode(),  #94 (line in Coconut source)
            "",  #95 (line in Coconut source)
            "Schema:",  #96 (line in Coconut source)
            encodePretty(_coconut_where_schema_1).decode(),  #97 (line in Coconut source)
            "",  #98 (line in Coconut source)
            "Schemas that it refers to:",  #99 (line in Coconut source)
            encodePretty(_coconut_where_definitions_1).decode(),  #100 (line in Coconut source)
            ""]))  #101 (line in Coconut source)
    return nothing  #102 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderValidationErrors)  #81 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def validateJSON(  #107 (line in Coconut source)
    definitions: Definitions[Schema],  #108 (line in Coconut source)
    schema: Schema,  #109 (line in Coconut source)
    value: Value) -> _coconut.typing.Sequence[ValidationError]:  #110 (line in Coconut source)
    """
    validateJSON :: Definitions Schema -> Schema -> Value -> [ValidationError]
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(validateJSONWithPatternChecker)(_unchecked, definitions, schema, value)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateJSON)  #107 (line in Coconut source)


def validateJSONWithPatternChecker(  #118 (line in Coconut source)
    checker: _Checker,  #119 (line in Coconut source)
    definitions: Definitions[Schema],  #120 (line in Coconut source)
    schema: Schema,  #121 (line in Coconut source)
    value: Value) -> _coconut.typing.Sequence[ValidationError]:  #122 (line in Coconut source)
    """
    validateJSONWithPatternChecker :: (Pattern -> Text -> Bool) -> Definitions Schema -> Schema -> Value -> [ValidationError]
    """  #126 (line in Coconut source)
    return list(_errors(Config(checker, definitions), schema, value))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateJSONWithPatternChecker)  #118 (line in Coconut source)


class Config(_coconut.NamedTuple("Config", [("configPatternChecker", '_Checker'), ("configDefinitions", 'Definitions[Schema]')])):  #130 (line in Coconut source)
    """
    data Config = Config {configPatternChecker :: Pattern -> Text -> Bool, configDefinitions :: Definitions Schema}
    """  #136 (line in Coconut source)


    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('configPatternChecker', 'configDefinitions')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        configPatternChecker: _Checker  #130 (line in Coconut source)
        configDefinitions: Definitions[Schema]  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (configPatternChecker, configDefinitions,) = _coconut.data_field_getters(2)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    def __new__(cls,  #130 (line in Coconut source)
        configPatternChecker: _Checker=_unchecked,  #131 (line in Coconut source)
        configDefinitions: Definitions[Schema]=frozendict()):  #132 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (configPatternChecker, configDefinitions))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #130 (line in Coconut source)
        _field_defaults = {"configPatternChecker": __new__.__defaults__[0], "configDefinitions": __new__.__defaults__[1]}  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('configPatternChecker', 'configDefinitions'))  #130 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def _show(json: Value) -> str:  #139 (line in Coconut source)
    return _coconut_tail_call_of(encode(json).decode)()  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show)  #139 (line in Coconut source)


if TYPE_CHECKING:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def _errors(config: Config, schema: Referenced[Schema], value: Value) -> _coconut.typing.Iterable[str]:  #142 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        if _coconut.isinstance(schema, Ref):  #144 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Ref)(schema))[0]  #144 (line in Coconut source)
            if _coconut_case_name_0 in config.configDefinitions:  #144 (line in Coconut source)
                return _errors(config, config.configDefinitions[_coconut_case_name_0], value)  #145 (line in Coconut source)
        if _coconut.isinstance(schema, Ref):  #146 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(Ref)(schema))[0]  #146 (line in Coconut source)
            return [f"unknown schema {_coconut_case_name_1!r}",]  #146 (line in Coconut source)
        return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #147 (line in Coconut source)
            (lambda: _type_errors(config, T.cast(Schema, schema), value), lambda: _enum_errors(  #151 (line in Coconut source)
            T.cast(Schema, schema), value))))  #152 (line in Coconut source)


else:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    @_coconut_match_params('0 config, schema, value', {"config": 'Config', "schema": 'Referenced[Schema]', "value": 'Value', "return": '_coconut.typing.Iterable[str]'})  #142 (line in Coconut source)
    def _errors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)

        while True:  #142 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #142 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #142 (line in Coconut source)
            if not TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #142 (line in Coconut source)
            if not _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("config" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_args[0]  #144 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #144 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Ref if TYPE_CHECKING or _coconut_type(Ref) is _coconut_type else _coconut_checkable(Ref)):  #144 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Ref, 'Ref', 2)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_2  #144 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #144 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_0[0]  #144 (line in Coconut source)
                            if not _coconut_match_kwargs:  #144 (line in Coconut source)
                                _coconut_match_check_0 = True  #144 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #144 (line in Coconut source)
                            _coconut_match_check_0 = None  #144 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Ref, 'Ref', 2, ())  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)
                    config = _coconut_match_set_name_config  #144 (line in Coconut source)
                    name = _coconut_match_set_name_name  #144 (line in Coconut source)
                    value = _coconut_match_set_name_value  #144 (line in Coconut source)
                    if name in config.configDefinitions:  #144 (line in Coconut source)

                        try:  #145 (line in Coconut source)
                            _coconut_tre_check_0 = _errors is _coconut_recursive_func_0  #145 (line in Coconut source)
                        except _coconut.NameError:  #145 (line in Coconut source)
                            _coconut_tre_check_0 = False  #145 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #145 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (config, config.configDefinitions[name], value,), {}  #145 (line in Coconut source)
                            continue  #145 (line in Coconut source)
                        else:  #145 (line in Coconut source)
                            return _coconut_tail_call_of(_errors)(config, config.configDefinitions[name], value)  #145 (line in Coconut source)

                    else:  #144 (line in Coconut source)
                        _coconut_match_check_0 = False  #144 (line in Coconut source)

            if not _coconut_match_check_0:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
                if _coconut_match_args_len == 3:  #146 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #146 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_3 or _coconut.isinstance(_coconut_match_temp_3, Ref if TYPE_CHECKING or _coconut_type(Ref) is _coconut_type else _coconut_checkable(Ref))):  #146 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Ref, 'Ref', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_3 else _coconut_match_temp_3  # type: _coconut_matched_fields  #146 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #146 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_4[0]  #146 (line in Coconut source)
                            if not _coconut_match_kwargs:  #146 (line in Coconut source)
                                _coconut_match_check_0 = True  #146 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #146 (line in Coconut source)
                            _coconut_match_check_0 = None  #146 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Ref, 'Ref', 2, ())  #146 (line in Coconut source)
                if _coconut_match_check_0:  #146 (line in Coconut source)
                    name = _coconut_match_set_name_name  #146 (line in Coconut source)

                    return [f"unknown schema {name!r}",]  #146 (line in Coconut source)

            if not _coconut_match_check_0:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("config" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("schema" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("config")  #147 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("schema")  #147 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #147 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_temp_5  #147 (line in Coconut source)
                    _coconut_match_set_name_schema = _coconut_match_temp_6  #147 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_7  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)
                    config = _coconut_match_set_name_config  #147 (line in Coconut source)
                    schema = _coconut_match_set_name_schema  #147 (line in Coconut source)
                    value = _coconut_match_set_name_value  #147 (line in Coconut source)

                    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _type_errors(config, T.cast(Schema, schema), value), lambda: _enum_errors(  #151 (line in Coconut source)
                        T.cast(Schema, schema), value))))  #152 (line in Coconut source)



            if not _coconut_match_check_0:  #142 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _errors', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #142 (line in Coconut source)
            return None  #142 (line in Coconut source)

    _coconut_recursive_func_0 = _errors  #142 (line in Coconut source)



def _enum_errors(schema: Schema, value: Value) -> _coconut.typing.Iterable[str]:  #156 (line in Coconut source)
    return [  #157 (line in Coconut source)
        f"expected one of {_show(toJSON(schema.enum_))} but got {_show(value)}",  #158 (line in Coconut source)
        ] if schema.enum_ is not None and value not in map(toJSON, schema.enum_) else []  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_enum_errors)  #156 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _type_errors(config: Config, schema: Schema, value: Value) -> _coconut.typing.Iterable[str]:  #162 (line in Coconut source)
    if schema.oneOf is not None:  #163 (line in Coconut source)
        fitting = [  #164 (line in Coconut source)
            variant  #165 (line in Coconut source)
            for variant in schema.oneOf  #166 (line in Coconut source)
            if not any((True for _ in _errors(config, variant, value)))]  #167 (line in Coconut source)
        return [] if len(fitting) == 1 else [  #169 (line in Coconut source)
            f"Value matches more than one of 'oneOf' schemas: {_show(value)}" if fitting  #170 (line in Coconut source)
            else f"Value not valid under any of 'oneOf' schemas: {_show(value)}",]  #171 (line in Coconut source)
    if schema.anyOf is not None:  #173 (line in Coconut source)
        return [] if any((not any((True for _ in _errors(config, variant, value))) for variant in schema.anyOf)) else [  #174 (line in Coconut source)
            f"Value not valid under any of 'anyOf' schemas: {_show(value)}",]  #175 (line in Coconut source)
    if schema.allOf is not None:  #177 (line in Coconut source)
        return [error for part in schema.allOf for error in _errors(config, part, value)]  #178 (line in Coconut source)
    if value == Null() and schema.nullable:  #179 (line in Coconut source)
        return []  #180 (line in Coconut source)
    return _coconut_tail_call_of(_value_errors)(config, schema, schema.type_, value)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_errors)  #162 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def _value_errors(config: Config, schema: Schema, tp: _coconut.typing.Optional[OpenApiType], value: Value) -> _coconut.typing.Iterable[str]:  #184 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, OpenApiNull, 'OpenApiNull', 0)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Null, 'Null', 0)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, OpenApiBoolean, 'OpenApiBoolean', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, OpenApiInteger, 'OpenApiInteger', 0)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, OpenApiInteger, 'OpenApiInteger', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, OpenApiNumber, 'OpenApiNumber', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Number, 'Number', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, OpenApiString, 'OpenApiString', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, OpenApiArray, 'OpenApiArray', 0)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, OpenApiObject, 'OpenApiObject', 0)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        _coconut_case_item_0 = tp  #186 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(OpenApiNull, _coconut.typing.cast(OpenApiNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #186 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Null, _coconut.typing.cast(Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #186 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_1) and _coconut.bool():  #186 (line in Coconut source)
            assert (_coconut_case_item_0 is None or _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0))  #186 (line in Coconut source)
            return []  #186 (line in Coconut source)
        _coconut_case_item_1 = tp  #187 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(OpenApiBoolean, _coconut.typing.cast(OpenApiBoolean, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #187 (line in Coconut source)
        if _coconut.isinstance(value, Bool) and _coconut.bool():  #187 (line in Coconut source)
            assert (_coconut_case_item_1 is None or _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_2))  #187 (line in Coconut source)
            return []  #187 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(OpenApiInteger, _coconut.typing.cast(OpenApiInteger, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #188 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_3) and _coconut.isinstance(value, Number):  #188 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(Number)(value))[0]  #188 (line in Coconut source)
            if _exactly(_coconut_case_n_0).denominator != 1:  #188 (line in Coconut source)
                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["not an integer",], lambda: _number_errors(schema, _coconut_case_n_0))))  #189 (line in Coconut source)
        _coconut_case_item_2 = tp  #190 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(OpenApiInteger, _coconut.typing.cast(OpenApiInteger, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(OpenApiNumber, _coconut.typing.cast(OpenApiNumber, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        if _coconut.isinstance(value, Number) and _coconut.bool():  #194 (line in Coconut source)
            _coconut_case_n_1 = _coconut_sentinel  #190 (line in Coconut source)
            assert (_coconut_case_item_2 is None or _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_4) or _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_5))  #195 (line in Coconut source)
            return _number_errors(schema, _coconut_case_n_1)  #195 (line in Coconut source)
        _coconut_case_item_3 = tp  #196 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(OpenApiString, _coconut.typing.cast(OpenApiString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #196 (line in Coconut source)
        if _coconut.isinstance(value, String) and _coconut.bool():  #200 (line in Coconut source)
            s = _coconut_sentinel  #196 (line in Coconut source)
            assert (_coconut_case_item_3 is None or _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_6))  #201 (line in Coconut source)
            return _string_errors(config, schema, s)  #201 (line in Coconut source)
        _coconut_case_item_4 = tp  #202 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(OpenApiArray, _coconut.typing.cast(OpenApiArray, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #202 (line in Coconut source)
        if _coconut.isinstance(value, Array) and _coconut.bool():  #206 (line in Coconut source)
            elements = _coconut_sentinel  #202 (line in Coconut source)
            assert (_coconut_case_item_4 is None or _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_7))  #207 (line in Coconut source)
            return _array_errors(config, schema, elements)  #207 (line in Coconut source)
        _coconut_case_item_5 = tp  #208 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(OpenApiObject, _coconut.typing.cast(OpenApiObject, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #208 (line in Coconut source)
        if _coconut.isinstance(value, Object) and _coconut.bool():  #212 (line in Coconut source)
            items = _coconut_sentinel  #208 (line in Coconut source)
            assert (_coconut_case_item_5 is None or _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_8))  #213 (line in Coconut source)
            return _object_errors(config, schema, items)  #213 (line in Coconut source)
        _coconut_case_tp_0 = _coconut_case_value_0 = _coconut_sentinel  #214 (line in Coconut source)
        return [  #214 (line in Coconut source)
            f"expected JSON value of type {type(_coconut_case_tp_0).__name__}, but got {_show(_coconut_case_value_0)}",]  #215 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('0 config, schema, tp, value', {"config": 'Config', "schema": 'Schema', "tp": '_coconut.typing.Optional[OpenApiType]', "value": 'Value', "return": '_coconut.typing.Iterable[str]'})  #184 (line in Coconut source)
    def _value_errors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        if not TYPE_CHECKING:  #184 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_temp_9 = _coconut_sentinel  #184 (line in Coconut source)
        if not _coconut_match_check_1:  #186 (line in Coconut source)
            if _coconut_match_args_len == 4:  #186 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2]  #186 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #186 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Null, 'Null', 0)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_1 = True  #186 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #186 (line in Coconut source)
                        _coconut_match_check_1 = None  #186 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Null, 'Null', 0, ())  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                _coconut_match_check_1 = False  #186 (line in Coconut source)
                if not _coconut_match_check_1:  #186 (line in Coconut source)
                    if _coconut_match_temp_10 is None:  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)

                if not _coconut_match_check_1:  #186 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, OpenApiNull if TYPE_CHECKING or _coconut_type(OpenApiNull) is _coconut_type else _coconut_checkable(OpenApiNull)):  #186 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_10, OpenApiNull, 'OpenApiNull', 0)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #186 (line in Coconut source)
                            _coconut_match_check_1 = True  #186 (line in Coconut source)

            if _coconut_match_check_1:  #186 (line in Coconut source)

                return []  #186 (line in Coconut source)

        if not _coconut_match_check_1:  #187 (line in Coconut source)
            if _coconut_match_args_len == 4:  #187 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #187 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Bool if TYPE_CHECKING or _coconut_type(Bool) is _coconut_type else _coconut_checkable(Bool)):  #187 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Bool, 'Bool', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_1 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #187 (line in Coconut source)
                        _coconut_match_check_1 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, Bool, 'Bool', 1, ())  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                _coconut_match_check_1 = False  #187 (line in Coconut source)
                if not _coconut_match_check_1:  #187 (line in Coconut source)
                    if _coconut_match_temp_14 is None:  #187 (line in Coconut source)
                        _coconut_match_check_1 = True  #187 (line in Coconut source)

                if not _coconut_match_check_1:  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, OpenApiBoolean if TYPE_CHECKING or _coconut_type(OpenApiBoolean) is _coconut_type else _coconut_checkable(OpenApiBoolean)):  #187 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_14, OpenApiBoolean, 'OpenApiBoolean', 0)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #187 (line in Coconut source)
                            _coconut_match_check_1 = True  #187 (line in Coconut source)

            if _coconut_match_check_1:  #187 (line in Coconut source)

                return []  #187 (line in Coconut source)

        if not _coconut_match_check_1:  #188 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("schema" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #188 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2]  #188 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3]  #188 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, OpenApiInteger if TYPE_CHECKING or _coconut_type(OpenApiInteger) is _coconut_type else _coconut_checkable(OpenApiInteger))) and (_coconut.isinstance(_coconut_match_temp_19, Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number))):  #188 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_18, OpenApiInteger, 'OpenApiInteger', 0)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_19, Number, 'Number', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #188 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_9[0]  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_1 = True  #188 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #188 (line in Coconut source)
                        _coconut_match_check_1 = None  #188 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, OpenApiInteger, 'OpenApiInteger', 0, ())  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #188 (line in Coconut source)
                n = _coconut_match_set_name_n  #188 (line in Coconut source)
                if _exactly(n).denominator != 1:  #188 (line in Coconut source)

                    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: ["not an integer",], lambda: _number_errors(schema, n))))  #189 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_1 = False  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #190 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("schema" not in _coconut_match_kwargs):  #190 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #190 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2]  #190 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3]  #190 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_match_temp_21 or  #190 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_21,  #193 (line in Coconut source)
                    Number if TYPE_CHECKING or _coconut_type(Number) is _coconut_type else _coconut_checkable(Number))):  #194 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Number, 'Number', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_21 else _coconut_match_temp_21  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_22[0]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #190 (line in Coconut source)
                        _coconut_match_check_1 = None  #190 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, Number, 'Number', 1, ())  #190 (line in Coconut source)
            if _coconut_match_check_1:  #190 (line in Coconut source)
                _coconut_match_check_1 = False  #190 (line in Coconut source)
                if not _coconut_match_check_1:  #190 (line in Coconut source)
                    if _coconut_match_temp_20 is None:  #190 (line in Coconut source)
                        _coconut_match_check_1 = True  #190 (line in Coconut source)

                if not _coconut_match_check_1:  #190 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_8 is _coconut_match_temp_20 or  #190 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_20, OpenApiInteger if TYPE_CHECKING or _coconut_type(OpenApiInteger) is _coconut_type else _coconut_checkable(OpenApiInteger))):  #193 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_20, OpenApiInteger, 'OpenApiInteger', 0) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_20 else _coconut_match_temp_20  # type: _coconut_matched_fields  #190 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)

                if not _coconut_match_check_1:  #190 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_20  #190 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, OpenApiNumber if TYPE_CHECKING or _coconut_type(OpenApiNumber) is _coconut_type else _coconut_checkable(OpenApiNumber)):  #190 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, OpenApiNumber, 'OpenApiNumber', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)

            if _coconut_match_check_1:  #190 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #190 (line in Coconut source)
                n = _coconut_match_set_name_n  #190 (line in Coconut source)

                return _coconut_tail_call_of(_number_errors)(schema, n)  #195 (line in Coconut source)

        if not _coconut_match_check_1:  #196 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("config" not in _coconut_match_kwargs) and ("schema" not in _coconut_match_kwargs):  #196 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[0]  #196 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #196 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #196 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27,  #196 (line in Coconut source)
                    String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #200 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, String, 'String', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_28[0]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_1 = True  #196 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #196 (line in Coconut source)
                        _coconut_match_check_1 = None  #196 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_27, String, 'String', 1, ())  #196 (line in Coconut source)
            if _coconut_match_check_1:  #196 (line in Coconut source)
                _coconut_match_check_1 = False  #196 (line in Coconut source)
                if not _coconut_match_check_1:  #196 (line in Coconut source)
                    if _coconut_match_temp_26 is None:  #196 (line in Coconut source)
                        _coconut_match_check_1 = True  #196 (line in Coconut source)

                if not _coconut_match_check_1:  #196 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, OpenApiString if TYPE_CHECKING or _coconut_type(OpenApiString) is _coconut_type else _coconut_checkable(OpenApiString)):  #196 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_26, OpenApiString, 'OpenApiString', 0)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #196 (line in Coconut source)
                            _coconut_match_check_1 = True  #196 (line in Coconut source)

            if _coconut_match_check_1:  #196 (line in Coconut source)
                config = _coconut_match_set_name_config  #196 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #196 (line in Coconut source)
                s = _coconut_match_set_name_s  #196 (line in Coconut source)

                return _coconut_tail_call_of(_string_errors)(config, schema, s)  #201 (line in Coconut source)

        if not _coconut_match_check_1:  #202 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("config" not in _coconut_match_kwargs) and ("schema" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[0]  #202 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #202 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #202 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31,  #202 (line in Coconut source)
                    Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #206 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Array, 'Array', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #202 (line in Coconut source)
                        _coconut_match_set_name_elements = _coconut_match_temp_32[0]  #202 (line in Coconut source)
                        if not _coconut_match_kwargs:  #202 (line in Coconut source)
                            _coconut_match_check_1 = True  #202 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #202 (line in Coconut source)
                        _coconut_match_check_1 = None  #202 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_31, Array, 'Array', 1, ())  #202 (line in Coconut source)
            if _coconut_match_check_1:  #202 (line in Coconut source)
                _coconut_match_check_1 = False  #202 (line in Coconut source)
                if not _coconut_match_check_1:  #202 (line in Coconut source)
                    if _coconut_match_temp_30 is None:  #202 (line in Coconut source)
                        _coconut_match_check_1 = True  #202 (line in Coconut source)

                if not _coconut_match_check_1:  #202 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, OpenApiArray if TYPE_CHECKING or _coconut_type(OpenApiArray) is _coconut_type else _coconut_checkable(OpenApiArray)):  #202 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_30, OpenApiArray, 'OpenApiArray', 0)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #202 (line in Coconut source)
                            _coconut_match_check_1 = True  #202 (line in Coconut source)

            if _coconut_match_check_1:  #202 (line in Coconut source)
                config = _coconut_match_set_name_config  #202 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #202 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #202 (line in Coconut source)

                return _coconut_tail_call_of(_array_errors)(config, schema, elements)  #207 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("config" not in _coconut_match_kwargs) and ("schema" not in _coconut_match_kwargs):  #208 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[0]  #208 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #208 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2]  #208 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[3]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35,  #208 (line in Coconut source)
                    Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #212 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Object, 'Object', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_36[0]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_1 = True  #208 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #208 (line in Coconut source)
                        _coconut_match_check_1 = None  #208 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_35, Object, 'Object', 1, ())  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                _coconut_match_check_1 = False  #208 (line in Coconut source)
                if not _coconut_match_check_1:  #208 (line in Coconut source)
                    if _coconut_match_temp_34 is None:  #208 (line in Coconut source)
                        _coconut_match_check_1 = True  #208 (line in Coconut source)

                if not _coconut_match_check_1:  #208 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, OpenApiObject if TYPE_CHECKING or _coconut_type(OpenApiObject) is _coconut_type else _coconut_checkable(OpenApiObject)):  #208 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_34, OpenApiObject, 'OpenApiObject', 0)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #208 (line in Coconut source)
                            _coconut_match_check_1 = True  #208 (line in Coconut source)

            if _coconut_match_check_1:  #208 (line in Coconut source)
                config = _coconut_match_set_name_config  #208 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #208 (line in Coconut source)
                items = _coconut_match_set_name_items  #208 (line in Coconut source)

                return _coconut_tail_call_of(_object_errors)(config, schema, items)  #213 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("value" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #214 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("value")  #214 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_38  #214 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_39  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #214 (line in Coconut source)
                value = _coconut_match_set_name_value  #214 (line in Coconut source)

                return [f"expected JSON value of type {type(tp).__name__}, but got {_show(value)}",]  #215 (line in Coconut source)



        if not _coconut_match_check_1:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value_errors', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #184 (line in Coconut source)




@_coconut_tco  #219 (line in Coconut source)
def _exactly(n: T.Any) -> _Fraction:  #219 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(str(n))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #219 (line in Coconut source)


def _failing(*checks: (_coconut.typing.Tuple[bool, str])) -> _coconut.typing.Sequence[str]:  #222 (line in Coconut source)
    return [error for failed, error in checks if failed]  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #222 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _number_errors(schema: Schema, n: T.Any) -> _coconut.typing.Sequence[str]:  #227 (line in Coconut source)
    _coconut_where_most_0, _coconut_where_least_0 = schema.maximum_, schema.minimum_  #243 (line in Coconut source)


    return _coconut_tail_call_of(_failing)(  #227 (line in Coconut source)
            (_coconut_where_most_0 is not None and (n >= _coconut_where_most_0 if schema.exclusiveMaximum else n > _coconut_where_most_0),  #229 (line in Coconut source)
            f"value {n} exceeds maximum (should be {'<' if schema.exclusiveMaximum else '<='}{_coconut_where_most_0})"),  #230 (line in Coconut source)
            (_coconut_where_least_0 is not None and (n <= _coconut_where_least_0 if schema.exclusiveMinimum else n < _coconut_where_least_0),  #233 (line in Coconut source)
            f"value {n} falls below minimum (should be {'>' if schema.exclusiveMinimum else '>='}{_coconut_where_least_0})"), (  #234 (line in Coconut source)
            schema.multipleOf is not None and (  #237 (line in Coconut source)
                _exactly(n) / _exactly(schema.multipleOf)  #238 (line in Coconut source)
            ).denominator != 1,  #239 (line in Coconut source)
            f"expected a multiple of {schema.multipleOf} but got {n}"))  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number_errors)  #227 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def _string_errors(config: Config, schema: Schema, s: str) -> _coconut.typing.Sequence[str]:  #246 (line in Coconut source)
    return _coconut_tail_call_of(_failing)((  #246 (line in Coconut source)
            schema.maxLength is not None and len(s) > schema.maxLength,  #248 (line in Coconut source)
            f"string is too long (length should be <={schema.maxLength})"), (  #249 (line in Coconut source)
            schema.minLength is not None and len(s) < schema.minLength,  #252 (line in Coconut source)
            f"string is too short (length should be >={schema.minLength})"), (  #253 (line in Coconut source)
            schema.pattern is not None and not config.configPatternChecker(  #256 (line in Coconut source)
                schema.pattern, s),  #257 (line in Coconut source)
            f"string does not match pattern {schema.pattern!r}"))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string_errors)  #246 (line in Coconut source)


def _array_errors(  #264 (line in Coconut source)
    config: Config,  #265 (line in Coconut source)
    schema: Schema,  #266 (line in Coconut source)
    elements: _coconut.typing.Sequence[Value]) -> _coconut.typing.Iterable[str]:  #267 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _failing((  #268 (line in Coconut source)
            schema.maxItems is not None and len(elements) > schema.maxItems,  #270 (line in Coconut source)
            f"array exceeds maximum size (should be <={schema.maxItems})"), (  #271 (line in Coconut source)
            schema.minItems is not None and len(elements) < schema.minItems,  #274 (line in Coconut source)
            f"array is too short (size should be >={schema.minItems})"), (  #275 (line in Coconut source)
            bool(schema.uniqueItems) and len(set(map(encode, elements))) != len(elements),  #278 (line in Coconut source)
            "array is expected to contain unique items, but it does not")),  #279 (line in Coconut source)
        lambda: _element_errors(config, schema.items, elements))))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array_errors)  #264 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    def _element_errors(config: Config, items: T.Any, elements: _coconut.typing.Sequence[Value]) -> _coconut.typing.Iterable[str]:  #284 (line in Coconut source)

        if items is None:  #286 (line in Coconut source)
            return []  #286 (line in Coconut source)
        _coconut_case_item_6 = items  #287 (line in Coconut source)
        if _coconut.bool():  #287 (line in Coconut source)
            _coconut_case_items_0 = _coconut_sentinel  #287 (line in Coconut source)
            return (error for x in elements for error in _errors(config, _coconut_case_items_0, x))  #288 (line in Coconut source)
        _coconut_case_items_1 = _coconut_sentinel  #289 (line in Coconut source)
        return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _failing((  #289 (line in Coconut source)
            len(_coconut_case_items_1) != len(elements),  #290 (line in Coconut source)
            f"array size is invalid (should be exactly {len(_coconut_case_items_1)})")),  #291 (line in Coconut source)
            lambda: (error for item, x in zip(_coconut_case_items_1, elements) for error in _errors(config, item, x)))))  #292 (line in Coconut source)


else:  #284 (line in Coconut source)
    @_coconut_match_params('0 config, items, elements', {"config": 'Config', "items": 'T.Any', "elements": '_coconut.typing.Sequence[Value]', "return": '_coconut.typing.Iterable[str]'})  #284 (line in Coconut source)
    def _element_errors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #284 (line in Coconut source)
        if not _coconut_match_check_2:  #286 (line in Coconut source)
            if _coconut_match_args_len == 3:  #286 (line in Coconut source)
                if _coconut_match_args[1] is None:  #286 (line in Coconut source)
                    if not _coconut_match_kwargs:  #286 (line in Coconut source)
                        _coconut_match_check_2 = True  #286 (line in Coconut source)
            if _coconut_match_check_2:  #286 (line in Coconut source)

                return []  #286 (line in Coconut source)

        if not _coconut_match_check_2:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("config" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("elements" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("config")  #287 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #287 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("elements")  #287 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_temp_40  #287 (line in Coconut source)
                _coconut_match_set_name_elements = _coconut_match_temp_42  #287 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_41, (Schema, Ref)):  #287 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_41  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_2 = True  #287 (line in Coconut source)
            if _coconut_match_check_2:  #287 (line in Coconut source)
                config = _coconut_match_set_name_config  #287 (line in Coconut source)
                items = _coconut_match_set_name_items  #287 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #287 (line in Coconut source)

                return (error for x in elements for error in _errors(config, items, x))  #288 (line in Coconut source)

        if not _coconut_match_check_2:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("config" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("items" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("elements" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("config")  #289 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("items")  #289 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("elements")  #289 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_temp_43  #289 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_44  #289 (line in Coconut source)
                _coconut_match_set_name_elements = _coconut_match_temp_45  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_2 = True  #289 (line in Coconut source)
            if _coconut_match_check_2:  #289 (line in Coconut source)
                config = _coconut_match_set_name_config  #289 (line in Coconut source)
                items = _coconut_match_set_name_items  #289 (line in Coconut source)
                elements = _coconut_match_set_name_elements  #289 (line in Coconut source)

                return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _failing((  #289 (line in Coconut source)
                    len(items) != len(elements),  #290 (line in Coconut source)
                    f"array size is invalid (should be exactly {len(items)})")),  #291 (line in Coconut source)
                    lambda: (error for item, x in zip(items, elements) for error in _errors(config, item, x)))))  #292 (line in Coconut source)



        if _coconut_match_check_2 is False:  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _element_errors', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)




@_coconut_tco  #295 (line in Coconut source)
def _object_errors(  #295 (line in Coconut source)
    config: Config,  #296 (line in Coconut source)
    schema: Schema,  #297 (line in Coconut source)
    items: T.Mapping[str, Value]) -> _coconut.typing.Iterable[str]:  #298 (line in Coconut source)
    if schema.discriminator is not None:  #300 (line in Coconut source)
        return _coconut_tail_call_of(_discriminated)(config, schema.discriminator, items)  #300 (line in Coconut source)
    return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: _failing((  #300 (line in Coconut source)
            schema.maxProperties is not None and len(items) > schema.maxProperties,  #302 (line in Coconut source)
            f"object size exceeds maximum (total number of properties should be <={schema.maxProperties})"), (  #303 (line in Coconut source)
            schema.minProperties is not None and len(items) < schema.minProperties,  #306 (line in Coconut source)
            f"object size is too small (total number of properties should be >={schema.minProperties})"), *((  #307 (line in Coconut source)
            name not in items,  #310 (line in Coconut source)
            f"property {name!r} is required, but not found in {_show(Object(items))}"  #311 (line in Coconut source)
        ) for name in schema.required)),  #312 (line in Coconut source)
        lambda: (  #313 (line in Coconut source)
        error for key, x in items.items()  #314 (line in Coconut source)
        # (null is fine for something that needn't be there)
        if x != Null() or key in schema.required  #316 (line in Coconut source)
        for error in _property_errors(config, schema, key, x)))))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object_errors)  #295 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def _discriminated(  #321 (line in Coconut source)
    config: Config,  #322 (line in Coconut source)
    by: Discriminator,  #323 (line in Coconut source)
    items: T.Mapping[str, Value]) -> _coconut.typing.Iterable[str]:  #324 (line in Coconut source)
    _coconut_case_match_to_0 = items.get(by.propertyName)  #326 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #327 (line in Coconut source)
    if TYPE_CHECKING:  #327 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #327 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #327 (line in Coconut source)
        name = _coconut.unmatched  #327 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #327 (line in Coconut source)
        _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_0, String, 'String', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        if _coconut_match_temp_46 is not None:  #327 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_46[0]  #327 (line in Coconut source)
            _coconut_case_match_check_0 = True  #327 (line in Coconut source)
    if _coconut_case_match_check_0:  #327 (line in Coconut source)
        name = _coconut_match_set_name_name  #327 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #327 (line in Coconut source)
        return _coconut_tail_call_of(_errors)(  #327 (line in Coconut source)
            config, Ref(by.mapping.get(name, name)), Object(items))  #328 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #330 (line in Coconut source)
        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #330 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #330 (line in Coconut source)
            _coconut_case_match_check_0 = True  #330 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #330 (line in Coconut source)
            return [f"discriminator property {by.propertyName!r} is missing",]  #330 (line in Coconut source)
    if TYPE_CHECKING:  #331 (line in Coconut source)
        other = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #331 (line in Coconut source)
        assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(String, 1)[0] or String) and _coconut_case_match_to_0 is not None  #331 (line in Coconut source)
    other = _coconut_case_match_to_0  #331 (line in Coconut source)
    return [f"failed to parse discriminator property {by.propertyName!r}: {_show(other)}",]  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discriminated)  #321 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _property_errors(config: Config, schema: Schema, key: str, x: Value) -> _coconut.typing.Iterable[str]:  #336 (line in Coconut source)
    if key in schema.properties:  #337 (line in Coconut source)
        return _coconut_tail_call_of(_errors)(config, schema.properties[key], x)  #337 (line in Coconut source)
    return _coconut_tail_call_of(_additional_errors)(config,  #337 (line in Coconut source)
        ((True if _is_anything(schema) else None) if (__coconut_none_coalesce_0__ := schema.additionalProperties) is None else __coconut_none_coalesce_0__),  #339 (line in Coconut source)
        key,  #340 (line in Coconut source)
        x)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_property_errors)  #336 (line in Coconut source)


def _is_anything(schema: Schema) -> bool:  #345 (line in Coconut source)
    return schema.type_ is None and not schema.properties  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_anything)  #345 (line in Coconut source)


if TYPE_CHECKING:  #348 (line in Coconut source)
    @_coconut_tco  #348 (line in Coconut source)
    def _additional_errors(config: Config, allowed: T.Any, key: str, x: Value) -> _coconut.typing.Iterable[str]:  #348 (line in Coconut source)

        if _coconut.isinstance(allowed, _coconut.bool) and allowed is True:  #350 (line in Coconut source)
            return []  #350 (line in Coconut source)
        if _coconut.isinstance(allowed, _coconut.bool) and allowed is False:  #352 (line in Coconut source)
            return [f"additionalProperties=false but extra property {key!r} found",]  #352 (line in Coconut source)
        if allowed is None:  #355 (line in Coconut source)
            return [f"property {key!r} is found in JSON value, but it is not mentioned in the schema",]  #355 (line in Coconut source)
        schema = allowed  #357 (line in Coconut source)
        return _errors(config, T.cast(Schema, schema), x)  #357 (line in Coconut source)


else:  #348 (line in Coconut source)
    @_coconut_tco  #348 (line in Coconut source)
    @_coconut_match_params('2 config, allowed, key, x', {"config": 'Config', "allowed": 'T.Any', "key": 'str', "x": 'Value', "return": '_coconut.typing.Iterable[str]'})  #348 (line in Coconut source)
    def _additional_errors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #348 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #348 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #348 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #348 (line in Coconut source)
        if not _coconut_match_check_3:  #350 (line in Coconut source)
            if _coconut_match_args_len == 4:  #350 (line in Coconut source)
                if _coconut_match_args[1] is True:  #350 (line in Coconut source)
                    if not _coconut_match_kwargs:  #350 (line in Coconut source)
                        _coconut_match_check_3 = True  #350 (line in Coconut source)
            if _coconut_match_check_3:  #350 (line in Coconut source)

                return []  #350 (line in Coconut source)

        if not _coconut_match_check_3:  #351 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("key" not in _coconut_match_kwargs):  #351 (line in Coconut source)
                if _coconut_match_args[1] is False:  #351 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_args[2]  #351 (line in Coconut source)
                    if not _coconut_match_kwargs:  #351 (line in Coconut source)
                        _coconut_match_check_3 = True  #351 (line in Coconut source)
            if _coconut_match_check_3:  #351 (line in Coconut source)
                key = _coconut_match_set_name_key  #351 (line in Coconut source)

                return [f"additionalProperties=false but extra property {key!r} found",]  #352 (line in Coconut source)

        if not _coconut_match_check_3:  #354 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("key" not in _coconut_match_kwargs):  #354 (line in Coconut source)
                if _coconut_match_args[1] is None:  #354 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_args[2]  #354 (line in Coconut source)
                    if not _coconut_match_kwargs:  #354 (line in Coconut source)
                        _coconut_match_check_3 = True  #354 (line in Coconut source)
            if _coconut_match_check_3:  #354 (line in Coconut source)
                key = _coconut_match_set_name_key  #354 (line in Coconut source)

                return [f"property {key!r} is found in JSON value, but it is not mentioned in the schema",]  #355 (line in Coconut source)

        if not _coconut_match_check_3:  #357 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("config" not in _coconut_match_kwargs) and ("schema" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[0]  #357 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_args[1]  #357 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #357 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_47  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_3 = True  #357 (line in Coconut source)
            if _coconut_match_check_3:  #357 (line in Coconut source)
                config = _coconut_match_set_name_config  #357 (line in Coconut source)
                schema = _coconut_match_set_name_schema  #357 (line in Coconut source)
                x = _coconut_match_set_name_x  #357 (line in Coconut source)

                return _coconut_tail_call_of(_errors)(config, T.cast(Schema, schema), x)  #357 (line in Coconut source)



        if _coconut_match_check_3 is False:  #348 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _additional_errors', _coconut_match_args, _coconut_match_kwargs)  #348 (line in Coconut source)




def inferSchemaTypes(schema: Schema) -> _coconut.typing.Sequence[OpenApiType]:  #360 (line in Coconut source)
    """
    inferSchemaTypes :: Schema -> [OpenApiType]
    -- what a schema without a type could be of, from what else it has
    """  #364 (line in Coconut source)
    return [tp for tp, names in (  #365 (line in Coconut source)
        (OpenApiArray(), ("items", "maxItems", "minItems", "uniqueItems")), (  #366 (line in Coconut source)
            OpenApiInteger(), (  #368 (line in Coconut source)
                "exclusiveMaximum",  #370 (line in Coconut source)
                "exclusiveMinimum",  #371 (line in Coconut source)
                "maximum_",  #372 (line in Coconut source)
                "minimum_",  #373 (line in Coconut source)
                "multipleOf")),  #374 (line in Coconut source)
        (OpenApiString(), ("maxLength", "minLength", "pattern")), (  #377 (line in Coconut source)
            OpenApiObject(), (  #379 (line in Coconut source)
                "additionalProperties",  #381 (line in Coconut source)
                "maxProperties",  #382 (line in Coconut source)
                "minProperties",  #383 (line in Coconut source)
                "properties",  #384 (line in Coconut source)
                "required"))  #385 (line in Coconut source)
        ) if any((getattr(schema, name) != Schema._field_defaults[name] for name in names))]  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inferSchemaTypes)  #360 (line in Coconut source)


__all__ = [  #391 (line in Coconut source)
    "ValidationError",  #392 (line in Coconut source)
    "validateToJSON",  #393 (line in Coconut source)
    "validateToJSONWithPatternChecker",  #394 (line in Coconut source)
    "validatePrettyToJSON",  #395 (line in Coconut source)
    "renderValidationErrors",  #396 (line in Coconut source)
    "validateJSON",  #397 (line in Coconut source)
    "validateJSONWithPatternChecker",  #398 (line in Coconut source)
    "inferSchemaTypes"]  #399 (line in Coconut source)
