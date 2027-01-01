#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x45bb73a5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_morpheus.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Data.Morpheus: the examples of Haskell's own tests, for queries and schemas,
and for an API whose types Data.Morpheus.Document has written."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import json  #4 (line in Coconut source)
import sys  #5 (line in Coconut source)
from types import ModuleType  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import Fail  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.Aeson import encode  #15 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #15 (line in Coconut source)
from prelude.Data.Morpheus import deriveApp  #16 (line in Coconut source)
from prelude.Data.Morpheus import httpPlayground  #16 (line in Coconut source)
from prelude.Data.Morpheus import printSchema  #16 (line in Coconut source)
from prelude.Data.Morpheus import runApp  #16 (line in Coconut source)
from prelude.Data.Morpheus.Core import defaultConfig  #19 (line in Coconut source)
from prelude.Data.Morpheus.Core import parseRequest  #19 (line in Coconut source)
from prelude.Data.Morpheus.Core import parseRequestWith  #19 (line in Coconut source)
from prelude.Data.Morpheus.Core import parseSchema  #19 (line in Coconut source)
from prelude.Data.Morpheus.Core import render  #19 (line in Coconut source)
from prelude.Data.Morpheus.Document import generateDocument  #22 (line in Coconut source)
from prelude.Data.Morpheus.Document import printDocument  #22 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Failure  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #23 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #23 (line in Coconut source)
from prelude.Data.Morpheus.Types import GQLRequest  #24 (line in Coconut source)
from prelude.Data.Morpheus.Types import RootResolver  #24 (line in Coconut source)
from prelude.Data.Morpheus.Types import ResolveType  #24 (line in Coconut source)
from prelude.Data.Morpheus.Types import ScalarValue  #24 (line in Coconut source)
from prelude.Data.Morpheus.Types import defaultRootResolver  #24 (line in Coconut source)
from prelude.Data.Morpheus.Types import liftEither  #24 (line in Coconut source)
from prelude.Data.Morpheus.Types import subscribe  #24 (line in Coconut source)
from prelude.tests.helpers import compiled  #28 (line in Coconut source)
from prelude.tests.morpheus_examples import CORE  #29 (line in Coconut source)
from prelude.tests.morpheus_examples import DEFAULTS  #29 (line in Coconut source)
from prelude.tests.morpheus_examples import HOLISTIC  #29 (line in Coconut source)
from prelude.tests.morpheus_examples import RENDERING  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def request(query: str, variables: str) -> GQLRequest:  #32 (line in Coconut source)
    return _coconut_tail_call_of(GQLRequest)(  #33 (line in Coconut source)
        query,  #34 (line in Coconut source)
        variables=nothing if variables == "" else Just(toJSON(json.loads(variables))))  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #32 (line in Coconut source)


def ids(examples: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Sequence[str]:  #39 (line in Coconut source)
    return [x[0] for x in examples]  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ids)  #39 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def outcome(found: GQLResult[T.Any]) -> T.Any:  #42 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Success, 2)[0] or Success) or _coconut.isinstance(found, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #42 (line in Coconut source)
                pass  #42 (line in Coconut source)
            else:  #42 (line in Coconut source)
                _coconut.match_must_be_total(found)  #42 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Success, 'Success', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
        if _coconut.isinstance(found, Success):  #44 (line in Coconut source)
            return "OK"  #44 (line in Coconut source)
        if _coconut.isinstance(found, Failure):  #45 (line in Coconut source)
            errors = _coconut.data_fields_tuple(_coconut.fields_of(Failure)(found))[0]  #45 (line in Coconut source)
            return json.loads(encode(list(errors)))  #45 (line in Coconut source)


        raise _coconut.NotImplementedError  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'GQLResult[T.Any]', "return": 'T.Any'})  #42 (line in Coconut source)
    def outcome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Success, 'Success', 2)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #44 (line in Coconut source)
                        _coconut_match_check_0 = None  #44 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Success, 'Success', 2, ())  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)

                return "OK"  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #45 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_3[0]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #45 (line in Coconut source)
                        _coconut_match_check_0 = None  #45 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Failure, 'Failure', 1, ())  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #45 (line in Coconut source)

                return _coconut_tail_call_of(json.loads)(encode(list(errors)))  #45 (line in Coconut source)



        if not _coconut_match_check_0:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def outcome', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #42 (line in Coconut source)




