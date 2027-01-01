#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x40303461

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Client/Generate.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Client.Generate: writes the types of some queries' variables and
responses, from a server's schema. Haskell declares them as it's compiled
(declareGlobalTypes, declareLocalTypes); here they're a module in Coconut, so
that they can be read, and pyright knows them:

    printTypes(GQL(b"type Query { hero: Hero! } type Hero { name: String! }"), [
        "query GetHero { hero { name } }",
    ])

gives a Success with

    data GetHeroHero(name: str) from ClientObject

    @requestType("query GetHero { hero { name } }")
    data GetHero(hero: GetHeroHero) from ClientObject

after a docstring and imports. A name such as GetHeroHero is the path to what
has the type. Where there could be values of a few types, there's a type for
each that the query asks about, and one for the rest; and what a named
fragment asks for has a type that's named after it, wherever it's used.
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.source import safe_name  #27 (line in Coconut source)
from prelude.base.types import Nothing  #28 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.base.types import maybe  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #29 (line in Coconut source)
from prelude.Data.Morpheus.Client.Schema import SchemaSource  #30 (line in Coconut source)
from prelude.Data.Morpheus.Client.Schema import parseSchema  #30 (line in Coconut source)
from prelude.Data.Morpheus.Client.Schema import schemaSource  #30 (line in Coconut source)
from prelude.Data.Morpheus.Core import parseRequest  #31 (line in Coconut source)
from prelude.Data.Morpheus.Core import validateRequest  #31 (line in Coconut source)
import prelude.Data.Morpheus.Internal.AST as _AST  #32 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Field  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Operation  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Schema  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionField  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionSet  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Selections  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinition  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import SelectionContent  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeRef  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import UnionSelection  #33 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import asError  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import WITHOUT_VARIABLES  #38 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Input import defaultConfig  #38 (line in Coconut source)
from prelude.Data.Morpheus.Internal.IO import GQLRequest  #39 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #40 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #40 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import each  #40 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #40 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import Definition  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import Modules  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import annotated  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import capital  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import listed  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import longText  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import moduleOf  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import quotedText  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import shownScalars  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import sourceOf  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import tupled  #41 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import writeModule  #41 (line in Coconut source)


class _Scope(_coconut.NamedTuple("_Scope", [("schema", 'Schema'), ("scalars", 'T.Mapping[str, str]')])):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('schema', 'scalars')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        schema: Schema  #57 (line in Coconut source)
        scalars: T.Mapping[str, str]  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (schema, scalars,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('schema', 'scalars'))  #57 (line in Coconut source)


