#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4c5aed1a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Morpheus/Document.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Document: writes a server's types from a schema in GraphQL's own
language. Haskell declares them as it's compiled (importGQLDocument); here
they're a module in Coconut, so that they can be read, and pyright knows them:

    printDocument(b"type Query { hero(name: String!): Hero } type Hero { name: String! }")

gives a Success with

    data QueryHeroArgs(name: str)

    data Query(hero: QueryHeroArgs -> Monadic[Hero?])

    data Hero(name: Monadic[str])

after a docstring and imports. A field with arguments is a function of a data
type with all of them, which has the type's and the field's name. A union has
a constructor for each of its types, with the name of both (CharacterHero, for
the Hero of a Character), and a field that has an interface's type is a
TypeGuard.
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



import keyword as _keyword  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.source import declared  #27 (line in Coconut source)
from prelude.base.source import safe_name  #27 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import Nothing  #28 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.base.types import error  #28 (line in Coconut source)
from prelude.base.types import maybe  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #29 (line in Coconut source)
import prelude.Data.Morpheus.Internal.AST as _AST  #30 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DefaultInputValue  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import DirectiveDefinition  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldDefinition  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import FieldsDefinition  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeDefinition  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeList  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeRef  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import Value  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import fieldArguments  #31 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Parser import parseDefinitions  #35 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #36 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #36 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import Definition  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import Modules  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import annotated  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import capital  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import listed  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import longText  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import moduleOf  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import quotedText  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import shownScalars  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import sourceOf  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import tupled  #37 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Source import writeModule  #37 (line in Coconut source)


class _Scope(_coconut.NamedTuple("_Scope", [("types", 'T.Mapping[str, TypeDefinition]'), ("directives", 'T.Mapping[str, DirectiveDefinition]'), ("subscription", 'str'), ("scalars", 'T.Mapping[str, str]'), ("namespace", 'bool')])):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('types', 'directives', 'subscription', 'scalars', 'namespace')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        types: T.Mapping[str, TypeDefinition]  #53 (line in Coconut source)
        directives: T.Mapping[str, DirectiveDefinition]  #53 (line in Coconut source)
        subscription: str  #53 (line in Coconut source)
        scalars: T.Mapping[str, str]  #53 (line in Coconut source)
        namespace: bool  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (types, directives, subscription, scalars, namespace,) = _coconut.data_field_getters(5)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('types', 'directives', 'subscription', 'scalars', 'namespace'))  #53 (line in Coconut source)


_scalars: T.Mapping[str, str] = {  #62 (line in Coconut source)
    "Int": "int", "Float": "float", "String": "str", "Boolean": "bool", "ID": "ID"}  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)

_MODULES: Modules = (  #66 (line in Coconut source)
    ("typing", ["T",]),  #67 (line in Coconut source)
    ("prelude.base.classes", ["Monadic",]),  #68 (line in Coconut source)
    ("prelude.base.types", ["Either", "Just", "Right"]),  #69 (line in Coconut source)
    ("prelude.Data.Morpheus.Types", [  #70 (line in Coconut source)
        "Deprecated",  #71 (line in Coconut source)
        "Describe",  #72 (line in Coconut source)
        "DropNamespace",  #73 (line in Coconut source)
        "GQLDirective",  #74 (line in Coconut source)
        "ID",  #75 (line in Coconut source)
        "Rename",  #76 (line in Coconut source)
        "ScalarValue",  #77 (line in Coconut source)
        "SubscriptionField",  #78 (line in Coconut source)
        "TypeGuard",  #79 (line in Coconut source)
        "directives",  #80 (line in Coconut source)
        "enumDirective",  #81 (line in Coconut source)
        "fieldDirective"]))  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

_RESERVED: T.FrozenSet[str] = frozenset(flatten((names for _, names in _MODULES)))  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def printDocument(  #89 (line in Coconut source)
    document: bytes,  #90 (line in Coconut source)
    namespace: bool=False,  #91 (line in Coconut source)
    scalars: T.Mapping[str, str]=_coconut_frozendict()  #92 (line in Coconut source)
    ) -> GQLResult[str]:  #93 (line in Coconut source)
    """
    printDocument :: ByteString -> Bool -> HashMap TypeName Type -> GQLResult Text
    -- With a namespace, an enum's constructors start with its name, for enums
    --  that have some in common. scalars says which of your own types are some
    --  of the schema's: {"Date": "calendar.types.Date"}. Any other scalar gets
    --  a type that holds what's sent.
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(parseDefinitions(document).__bind__)(  #101 (line in Coconut source)
        lambda raw: _printed(_scope_of(raw, namespace, scalars), scalars))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printDocument)  #89 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _printed(scope: _Scope, scalars: T.Mapping[str, str]) -> GQLResult[str]:  #106 (line in Coconut source)
    _coconut_where_missing_0 = [  #113 (line in Coconut source)
        name  #114 (line in Coconut source)
        for name in _mentioned(scope)  #115 (line in Coconut source)
        if name not in scope.types and name not in scope.scalars]  #116 (line in Coconut source)


    if _coconut_where_missing_0:  #107 (line in Coconut source)
        return _coconut_tail_call_of(failed)(f"the type {_coconut_where_missing_0[0]} isn't defined, and not one of the scalars")  #107 (line in Coconut source)
    return _coconut_tail_call_of(moduleOf)("Types of a GraphQL API.", _MODULES, scalars, flatten(  #108 (line in Coconut source)
            (_ordered(scope, name, _coconut.frozenset())  #109 (line in Coconut source)
            for name in [*map((_coconut_left_section(_coconut.operator.add, "@")), scope.directives), *scope.types])))  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_printed)  #106 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def generateDocument(  #120 (line in Coconut source)
    path: str,  #121 (line in Coconut source)
    to: str,  #122 (line in Coconut source)
    namespace: bool=False,  #123 (line in Coconut source)
    scalars: T.Mapping[str, str]=_coconut_frozendict()  #124 (line in Coconut source)
    ) -> IO[Unit]:  #125 (line in Coconut source)
    """
    importGQLDocument :: FilePath -> Q [Dec]
    importGQLDocumentWithNamespace :: FilePath -> Q [Dec]
    -- from a schema's file to a module's
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: writeModule(to, printDocument(sourceOf(path), namespace, scalars)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateDocument)  #120 (line in Coconut source)