@pytest.mark.parametrize("name, schema, query, variables, expected", CORE, ids=ids(CORE))  #48 (line in Coconut source)
@_coconut_lazy_annotated  #49 (line in Coconut source)
def test_core(name, schema, query, variables, expected) -> None:  #49 (line in Coconut source)
    found = (  #50 (line in Coconut source)
        parseSchema(schema.encode("utf-8")) if query == ""  #51 (line in Coconut source)
        else parseRequest(request(query, variables)) if schema == ""  #52 (line in Coconut source)
        else parseSchema(schema.encode("utf-8")).__bind__(  #53 (line in Coconut source)
            lambda s: parseRequestWith(defaultConfig, s, request(query, variables))))  #54 (line in Coconut source)
    assert outcome(found) == json.loads(expected)  #57 (line in Coconut source)



@pytest.mark.parametrize(  #60 (line in Coconut source)
    "name, schema, query, variables, expected", RENDERING, ids=ids(RENDERING))  #61 (line in Coconut source)
@_coconut_lazy_annotated  #63 (line in Coconut source)
def test_rendering(name, schema, query, variables, expected) -> None:  #63 (line in Coconut source)
    found = parseSchema(schema.encode("utf-8")).__bind__(  #64 (line in Coconut source)
        lambda s: parseRequestWith(defaultConfig, s, request(query, variables)))  #65 (line in Coconut source)
    assert found.__fmap__(render) == Success(expected)  #67 (line in Coconut source)


# An API from a schema:



SCHEMA = '''
"""
type Description: TestEnum

some random enums for test
"""
enum TestEnum {
  """
  enumValue Description: EnumA
  """
  EnumA
  EnumB @deprecated(reason: "test deprecation enumValue")
  """
  enumValue Description: EnumC
  """
  EnumC @deprecated
}

enum CollidingEnum {
  """
  enumValue Description: EnumA
  """
  EnumA
  EnumB @deprecated(reason: "test deprecation enumValue")
  """
  enumValue Description: EnumC
  """
  EnumC @deprecated
}

input NestedInputObject {
  fieldTestID: ID!
}

input TestInputObject {
  fieldTestScalar: TestScalar!
  fieldNestedInputObject: [NestedInputObject]!
}

"""
type Description: Coordinates

some random text
"""
input Coordinates {
  """
  inputValue Description: latitude
  """
  latitude: TestScalar!
  """
  inputValue Description: longitude
  some random inputValue details
  """
  longitude: Int!
}

"""
type Description:

  Address
"""
type Address {
  """
  field Description: city
  """
  city: String! @deprecated(reason: "test deprecation field with reason")
  street(
    """
    argument Description: inputObject
    """
    argInputObject: TestInputObject!
    argMaybeString: String
  ): [[[[String!]!]!]] @deprecated
  houseNumber: Int!
}

"""
type Description: TestUnion

some random text for union type
"""
union TestUnion = User | Address

interface Person {
  name: String
}

"""
User

MultilineDescription

Test
"""
type User implements Person {
  """
  field description: name
  """
  name: String!
  """
  field description: email
  """
  email: String!
  address(coordinates: Coordinates!, comment: String): Address!
  office(zipCode: [Int!], cityID: TestEnum!): Address!
  friend: User
}

type Query {
  user: User!
  testUnion: TestUnion
  person: Person!
  testEnum(enum: CollidingEnum!): [CollidingEnum!]!
}

type Mutation {
  createUser(userID: String!, userName: String): User!
}

type Subscription {
  newUser: User!
  newAddress: Address!
}
'''  #196 (line in Coconut source)

EXTENSION = """
type ExtQuery { fail1: String! fail2: Int! type(in: TypeInput!): String! }
input TypeInput { data: String! }
"""  #201 (line in Coconut source)

INPUTS = """
enum TestEnum { EnumA EnumB EnumC }

input InputSimple {
  fieldWithDefault: ID! = "value from fieldWithDefault"
  simpleField: TestEnum
}

input InputCompound {
  inputField2: String! = "value from inputField2"
  inputField3: [InputSimple]! = [
    { fieldWithDefault: "value2 from inputField3", simpleField: EnumA }
    { simpleField: EnumA }
  ]
  inputField4: [InputSimple]! = [{ simpleField: EnumB }]
}

type User {
  inputs(
    inputCompound: InputCompound! = { inputField2: "value from argument inputCompound" }
    input: InputSimple
    comment: String = "test string"
  ): String!
}

type Query {
  user: User
  testSimple(i1: InputSimple, i2: String = "test string"): String!
}
"""  #232 (line in Coconut source)