_scalars: T.Mapping[str, str] = {  #60 (line in Coconut source)
    "Int": "int", "Float": "float", "String": "str", "Boolean": "bool", "ID": "ID"}  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def printTypes(  #65 (line in Coconut source)
    source: SchemaSource,  #66 (line in Coconut source)
    queries: _coconut.typing.Sequence[str],  #67 (line in Coconut source)
    scalars: T.Mapping[str, str]=_coconut_frozendict()  #68 (line in Coconut source)
    ) -> GQLResult[str]:  #69 (line in Coconut source)
    """
    printTypes :: SchemaSource -> [ExecutableSource] -> HashMap TypeName Type -> GQLResult Text
    -- scalars says which types a schema's own scalars have: {"Date": "str"}.
    --  Any others are JSON Values.
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(parseSchema(source).__bind__(  #75 (line in Coconut source)
        lambda schema: each(  #76 (line in Coconut source)
            _coconut_partial(_of_query, _Scope(schema, {**_scalars, **shownScalars(scalars)})), queries)  #77 (line in Coconut source)
        ).__bind__)(  #79 (line in Coconut source)
        lambda found: moduleOf(  #80 (line in Coconut source)
            "Types of GraphQL requests.", _MODULES, scalars, flatten(found)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printTypes)  #65 (line in Coconut source)


_MODULES: Modules = (  #86 (line in Coconut source)
    ("prelude.Data.Aeson", ["Value",]), (  #87 (line in Coconut source)
        "prelude.Data.Morpheus.Client",  #89 (line in Coconut source)
        ["ClientEnum", "ClientObject", "ID", "requestType"]))  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _of_query(scope: _Scope, query: str) -> GQLResult[_coconut.typing.Sequence[Definition]]:  #95 (line in Coconut source)
    return _coconut_tail_call_of(parseRequest(GQLRequest(query)).__bind__)(  #96 (line in Coconut source)
        lambda document: validateRequest(  #97 (line in Coconut source)
            defaultConfig._replace(validationMode=WITHOUT_VARIABLES),  #98 (line in Coconut source)
            scope.schema,  #99 (line in Coconut source)
            document  #100 (line in Coconut source)
        ).__bind__(_coconut_partial(_of_operation, scope, query, document.operation)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_query)  #95 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _of_operation(  #105 (line in Coconut source)
    scope: _Scope,  #106 (line in Coconut source)
    query: str,  #107 (line in Coconut source)
    raw: Operation,  #108 (line in Coconut source)
    operation: Operation  #109 (line in Coconut source)
    ) -> GQLResult[_coconut.typing.Sequence[Definition]]:  #110 (line in Coconut source)
    _coconut_where_name_0 = capital(fromMaybe("", operation.operationName))  #127 (line in Coconut source)
    _coconut_where_root_0 = scope.schema.roots()[operation.operationType]  #128 (line in Coconut source)
    _coconut_where_variables_0 = raw.operationArguments.values()  #129 (line in Coconut source)
    _coconut_where_arguments_0 = [*(  #130 (line in Coconut source)
            x  #132 (line in Coconut source)
            for variable in  #133 (line in Coconut source)
            _coconut_where_variables_0 for x in _named(scope, variable.variableType.typeConName, _coconut.frozenset())), *([  #134 (line in Coconut source)
            _inputs(  #137 (line in Coconut source)
                scope,  #138 (line in Coconut source)
                _coconut_where_name_0 + "Args",  #139 (line in Coconut source)
                [(x.variableName, x.variableType) for x in _coconut_where_variables_0]),] if _coconut_where_variables_0 else [])]  #140 (line in Coconut source)
    _coconut_where_decorator_0 = (  #144 (line in Coconut source)
        f"@requestType({longText(query)}{f', {_coconut_where_name_0}Args' if _coconut_where_variables_0 else ''})\n")  #145 (line in Coconut source)


    if _coconut_where_name_0 == "":  #112 (line in Coconut source)
        return _coconut_tail_call_of(failed)("a query needs a name, for its type to have")  #112 (line in Coconut source)
    return _coconut_tail_call_of(Success)(  #113 (line in Coconut source)
                [*_coconut_where_arguments_0,  #115 (line in Coconut source)
                *_object(scope, _coconut_where_name_0, _coconut_where_root_0, operation.operationSelection, _coconut_where_decorator_0)], [  #116 (line in Coconut source)
                asError(  #119 (line in Coconut source)
                    f'missing "__typename" for selection {tag}. this can lead to undesired'  #120 (line in Coconut source)
                    + " behavior at runtime!")  #121 (line in Coconut source)
                for tag in _without_typename(operation.operationSelection)])  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_operation)  #105 (line in Coconut source)


def _without_typename(selections: Selections) -> T.Iterator[str]:  #149 (line in Coconut source)
    """The types that are asked about without also asking which of them a value has."""  #150 (line in Coconut source)
    yield from flatten(  #151 (line in Coconut source)
        (_tags_without(x.selectionContent) for x in selections if (isinstance)(x, Field)))  #152 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_typename)  #149 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    def _tags_without(content: SelectionContent) -> _coconut.typing.Iterable[str]:  #156 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, UnionSelection, 'UnionSelection', 2)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        if _coconut.isinstance(content, SelectionSet):  #158 (line in Coconut source)
            selections = _coconut.data_fields_tuple(_coconut.fields_of(SelectionSet)(content))[0]  #158 (line in Coconut source)
            return _without_typename(selections)  #158 (line in Coconut source)
        if _coconut.isinstance(content, UnionSelection):  #159 (line in Coconut source)
            default = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(content))[0]  #159 (line in Coconut source)
            tags = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(content))[1]  #159 (line in Coconut source)
            return [*(tag.unionTagName  #161 (line in Coconut source)
                    for tag in tags.values()  #162 (line in Coconut source)
                    if not _has_typename([*tag.unionTagSelection, *fromMaybe([], default)])),  #163 (line in Coconut source)
                *flatten(  #165 (line in Coconut source)
                    (_without_typename(xs)  #166 (line in Coconut source)
                    for xs in (fromMaybe([], default), *map(((lambda _coconut_obj: _coconut_obj.unionTagSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("unionTagSelection")), tags.values()))))]  #167 (line in Coconut source)
        return []  #170 (line in Coconut source)


else:  #156 (line in Coconut source)
    @_coconut_tco  #156 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'SelectionContent', "return": '_coconut.typing.Iterable[str]'})  #156 (line in Coconut source)
    def _tags_without(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        if not _coconut_match_check_0:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet)):  #158 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #158 (line in Coconut source)
                        _coconut_match_set_name_selections = _coconut_match_temp_1[0]  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #158 (line in Coconut source)
                        _coconut_match_check_0 = None  #158 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, SelectionSet, 'SelectionSet', 1, ())  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)
                selections = _coconut_match_set_name_selections  #158 (line in Coconut source)

                return _coconut_tail_call_of(_without_typename)(selections)  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, UnionSelection if TYPE_CHECKING or _coconut_type(UnionSelection) is _coconut_type else _coconut_checkable(UnionSelection)):  #159 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, UnionSelection, 'UnionSelection', 2)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_3[0]  #159 (line in Coconut source)
                        _coconut_match_set_name_tags = _coconut_match_temp_3[1]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #159 (line in Coconut source)
                        _coconut_match_check_0 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, UnionSelection, 'UnionSelection', 2, ())  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                default = _coconut_match_set_name_default  #159 (line in Coconut source)
                tags = _coconut_match_set_name_tags  #159 (line in Coconut source)

                return [*(tag.unionTagName  #161 (line in Coconut source)
                        for tag in tags.values()  #162 (line in Coconut source)
                        if not _has_typename([*tag.unionTagSelection, *fromMaybe([], default)])),  #163 (line in Coconut source)
                    *flatten(  #165 (line in Coconut source)
                        (_without_typename(xs)  #166 (line in Coconut source)
                        for xs in (fromMaybe([], default), *map(((lambda _coconut_obj: _coconut_obj.unionTagSelection) if TYPE_CHECKING else _coconut.operator.attrgetter("unionTagSelection")), tags.values()))))]  #167 (line in Coconut source)

        if not _coconut_match_check_0:  #170 (line in Coconut source)
            if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)

                return []  #170 (line in Coconut source)



        if not _coconut_match_check_0:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tags_without', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #156 (line in Coconut source)




def _has_typename(selections: Selections) -> bool:  #173 (line in Coconut source)
    return any(((isinstance)(x, Field) and x.selectionName == "__typename" for x in selections))  #174 (line in Coconut source)


# What's answered:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_typename)  #173 (line in Coconut source)


def _object(  #180 (line in Coconut source)
    scope: _Scope,  #181 (line in Coconut source)
    name: str,  #182 (line in Coconut source)
    tp: TypeDefinition,  #183 (line in Coconut source)
    selections: Selections,  #184 (line in Coconut source)
    decorator: str="",  #185 (line in Coconut source)
    attributes: _coconut.typing.Sequence[str]=()) -> _coconut.typing.Sequence[Definition]:  #186 (line in Coconut source)
    """An object's type, after those of its fields."""  #188 (line in Coconut source)
    _coconut_where_fields_0 = [  #198 (line in Coconut source)
        _field(scope, name, tp, x) for x in selections if (isinstance)(x, Field)]  #199 (line in Coconut source)


    return [  #189 (line in Coconut source)
        *(x for _, _, more in _coconut_where_fields_0 for x in more), (  #190 (line in Coconut source)
            [name,],  #192 (line in Coconut source)
            decorator + _data(  #193 (line in Coconut source)
                name, [(key, shown, False) for key, shown, _ in _coconut_where_fields_0], attributes))]  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object)  #180 (line in Coconut source)