def _scope_of(  #134 (line in Coconut source)
    raw: _coconut.typing.Sequence[_AST.RawTypeDefinition],  #135 (line in Coconut source)
    namespace: bool,  #136 (line in Coconut source)
    scalars: T.Mapping[str, str]  #137 (line in Coconut source)
    ) -> _Scope:  #138 (line in Coconut source)
    _coconut_where_operations_0 = next((  #156 (line in Coconut source)
            x.schemaDefinition.unSchemaDefinition  #158 (line in Coconut source)
            for x in raw  #159 (line in Coconut source)
            if (isinstance)(x, _AST.RawSchemaDefinition)), {})  #160 (line in Coconut source)


    return _Scope({  #139 (line in Coconut source)
            x.typeDefinition.typeName: x.typeDefinition  #141 (line in Coconut source)
            for x in raw  #142 (line in Coconut source)
            if (isinstance)(x, _AST.RawType) and x.typeDefinition.typeName not in scalars}, {  #143 (line in Coconut source)
            x.directiveDefinition.directiveDefinitionName: x.directiveDefinition  #146 (line in Coconut source)
            for x in raw  #147 (line in Coconut source)
            if (isinstance)(x, _AST.RawDirectiveDefinition)},  #148 (line in Coconut source)
        _coconut_where_operations_0["subscription"].rootOperationTypeDefinitionName  #150 (line in Coconut source)
        if "subscription" in  #151 (line in Coconut source)
        _coconut_where_operations_0 else "Subscription",  #152 (line in Coconut source)
        {**_scalars, **shownScalars(scalars)},  #153 (line in Coconut source)
        namespace)  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scope_of)  #134 (line in Coconut source)


def _mentioned(scope: _Scope) -> T.Iterator[str]:  #166 (line in Coconut source)
    """The names of all of the types that are used."""  #167 (line in Coconut source)
    yield from (  #168 (line in Coconut source)
        ref.typeConName  #169 (line in Coconut source)
        for tp in scope.types.values()  #170 (line in Coconut source)
        for field in _fields_of(tp).values()  #171 (line in Coconut source)
        for ref in [  #172 (line in Coconut source)
            field.fieldType,  #173 (line in Coconut source)
            *(x.fieldType for x in fieldArguments(field).values())])  #174 (line in Coconut source)
    yield from (  #177 (line in Coconut source)
        x.memberName  #178 (line in Coconut source)
        for tp in scope.types.values()  #179 (line in Coconut source)
        if (isinstance)(tp.typeContent, _AST.DataUnion)  #180 (line in Coconut source)
        for x in tp.typeContent.unionMembers.values())  #181 (line in Coconut source)
    yield from (  #183 (line in Coconut source)
        x.fieldType.typeConName  #184 (line in Coconut source)
        for directive in scope.directives.values()  #185 (line in Coconut source)
        for x in directive.directiveDefinitionArgs.values())  #186 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mentioned)  #166 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _fields_of(tp: TypeDefinition) -> FieldsDefinition:  #190 (line in Coconut source)
    _coconut_case_match_to_0 = tp.typeContent  #191 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #192 (line in Coconut source)
    if TYPE_CHECKING:  #192 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #192 (line in Coconut source)
        _coconut_match_set_name_fields = _coconut.unmatched  #192 (line in Coconut source)
        fields = _coconut.unmatched  #192 (line in Coconut source)
    if _coconut_isinstance(_coconut_case_match_to_0, _AST.DataObject):  #192 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, _AST.DataObject, '_AST.DataObject', 2)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #192 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_match_temp_0[1]  #192 (line in Coconut source)
            _coconut_case_match_check_0 = True  #192 (line in Coconut source)
    if _coconut_case_match_check_0:  #192 (line in Coconut source)
        fields = _coconut_match_set_name_fields  #192 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #192 (line in Coconut source)
        return fields  #192 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #193 (line in Coconut source)
        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #193 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #193 (line in Coconut source)
            fields = _coconut.unmatched  #193 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_0, _AST.DataInterface):  #193 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, _AST.DataInterface, '_AST.DataInterface', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #193 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_1[0]  #193 (line in Coconut source)
                _coconut_case_match_check_0 = True  #193 (line in Coconut source)
        if _coconut_case_match_check_0:  #193 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #193 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
            return fields  #193 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #194 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #194 (line in Coconut source)
            fields = _coconut.unmatched  #194 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_0, _AST.DataInputObject):  #194 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, _AST.DataInputObject, '_AST.DataInputObject', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #194 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_2[0]  #194 (line in Coconut source)
                _coconut_case_match_check_0 = True  #194 (line in Coconut source)
        if _coconut_case_match_check_0:  #194 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #194 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #194 (line in Coconut source)
            return fields  #194 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #195 (line in Coconut source)
        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #195 (line in Coconut source)
            _coconut_match_set_name_members = _coconut.unmatched  #195 (line in Coconut source)
            members = _coconut.unmatched  #195 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_0, _AST.DataInputUnion):  #195 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, _AST.DataInputUnion, '_AST.DataInputUnion', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #195 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_3[0]  #195 (line in Coconut source)
                _coconut_case_match_check_0 = True  #195 (line in Coconut source)
        if _coconut_case_match_check_0:  #195 (line in Coconut source)
            members = _coconut_match_set_name_members  #195 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #195 (line in Coconut source)
            return _coconut_tail_call_of(_AST.mkInputUnionFields)(members)  #195 (line in Coconut source)
    return {}  #196 (line in Coconut source)


# The order of definitions, where defaults and directives need what they're
# made from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fields_of)  #190 (line in Coconut source)