RENDERED = """directive @TestDirective(name: String!, enum: TestEnum) on INPUT_OBJECT | OBJECT

scalar TestScalar

enum TestEnum @TestDirective(name: "SomeName") {
  EnumA
  EnumB @TestDirective(name: "SomeName")
  EnumC
}

enum _TestUnderscoredType {
  _TestUnderscoredType
}

enum testCharCases {
  lowerCaseA
  UpperCaseB
  _underscoredC
}

input Coordinates @TestDirective(name: "SomeName") {
  latitude: TestScalar!
  longitude: Int! = 4 @TestDirective(name: "SomeName")
}

type Address {
  street: [[[[String!]!]!]]
  score: Float! @TestDirective(name: "SomeName")
}

type User {
  type: String!
  address(coordinates: Coordinates!, type: String): Int!
  friend(id: ID!, cityID: TestEnum): User!
  CharCases: testCharCases
  _underscored: _TestUnderscoredType
}

union TestUnion @TestDirective(name: "SomeName") = User | Address

type MyQuery {
  user: User!
  testUnion: TestUnion
}

type MyMutation {
  newUser: User!
}

schema {
  query: MyQuery
  mutation: MyMutation
}
"""  #287 (line in Coconut source)


class TestScalar(_coconut.NamedTuple("TestScalar", [("x", 'int'), ("y", 'int')])):  #290 (line in Coconut source)
    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ('x', 'y')  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        x: int  #290 (line in Coconut source)
        y: int  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)
    __test__ = False  #291 (line in Coconut source)

    def __encodeScalar__(self) -> ScalarValue:  #293 (line in Coconut source)
        return self.x * 100 + self.y  #293 (line in Coconut source)


    @staticmethod  #295 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def __decodeScalar__(_x: ScalarValue) -> T.Any:  #296 (line in Coconut source)
        return _coconut_tail_call_of(Right)(TestScalar(1, 0))  #296 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #296 (line in Coconut source)

SCALARS = {"TestScalar": "morpheus_scalars.TestScalar"}  #299 (line in Coconut source)


def made(monkeypatch: T.Any, name: str, schema: str, **options: T.Any) -> T.Any:  #302 (line in Coconut source)
    """What the module that's written for a schema defines."""  #303 (line in Coconut source)
    types = ModuleType("morpheus_scalars")  #304 (line in Coconut source)
    vars(types).update(TestScalar=TestScalar)  #305 (line in Coconut source)
    monkeypatch.setitem(sys.modules, "morpheus_scalars", types)  #306 (line in Coconut source)
    found = printDocument(schema.encode("utf-8"), **options)  #307 (line in Coconut source)
    assert (isinstance)(found, Success)  #308 (line in Coconut source)
    compiled(monkeypatch, found.result, name)  #309 (line in Coconut source)
    return sys.modules[name]  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(made)  #302 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def holistic(monkeypatch: T.Any) -> T.Any:  #313 (line in Coconut source)
    _coconut_where_m_0 = made(monkeypatch, "holistic", SCHEMA, namespace=True, scalars=SCALARS)  #315 (line in Coconut source)
    _coconut_where_x_0 = made(monkeypatch, "extension", EXTENSION)  #316 (line in Coconut source)
    _coconut_where_address_0 = lambda _: pure(_coconut_where_m_0.Address(pure(""), const(pure(None)), pure(0)))  #317 (line in Coconut source)
    _coconut_where_called_0 = lambda name: _coconut_where_m_0.User(pure(name), pure(""), _coconut_where_address_0, _coconut_where_address_0, pure(None))  #318 (line in Coconut source)
    _coconut_where_root_0 = RootResolver(  #319 (line in Coconut source)
        _coconut_where_m_0.Query(  #320 (line in Coconut source)
            pure(_coconut_where_called_0("testName")),  #321 (line in Coconut source)
            pure(_coconut_where_m_0.TestUnionUser(_coconut_where_called_0("testName"))),  #322 (line in Coconut source)
            pure(ResolveType(_coconut_where_called_0("test Person Name"))),  #323 (line in Coconut source)
            lambda args: pure([args.enum, _coconut_where_m_0.CollidingEnumEnumA()])),  #324 (line in Coconut source)
        _coconut_where_m_0.Mutation(const(pure(_coconut_where_called_0("testName")))),  #326 (line in Coconut source)
        _coconut_where_m_0.Subscription(  #327 (line in Coconut source)
            subscribe("channel", pure(const(pure(_coconut_where_called_0("testName"))))),  #328 (line in Coconut source)
            subscribe("channel", pure(_coconut_where_address_0))))  #329 (line in Coconut source)
    _coconut_where_extension_0 = defaultRootResolver._replace(queryResolver=_coconut_where_x_0.ExtQuery(  #332 (line in Coconut source)
        liftEither(IO(lambda: Left("fail with Either"))),  #333 (line in Coconut source)
        Fail("fail with MonadFail"),  #334 (line in Coconut source)
        lambda args: pure(args.in_.data)))  #335 (line in Coconut source)


    return _coconut_tail_call_of(deriveApp(_coconut_where_root_0).__mappend__)(deriveApp(_coconut_where_extension_0))  #314 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(holistic)  #313 (line in Coconut source)