def _field(  #203 (line in Coconut source)
    scope: _Scope,  #204 (line in Coconut source)
    owner: str,  #205 (line in Coconut source)
    tp: TypeDefinition,  #206 (line in Coconut source)
    selection: Field) -> (  #207 (line in Coconut source)
    _coconut.typing.Tuple[str, str, _coconut.typing.Sequence[Definition]]):  #208 (line in Coconut source)
    _coconut_where_key_0 = selection.key()  #210 (line in Coconut source)
    _coconut_where_ref_0 = (  #211 (line in Coconut source)
        TypeRef("String") if selection.selectionName == "__typename"  #212 (line in Coconut source)
        else _fields_of(tp)[selection.selectionName].fieldType)  #213 (line in Coconut source)
    (_coconut_where_shown_0, _coconut_where_definitions_0) = _selected(  #215 (line in Coconut source)
        scope, owner + capital(_coconut_where_key_0), _coconut_where_ref_0.typeConName, selection.selectionContent)  #216 (line in Coconut source)


    return (_coconut_where_key_0, annotated(_coconut_where_ref_0.typeWrappers, _coconut_where_shown_0), _coconut_where_definitions_0)  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #203 (line in Coconut source)


def _fields_of(tp: TypeDefinition) -> _AST.FieldsDefinition:  #220 (line in Coconut source)
    _coconut_case_match_to_0 = tp.typeContent  #221 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #222 (line in Coconut source)
    if TYPE_CHECKING:  #222 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #222 (line in Coconut source)
        _coconut_match_set_name_fields = _coconut.unmatched  #222 (line in Coconut source)
        fields = _coconut.unmatched  #222 (line in Coconut source)
    if _coconut_isinstance(_coconut_case_match_to_0, _AST.DataObject):  #222 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, _AST.DataObject, '_AST.DataObject', 2)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #222 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_4[1]  #222 (line in Coconut source)
            _coconut_case_match_check_0 = True  #222 (line in Coconut source)
    if _coconut_case_match_check_0:  #222 (line in Coconut source)
        fields = _coconut_match_set_name_fields  #222 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #222 (line in Coconut source)
        return fields  #222 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #223 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #223 (line in Coconut source)
            fields = _coconut.unmatched  #223 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_0, _AST.DataInterface):  #223 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, _AST.DataInterface, '_AST.DataInterface', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #223 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_5[0]  #223 (line in Coconut source)
                _coconut_case_match_check_0 = True  #223 (line in Coconut source)
        if _coconut_case_match_check_0:  #223 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #223 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #223 (line in Coconut source)
            return fields  #223 (line in Coconut source)
    return {}  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #220 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def _selected(scope: _Scope, path: str, name: str, content: SelectionContent) -> (_coconut.typing.Tuple[str, _coconut.typing.Sequence[Definition]]):  #227 (line in Coconut source)
        """What a field has, and the types that are only for it."""  #227 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #227 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(SelectionField, 0)[0] or SelectionField) or _coconut.isinstance(content, _coconut.unhandled_data_type(SelectionSet, 1)[0] or SelectionSet) or _coconut.isinstance(content, _coconut.unhandled_data_type(UnionSelection, 2)[0] or UnionSelection):  #227 (line in Coconut source)
                pass  #227 (line in Coconut source)
            else:  #227 (line in Coconut source)
                _coconut.match_must_be_total(content)  #227 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SelectionField, 'SelectionField', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, UnionSelection, 'UnionSelection', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SelectionField, _coconut.typing.cast(SelectionField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #235 (line in Coconut source)
        if _coconut.is_instance(content, _coconut_case_instance_0):  #236 (line in Coconut source)
            return (_shown(scope, name),  #236 (line in Coconut source)
                _named(scope, name, _coconut.frozenset()))  #237 (line in Coconut source)
        if _coconut.isinstance(content, SelectionSet):  #239 (line in Coconut source)
            selections = _coconut.data_fields_tuple(_coconut.fields_of(SelectionSet)(content))[0]  #239 (line in Coconut source)
            return _maybe_fragment(scope, path, _type_of(scope, name), selections, ())  #240 (line in Coconut source)
        if _coconut.isinstance(content, UnionSelection):  #241 (line in Coconut source)
            default = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(content))[0]  #241 (line in Coconut source)
            tags = _coconut.data_fields_tuple(_coconut.fields_of(UnionSelection)(content))[1]  #241 (line in Coconut source)
            _coconut_where_variants_0 = [*(  #246 (line in Coconut source)
                    _maybe_fragment(  #248 (line in Coconut source)
                        scope,  #249 (line in Coconut source)
                        path + capital(tag.unionTagName),  #250 (line in Coconut source)
                        _type_of(scope, tag.unionTagName),  #251 (line in Coconut source)
                        tag.unionTagSelection,  #252 (line in Coconut source)
                        [f"__only__ = {_names(_possible(scope, tag.unionTagName))}",])  #253 (line in Coconut source)
                    for tag in tags.values()),  #255 (line in Coconut source)
                _maybe_fragment(  #257 (line in Coconut source)
                    scope,  #258 (line in Coconut source)
                    path + ("Other" if (isinstance)(default, Nothing) else capital(name)),  #259 (line in Coconut source)
                    _type_of(scope, name),  #260 (line in Coconut source)
                    fromMaybe([], default),  #261 (line in Coconut source)
                    [f"__except__ = {_names(sorted(frozenset(flatten((_possible(scope, tag) for tag in tags)))))}",])]  #262 (line in Coconut source)


            return (path, [  #242 (line in Coconut source)
                *(x for _, more in _coconut_where_variants_0 for x in more),  #243 (line in Coconut source)
                ([path,], f"type {path} = " + " | ".join([_coconut_obj[0] for _coconut_obj in _coconut_where_variants_0]))])  #244 (line in Coconut source)

        raise _coconut.NotImplementedError  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    @_coconut_match_params('4 scope, path, name, content', {"scope": '_Scope', "path": 'str', "name": 'str', "content": 'SelectionContent', "return": '(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Definition]])'})  #227 (line in Coconut source)
    def _selected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """What a field has, and the types that are only for it."""  #227 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        if not _coconut_match_check_1:  #235 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("scope" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #235 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[2]  #235 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SelectionField if TYPE_CHECKING or _coconut_type(SelectionField) is _coconut_type else _coconut_checkable(SelectionField)):  #235 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SelectionField, 'SelectionField', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_1 = True  #235 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #235 (line in Coconut source)
                        _coconut_match_check_1 = None  #235 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, SelectionField, 'SelectionField', 0, ())  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #235 (line in Coconut source)
                name = _coconut_match_set_name_name  #235 (line in Coconut source)

                return (_shown(scope, name),  #236 (line in Coconut source)
                    _named(scope, name, _coconut.frozenset()))  #237 (line in Coconut source)

        if not _coconut_match_check_1:  #239 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("scope" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #239 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #239 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[1]  #239 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[2]  #239 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, SelectionSet if TYPE_CHECKING or _coconut_type(SelectionSet) is _coconut_type else _coconut_checkable(SelectionSet)):  #239 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, SelectionSet, 'SelectionSet', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_selections = _coconut_match_temp_9[0]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_1 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #239 (line in Coconut source)
                        _coconut_match_check_1 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, SelectionSet, 'SelectionSet', 1, ())  #239 (line in Coconut source)
            if _coconut_match_check_1:  #239 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #239 (line in Coconut source)
                path = _coconut_match_set_name_path  #239 (line in Coconut source)
                name = _coconut_match_set_name_name  #239 (line in Coconut source)
                selections = _coconut_match_set_name_selections  #239 (line in Coconut source)

                return _coconut_tail_call_of(_maybe_fragment)(scope, path, _type_of(scope, name), selections, ())  #240 (line in Coconut source)

        if not _coconut_match_check_1:  #241 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("scope" not in _coconut_match_kwargs) and ("path" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[1]  #241 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[2]  #241 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, UnionSelection if TYPE_CHECKING or _coconut_type(UnionSelection) is _coconut_type else _coconut_checkable(UnionSelection)):  #241 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, UnionSelection, 'UnionSelection', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_11[0]  #241 (line in Coconut source)
                        _coconut_match_set_name_tags = _coconut_match_temp_11[1]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_1 = True  #241 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #241 (line in Coconut source)
                        _coconut_match_check_1 = None  #241 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, UnionSelection, 'UnionSelection', 2, ())  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #241 (line in Coconut source)
                path = _coconut_match_set_name_path  #241 (line in Coconut source)
                name = _coconut_match_set_name_name  #241 (line in Coconut source)
                default = _coconut_match_set_name_default  #241 (line in Coconut source)
                tags = _coconut_match_set_name_tags  #241 (line in Coconut source)

                _coconut_where_variants_0 = [*(_maybe_fragment(  #248 (line in Coconut source)
                            scope,  #249 (line in Coconut source)
                            path + capital(tag.unionTagName),  #250 (line in Coconut source)
                            _type_of(scope, tag.unionTagName),  #251 (line in Coconut source)
                            tag.unionTagSelection,  #252 (line in Coconut source)
                            [f"__only__ = {_names(_possible(scope, tag.unionTagName))}",])  #253 (line in Coconut source)
                        for tag in tags.values()),  #255 (line in Coconut source)
                    _maybe_fragment(  #257 (line in Coconut source)
                        scope,  #258 (line in Coconut source)
                        path + ("Other" if (isinstance)(default, Nothing) else capital(name)),  #259 (line in Coconut source)
                        _type_of(scope, name),  #260 (line in Coconut source)
                        fromMaybe([], default),  #261 (line in Coconut source)
                        [f"__except__ = {_names(sorted(frozenset(flatten((_possible(scope, tag) for tag in tags)))))}",])]  #262 (line in Coconut source)


                return (path, [  #242 (line in Coconut source)
                    *(x for _, more in _coconut_where_variants_0 for x in more),  #243 (line in Coconut source)
                    ([path,], f"type {path} = " + " | ".join([_coconut_obj[0] for _coconut_obj in _coconut_where_variants_0]))])  #244 (line in Coconut source)


        if not _coconut_match_check_1:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _selected', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #227 (line in Coconut source)