def _ordered(scope: _Scope, name: str, seen: T.FrozenSet[str]) -> T.Iterator[Definition]:  #203 (line in Coconut source)
    """What defines a type, or a directive that starts with @, after what it needs."""  #204 (line in Coconut source)
    if name not in seen and (name in scope.types or name[1:] in scope.directives):  #205 (line in Coconut source)
        yield from flatten(  #206 (line in Coconut source)
            (_ordered(scope, x, seen | {name}) for x in _needed(scope, name)))  #207 (line in Coconut source)
        yield from (  #209 (line in Coconut source)
            _of_type(scope, scope.types[name]) if name in scope.types  #210 (line in Coconut source)
            else [_of_directive(scope, scope.directives[name[1:]]),])  #211 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordered)  #203 (line in Coconut source)


def _needed(scope: _Scope, name: str) -> T.Iterator[str]:  #215 (line in Coconut source)
    if name in scope.types:  #216 (line in Coconut source)
        tp = scope.types[name]  #217 (line in Coconut source)
        fields = [  #218 (line in Coconut source)
            *_fields_of(tp).values(), *(  #219 (line in Coconut source)
                x  #221 (line in Coconut source)
                for field in _fields_of(tp).values()  #222 (line in Coconut source)
                for x in fieldArguments(field).values())]  #223 (line in Coconut source)
        yield from (  #226 (line in Coconut source)
            x.fieldType.typeConName for x in fields if (isinstance)(_default_of(x), Just))  #227 (line in Coconut source)
        uses = [  #229 (line in Coconut source)
            *tp.typeDirectives,  #230 (line in Coconut source)
            *flatten((x.fieldDirectives for x in fields)),  #231 (line in Coconut source)
            *flatten((x.enumDirectives for x in _members_of(tp)))]  #232 (line in Coconut source)
        yield from (  #234 (line in Coconut source)
            needed  #235 (line in Coconut source)
            for use in uses  #236 (line in Coconut source)
            if use in scope.directives  #237 (line in Coconut source)
            for needed in [  #238 (line in Coconut source)
                "@" + use, *(  #239 (line in Coconut source)
                    x.fieldType.typeConName  #241 (line in Coconut source)
                    for x in scope.directives[use].directiveDefinitionArgs.values())])  #242 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_needed)  #215 (line in Coconut source)


def _members_of(tp: TypeDefinition) -> _coconut.typing.Sequence[_AST.EnumValue]:  #248 (line in Coconut source)
    return tp.typeContent.enumMembers if (isinstance)(tp.typeContent, _AST.DataEnum) else []  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_members_of)  #248 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _default_of(field: FieldDefinition) -> Maybe[Value]:  #252 (line in Coconut source)
    _coconut_case_match_to_1 = field.fieldContent  #253 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #254 (line in Coconut source)
    if TYPE_CHECKING:  #254 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #254 (line in Coconut source)
        value = _coconut.unmatched  #254 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #254 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #254 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #254 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_5, DefaultInputValue if TYPE_CHECKING or _coconut_type(DefaultInputValue) is _coconut_type else _coconut_checkable(DefaultInputValue)):  #254 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, DefaultInputValue, 'DefaultInputValue', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #254 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_6[0]  #254 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #254 (line in Coconut source)
    if _coconut_case_match_check_1:  #254 (line in Coconut source)
        value = _coconut_match_set_name_value  #254 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #254 (line in Coconut source)
        return _coconut_tail_call_of(Just)(value)  #254 (line in Coconut source)
    return nothing  #255 (line in Coconut source)


# Definitions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_of)  #252 (line in Coconut source)


def _own(name: str) -> str:  #261 (line in Coconut source)
    """A type's name in Coconut."""  #262 (line in Coconut source)
    return name + "_" if name in _RESERVED or _keyword.iskeyword(name) else name  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_own)  #261 (line in Coconut source)


def _renamed(own: str, name: str) -> _coconut.typing.Sequence[str]:  #266 (line in Coconut source)
    """What Rename is called with, if the name is different."""  #267 (line in Coconut source)
    return [] if own == name else [f"Rename({quotedText(name)})",]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_renamed)  #266 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _described(text: Maybe[str]) -> _coconut.typing.Sequence[str]:  #271 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda x: [f"Describe({quotedText(x)})",], text)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #271 (line in Coconut source)