def answers(app: T.Any, examples: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str, str, str])]) -> _coconut.typing.Sequence[T.Any]:  #339 (line in Coconut source)
    """The names, answers, and expected answers of the examples that differ."""  #340 (line in Coconut source)
    return [  #341 (line in Coconut source)
        (name, found, wanted)  #342 (line in Coconut source)
        for name, query, variables, expected in examples  #343 (line in Coconut source)
        for found, wanted in [(  #344 (line in Coconut source)
            json.loads(encode(unIO(runApp(app, request(query, variables))))),  #345 (line in Coconut source)
            json.loads(expected)),]  #346 (line in Coconut source)
        if found != wanted]  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answers)  #339 (line in Coconut source)


def test_holistic(monkeypatch) -> None:  #352 (line in Coconut source)
    assert answers(holistic(monkeypatch), HOLISTIC) == []  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_holistic)  #352 (line in Coconut source)


def test_defaults(monkeypatch) -> None:  #356 (line in Coconut source)
    m = made(monkeypatch, "inputs", INPUTS)  #357 (line in Coconut source)
    app = deriveApp(defaultRootResolver._replace(  #358 (line in Coconut source)
        queryResolver=m.Query(pure(m.User(_coconut_base_compose(show, (pure, 0, False)))), _coconut_base_compose(show, (pure, 0, False)))))  #359 (line in Coconut source)
    assert answers(app, DEFAULTS) == []  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_defaults)  #356 (line in Coconut source)


def test_schemas_of_types(monkeypatch) -> None:  #364 (line in Coconut source)
    m = made(monkeypatch, "rendering", RENDERED, namespace=True, scalars=SCALARS)  #365 (line in Coconut source)
    assert printSchema(RootResolver(m.MyQuery, m.MyMutation)) == RENDERED  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_schemas_of_types)  #364 (line in Coconut source)


WRITTEN = r'''"""Types of a GraphQL API."""

import typing as T

from prelude.base.classes import Monadic
from prelude.base.types import Either, Right
from prelude.Data.Morpheus.Types import (
    Describe,
    ID,
    Rename,
    ScalarValue,
    SubscriptionField,
    TypeGuard,
    directives,
    enumDirective,
)


@directives(Describe("what has happened"))
data Event(value: ScalarValue):
    def __encodeScalar__(self) -> ScalarValue = self.value

    @staticmethod
    def __decodeScalar__(x: ScalarValue) -> Either[str, Event] = Right(Event(x))


data Node(id: Monadic[ID])


union NodeTypes:
    data NodeTypesA(x: A)
    data NodeTypesB(x: B)


data A(id: Monadic[ID], from_: Monadic[Event])


data B(id: Monadic[ID])


@directives(Rename("None"), enumDirective("None__", Rename("None")))
union None_:
    data None__
    data Other


data Range(
    to: int,
    from_: int? = 1,
    by: float[]? = (2.5,),
    when: Event? = Event("now"),
)


data QueryNodesArgs(range: Range? = None)


data Query(
    nodes: QueryNodesArgs -> Monadic[(TypeGuard[Node, NodeTypes]?)[]],
    last: Monadic[None_?],
)


data SubscriptionNodeArgs(id: ID)


data Subscription(
    node: SubscriptionNodeArgs -> SubscriptionField[T.Any, Monadic[TypeGuard[Node, NodeTypes]]],
)
'''  #438 (line in Coconut source)