@_coconut_tco  #269 (line in Coconut source)
def _names(names: _coconut.typing.Sequence[str]) -> str:  #269 (line in Coconut source)
    return _coconut_tail_call_of(tupled)(map(quotedText, names))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #269 (line in Coconut source)


def _possible(scope: _Scope, name: str) -> _coconut.typing.Sequence[str]:  #272 (line in Coconut source)
    """The objects that are of a type, if they implement it or are it."""  #273 (line in Coconut source)
    return [tp.typeName for tp in scope.schema.possibleInterfaceTypes(name)]  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_possible)  #272 (line in Coconut source)


def _maybe_fragment(  #277 (line in Coconut source)
    scope: _Scope,  #278 (line in Coconut source)
    path: str,  #279 (line in Coconut source)
    tp: TypeDefinition,  #280 (line in Coconut source)
    selections: Selections,  #281 (line in Coconut source)
    attributes: _coconut.typing.Sequence[str]) -> (  #282 (line in Coconut source)
    _coconut.typing.Tuple[str, _coconut.typing.Sequence[Definition]]):  #283 (line in Coconut source)
    """What's all asked for by the same fragment has the fragment's name."""  #284 (line in Coconut source)
    _coconut_where_origins_0 = {x.selectionOrigin for x in selections if (isinstance)(x, Field)}  #286 (line in Coconut source)
    _coconut_where_fragment_0 = next(iter(_coconut_where_origins_0)) if len(_coconut_where_origins_0) == 1 else nothing  #287 (line in Coconut source)
    _coconut_where_name_1 = maybe(path, _coconut_base_compose(capital, ((_coconut_left_section(_coconut.operator.add, "Fragment")), 0, False)), _coconut_where_fragment_0)  #288 (line in Coconut source)


    return (_coconut_where_name_1, _object(scope, _coconut_where_name_1, tp, selections, "", attributes))  #285 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_fragment)  #277 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _type_of(scope: _Scope, name: str) -> TypeDefinition:  #291 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(_AST.mkScalar(name), scope.schema.lookupType(name))  #292 (line in Coconut source)