def _decorated(uses: _coconut.typing.Sequence[str], text: str) -> str:  #275 (line in Coconut source)
    return f"@directives{listed(uses)}\n{text}" if uses else text  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decorated)  #275 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _of_type(scope: _Scope, tp: TypeDefinition) -> _coconut.typing.Sequence[Definition]:  #279 (line in Coconut source)
    _coconut_where_own_0 = _own(tp.typeName)  #296 (line in Coconut source)
    _coconut_where_uses_0 = [  #297 (line in Coconut source)
        *_renamed(_coconut_where_own_0, tp.typeName),  #298 (line in Coconut source)
        *_described(tp.typeDescription),  #299 (line in Coconut source)
        *_uses(scope, tp.typeDirectives)]  #300 (line in Coconut source)


    _coconut_case_match_to_2 = tp.typeContent  #280 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #281 (line in Coconut source)
    if TYPE_CHECKING:  #281 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #281 (line in Coconut source)
    if _coconut_isinstance(_coconut_case_match_to_2, _AST.DataScalar):  #281 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_2, _AST.DataScalar, '_AST.DataScalar', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #281 (line in Coconut source)
            _coconut_case_match_check_2 = True  #281 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #281 (line in Coconut source)
        return [([_coconut_where_own_0,], _decorated(_coconut_where_uses_0, _scalar_source(_coconut_where_own_0))),]  #281 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #282 (line in Coconut source)
        if TYPE_CHECKING:  #282 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #282 (line in Coconut source)
            _coconut_match_set_name_members = _coconut.unmatched  #282 (line in Coconut source)
            members = _coconut.unmatched  #282 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_2, _AST.DataEnum):  #282 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_2, _AST.DataEnum, '_AST.DataEnum', 1)  # type: _coconut_matched_fields  #282 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #282 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_8[0]  #282 (line in Coconut source)
                _coconut_case_match_check_2 = True  #282 (line in Coconut source)
        if _coconut_case_match_check_2:  #282 (line in Coconut source)
            members = _coconut_match_set_name_members  #282 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #282 (line in Coconut source)
            return [_of_enum(scope, _coconut_where_own_0, _coconut_where_uses_0, members),]  #282 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #283 (line in Coconut source)
        if TYPE_CHECKING:  #283 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #283 (line in Coconut source)
            _coconut_match_set_name_members = _coconut.unmatched  #283 (line in Coconut source)
            members = _coconut.unmatched  #283 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_2, _AST.DataUnion):  #283 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_2, _AST.DataUnion, '_AST.DataUnion', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #283 (line in Coconut source)
                _coconut_match_set_name_members = _coconut_match_temp_9[0]  #283 (line in Coconut source)
                _coconut_case_match_check_2 = True  #283 (line in Coconut source)
        if _coconut_case_match_check_2:  #283 (line in Coconut source)
            members = _coconut_match_set_name_members  #283 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #283 (line in Coconut source)
            return [_of_union(_coconut_where_own_0, _coconut_where_uses_0, [_own(x.memberName) for x in members.values()]),]  #284 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #286 (line in Coconut source)
        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #286 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #286 (line in Coconut source)
            fields = _coconut.unmatched  #286 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_2, _AST.DataObject):  #286 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_2, _AST.DataObject, '_AST.DataObject', 2)  # type: _coconut_matched_fields  #286 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #286 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_10[1]  #286 (line in Coconut source)
                _coconut_case_match_check_2 = True  #286 (line in Coconut source)
        if _coconut_case_match_check_2:  #286 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #286 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #286 (line in Coconut source)
            return _coconut_tail_call_of(_of_object)(scope, tp, _coconut_where_uses_0, fields)  #286 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #287 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut.unmatched  #287 (line in Coconut source)
            fields = _coconut.unmatched  #287 (line in Coconut source)
        if _coconut_isinstance(_coconut_case_match_to_2, _AST.DataInterface):  #287 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_2, _AST.DataInterface, '_AST.DataInterface', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #287 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_11[0]  #287 (line in Coconut source)
                _coconut_case_match_check_2 = True  #287 (line in Coconut source)
        if _coconut_case_match_check_2:  #287 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #287 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #287 (line in Coconut source)
            _coconut_where_possible_0 = _possible(scope, tp.typeName)  #293 (line in Coconut source)
            return [*_of_object(scope, tp, _coconut_where_uses_0, fields), *([  #288 (line in Coconut source)
                    _of_union(_coconut_where_own_0 + "Types", [], _coconut_where_possible_0),  #290 (line in Coconut source)
                ] if len(_coconut_where_possible_0) > 1 else [])]  #291 (line in Coconut source)

    return [_of_input(scope, _coconut_where_own_0, _coconut_where_uses_0, _fields_of(tp).values()),]  #294 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_type)  #279 (line in Coconut source)


def _scalar_source(own: str) -> str:  #308 (line in Coconut source)
    return f"""data {own}(value: ScalarValue):
    def __encodeScalar__(self) -> ScalarValue = self.value

    @staticmethod
    def __decodeScalar__(x: ScalarValue) -> Either[str, {own}] = Right({own}(x))"""  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scalar_source)  #308 (line in Coconut source)


def _constructor(scope: _Scope, tp: TypeDefinition, name: str) -> str:  #311 (line in Coconut source)
    """What an enum's value is called, where only one that's alone can have the enum's name."""  #312 (line in Coconut source)
    _coconut_where_own_1 = _own(tp.typeName)  #318 (line in Coconut source)
    _coconut_where_plain_0 = _own(name)  #319 (line in Coconut source)


    return (  #313 (line in Coconut source)
        _coconut_where_own_1 + name if scope.namespace  #314 (line in Coconut source)
        else _coconut_where_plain_0 if _coconut_where_plain_0 != _coconut_where_own_1 or len(_members_of(tp)) == 1  #315 (line in Coconut source)
        else _coconut_where_plain_0 + "_")  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #311 (line in Coconut source)


def _of_enum(  #322 (line in Coconut source)
    scope: _Scope,  #323 (line in Coconut source)
    own: str,  #324 (line in Coconut source)
    uses: _coconut.typing.Sequence[str],  #325 (line in Coconut source)
    members: _coconut.typing.Sequence[_AST.EnumValue]  #326 (line in Coconut source)
    ) -> Definition:  #327 (line in Coconut source)
    _coconut_where_tp_0 = scope.types[own] if own in scope.types else scope.types[own[:-1]]  #334 (line in Coconut source)
    _coconut_where_names_0 = [_constructor(scope, _coconut_where_tp_0, x.enumName) for x in members]  #335 (line in Coconut source)
    _coconut_where_everything_0 = [  #336 (line in Coconut source)
        *uses,  #337 (line in Coconut source)
        *([f"DropNamespace({quotedText(own)})",] if scope.namespace else []), *(  #338 (line in Coconut source)
            f"enumDirective({quotedText(name)}, {use})"  #340 (line in Coconut source)
            for name, x in zip(_coconut_where_names_0, members)  #341 (line in Coconut source)
            for use in [  #342 (line in Coconut source)
                *([] if scope.namespace else _renamed(name, x.enumName)),  #343 (line in Coconut source)
                *_described(x.enumDescription),  #344 (line in Coconut source)
                *_uses(scope, x.enumDirectives)])]  #345 (line in Coconut source)


    return (  #328 (line in Coconut source)
        ([own,], _decorated(_coconut_where_everything_0, f"data {own}")) if _coconut_where_names_0 == [own,]  #329 (line in Coconut source)
        else ([own, *_coconut_where_names_0], _decorated(_coconut_where_everything_0, "\n".join([  #330 (line in Coconut source)
            f"union {own}:", *(f"    data {name}" for name in _coconut_where_names_0)]))))  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_enum)  #322 (line in Coconut source)


def _of_union(own: str, uses: _coconut.typing.Sequence[str], members: _coconut.typing.Sequence[str]) -> Definition:  #351 (line in Coconut source)
    return ([own, *(own + x for x in members)], _decorated(uses, "\n".join([  #352 (line in Coconut source)
        f"union {own}:", *(f"    data {own}{x}(x: {x})" for x in members)])))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_union)  #351 (line in Coconut source)