NODES = b'''
"what has happened"
scalar Event
interface Node { id: ID! }
type A implements Node { id: ID! from: Event! }
type B implements Node { id: ID! }
enum None { None Other }
input Range { from: Int = 1, to: Int!, by: [Float!] = 2.5, when: Event = "now" }
type Query { nodes(range: Range): [Node]! last: None }
type Subscription { node(id: ID!): Node! }
'''  #450 (line in Coconut source)


def test_written_types(monkeypatch, tmp_path) -> None:  #453 (line in Coconut source)
    (tmp_path / "a.gql").write_bytes(NODES)  #454 (line in Coconut source)
    unIO(generateDocument(str(tmp_path / "a.gql"), str(tmp_path / "a.coco")))  #455 (line in Coconut source)
    written = (tmp_path / "a.coco").read_text(encoding="utf-8")  #456 (line in Coconut source)
    assert written == WRITTEN, TYPE_CHECKING or _coconut_assert_msg('written == WRITTEN', 'written', written, 'WRITTEN', WRITTEN)  #457 (line in Coconut source)
    made = compiled(monkeypatch, written)  #458 (line in Coconut source)
    # its schema is the same, apart from the order of what has to be given
    shown = printSchema(defaultRootResolver._replace(  #460 (line in Coconut source)
        queryResolver=made["Query"], subscriptionResolver=made["Subscription"]))  #461 (line in Coconut source)
    assert "input Range {\n  to: Int!\n  from: Int = 1\n  by: [Float!] = [2.5]" in shown, TYPE_CHECKING or _coconut_assert_msg('"input Range {\\n  to: Int!\\n  from: Int = 1\\n  by: [Float!] = [2.5]" in shown', 'shown', shown)  #463 (line in Coconut source)
    assert (  #464 (line in Coconut source)
        "  node(id: ID!): Node!" in shown and "enum None {\n  None\n  Other\n}" in shown)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_written_types)  #453 (line in Coconut source)


def test_problems_with_documents() -> None:  #469 (line in Coconut source)
    def problem(text: str) -> str:  #470 (line in Coconut source)
        _coconut_case_match_to_0 = printDocument(text.encode("utf-8"))  #471 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #472 (line in Coconut source)
        if TYPE_CHECKING:  #472 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #472 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #472 (line in Coconut source)
            errors = _coconut.unmatched  #472 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #472 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #472 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #472 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_4[0]  #472 (line in Coconut source)
                _coconut_case_match_check_0 = True  #472 (line in Coconut source)
        if _coconut_case_match_check_0:  #472 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #472 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #472 (line in Coconut source)
            return errors[0].message  #472 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #473 (line in Coconut source)
            if TYPE_CHECKING:  #473 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #473 (line in Coconut source)
                _coconut_match_set_name_written = _coconut.unmatched  #473 (line in Coconut source)
                written = _coconut.unmatched  #473 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #473 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 2)  # type: _coconut_matched_fields  #473 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #473 (line in Coconut source)
                    _coconut_match_set_name_written = _coconut_match_temp_5[0]  #473 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #473 (line in Coconut source)
            if _coconut_case_match_check_0:  #473 (line in Coconut source)
                written = _coconut_match_set_name_written  #473 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #473 (line in Coconut source)
                return written  #473 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #471 (line in Coconut source)
            if TYPE_CHECKING:  #471 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #471 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Failure, 1)[0] or Failure) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Success, 2)[0] or Success):  #471 (line in Coconut source)
                    _coconut.match_already_handled()  #471 (line in Coconut source)
                else:  #471 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #471 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #471 (line in Coconut source)

        raise _coconut_MatchError('match printDocument(text.encode("utf-8")):', _coconut_case_match_to_0)  #471 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"str": lambda: str})  #470 (line in Coconut source)


    assert (  #475 (line in Coconut source)
        problem("type Query { a: A }")  #476 (line in Coconut source)
        == "the type A isn't defined, and not one of the scalars")  #477 (line in Coconut source)
    assert problem("enum A { X } enum B { X }") == (  #479 (line in Coconut source)
        "there are a few types or constructors with the name X")  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_problems_with_documents)  #469 (line in Coconut source)


def test_playground() -> None:  #484 (line in Coconut source)
    assert (  #485 (line in Coconut source)
        httpPlayground.startswith(b"<!doctype html>") and b"graphiql" in httpPlayground)  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_playground)  #484 (line in Coconut source)