# What's both asked and answered:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #291 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _named(scope: _Scope, name: str, seen: T.FrozenSet[str]) -> _coconut.typing.Sequence[Definition]:  #298 (line in Coconut source)
    """An enum, or an input's type with the types of its fields."""  #299 (line in Coconut source)
    _coconut_where_own_0 = capital(name)  #310 (line in Coconut source)

    def _coconut_where__input_type_0(fields: _AST.FieldsDefinition) -> _coconut.typing.Sequence[Definition]:  #312 (line in Coconut source)
        return [_inputs(scope, _coconut_where_own_0, [(x.fieldName, x.fieldType) for x in fields.values()]), *(  #313 (line in Coconut source)
                x  #315 (line in Coconut source)
                for field in fields.values()  #316 (line in Coconut source)
                for x in _named(scope, field.fieldType.typeConName, seen | {name}))]  #317 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__input_type_0, None, lambda: {"_AST": lambda: _AST, "_coconut": lambda: _coconut, "Definition": lambda: Definition})  #312 (line in Coconut source)


    _coconut_case_match_to_1 = _type_of(scope, name).typeContent  #300 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #301 (line in Coconut source)
    if TYPE_CHECKING:  #301 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #301 (line in Coconut source)
    _coconut_case_match_check_1 = True  #301 (line in Coconut source)
    if _coconut_case_match_check_1 and not (name in seen):  #301 (line in Coconut source)
        _coconut_case_match_check_1 = False  #301 (line in Coconut source)

    if _coconut_case_match_check_1 is True:  #301 (line in Coconut source)
        if TYPE_CHECKING:  #301 (line in Coconut source)
            assert name in seen  #301 (line in Coconut source)
        return []  #301 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #302 (line in Coconut source)
        if TYPE_CHECKING:  #302 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #302 (line in Coconut source)
            _coconut_match_set_name_members = _coconut.unmatched  #302 (line in Coconut source)
            members = _coconut.unmatched  #302 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_1, _AST.DataEnum):  #302 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_1, _AST.DataEnum, '_AST.DataEnum', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #302 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_12[0]  #302 (line in Coconut source)
                _coconut_case_match_check_1 = True  #302 (line in Coconut source)
        if _coconut_case_match_check_1:  #302 (line in Coconut source)
            members = _coconut_match_set_name_members  #302 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #302 (line in Coconut source)
            return [([_coconut_where_own_0, *(_coconut_where_own_0 + x.enumName for x in members)], "\n".join([  #302 (line in Coconut source)
                f"union {_coconut_where_own_0} from ClientEnum:",  #303 (line in Coconut source)
                *(f"    data {_coconut_where_own_0}{x.enumName}" for x in members)])),]  #304 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #306 (line in Coconut source)
        if TYPE_CHECKING:  #306 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #306 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #306 (line in Coconut source)
            _coconut_case_fields_5 = _coconut.unmatched  #306 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_1, _AST.DataInputObject):  #306 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_1, _AST.DataInputObject, '_AST.DataInputObject', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #306 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_13[0]  #306 (line in Coconut source)
                _coconut_case_match_check_1 = True  #306 (line in Coconut source)
        if _coconut_case_match_check_1:  #306 (line in Coconut source)
            _coconut_case_fields_5 = _coconut_match_set_name_fields  #306 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #306 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where__input_type_0)(_coconut_case_fields_5)  #306 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #307 (line in Coconut source)
        if TYPE_CHECKING:  #307 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #307 (line in Coconut source)
            _coconut_match_set_name_members = _coconut.unmatched  #307 (line in Coconut source)
            members = _coconut.unmatched  #307 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_1, _AST.DataInputUnion):  #307 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, _AST.DataInputUnion, '_AST.DataInputUnion', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #307 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_14[0]  #307 (line in Coconut source)
                _coconut_case_match_check_1 = True  #307 (line in Coconut source)
        if _coconut_case_match_check_1:  #307 (line in Coconut source)
            members = _coconut_match_set_name_members  #307 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #307 (line in Coconut source)
            return _coconut_tail_call_of(_coconut_where__input_type_0)(_AST.mkInputUnionFields(members))  #307 (line in Coconut source)
    return []  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #298 (line in Coconut source)