def _possible(scope: _Scope, interface: str) -> _coconut.typing.Sequence[str]:  #357 (line in Coconut source)
    return [_own(tp.typeName)  #358 (line in Coconut source)
        for tp in scope.types.values()  #359 (line in Coconut source)
        if (isinstance)(tp.typeContent, _AST.DataObject)  #360 (line in Coconut source)
        and interface in tp.typeContent.objectImplements]  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_possible)  #357 (line in Coconut source)


def _of_object(  #365 (line in Coconut source)
    scope: _Scope,  #366 (line in Coconut source)
    tp: TypeDefinition,  #367 (line in Coconut source)
    uses: _coconut.typing.Sequence[str],  #368 (line in Coconut source)
    fields: FieldsDefinition) -> _coconut.typing.Sequence[Definition]:  #369 (line in Coconut source)
    _coconut_where_own_2 = _own(tp.typeName)  #382 (line in Coconut source)


    return [*(  #371 (line in Coconut source)
            _of_input(scope, _args_of(_coconut_where_own_2, field), [], fieldArguments(field).values())  #373 (line in Coconut source)
            for field in fields.values()  #374 (line in Coconut source)
            if fieldArguments(field)),  #375 (line in Coconut source)
        ([_coconut_where_own_2,], _decorated([*uses, *_field_uses(scope, fields.values())], "data " + declared(_coconut_where_own_2) + listed([  #377 (line in Coconut source)
            f"{safe_name(field.fieldName)}: {_field_type(scope, tp, field)}"  #378 (line in Coconut source)
            for field in fields.values()])))]  #379 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_object)  #365 (line in Coconut source)


def _args_of(own: str, field: FieldDefinition) -> str:  #385 (line in Coconut source)
    return (own + capital(field.fieldName) + "Args")  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_args_of)  #385 (line in Coconut source)


def _field_type(scope: _Scope, tp: TypeDefinition, field: FieldDefinition) -> str:  #390 (line in Coconut source)
    _coconut_where_args_0 = (  #394 (line in Coconut source)
        f"{_args_of(_own(tp.typeName), field)} -> " if fieldArguments(field) else "")  #395 (line in Coconut source)
    _coconut_where_ref_0 = field.fieldType  #397 (line in Coconut source)
    _coconut_where_answered_0 = (  #398 (line in Coconut source)
        "Monadic["  #399 (line in Coconut source)
        + annotated(_coconut_where_ref_0.typeWrappers, _answer(scope, _coconut_where_ref_0.typeConName))  #400 (line in Coconut source)
        + "]")  #401 (line in Coconut source)


    return (f"{_coconut_where_args_0}SubscriptionField[T.Any, {_coconut_where_answered_0}]" if tp.typeName == scope.subscription  #391 (line in Coconut source)
        else _coconut_where_args_0 + _coconut_where_answered_0)  #392 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_type)  #390 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def _answer(scope: _Scope, name: str) -> str:  #405 (line in Coconut source)
    """What's written for the type of a field's value."""  #406 (line in Coconut source)
    _coconut_where_own_3 = _own(name)  #415 (line in Coconut source)


    if name not in scope.types or not (isinstance)(scope.types[name].typeContent, _AST.DataInterface):  #409 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(scope, name)  #408 (line in Coconut source)
    return f"TypeGuard[{_coconut_where_own_3}, {(possible[0] if len(possible) == 1 else _coconut_where_own_3 + 'Types')}]" if (  #411 (line in Coconut source)
        possible := _possible(scope, name)) else _coconut_where_own_3  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #405 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def _shown(scope: _Scope, name: str) -> str:  #418 (line in Coconut source)
    if name in scope.types:  #419 (line in Coconut source)
        return _coconut_tail_call_of(_own)(name)  #419 (line in Coconut source)
    return scope.scalars[name]  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #418 (line in Coconut source)


def _field_uses(scope: _Scope, fields: _coconut.typing.Iterable[FieldDefinition]) -> _coconut.typing.Sequence[str]:  #422 (line in Coconut source)
    return [f"fieldDirective({quotedText(own)}, {use})"  #423 (line in Coconut source)
        for x in fields  #424 (line in Coconut source)
        for own in [safe_name(x.fieldName),]  #425 (line in Coconut source)
        for use in [  #426 (line in Coconut source)
            # (a name that ends with an underscore is known to be a keyword's)
            *([] if own == x.fieldName + "_" else _renamed(own, x.fieldName)),  #428 (line in Coconut source)
            *_described(x.fieldDescription),  #429 (line in Coconut source)
            *_uses(scope, x.fieldDirectives)]]  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_uses)  #422 (line in Coconut source)


def _of_input(  #435 (line in Coconut source)
    scope: _Scope,  #436 (line in Coconut source)
    own: str,  #437 (line in Coconut source)
    uses: _coconut.typing.Sequence[str],  #438 (line in Coconut source)
    fields: _coconut.typing.Iterable[FieldDefinition]  #439 (line in Coconut source)
    ) -> Definition:  #440 (line in Coconut source)
    _coconut_where_found_0 = reiterable(fields)  #448 (line in Coconut source)


    return (  #441 (line in Coconut source)
        [own,],  #442 (line in Coconut source)
        _decorated(  #443 (line in Coconut source)
            [*uses, *_field_uses(scope, _coconut_where_found_0)],  #444 (line in Coconut source)
            "data " + declared(own) + listed(_parameters(scope, _coconut_where_found_0))))  #445 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_input)  #435 (line in Coconut source)


def _parameters(scope: _Scope, fields: _coconut.typing.Iterable[FieldDefinition]) -> _coconut.typing.Sequence[str]:  #451 (line in Coconut source)
    """
    Inputs, with their defaults. None is the default of the last ones that are nullable, and
    only if something else has one before a field that needs to be given do they change places.
    """  #455 (line in Coconut source)
    def _coconut_where_needed_0(x: FieldDefinition) -> bool:  #466 (line in Coconut source)
        return (isinstance)(_default_of(x), Nothing) and not x.fieldType.isNullable()  #467 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_needed_0, None, lambda: {"FieldDefinition": lambda: FieldDefinition, "bool": lambda: bool})  #466 (line in Coconut source)


    def _coconut_where_start_0(xs: _coconut.typing.Sequence[FieldDefinition]) -> int:  #469 (line in Coconut source)
        return max(  #469 (line in Coconut source)
            (i + 1 for i, x in enumerate(xs) if _coconut_where_needed_0(x)), default=0)  #470 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_start_0, None, lambda: {"_coconut": lambda: _coconut, "FieldDefinition": lambda: FieldDefinition, "int": lambda: int})  #469 (line in Coconut source)


    _coconut_where_given_0 = list(fields)  #473 (line in Coconut source)
    _coconut_where_kept_0 = all(((isinstance)(_default_of(x), Nothing) for x in _coconut_where_given_0[:_coconut_where_start_0(_coconut_where_given_0)]))  #474 (line in Coconut source)
    _coconut_where_ordered_0 = _coconut_where_given_0 if _coconut_where_kept_0 else sorted(_coconut_where_given_0, key=lambda x: not _coconut_where_needed_0(x))  #475 (line in Coconut source)
    _coconut_where_first_0 = _coconut_where_start_0(_coconut_where_ordered_0)  #476 (line in Coconut source)


    # Directives:


    return [  #456 (line in Coconut source)
        f"{safe_name(x.fieldName)}: "  #457 (line in Coconut source)
        + annotated(x.fieldType.typeWrappers, _shown(scope, x.fieldType.typeConName))  #458 (line in Coconut source)
        + (  #459 (line in Coconut source)
            f" = {_source(scope, x.fieldType, fromMaybe(_AST.Null(), _default_of(x)))}"  #460 (line in Coconut source)
            if i >=  #461 (line in Coconut source)
            _coconut_where_first_0 else "")  #462 (line in Coconut source)
        for i, x in enumerate(_coconut_where_ordered_0)]  #464 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parameters)  #451 (line in Coconut source)


def _of_directive(scope: _Scope, directive: DirectiveDefinition) -> Definition:  #482 (line in Coconut source)
    _coconut_where_own_4 = _own(directive.directiveDefinitionName)  #498 (line in Coconut source)


    return ([_coconut_where_own_4,], _decorated([  #483 (line in Coconut source)
            *_described(directive.directiveDefinitionDescription),  #485 (line in Coconut source)
            *_field_uses(scope, directive.directiveDefinitionArgs.values())],  #486 (line in Coconut source)
        "\n".join([  #488 (line in Coconut source)
            "data " + declared(_coconut_where_own_4)  #489 (line in Coconut source)
            + listed(_parameters(scope, directive.directiveDefinitionArgs.values()))  #490 (line in Coconut source)
            + " from GQLDirective:",  #491 (line in Coconut source)
            f"    __locations__ = {tupled(map(quotedText, directive.directiveDefinitionLocations))}", *([  #492 (line in Coconut source)
                f"    __typeName__ = {quotedText(directive.directiveDefinitionName)}",] if  #494 (line in Coconut source)
            _coconut_where_own_4 != directive.directiveDefinitionName else [])])))  #495 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_directive)  #482 (line in Coconut source)


def _uses(scope: _Scope, directives: _AST.Directives) -> _coconut.typing.Sequence[str]:  #501 (line in Coconut source)
    return [("Deprecated(" + ", ".join(  #503 (line in Coconut source)
                [f'Just({_source(scope, TypeRef("String"), _coconut_comp_x.argumentValue)})'  #504 (line in Coconut source)
                for _coconut_comp_x in directive.directiveArgs.values()]  #505 (line in Coconut source)
            ) + ")"  #506 (line in Coconut source)
            if name == "deprecated"  #507 (line in Coconut source)
            else _made(  #508 (line in Coconut source)
                scope,  #509 (line in Coconut source)
                _own(name),  #510 (line in Coconut source)
                scope.directives[name].directiveDefinitionArgs,  #511 (line in Coconut source)
                {key: x.argumentValue for key, x in directive.directiveArgs.items()}))  #512 (line in Coconut source)
        for name, directive in directives.items()  #515 (line in Coconut source)
        if name == "deprecated" or name in scope.directives]  #516 (line in Coconut source)


# Values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uses)  #501 (line in Coconut source)


def _made(  #523 (line in Coconut source)
    scope: _Scope,  #524 (line in Coconut source)
    own: str,  #525 (line in Coconut source)
    fields: FieldsDefinition,  #526 (line in Coconut source)
    values: T.Mapping[str, Value]  #527 (line in Coconut source)
    ) -> str:  #528 (line in Coconut source)
    return f"{own}({', '.join([f'{safe_name(name)}={_source(scope, fields[name].fieldType, x)}' for name, x in values.items()])})"  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #523 (line in Coconut source)