def _inputs(scope: _Scope, name: str, fields: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, TypeRef])]) -> Definition:  #322 (line in Coconut source)
    """A type whose fields that can be left out are its last ones."""  #323 (line in Coconut source)
    return ([name,], _data(name, [(  #324 (line in Coconut source)
            key,  #326 (line in Coconut source)
            annotated(ref.typeWrappers, _shown(scope, ref.typeConName)),  #327 (line in Coconut source)
            ref.isNullable())  #328 (line in Coconut source)
        for key, ref in sorted(fields, key=lambda x: x[1].isNullable())]))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inputs)  #322 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def _shown(scope: _Scope, name: str) -> str:  #334 (line in Coconut source)
    _coconut_case_match_to_2 = _type_of(scope, name).typeContent  #335 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #336 (line in Coconut source)
    if _coconut_isinstance(_coconut_case_match_to_2, _AST.DataScalar):  #336 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, _AST.DataScalar, '_AST.DataScalar', 1)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #336 (line in Coconut source)
            _coconut_case_match_check_2 = True  #336 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #336 (line in Coconut source)
        return _coconut_tail_call_of(scope.scalars.get)(name, "Value")  #336 (line in Coconut source)
    return _coconut_tail_call_of(capital)(name)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #334 (line in Coconut source)