if TYPE_CHECKING:  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    def _source(scope: _Scope, ref: TypeRef, value: Value) -> str:  #534 (line in Coconut source)
        """The source of a value of some type."""  #534 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _AST.Null, '_AST.Null', 0)  # type: _coconut_matched_fields  #537 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TypeRef, 'TypeRef', 2)  # type: _coconut_matched_fields  #538 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TypeList, 'TypeList', 2)  # type: _coconut_matched_fields  #538 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TypeRef, 'TypeRef', 2)  # type: _coconut_matched_fields  #542 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _AST.Enum, '_AST.Enum', 1)  # type: _coconut_matched_fields  #542 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TypeRef, 'TypeRef', 2)  # type: _coconut_matched_fields  #544 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _AST.Object, '_AST.Object', 1)  # type: _coconut_matched_fields  #544 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, TypeRef, 'TypeRef', 2)  # type: _coconut_matched_fields  #546 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _AST.Scalar, '_AST.Scalar', 1)  # type: _coconut_matched_fields  #546 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_AST.Null, _coconut.typing.cast(_AST.Null, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #537 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_0):  #537 (line in Coconut source)
            return "None"  #537 (line in Coconut source)
        if _coconut.isinstance(ref, TypeRef) and _coconut.bool():  #538 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRef)(ref))[1]  #538 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, TypeList)  #538 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRef)(ref))[0]  #538 (line in Coconut source)
            elem = _coconut.data_fields_tuple(_coconut.fields_of(TypeList)(_coconut_case_item_0))[0]  #538 (line in Coconut source)
            return tupled(  #538 (line in Coconut source)
                (_source(scope, TypeRef(_coconut_case_name_0, elem), x)  #539 (line in Coconut source)
                for x in (value.items if (isinstance)(value, _AST.List) else [value,])))  #540 (line in Coconut source)
        if _coconut.isinstance(ref, TypeRef) and _coconut.isinstance(value, _AST.Enum):  #542 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRef)(ref))[0]  #542 (line in Coconut source)
            _coconut_case_value_0 = _coconut.data_fields_tuple(_coconut.fields_of(_AST.Enum)(value))[0]  #542 (line in Coconut source)
            if _coconut_case_name_1 in scope.types:  #542 (line in Coconut source)
                return _constructor(scope, scope.types[_coconut_case_name_1], _coconut_case_value_0) + "()"  #543 (line in Coconut source)
        if _coconut.isinstance(ref, TypeRef) and _coconut.isinstance(value, _AST.Object):  #544 (line in Coconut source)
            _coconut_case_name_2 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRef)(ref))[0]  #544 (line in Coconut source)
            fields = _coconut.data_fields_tuple(_coconut.fields_of(_AST.Object)(value))[0]  #544 (line in Coconut source)
            if _coconut_case_name_2 in scope.types:  #544 (line in Coconut source)
                return _made(scope, _own(_coconut_case_name_2), _fields_of(scope.types[_coconut_case_name_2]), fields)  #545 (line in Coconut source)
        if _coconut.isinstance(ref, TypeRef) and _coconut.isinstance(value, _AST.Scalar):  #546 (line in Coconut source)
            _coconut_case_name_3 = _coconut_sentinel  #546 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(_AST.Scalar)(value))[0]  #546 (line in Coconut source)
            _coconut_where_literal_0 = longText(_coconut_case_x_0) if (_coconut.isinstance)(_coconut_case_x_0, str) else repr(_coconut_case_x_0)  #551 (line in Coconut source)
            return (f"{_shown(scope, _coconut_case_name_3)}({_coconut_where_literal_0})" if _coconut_case_name_3 in scope.types or _coconut_case_name_3 == "ID"  #547 (line in Coconut source)
                else _coconut_where_literal_0 if _coconut_case_name_3 in _scalars  #548 (line in Coconut source)
                else f"{_shown(scope, _coconut_case_name_3)}.__decodeScalar__({_coconut_where_literal_0}).x")  #549 (line in Coconut source)

        _coconut_case_ref_0 = _coconut_sentinel  #552 (line in Coconut source)
        return error(f"a default isn't a {_coconut_case_ref_0.typeConName}")  #552 (line in Coconut source)


else:  #534 (line in Coconut source)
    @_coconut_tco  #534 (line in Coconut source)
    @_coconut_match_params('0 scope, ref, value', {"scope": '_Scope', "ref": 'TypeRef', "value": 'Value', "return": 'str'})  #534 (line in Coconut source)
    def _source(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #534 (line in Coconut source)
        """The source of a value of some type."""  #534 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #534 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #534 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #534 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #534 (line in Coconut source)
        if not TYPE_CHECKING:  #534 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_sentinel  #534 (line in Coconut source)
        if not _coconut_match_check_0:  #537 (line in Coconut source)
            if _coconut_match_args_len == 3:  #537 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #537 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_13, _AST.Null):  #537 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _AST.Null, '_AST.Null', 0)  # type: _coconut_matched_fields  #537 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #537 (line in Coconut source)
                        if not _coconut_match_kwargs:  #537 (line in Coconut source)
                            _coconut_match_check_0 = True  #537 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #537 (line in Coconut source)
                        _coconut_match_check_0 = None  #537 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, _AST.Null, '_AST.Null', 0, ())  #537 (line in Coconut source)
            if _coconut_match_check_0:  #537 (line in Coconut source)

                return "None"  #537 (line in Coconut source)

        if not _coconut_match_check_0:  #538 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #538 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("scope" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("value" in _coconut_match_kwargs)):  #538 (line in Coconut source)
                _coconut_match_set_name_scope = _coconut_match_args[0]  #538 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #538 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("value")  #538 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, TypeRef if TYPE_CHECKING or _coconut_type(TypeRef) is _coconut_type else _coconut_checkable(TypeRef)):  #538 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_15, TypeRef, 'TypeRef', 2)  # type: _coconut_matched_fields  #538 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_16  #538 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #538 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_12[0]  #538 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_12[1]  #538 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_17, TypeList if TYPE_CHECKING or _coconut_type(TypeList) is _coconut_type else _coconut_checkable(TypeList)):  #538 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, TypeList, 'TypeList', 2)  # type: _coconut_matched_fields  #538 (line in Coconut source)
                            if _coconut_match_temp_18 is not None:  #538 (line in Coconut source)
                                _coconut_match_set_name_elem = _coconut_match_temp_18[0]  #538 (line in Coconut source)
                                if not _coconut_match_kwargs:  #538 (line in Coconut source)
                                    _coconut_match_check_0 = True  #538 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #538 (line in Coconut source)
                                _coconut_match_check_0 = None  #538 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_17, TypeList, 'TypeList', 2, ())  #538 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #538 (line in Coconut source)
                        _coconut_match_check_0 = None  #538 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, TypeRef, 'TypeRef', 2, ())  #538 (line in Coconut source)
            if _coconut_match_check_0:  #538 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #538 (line in Coconut source)
                name = _coconut_match_set_name_name  #538 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #538 (line in Coconut source)
                value = _coconut_match_set_name_value  #538 (line in Coconut source)

                return _coconut_tail_call_of(tupled)(  #538 (line in Coconut source)
                    (_source(scope, TypeRef(name, elem), x)  #539 (line in Coconut source)
                    for x in (value.items if (isinstance)(value, _AST.List) else [value,])))  #540 (line in Coconut source)

        if not _coconut_match_check_0:  #542 (line in Coconut source)
            if not TYPE_CHECKING:  #542 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], TypeRef if TYPE_CHECKING or _coconut_type(TypeRef) is _coconut_type else _coconut_checkable(TypeRef))) if _coconut_match_args_len == 3 else False  #542 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #542 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #542 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("scope" not in _coconut_match_kwargs):  #542 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_args[0]  #542 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #542 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[2]  #542 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_19, TypeRef if TYPE_CHECKING or _coconut_type(TypeRef) is _coconut_type else _coconut_checkable(TypeRef)))) and (_coconut_isinstance(_coconut_match_temp_20, _AST.Enum)):  #542 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, TypeRef, 'TypeRef', 2) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_match_temp_19 else _coconut_match_temp_19  # type: _coconut_matched_fields  #542 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, _AST.Enum, '_AST.Enum', 1)  # type: _coconut_matched_fields  #542 (line in Coconut source)
                        if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #542 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_21[0]  #542 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_22[0]  #542 (line in Coconut source)
                            if not _coconut_match_kwargs:  #542 (line in Coconut source)
                                _coconut_match_check_0 = True  #542 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #542 (line in Coconut source)
                            _coconut_match_check_0 = None  #542 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, TypeRef, 'TypeRef', 2, ())  #542 (line in Coconut source)
                if _coconut_match_check_0:  #542 (line in Coconut source)
                    scope = _coconut_match_set_name_scope  #542 (line in Coconut source)
                    name = _coconut_match_set_name_name  #542 (line in Coconut source)
                    value = _coconut_match_set_name_value  #542 (line in Coconut source)
                    if name in scope.types:  #542 (line in Coconut source)

                        return _constructor(scope, scope.types[name], value) + "()"  #543 (line in Coconut source)
                    else:  #542 (line in Coconut source)
                        _coconut_match_check_0 = False  #542 (line in Coconut source)
                        if not TYPE_CHECKING:  #542 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], TypeRef if TYPE_CHECKING or _coconut_type(TypeRef) is _coconut_type else _coconut_checkable(TypeRef))) if _coconut_match_args_len == 3 else False  #542 (line in Coconut source)

        if not _coconut_match_check_0:  #544 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #544 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #544 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("scope" not in _coconut_match_kwargs):  #544 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_args[0]  #544 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #544 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2]  #544 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_23, TypeRef if TYPE_CHECKING or _coconut_type(TypeRef) is _coconut_type else _coconut_checkable(TypeRef)))) and (_coconut_isinstance(_coconut_match_temp_24, _AST.Object)):  #544 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, TypeRef, 'TypeRef', 2) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_match_temp_23 else _coconut_match_temp_23  # type: _coconut_matched_fields  #544 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, _AST.Object, '_AST.Object', 1)  # type: _coconut_matched_fields  #544 (line in Coconut source)
                        if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_26 is not None):  #544 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_25[0]  #544 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_26[0]  #544 (line in Coconut source)
                            if not _coconut_match_kwargs:  #544 (line in Coconut source)
                                _coconut_match_check_0 = True  #544 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #544 (line in Coconut source)
                            _coconut_match_check_0 = None  #544 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_23, TypeRef, 'TypeRef', 2, ())  #544 (line in Coconut source)
                if _coconut_match_check_0:  #544 (line in Coconut source)
                    scope = _coconut_match_set_name_scope  #544 (line in Coconut source)
                    name = _coconut_match_set_name_name  #544 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #544 (line in Coconut source)
                    if name in scope.types:  #544 (line in Coconut source)

                        return _coconut_tail_call_of(_made)(scope, _own(name), _fields_of(scope.types[name]), fields)  #545 (line in Coconut source)
                    else:  #544 (line in Coconut source)
                        _coconut_match_check_0 = False  #544 (line in Coconut source)
                        if not TYPE_CHECKING:  #544 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], TypeRef if TYPE_CHECKING or _coconut_type(TypeRef) is _coconut_type else _coconut_checkable(TypeRef))) if _coconut_match_args_len == 3 else False  #544 (line in Coconut source)

        if not _coconut_match_check_0:  #546 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #546 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #546 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("scope" not in _coconut_match_kwargs):  #546 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_args[0]  #546 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1]  #546 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2]  #546 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_27, TypeRef if TYPE_CHECKING or _coconut_type(TypeRef) is _coconut_type else _coconut_checkable(TypeRef)))) and (_coconut_isinstance(_coconut_match_temp_28, _AST.Scalar)):  #546 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, TypeRef, 'TypeRef', 2) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_match_temp_27 else _coconut_match_temp_27  # type: _coconut_matched_fields  #546 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, _AST.Scalar, '_AST.Scalar', 1)  # type: _coconut_matched_fields  #546 (line in Coconut source)
                        if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #546 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_29[0]  #546 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_30[0]  #546 (line in Coconut source)
                            if not _coconut_match_kwargs:  #546 (line in Coconut source)
                                _coconut_match_check_0 = True  #546 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #546 (line in Coconut source)
                            _coconut_match_check_0 = None  #546 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_27, TypeRef, 'TypeRef', 2, ())  #546 (line in Coconut source)
                if _coconut_match_check_0:  #546 (line in Coconut source)
                    scope = _coconut_match_set_name_scope  #546 (line in Coconut source)
                    name = _coconut_match_set_name_name  #546 (line in Coconut source)
                    x = _coconut_match_set_name_x  #546 (line in Coconut source)

                    _coconut_where_literal_0 = longText(x) if (_coconut.isinstance)(x, str) else repr(x)  #551 (line in Coconut source)
                    return (f"{_shown(scope, name)}({_coconut_where_literal_0})" if name in scope.types or name == "ID"  #547 (line in Coconut source)
                        else _coconut_where_literal_0 if name in _scalars  #548 (line in Coconut source)
                        else f"{_shown(scope, name)}.__decodeScalar__({_coconut_where_literal_0}).x")  #549 (line in Coconut source)


        if not _coconut_match_check_0:  #552 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #552 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("ref" not in _coconut_match_kwargs):  #552 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_args[1]  #552 (line in Coconut source)
                if not _coconut_match_kwargs:  #552 (line in Coconut source)
                    _coconut_match_check_0 = True  #552 (line in Coconut source)
            if _coconut_match_check_0:  #552 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #552 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"a default isn't a {ref.typeConName}")  #552 (line in Coconut source)



        if not _coconut_match_check_0:  #534 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _source', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #534 (line in Coconut source)




__all__ = ["printDocument", "generateDocument"]  #555 (line in Coconut source)