def _data(name: str, fields: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str, bool])], attributes: _coconut.typing.Sequence[str]=()) -> str:  #340 (line in Coconut source)
    """A data type with some fields, each with whether it can be left out."""  #341 (line in Coconut source)
    _coconut_where_names_0 = [(key, safe_name(key)) for key, _, _ in fields]  #345 (line in Coconut source)
    _coconut_where_shown_1 = [  #346 (line in Coconut source)
        f"{safe_name(key)}: {tp}" + (" = None" if optional else "")  #347 (line in Coconut source)
        for key, tp, optional in fields]  #348 (line in Coconut source)
    _coconut_where_renamed_0 = [f'"{own}": "{key}"' for key, own in _coconut_where_names_0 if own != key]  #350 (line in Coconut source)
    _coconut_where_body_0 = [  #351 (line in Coconut source)
        *attributes,  #352 (line in Coconut source)
        *([f"__names__ = {{{', '.join(_coconut_where_renamed_0)}}}",] if _coconut_where_renamed_0 else [])]  #353 (line in Coconut source)


    # Files:


    return "\n    ".join([  #342 (line in Coconut source)
        f"data {name}{listed(_coconut_where_shown_1)} from ClientObject" + (":" if _coconut_where_body_0 else ""), *_coconut_where_body_0])  #343 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data)  #340 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def generateTypes(  #360 (line in Coconut source)
    schema: str,  #361 (line in Coconut source)
    queries: _coconut.typing.Sequence[str],  #362 (line in Coconut source)
    to: str,  #363 (line in Coconut source)
    scalars: T.Mapping[str, str]=_coconut_frozendict()  #364 (line in Coconut source)
    ) -> IO[Unit]:  #365 (line in Coconut source)
    """
    generateTypes :: FilePath -> [FilePath] -> FilePath -> HashMap TypeName Type -> IO ()
    -- from a schema's file, which is JSON if its name ends with .json, and
    --  files with a query each, to a module. It shows any warnings.
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: writeModule(to, printTypes(  #371 (line in Coconut source)
        schemaSource(schema, sourceOf(schema)),  #372 (line in Coconut source)
        [sourceOf(x).decode("utf-8") for x in queries],  #373 (line in Coconut source)
        scalars)))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateTypes)  #360 (line in Coconut source)


__all__ = [  #378 (line in Coconut source)
    "generateTypes",  #379 (line in Coconut source)
    "printTypes"]  #380 (line in Coconut source)
