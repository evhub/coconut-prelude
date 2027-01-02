#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6f9fed25

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/morpheus_examples.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What GraphQL servers are asked, and what they answer, from the tests of Haskell's morpheus-graphql packages.

A few answers show values as Coconut has them, or say "type" rather than "Haskell type".
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

FULL_TYPE: str = """fragment FullType on __Type {
  kind
  name
  fields(includeDeprecated: true) {
    name
    args {
      ...InputValue
    }
    type {
      ...TypeRef
    }
    isDeprecated
    deprecationReason
  }
  inputFields {
    ...InputValue
  }
  interfaces {
    ...TypeRef
  }
  enumValues(includeDeprecated: true) {
    name
    isDeprecated
    deprecationReason
  }
  possibleTypes {
    ...TypeRef
  }
}

fragment InputValue on __InputValue {
  name
  type {
    ...TypeRef
  }
  defaultValue
}

fragment TypeRef on __Type {
  kind
  name
  ofType {
    kind
    name
    ofType {
      kind
      name
      ofType {
        kind
        name
        ofType {
          kind
          name
          ofType {
            kind
            name
            ofType {
              kind
              name
              ofType {
                kind
                name
              }
            }
          }
        }
      }
    }
  }
}"""  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

# each with its name, schema, query, variables (or ""), and response

CORE: T.List[(_coconut.typing.Tuple[str, str, str, str, str])] = [  #82 (line in Coconut source)
    ("query/parsing/selection-set/empty-selection", "", """query {
  field1 {
  }
}
""", "", r'[{"message":"empty selection sets are not supported."}]'),  #87 (line in Coconut source)
    ("query/parsing/selection-set/empty-selection-2", "", """query {
  field1 {
    ... on X {
    }
  }
}
""", "", r'[{"message":"empty selection sets are not supported."}]'),  #94 (line in Coconut source)
    ("query/parsing/selection-set/non-empty-selection", "", """query {
  field1 {
    name
  }
}
""", "", r'"OK"'),  #100 (line in Coconut source)
    ("query/parsing/selection-set/non-empty-selection-2", "", """query {
  field1 {
    ... on X {
      name
    }
  }
}
""", "", r'"OK"'),  #108 (line in Coconut source)
    ("query/validation/__typename/arguments", """type Query {
  field: String
}
""", """query {
  __typename(myArg: 1)
}
""", "", r'[{"message":"Unknown Argument \"myArg\" on Field \"__typename\".","locations":[{"line":2,"column":14}]}]'),  #115 (line in Coconut source)
    ("query/validation/__typename/selection-set", """type Query {
  field: String
}
""", """query {
  __typename {
    someSelection
  }
}
""", "", r'[{"message":"Field \"__typename\" must not have a selection since type \"String\" has no subfields.","locations":[{"line":2,"column":3}]}]'),  #124 (line in Coconut source)
    ("query/validation/__typename/success", """type Query {
  field: String
}
""", """query {
  __typename
}
""", "", r'"OK"'),  #131 (line in Coconut source)
    ("schema/parsing/descriptions/grave-accent", """\"\"\"
A condition to be used against `ActivityLog` object types. All fields are tested
for equality and combined with a logical ‘and.’
\"\"\"
type Query {
  field: Int
}
""", "", "", r'"OK"'),  #139 (line in Coconut source)
    ("schema/parsing/descriptions/ok", """\"\"\"
qw
q
haha52352 "
""

3434
"
\"\"\"
type MyType {
  field: Int
}

\"\"\"
qw
q
haha52352 "
""

""
\"\"\"
type Query {
  name: String
}
""", "", "", r'"OK"'),  #164 (line in Coconut source)
    ("schema/parsing/directive/ok/simple", """directive @MyDirective on FIELD_DEFINITION | OBJECT

type Query {
  name: String
}
""", "", "", r'"OK"'),  #170 (line in Coconut source)
    ("schema/parsing/directive/ok/sophisticated", """directive @DirectiveA on SCALAR

directive @DirectiveB(arg: Int) on FIELD_DEFINITION | INPUT_OBJECT

directive @DirectiveC(arg: MyInput! = {}) on FIELD_DEFINITION | FIELD_DEFINITION

directive @DirectiveD(
  arg: String = "bla"
) on FIELD_DEFINITION | FIELD_DEFINITION

input MyInput {
  field: Int
}

type Query {
  name: String
}
""", "", "", r'"OK"'),  #188 (line in Coconut source)
    ("schema/parsing/schema-definition/fail/dupplicate-field/query", """type Query {
  name: String
}

schema {
  query: Query
  query: Query
  query: Query
}
""", "", "", r'[{"message":"There can Be only One TypeDefinition for schema.\"query\""},{"message":"There can Be only One TypeDefinition for schema.\"query\""},{"message":"There can Be only One TypeDefinition for schema.\"query\""}]'),  #198 (line in Coconut source)
    ("schema/parsing/schema-definition/fail/dupplicate-field/query-mutation-subscription", """type Query {
  name: String
}

type Mutation {
  name: String
}

type Subscription {
  name: String
}

schema {
  query: Query
  query: Query
  mutation: Mutation
  mutation: Mutation
  subscription: Subscription
  subscription: Subscription
  subscription: Subscription
}
""", "", "", r'[{"message":"There can Be only One TypeDefinition for schema.\"mutation\""},{"message":"There can Be only One TypeDefinition for schema.\"mutation\""},{"message":"There can Be only One TypeDefinition for schema.\"query\""},{"message":"There can Be only One TypeDefinition for schema.\"query\""},{"message":"There can Be only One TypeDefinition for schema.\"subscription\""},{"message":"There can Be only One TypeDefinition for schema.\"subscription\""},{"message":"There can Be only One TypeDefinition for schema.\"subscription\""}]'),  #220 (line in Coconut source)
    ("schema/parsing/schema-definition/fail/dupplicate-schema-definition", """type Query {
  name: String
}

schema {
  query: Query
  mutation: Mutation
  subscription: Subscription
}

schema {
  query: Query
  mutation: Mutation
  subscription: Subscription
}

type Mutation {
  name: String
}

type Subscription {
  name: String
}

schema {
  query: Query
  mutation: Mutation
  subscription: Subscription
}
""", "", "", r'[{"message":"There can Be only One SchemaDefinition."},{"message":"There can Be only One SchemaDefinition."},{"message":"There can Be only One SchemaDefinition."}]'),  #250 (line in Coconut source)
    ("schema/parsing/schema-definition/fail/unknown-fields/bla", """type MyType {
  name: String
}

schema {
  query: MyType
  mutation: MyType
  bla: MyType
}
""", "", "", r"""[{"message":"offset=78:\nunexpected 'b'\nexpecting '#', '}', IgnoredTokens, or OperationType\n","locations":[{"line":8,"column":3}]}]"""),  #260 (line in Coconut source)
    ("schema/parsing/schema-definition/fail/unknown-fields/uppercase", """type MyType {
  name: String
}

schema {
  Query: MyType
}
""", "", "", r"""[{"message":"offset=43:\nunexpected 'Q'\nexpecting '#', '}', or OperationType\n","locations":[{"line":6,"column":3}]}]"""),  #268 (line in Coconut source)
    ("schema/parsing/schema-definition/ok/query", """type Query {
  name: String
}

type Mutation {
  name: String
}

schema {
  query: Query
  mutation: Mutation
}
""", "", "", r'"OK"'),  #281 (line in Coconut source)
    ("schema/parsing/schema-definition/ok/query-mutation", """type Query {
  name: String
}

type Mutation {
  name: String
}

schema {
  query: Query
  mutation: Mutation
}
""", "", "", r'"OK"'),  #294 (line in Coconut source)
    ("schema/parsing/schema-definition/ok/query-mutation-subscription", """type Query {
  name: String
}

type Mutation {
  name: String
}

type Subscription {
  name: String
}

schema {
  query: Query
  mutation: Mutation
  subscription: Subscription
}
""", "", "", r'"OK"'),  #312 (line in Coconut source)
    ("schema/validation/default-value/argument/compound-ok", """enum TestEnum {
  EnumA
  EnumB
  EnumC
}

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
    inputCompound: InputCompound! = {
      inputField2: "value from argument inputCompound"
    }
    input: InputSimple
    comment: String = "test string"
    input3: InputSimple!
    i3: Int
  ): String!
}

type Query {
  user: User
}
""", "", "", r'"OK"'),  #348 (line in Coconut source)
    ("schema/validation/default-value/argument/missing-field", """input Input1 {
  field: Int!
}

input Input2 {
  field: Input1!
  field2: Int!
  field3: Int
  field4: Int! = 123
}

input Input3 {
  field: Input2!
}

type Query {
  field(
    i1: Input3 = { field: {} }
    i2: Input3 = {}
    i3: Input3 = { field: { field: {} } }
  ): Int
}
""", "", "", r'[{"message":"Field Query.field(i1:) got invalid default value. in field \"field\": Undefined Field \"field\".","path":["Query","field"]},{"message":"Field Query.field(i1:) got invalid default value. in field \"field\": Undefined Field \"field2\".","path":["Query","field"]},{"message":"Field Query.field(i2:) got invalid default value. Undefined Field \"field\".","path":["Query","field"]},{"message":"Field Query.field(i3:) got invalid default value. in field \"field\": Undefined Field \"field2\".","path":["Query","field"]},{"message":"Field Query.field(i3:) got invalid default value. in field \"field.field\": Undefined Field \"field\".","path":["Query","field"]}]'),  #371 (line in Coconut source)
    ("schema/validation/default-value/argument/unexpected-value", """enum TestEnum {
  EnumA
  EnumB
}

input Input1 {
  field1: ID = 1
  field2: String = "some text"
  field3: TestEnum = EnumB
}

input Input2 {
  field1: Input1
  field2: String
}

type Query {
  field(
    i1: Input2 = { field1: { field2: 1 }, field2: true }
    i2: Input1 = { field1: { field3: 2344 }, field2: 123 }
    i3: TestEnum = EnumBB
    i4: ID = true
    i5: Int = "some text"
  ): Int
}
""", "", "", r'[{"message":"Field Query.field(i1:) got invalid default value. in field \"field1.field2\": Expected type \"String\" found 1."},{"message":"Field Query.field(i1:) got invalid default value. in field \"field2\": Expected type \"String\" found true."},{"message":"Field Query.field(i2:) got invalid default value. in field \"field1\": Expected type \"ID\" found { field3: 2344 }."},{"message":"Field Query.field(i2:) got invalid default value. in field \"field2\": Expected type \"String\" found 123."},{"message":"Field Query.field(i3:) got invalid default value. Expected type \"TestEnum\" found EnumBB."},{"message":"Field Query.field(i4:) got invalid default value. Expected type \"ID\" found true."},{"message":"Field Query.field(i5:) got invalid default value. Expected type \"Int\" found \"some text\"."}]'),  #397 (line in Coconut source)
    ("schema/validation/default-value/argument/unknown-field", """input Input1 {
  field: Int = 123
}

input Input2 {
  field: Input1 = {}
}

input Input3 {
  field: Input2 = {}
}

type Query {
  field(
    i1: Input3 = {
      field: { field2: null, field: { field3: null } }
      field2: null
    }
  ): Int
}
""", "", "", r'[{"message":"Field Query.field(i1:) got invalid default value. Unknown Field \"field2\".","path":["Query","field"]},{"message":"Field Query.field(i1:) got invalid default value. in field \"field\": Unknown Field \"field2\".","path":["Query","field"]},{"message":"Field Query.field(i1:) got invalid default value. in field \"field.field\": Unknown Field \"field3\".","path":["Query","field"]}]'),  #418 (line in Coconut source)
    ("schema/validation/default-value/field/compound-ok", """enum TestEnum {
  EnumA
  EnumB
  EnumC
}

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

type Query {
  field: String!
}
""", "", "", r'"OK"'),  #442 (line in Coconut source)
    ("schema/validation/default-value/field/missing-field", """input Input1 {
  field: Int!
}

input Input2 {
  field: Input1!
  field2: Int!
  field3: Int
  field4: Int! = 123
}

input Input3 {
  field1: Input2! = { field: {} }
}

type Query {
  field: Int
}
""", "", "", r'[{"message":"Field Input3.field1 got invalid default value. Undefined Field \"field2\".","path":["Input3","field1"]},{"message":"Field Input3.field1 got invalid default value. in field \"field\": Undefined Field \"field\".","path":["Input3","field1"]}]'),  #461 (line in Coconut source)
    ("schema/validation/default-value/field/unexpected-value", """enum TestEnum {
  EnumA
  EnumB
  EnumC
}

input Input1 {
  field1: ID! = EnumA
  field2: String! = EnumA
  field3: TestEnum = UnknownEnum
  field4: TestEnum! = 1
  field5: TestEnum = "some text"
}

input Input2 {
  objectField: Input1 = { field1: true, field2: true, field3: true }
  fieldString: String
}

type Query {
  field: Int
}
""", "", "", r'[{"message":"Field Input1.field1 got invalid default value. Expected type \"ID!\" found EnumA."},{"message":"Field Input1.field2 got invalid default value. Expected type \"String!\" found EnumA."},{"message":"Field Input1.field3 got invalid default value. Expected type \"TestEnum\" found UnknownEnum."},{"message":"Field Input1.field4 got invalid default value. Expected type \"TestEnum!\" found 1."},{"message":"Field Input1.field5 got invalid default value. Expected type \"TestEnum\" found \"some text\"."},{"message":"Field Input2.objectField got invalid default value. in field \"field1\": Expected type \"ID!\" found true."},{"message":"Field Input2.objectField got invalid default value. in field \"field2\": Expected type \"String!\" found true."},{"message":"Field Input2.objectField got invalid default value. in field \"field3\": Expected type \"TestEnum\" found true."},{"message":"Field Input2.objectField got invalid default value. in field \"field4\": Expected type \"TestEnum!\" found 1."},{"message":"Field Input2.objectField got invalid default value. in field \"field5\": Expected type \"TestEnum\" found \"some text\"."}]'),  #484 (line in Coconut source)
    ("schema/validation/default-value/field/unknown-field", """input Input1 {
  field: Int
}

input Input2 {
  field: Input1
}

input Input3 {
  field: Input2 = {
    field: { field: null, field2: null, field3: null }
    field2: null
  }
}

type Query {
  field: Int
}
""", "", "", r'[{"message":"Field Input3.field got invalid default value. Unknown Field \"field2\".","path":["Input3","field"]},{"message":"Field Input3.field got invalid default value. in field \"field\": Unknown Field \"field2\".","path":["Input3","field"]},{"message":"Field Input3.field got invalid default value. in field \"field\": Unknown Field \"field3\".","path":["Input3","field"]}]'),  #503 (line in Coconut source)
    ("schema/validation/directive/fail/at-invalid-place", """directive @DirectiveA on INPUT_OBJECT

directive @DirectiveB on SCALAR

directive @DirectiveC on ENUM

directive @DirectiveD on INPUT_FIELD_DEFINITION

scalar MyScalar @DirectiveA

enum TestEnum @DirectiveB {
  EnumA @DirectiveC
  EnumB
}

input Input1 @deprecated {
  field1: ID @include(if: true)
  field2: String
}

type Query @deprecated {
  field(a1: Int @DirectiveD): Int @include(if: true)
}
""", "", "", r'[{"message":"Directive \"DirectiveA\" may not to be used on SCALAR","locations":[{"line":9,"column":17}]},{"message":"Directive \"DirectiveB\" may not to be used on ENUM","locations":[{"line":11,"column":15}]},{"message":"Directive \"DirectiveC\" may not to be used on ENUM_VALUE","locations":[{"line":12,"column":9}]},{"message":"Directive \"deprecated\" may not to be used on INPUT_OBJECT","locations":[{"line":16,"column":14}]},{"message":"Directive \"include\" may not to be used on INPUT_FIELD_DEFINITION","locations":[{"line":17,"column":14}]},{"message":"Directive \"deprecated\" may not to be used on OBJECT","locations":[{"line":21,"column":12}]},{"message":"Directive \"DirectiveD\" may not to be used on ARGUMENT_DEFINITION","locations":[{"line":22,"column":17}]},{"message":"Directive \"include\" may not to be used on FIELD_DEFINITION","locations":[{"line":22,"column":35}]}]'),  #527 (line in Coconut source)
    ("schema/validation/directive/fail/missing-argument", """directive @DirectiveA(a1: String!, a2: Int!) on SCALAR | ENUM | ENUM_VALUE

directive @DirectiveB(a1: Int!) on INPUT_FIELD_DEFINITION | INPUT_OBJECT

directive @DirectiveC(
  arg: MyInput!
) on FIELD_DEFINITION | OBJECT | ARGUMENT_DEFINITION

scalar MyScalar @DirectiveA

enum MyEnum @DirectiveA {
  EnumA @DirectiveA
}

input MyInput @DirectiveB {
  field: String @DirectiveB
}

type MyType @DirectiveC {
  field(a1: Int @DirectiveC): String @DirectiveC
}

type Query {
  name: String
}
""", "", "", r'[{"message":"Directive \"DirectiveA\" argument \"a1\" is required but not provided.","path":["MyScalar"],"locations":[{"line":9,"column":17}]},{"message":"Directive \"DirectiveA\" argument \"a2\" is required but not provided.","path":["MyScalar"],"locations":[{"line":9,"column":17}]},{"message":"Directive \"DirectiveA\" argument \"a1\" is required but not provided.","path":["MyEnum"],"locations":[{"line":11,"column":13}]},{"message":"Directive \"DirectiveA\" argument \"a2\" is required but not provided.","path":["MyEnum"],"locations":[{"line":11,"column":13}]},{"message":"Directive \"DirectiveA\" argument \"a1\" is required but not provided.","path":["MyEnum"],"locations":[{"line":12,"column":9}]},{"message":"Directive \"DirectiveA\" argument \"a2\" is required but not provided.","path":["MyEnum"],"locations":[{"line":12,"column":9}]},{"message":"Directive \"DirectiveB\" argument \"a1\" is required but not provided.","path":["MyInput"],"locations":[{"line":15,"column":15}]},{"message":"Directive \"DirectiveB\" argument \"a1\" is required but not provided.","path":["MyInput","field"],"locations":[{"line":16,"column":17}]},{"message":"Directive \"DirectiveC\" argument \"arg\" is required but not provided.","path":["MyType"],"locations":[{"line":19,"column":13}]},{"message":"Directive \"DirectiveC\" argument \"arg\" is required but not provided.","path":["MyType","field"],"locations":[{"line":20,"column":17}]},{"message":"Directive \"DirectiveC\" argument \"arg\" is required but not provided.","path":["MyType","field"],"locations":[{"line":20,"column":38}]}]'),  #553 (line in Coconut source)
    ("schema/validation/directive/fail/sopthisticated", """directive @DirectiveA(a1: String!) on SCALAR

directive @DirectiveC(arg: Int!) on ARGUMENT_DEFINITION

enum MyEnum {
  EnumA @DirectiveA
}

type MyType @SomeDirective {
  field(a1: Int @DirectiveC(arg: True, someargs: 1)): String @DirectiveC
}

input Input @include {
  field: ID @skip
}

type Query @DirectiveC(arg: "bla") {
  field(a1: Int): Int @skip
}
""", "", "", r'[{"message":"Directive \"DirectiveA\" argument \"a1\" is required but not provided.","path":["MyEnum"],"locations":[{"line":6,"column":9}]},{"message":"Directive \"DirectiveA\" may not to be used on ENUM_VALUE","locations":[{"line":6,"column":9}]},{"message":"Unknown Directive \"SomeDirective\".","path":["MyType"],"locations":[{"line":9,"column":13}]},{"message":"Argument \"arg\" got invalid value. Expected type \"Int!\" found True.","locations":[{"line":10,"column":29}]},{"message":"Unknown Argument \"someargs\" on Directive \"DirectiveC\".","path":["MyType","field"],"locations":[{"line":10,"column":40}]},{"message":"Directive \"DirectiveC\" argument \"arg\" is required but not provided.","path":["MyType","field"],"locations":[{"line":10,"column":62}]},{"message":"Directive \"DirectiveC\" may not to be used on FIELD_DEFINITION","locations":[{"line":10,"column":62}]},{"message":"Directive \"include\" argument \"if\" is required but not provided.","path":["Input"],"locations":[{"line":13,"column":13}]},{"message":"Directive \"include\" may not to be used on INPUT_OBJECT","locations":[{"line":13,"column":13}]},{"message":"Directive \"skip\" argument \"if\" is required but not provided.","path":["Input","field"],"locations":[{"line":14,"column":13}]},{"message":"Directive \"skip\" may not to be used on INPUT_FIELD_DEFINITION","locations":[{"line":14,"column":13}]},{"message":"Directive \"DirectiveC\" may not to be used on OBJECT","locations":[{"line":17,"column":12}]},{"message":"Argument \"arg\" got invalid value. Expected type \"Int!\" found \"bla\".","locations":[{"line":17,"column":24}]},{"message":"Directive \"skip\" argument \"if\" is required but not provided.","path":["Query","field"],"locations":[{"line":18,"column":23}]},{"message":"Directive \"skip\" may not to be used on FIELD_DEFINITION","locations":[{"line":18,"column":23}]}]'),  #573 (line in Coconut source)
    ("schema/validation/directive/fail/unexpected-value", """directive @DirectiveA(a1: Int!) on SCALAR

directive @DirectiveB(a1: MyInput!) on INPUT_FIELD_DEFINITION

input MyInput {
  field: String
}

scalar MyScalar @DirectiveA(a1: 0.1)
scalar MyScalar2 @DirectiveA(a1: "some string")
scalar MyScalar3 @DirectiveA(a1: True)

enum TestEnum {
  EnumA @deprecated(reason: EnumA)
  EnumB @deprecated(reason: 1)
  EnumB @deprecated(reason: Bool)
}

input Input {
  field1: ID @DirectiveB(a1: { field: 2394 })
  field2: String @DirectiveB(a1: ["some deprication"])
}

type Query {
  field: Int
}
""", "", "", r'[{"message":"Argument \"a1\" got invalid value. Expected type \"Int!\" found 0.1.","locations":[{"line":9,"column":29}]},{"message":"Argument \"a1\" got invalid value. Expected type \"Int!\" found \"some string\".","locations":[{"line":10,"column":30}]},{"message":"Argument \"a1\" got invalid value. Expected type \"Int!\" found True.","locations":[{"line":11,"column":30}]},{"message":"Argument \"reason\" got invalid value. Expected type \"String\" found EnumA.","locations":[{"line":14,"column":21}]},{"message":"Argument \"reason\" got invalid value. Expected type \"String\" found 1.","locations":[{"line":15,"column":21}]},{"message":"Argument \"reason\" got invalid value. Expected type \"String\" found Bool.","locations":[{"line":16,"column":21}]},{"message":"Argument \"a1\" got invalid value. in field \"field\": Expected type \"String\" found 2394.","locations":[{"line":20,"column":26}]},{"message":"Argument \"a1\" got invalid value. Expected type \"MyInput!\" found [\"some deprication\"].","locations":[{"line":21,"column":30}]}]'),  #600 (line in Coconut source)
    ("schema/validation/directive/fail/unknown-directive", """scalar MyScalar @DirectveA

enum TestEnum @DirectveB {
  EnumA @DirectveB
  EnumB
}
type A @DirectveC {
  name: String! @DirectveC
}

type B @DirectveC {
  name: String! @DirectveC
}

union MyUnion @DirectveD = A | B

input Input1 @DirectveE {
  field1: ID @DirectveE
  field2: String
}

type Query @DirectveF {
  field(a1: Int @DirectveF): Int @DirectveF
}
""", "", "", r'[{"message":"Unknown Directive \"DirectveA\".","path":["MyScalar"],"locations":[{"line":1,"column":17}]},{"message":"Unknown Directive \"DirectveB\".","path":["TestEnum"],"locations":[{"line":3,"column":15}]},{"message":"Unknown Directive \"DirectveB\".","path":["TestEnum"],"locations":[{"line":4,"column":9}]},{"message":"Unknown Directive \"DirectveC\".","path":["A"],"locations":[{"line":7,"column":8}]},{"message":"Unknown Directive \"DirectveC\".","path":["A","name"],"locations":[{"line":8,"column":17}]},{"message":"Unknown Directive \"DirectveC\".","path":["B"],"locations":[{"line":11,"column":8}]},{"message":"Unknown Directive \"DirectveC\".","path":["B","name"],"locations":[{"line":12,"column":17}]},{"message":"Unknown Directive \"DirectveD\".","path":["MyUnion"],"locations":[{"line":15,"column":15}]},{"message":"Unknown Directive \"DirectveE\".","path":["Input1"],"locations":[{"line":17,"column":14}]},{"message":"Unknown Directive \"DirectveE\".","path":["Input1","field1"],"locations":[{"line":18,"column":14}]},{"message":"Unknown Directive \"DirectveF\".","path":["Query"],"locations":[{"line":22,"column":12}]},{"message":"Unknown Directive \"DirectveF\".","path":["Query","field"],"locations":[{"line":23,"column":17}]},{"message":"Unknown Directive \"DirectveF\".","path":["Query","field"],"locations":[{"line":23,"column":34}]}]'),  #625 (line in Coconut source)
    ("schema/validation/directive/ok/deprecated", """scalar MyScalar

enum TestEnum {
  EnumA @deprecated
  EnumB
}

input Input1 {
  field1: ID
  field2: String
}

type Query {
  field(a1: Int): Int @deprecated
}
""", "", "", r'"OK"'),  #641 (line in Coconut source)
    ("schema/validation/directive/ok/deprecated/custom-directive", """directive @DirectiveA on SCALAR | ENUM | ENUM_VALUE

directive @DirectiveB(arg: Int) on INPUT_FIELD_DEFINITION | INPUT_OBJECT

directive @DirectiveC(
  arg: MyInput! = {}
) on FIELD_DEFINITION | OBJECT | ARGUMENT_DEFINITION

scalar MyScalar @DirectiveA

enum MyEnum @DirectiveA {
  EnumA @DirectiveA
}

input MyInput @DirectiveB {
  field: String @DirectiveB
}

type MyType @DirectiveC {
  field(a1: Int @DirectiveC): String @DirectiveC
}

type Query {
  name: String
}
""", "", "", r'"OK"'),  #667 (line in Coconut source)
    ("schema/validation/interface/field-args/fail", """type Query {
  deity(name: String): Deity!
}

interface Character {
  name(id: ID): String!
}

interface Supernatural {
  power(id: ID!): [String!]!
}

type Deity implements Character & Supernatural {
  # undefined args (id: String)
  name: String!
  # arg: id has different type
  power(id: String!): [String!]!
}

type Hero implements Supernatural {
  # arg: id has weeker type
  power(id: ID): String!
}
""", "", "", r'[{"message":"Interface field Supernatural.power expects type \"[String!]!\" but Hero.power is type \"String!\"."},{"message":"Interface field argument Character.name(id:) expected but Deity.name does not provide it."},{"message":"Interface field argument Supernatural.power(id:) expects type \"ID!\" but Deity.power(id:) is type \"String!\"."},{"message":"Interface field argument Supernatural.power(id:) expects type \"ID!\" but Hero.power(id:) is type \"ID\"."}]'),  #691 (line in Coconut source)
    ("schema/validation/interface/field-args/ok", """type Query {
  deity(name: String): Deity!
}

interface Character {
  name(id: ID): String!
}

interface Supernatural {
  power(id: ID!): [String!]!
}

type Deity implements Character & Supernatural {
  # arg id has stronger type
  name(id: ID!): String!
  # arg: has same type
  power(id: ID!, age: Int!): [String!]!
}
""", "", "", r'"OK"'),  #710 (line in Coconut source)
    ("schema/validation/interface/field-type/fail", """type Query {
  deity(name: String): Deity!
}

interface Character {
  name: String
}

interface Supernatural {
  power: [String!]!
}

type Hero implements Character {
  field: String
}

type Deity implements Character & Supernatural {
  name: Int
  power: [String!]
}
""", "", "", r'[{"message":"Interface field Character.name expected but \"Hero\" does not provide it."},{"message":"Interface field Character.name expects type \"String\" but Deity.name is type \"Int\"."},{"message":"Interface field Supernatural.power expects type \"[String!]!\" but Deity.power is type \"[String!]\"."}]'),  #731 (line in Coconut source)
    ("schema/validation/interface/field-type/ok", """type Query {
  deity(name: String): Deity!
}

interface Character {
  name: String
}

interface Supernatural {
  power: [String!]!
}

type Hero implements Character {
  name: String
}

type Deity implements Character & Supernatural {
  name: String!
  power: [String!]!
}
""", "", "", r'"OK"'),  #752 (line in Coconut source)
    ("schema/validation/schema-definition/fail/non-object-kind/from-schema", """input MyType {
  name: String
}

type MyType1 {
  name: String
}

enum MyEnum {
  Enum1
}

union MyUnion = MyType1

schema {
  query: MyType
  mutation: MyUnion
  subscription: MyEnum
}
""", "", "", r'[{"message":"mutation root type must be Object type if provided, it cannot be \"MyUnion\""},{"message":"query root type must be Object type if provided, it cannot be \"MyType\""},{"message":"subscription root type must be Object type if provided, it cannot be \"MyEnum\""}]'),  #772 (line in Coconut source)
    ("schema/validation/schema-definition/fail/non-object-kind/without-schema", """type MyType1 {
  name: String
}

input Query {
  name: String
}

union Mutation = MyType1

enum Subscription {
  Enum1
}
""", "", "", r'[{"message":"mutation root type must be Object type if provided, it cannot be \"Mutation\""},{"message":"query root type must be Object type if provided, it cannot be \"Query\""},{"message":"subscription root type must be Object type if provided, it cannot be \"Subscription\""}]'),  #786 (line in Coconut source)
    ("schema/validation/schema-definition/fail/required query/empty", """type MyType {
  name: String
}

schema {}
""", "", "", r'[{"message":"Query root type must be provided."}]'),  #792 (line in Coconut source)
    ("schema/validation/schema-definition/fail/required query/no-query", """type MyType {
  name: String
}

schema {
  mutation: MyType
}
""", "", "", r'[{"message":"Query root type must be provided."}]'),  #800 (line in Coconut source)
    ("schema/validation/schema-definition/fail/required query/no-schema-no-query", """type MyType {
  name: String
}
""", "", "", r'[{"message":"Query root type must be provided."}]'),  #804 (line in Coconut source)
    ("schema/validation/schema-definition/fail/required query/schema-with-query", """type MyType {
  name: String
}

type Query {
  name: String
}

schema {
  mutation: MyType
}
""", "", "", r'[{"message":"Query root type must be provided."}]'),  #816 (line in Coconut source)
    ("schema/validation/schema-definition/fail/unknown-type/unknown", """type MyType {
  name: String
}

schema {
  query: MyType1
  mutation: Asfwe
  subscription: GjsO
}
""", "", "", r'[{"message":"Unknown type \"Asfwe\"."},{"message":"Unknown type \"GjsO\"."},{"message":"Unknown type \"MyType1\"."}]'),  #826 (line in Coconut source)
    ("schema/validation/schema-definition/ok/full", """type Query {
  name: String
}

type Mutation {
  name: String
}

type Subscription {
  name: String
}

schema {
  query: Query
  mutation: Mutation
  subscription: Subscription
}
""", "", "", r'"OK"')]  #844 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)

RENDERING: T.List[(_coconut.typing.Tuple[str, str, str, str, str])] = [  #847 (line in Coconut source)
    ("rendering/simple/directive", """directive @MyDirective(name: String) on FIELD | QUERY

type Deity {
  name: String!
  power: [String!]!
  friends: [Deity!]!
}

type Query {
  deity(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query MyQuery @MyDirective {
  deity @MyDirective {
    name @MyDirective(name: "Some Name")
  }
}
""", "", """query MyQuery @MyDirective {
  deity @MyDirective {
    name @MyDirective(name: "Some Name")
  }
}
"""),  #875 (line in Coconut source)
    ("rendering/simple/fragment", """directive @MyDirective(name: String) on FIELD | QUERY

type Deity {
  name: String!
  power: [String!]!
  friends: [Deity!]!
}

type Query {
  deity(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query {
  deity {
    ...OnDeity
  }
}

fragment OnDeity on Deity {
  name
  power
  friends {
    name
  }
}
""", "", """query {
  deity {
    name
    power
    friends {
      name
    }
  }
}
"""),  #915 (line in Coconut source)
    ("rendering/simple/mutation", """directive @MyDirective(name: String) on FIELD | QUERY

type Deity {
  name: String!
  power: [String!]!
  friends: [Deity!]!
}

type Query {
  deity(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """mutation MyMutation {
  deity {
    name
    power
    friends {
      name
    }
  }
}
""", "", """mutation MyMutation {
  deity {
    name
    power
    friends {
      name
    }
  }
}
"""),  #951 (line in Coconut source)
    ("rendering/simple/nested", """directive @MyDirective(name: String) on FIELD | QUERY

type Deity {
  name: String!
  power: [String!]!
  friends: [Deity!]!
}

type Query {
  deity(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """{
  deity {
    name
    power
    friends {
      name
      friends {
        power
        name
        friends {
          name
          friends {
            name
            friends {
              name
            }
          }
        }
      }
    }
  }
}
""", "", """query {
  deity {
    name
    power
    friends {
      name
      friends {
        power
        name
        friends {
          name
          friends {
            name
            friends {
              name
            }
          }
        }
      }
    }
  }
}
"""),  #1013 (line in Coconut source)
    ("rendering/simple/query", """directive @MyDirective(name: String) on FIELD | QUERY

type Deity {
  name: String!
  power: [String!]!
  friends: [Deity!]!
}

type Query {
  deity(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query MyQuery {
  deity {
    name
    power
    friends {
      name
    }
  }
}
""", "", """query MyQuery {
  deity {
    name
    power
    friends {
      name
    }
  }
}
"""),  #1049 (line in Coconut source)
    ("rendering/simple/simple", """directive @MyDirective(name: String) on FIELD | QUERY

type Deity {
  name: String!
  power: [String!]!
  friends: [Deity!]!
}

type Query {
  deity(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """{
  deity {
    name
    power
    friends {
      name
    }
  }
}
""", "", """query {
  deity {
    name
    power
    friends {
      name
    }
  }
}
"""),  #1085 (line in Coconut source)
    ("rendering/simple/subscription", """directive @MyDirective(name: String) on FIELD | QUERY

type Deity {
  name: String!
  power: [String!]!
  friends: [Deity!]!
}

type Query {
  deity(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """subscription MySubscription {
  deity {
    name
    power
    friends {
      name
    }
  }
}
""", "", """subscription MySubscription {
  deity {
    name
    power
    friends {
      name
    }
  }
}
"""),  #1121 (line in Coconut source)
    ("rendering/union/interface", """directive @Turbo(name: String) on FIELD | QUERY

directive @Speed(name: String) on FIELD | QUERY

interface Character {
  name: String
}

interface Supernatural {
  power: [String!]!
}

type Hero implements Character {
  name: String
  hobby: String
}

type Deity implements Character & Supernatural {
  name: String!
  power: [String!]!
  friends: [Deity!]!
}

type Animal {
  name: String
  weight: Int
}

type Human {
  name: String
  age: Int
}

union Mortal = Human | Animal

type Query {
  deity: Deity!
  mortal: Mortal!
  character: Character!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query {
  character {
    ...OnCharacter
    ... on Hero {
      hobby
    }
  }
}

fragment OnCharacter on Character {
  name
}
""", "", """query {
  character {
    name
    ... on Hero {
      name
      hobby
    }
  }
}
"""),  #1189 (line in Coconut source)
    ("rendering/union/union", """directive @Turbo(name: String) on FIELD | QUERY

directive @Speed(name: String) on FIELD | QUERY

interface Character {
  name: String
}

interface Supernatural {
  power: [String!]!
}

type Hero implements Character {
  name: String
  hobby: String
}

type Deity implements Character & Supernatural {
  name: String!
  power: [String!]!
  friends: [Deity!]!
}

type Animal {
  name: String
  weight: Int
}

type Human {
  name: String
  age: Int
}

union Mortal = Human | Animal

type Query {
  deity: Deity!
  mortal: Mortal!
  character: Character!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query {
  mortal {
    ...OnHuman
    ...onAnimal
  }
}

fragment OnHuman on Human {
  name
}

fragment onAnimal on Animal {
  weight
}
""", "", """query {
  mortal {
    ... on Animal {
      weight
    }
    ... on Human {
      name
    }
  }
}
"""),  #1260 (line in Coconut source)
    ("rendering/variable/enum", """scalar MyScalar

enum MyEnum {
  A
  B
}

input Input {
  id: String = "def value"
  int: MyScalar!
}

type Deity {
  name(i: Input, enum: MyEnum, list: [Input]): String!
  power: [String!]!
}

type Query {
  simple(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query($enum: MyEnum!) {
  simple {
    name(enum: $enum)
    power
  }
}
""", "{\"enum\":\"A\"}", """query {
  simple {
    name(enum: A)
    power
  }
}
"""),  #1299 (line in Coconut source)
    ("rendering/variable/include-exclude", """scalar MyScalar

enum MyEnum {
  A
  B
}

input Input {
  id: String = "def value"
  int: MyScalar!
}

type Deity {
  name(i: Input, enum: MyEnum, list: [Input]): String!
  power: [String!]!
}

type Query {
  simple(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query($isTrue: Boolean!, $isFalse: Boolean!) {
  a: simple {
    value: name @include(if: $isTrue)
    skip: name @skip(if: $isTrue)
  }
  b: simple {
    skip: name @include(if: $isFalse)
    value: name @skip(if: $isFalse)
  }
}
""", "{\"isTrue\":true,\"isFalse\":false}", """query {
  a {
    value
  }
  b {
    value
  }
}
"""),  #1344 (line in Coconut source)
    ("rendering/variable/input", """scalar MyScalar

enum MyEnum {
  A
  B
}

input Input {
  id: String = "def value"
  int: MyScalar!
}

type Deity {
  name(i: Input, enum: MyEnum, list: [Input]): String!
  power: [String!]!
}

type Query {
  simple(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query($input: Input!) {
  simple {
    name(i: $input)
    power
  }
}
""", "{\"input\":{\"int\":5}}", """query {
  simple {
    name(i: { id: "def value", int: 5 })
    power
  }
}
"""),  #1383 (line in Coconut source)
    ("rendering/variable/list", """scalar MyScalar

enum MyEnum {
  A
  B
}

input Input {
  id: String = "def value"
  int: MyScalar!
}

type Deity {
  name(i: Input, enum: MyEnum, list: [Input]): String!
  power: [String!]!
}

type Query {
  simple(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query($list: [Input!]!) {
  simple {
    name(list: $list)
    power
  }
}
""", "{\"list\":[{\"int\":1},{\"id\":\"some-id\",\"int\":2}]}", """query {
  simple {
    name(list: [{ id: "def value", int: 1 }, { id: "some-id", int: 2 }])
    power
  }
}
"""),  #1422 (line in Coconut source)
    ("rendering/variable/simple", """scalar MyScalar

enum MyEnum {
  A
  B
}

input Input {
  id: String = "def value"
  int: MyScalar!
}

type Deity {
  name(i: Input, enum: MyEnum, list: [Input]): String!
  power: [String!]!
}

type Query {
  simple(name: String): Deity!
}

schema {
  query: Query
  mutation: Query
  subscription: Query
}
""", """query($name: String!) {
  simple(name: $name) {
    name
    power
  }
}
""", "{\"name\":\"value 1\"}", """query {
  simple(name: "value 1") {
    name
    power
  }
}
""")]  #1461 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #847 (line in Coconut source)

SERVER: T.List[(_coconut.typing.Tuple[str, str, str, str])] = [  #1464 (line in Coconut source)
    ("Input/collections/assoc/invalid", """query InvalidAssoc {
  f1: testAssoc(value: {})
  f2: testAssoc(value: 635)
  f3: testAssoc(value: [{ _0: "235" }])
  f4: testAssoc(value: [{ _0: "235", _1: "235235" }])
  f5: testAssoc(value: [{ _0: "235", _1: false }])
  f6: testAssoc(value: [{ _0: "34", _1: 2353 }])
}
""", "", r'{"errors":[{"message":"Argument \"value\" got invalid value. Undefined Field \"_0\".","locations":[{"line":2,"column":17}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":2,"column":17}]},{"message":"Argument \"value\" got invalid value. Expected type \"InputPairTextInt!\" found 635.","locations":[{"line":3,"column":17}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":4,"column":17}]},{"message":"Argument \"value\" got invalid value. in field \"_1\": Expected type \"Int!\" found \"235235\".","locations":[{"line":5,"column":17}]},{"message":"Argument \"value\" got invalid value. in field \"_1\": Expected type \"Int!\" found false.","locations":[{"line":6,"column":17}]},{"message":"Field \"testAssoc\" of type \"PairTextInt\" must have a selection of subfields","locations":[{"line":7,"column":3}]}]}'),  #1473 (line in Coconut source)
    ("Input/collections/assoc/ok", """query ValidAssoc {
  f1: testAssoc(value: []) {
    ...Entry
  }
  f2: testAssoc(
    value: [
      { _0: "zeus", _1: 3468 }
      { _0: "morpheus", _1: 4236 }
      { _0: "cronos", _1: 547 }
    ]
  ) {
    ...Entry
  }
}

fragment Entry on PairTextInt {
  _0
  _1
}
""", "", r'{"data":{"f2":[{"_0":"zeus","_1":3468},{"_0":"morpheus","_1":4236},{"_0":"cronos","_1":547}],"f1":[]}}'),  #1493 (line in Coconut source)
    ("Input/collections/map/invalid", """query InvalidMap {
  f1: testMap(value: {})
  f2: testMap(value: 635)
  f3: testMap(value: [{ _0: "235" }])
  f4: testMap(value: [{ _0: "235", _1: "235235" }])
  f5: testMap(value: [{ _0: "235", _1: false }])
  f6: testMap(value: [{ _0: "34", _1: 2353 }])
}
""", "", r'{"errors":[{"message":"Argument \"value\" got invalid value. Undefined Field \"_0\".","locations":[{"line":2,"column":15}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":2,"column":15}]},{"message":"Argument \"value\" got invalid value. Expected type \"InputPairTextInt!\" found 635.","locations":[{"line":3,"column":15}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":4,"column":15}]},{"message":"Argument \"value\" got invalid value. in field \"_1\": Expected type \"Int!\" found \"235235\".","locations":[{"line":5,"column":15}]},{"message":"Argument \"value\" got invalid value. in field \"_1\": Expected type \"Int!\" found false.","locations":[{"line":6,"column":15}]},{"message":"Field \"testMap\" of type \"PairTextInt\" must have a selection of subfields","locations":[{"line":7,"column":3}]}]}'),  #1502 (line in Coconut source)
    ("Input/collections/map/ok", """query ValidMap {
  f1: testMap(value: []) {
    ...Entry
  }
  f2: testMap(
    value: [
      { _0: "zeus", _1: 3468 }
      { _0: "morpheus", _1: 4236 }
      { _0: "cronos", _1: 547 }
    ]
  ) {
    ...Entry
  }
}

fragment Entry on PairTextInt {
  _0
  _1
}
""", "", r'{"data":{"f1":[],"f2":[{"_0":"zeus","_1":3468},{"_0":"morpheus","_1":4236},{"_0":"cronos","_1":547}]}}'),  #1522 (line in Coconut source)
    ("Input/collections/nonempty/invalid", """query FailOnEmpty {
  testNonEmpty(value: [])
}
""", "", r'{"errors":[{"message":"Failure on Resolving Field \"testNonEmpty\": Type mismatch! expected:Expected a NonEmpty list, got: []","locations":[{"line":2,"column":3}]}]}'),  #1526 (line in Coconut source)
    ("Input/collections/nonempty/ok", """query ValidNonEmpty {
  f1: testNonEmpty(value: [32])
  f2: testNonEmpty(value: [32, 235, 235, 6463, 352123])
}
""", "", r'{"data":{"f1":[32],"f2":[32,235,235,6463,352123]}}'),  #1531 (line in Coconut source)
    ("Input/collections/product/invalid", """query InvalidProduct {
  f1: testProduct(value: [])
  f2: testProduct(value: {})
  f3: testProduct(value: { _0: 2 })
  f4: testProduct(value: { _0: "235" })
  f4: testProduct(value: { _0: "235", _1: "235235" })
  f4: testProduct(value: { _0: "235", _1: false })
  f5: testProduct(value: { _0: "34", _1: 2353, _2: false })
}
""", "", r'{"errors":[{"message":"Argument \"value\" got invalid value. Expected type \"InputProduct!\" found [].","locations":[{"line":2,"column":19}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_0\".","locations":[{"line":3,"column":19}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":3,"column":19}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_2\".","locations":[{"line":3,"column":19}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":4,"column":19}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_2\".","locations":[{"line":4,"column":19}]},{"message":"Argument \"value\" got invalid value. in field \"_0\": Expected type \"String!\" found 2.","locations":[{"line":4,"column":19}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":5,"column":19}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_2\".","locations":[{"line":5,"column":19}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_2\".","locations":[{"line":6,"column":19}]},{"message":"Argument \"value\" got invalid value. in field \"_1\": Expected type \"Int!\" found \"235235\".","locations":[{"line":6,"column":19}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_2\".","locations":[{"line":7,"column":19}]},{"message":"Argument \"value\" got invalid value. in field \"_1\": Expected type \"Int!\" found false.","locations":[{"line":7,"column":19}]},{"message":"Field \"testProduct\" of type \"Product\" must have a selection of subfields","locations":[{"line":8,"column":3}]}]}'),  #1541 (line in Coconut source)
    ("Input/collections/product/ok", """query ValidProduct {
  f1: testProduct(value: { _0: "abc", _1: 4235, _2: true }) {
    ...Product
  }
  f2: testProduct(value: { _0: "324523", _1: 3468, _2: false, _3: 0.635 }) {
    ...Product
  }
}

fragment Product on Product {
  _0
  _1
  _2
  _3
}
""", "", r'{"data":{"f1":{"_0":"abc","_1":4235,"_2":true,"_3":null},"f2":{"_0":"324523","_1":3468,"_2":false,"_3":0.635}}}'),  #1557 (line in Coconut source)
    ("Input/collections/seq", """query ValidSeq {
  f1: tesSeq(value: [])
  f2: tesSeq(value: [32])
  f3: tesSeq(value: [32, 235, 6463, 352123])
}
""", "", r'{"data":{"f1":[],"f2":[32],"f3":[32,235,6463,352123]}}'),  #1563 (line in Coconut source)
    ("Input/collections/set/invalid", """query FailSet {
  f1: testSet(value: [2, 2])
  f2: testSet(value: [32, 32, 32])
  f3: testSet(value: [32, 235, 235, 6463, 352123])
}
""", "", r'{"errors":[{"message":"Failure on Resolving Field \"testSet\": Expected a List without duplicates, found 1 duplicates","locations":[{"line":2,"column":3}]},{"message":"Failure on Resolving Field \"testSet\": Expected a List without duplicates, found 2 duplicates","locations":[{"line":3,"column":3}]},{"message":"Failure on Resolving Field \"testSet\": Expected a List without duplicates, found 1 duplicates","locations":[{"line":4,"column":3}]}]}'),  #1569 (line in Coconut source)
    ("Input/collections/set/ok", """query ValidSet {
  f1: testSet(value: [])
  f2: testSet(value: [32])
  f3: testSet(value: [32, 235, 6463, 352123])
}
""", "", r'{"data":{"f1":[],"f2":[32],"f3":[32,235,6463,352123]}}'),  #1575 (line in Coconut source)
    ("Input/collections/tuple/invalid", """query InvalidTuple {
  f1: testTuple(value: [])
  f2: testTuple(value: {})
  f3: testTuple(value: { _0: 2 })
  f4: testTuple(value: { _0: "235" })
  f4: testTuple(value: { _0: "235", _1: "235235" })
  f4: testTuple(value: { _0: "235", _1: false })
  f5: testTuple(value: { _0: "34", _1: 2353 })
}
""", "", r'{"errors":[{"message":"Argument \"value\" got invalid value. Expected type \"InputPairTextInt!\" found [].","locations":[{"line":2,"column":17}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_0\".","locations":[{"line":3,"column":17}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":3,"column":17}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":4,"column":17}]},{"message":"Argument \"value\" got invalid value. in field \"_0\": Expected type \"String!\" found 2.","locations":[{"line":4,"column":17}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"_1\".","locations":[{"line":5,"column":17}]},{"message":"Argument \"value\" got invalid value. in field \"_1\": Expected type \"Int!\" found \"235235\".","locations":[{"line":6,"column":17}]},{"message":"Argument \"value\" got invalid value. in field \"_1\": Expected type \"Int!\" found false.","locations":[{"line":7,"column":17}]},{"message":"Field \"testTuple\" of type \"PairTextInt\" must have a selection of subfields","locations":[{"line":8,"column":3}]}]}'),  #1585 (line in Coconut source)
    ("Input/collections/tuple/ok", """query ValidTuple {
  f1: testTuple(value: { _0: "abc", _1: 4235 }) {
    _0
    _1
  }
  f2: testTuple(value: { _0: "324523", _1: 3468 }) {
    _0
    _1
  }
}
""", "", r'{"data":{"f1":{"_0":"abc","_1":4235},"f2":{"_0":"324523","_1":3468}}}'),  #1596 (line in Coconut source)
    ("Input/collections/vector", """query ValidSeq {
  f1: testVector(value: [])
  f2: testVector(value: [32])
  f3: testVector(value: [32, 235, 6463, 352123])
}
""", "", r'{"data":{"f1":[],"f2":[32],"f3":[32,235,6463,352123]}}'),  #1602 (line in Coconut source)
    ("Input/enums/decode2Con", """query ValidDecoding {
  test2 (level:LA)
}""", "", r'{"data":{"test2":"LA"}}'),  #1605 (line in Coconut source)
    ("Input/enums/decode3Con", """query ValidDecoding {
  test3 (level:T1)
}""", "", r'{"data":{"test3":"T1"}}'),  #1608 (line in Coconut source)
    ("Input/enums/decodeInvalidValue", """query ValidDecoding {
  test2 ( level: LK )
}""", "", r'{"errors":[{"message":"Argument \"level\" got invalid value. Expected type \"TwoCon!\" found LK.","locations":[{"line":2,"column":11}]}]}'),  #1611 (line in Coconut source)
    ("Input/enums/decodeMany/con0", """query ValidDecoding {
  test (level:L0)
}""", "", r'{"data":{"test":"L0"}}'),  #1614 (line in Coconut source)
    ("Input/enums/decodeMany/con1", """query ValidDecoding {
  test (level:L1)
}""", "", r'{"data":{"test":"L1"}}'),  #1617 (line in Coconut source)
    ("Input/enums/decodeMany/con2", """query ValidDecoding {
  test (level:L2)
}""", "", r'{"data":{"test":"L2"}}'),  #1620 (line in Coconut source)
    ("Input/enums/decodeMany/con3", """query ValidDecoding {
  test (level:L3)
}""", "", r'{"data":{"test":"L3"}}'),  #1623 (line in Coconut source)
    ("Input/enums/decodeMany/con4", """query ValidDecoding {
  test (level:L4)
}""", "", r'{"data":{"test":"L4"}}'),  #1626 (line in Coconut source)
    ("Input/enums/decodeMany/con5", """query ValidDecoding {
  test (level:L5)
}""", "", r'{"data":{"test":"L5"}}'),  #1629 (line in Coconut source)
    ("Input/enums/decodeMany/con6", """query ValidDecoding {
  test (level:L6)
}""", "", r'{"data":{"test":"L6"}}'),  #1632 (line in Coconut source)
    ("Input/enums/invalidEnumFromJSONVariable", """query ValidDecoding($x: TwoCon!) {
  test2(level: $x)
}
""", "{\"x\":\"BLA\"}", r'{"errors":[{"message":"Variable \"$x\" got invalid value. Expected type \"TwoCon!\" found \"BLA\".","locations":[{"line":1,"column":21}]}]}'),  #1636 (line in Coconut source)
    ("Input/enums/invalidStringDefaultValue", """query ValidDecoding($x: TwoCon! = "LA") {
  test2(level: $x)
}
""", "", r'{"errors":[{"message":"Variable \"$x\" got invalid value. Expected type \"TwoCon!\" found \"LA\".","locations":[{"line":1,"column":21}]}]}'),  #1640 (line in Coconut source)
    ("Input/enums/invalidStringInput", """query ValidDecoding {
  test2(level: "LA")
}
""", "", r'{"errors":[{"message":"Argument \"level\" got invalid value. Expected type \"TwoCon!\" found \"LA\".","locations":[{"line":2,"column":9}]}]}'),  #1644 (line in Coconut source)
    ("Input/enums/validEnumFromJSONVariable", """query ValidDecoding($x: TwoCon!) {
  test2(level: $x)
}
""", "{\"x\":\"LA\"}", r'{"data":{"test2":"LA"}}'),  #1648 (line in Coconut source)
    ("Input/objects/nullableUndefinedField", """query NullableUndefinedField {
  input(value: { field: "value" })
}
""", "", r'{"data":{"input":"InputObject {field = \"value\", nullableField = Nothing, recursive = Nothing}"}}'),  #1652 (line in Coconut source)
    ("Input/objects/resolveObject", """query ResolveObject {
  i1: input(value: { field: "v1", nullableField: 123 })
  i2: input(value: { field: "v2" , recursive: { field: "v3" } })
}
""", "", r'{"data":{"i1":"InputObject {field = \"v1\", nullableField = Just 123, recursive = Nothing}","i2":"InputObject {field = \"v2\", nullableField = Nothing, recursive = Just (InputObject {field = \"v3\", nullableField = Nothing, recursive = Nothing})}"}}'),  #1657 (line in Coconut source)
    ("Input/objects/resolveVariable", """query ResolveVariable($v1: String!, $v2: Int!, $v3: Int) {
  i1: input(value: { field: $v1, nullableField: $v2 })
  i2: input(value: { field: "", nullableField: $v3 })
}
""", "{\"v1\":\"string from variable\",\"v2\":123011}", r'{"data":{"i1":"InputObject {field = \"string from variable\", nullableField = Just 123011, recursive = Nothing}","i2":"InputObject {field = \"\", nullableField = Nothing, recursive = Nothing}"}}'),  #1662 (line in Coconut source)
    ("Input/objects/undefinedField", """query UndefinedField {
  i1: input(value: { nullableField: 1 })
  i2: input(value: { })
  i3: input(value: { field: "v2" , recursive: { field: "v3" , recursive: {}  } })
}
""", "", r'{"errors":[{"message":"Argument \"value\" got invalid value. Undefined Field \"field\".","locations":[{"line":2,"column":13}]},{"message":"Argument \"value\" got invalid value. Undefined Field \"field\".","locations":[{"line":3,"column":13}]},{"message":"Argument \"value\" got invalid value. in field \"recursive.recursive\": Undefined Field \"field\".","locations":[{"line":4,"column":13}]}]}'),  #1668 (line in Coconut source)
    ("Input/objects/unexpectedValue", """query UnexpectedValue {
  i1: input(value: "some text")
  i2: input(value: 1)
  i3: input(value: { field: {} })
  i4: input(value: { field: 3 })
  i5: input(value: { field: null } )
  # deep recursive
  i6: input(value: { field: "v2" , recursive: { field: "v3" , recursive: { field: 5 }  } })
}
""", "", r'{"errors":[{"message":"Argument \"value\" got invalid value. Expected type \"InputObject!\" found \"some text\".","locations":[{"line":2,"column":13}]},{"message":"Argument \"value\" got invalid value. Expected type \"InputObject!\" found 1.","locations":[{"line":3,"column":13}]},{"message":"Argument \"value\" got invalid value. in field \"field\": Expected type \"String!\" found {}.","locations":[{"line":4,"column":13}]},{"message":"Argument \"value\" got invalid value. in field \"field\": Expected type \"String!\" found 3.","locations":[{"line":5,"column":13}]},{"message":"Argument \"value\" got invalid value. in field \"field\": Expected type \"String!\" found null.","locations":[{"line":6,"column":13}]},{"message":"Argument \"value\" got invalid value. in field \"recursive.recursive.field\": Expected type \"String!\" found 5.","locations":[{"line":8,"column":13}]}]}'),  #1678 (line in Coconut source)
    ("Input/objects/unexpectedVariable", """query Unexpectedvariable($v1: String, $v2: String) {
  i1: input(value: { field: $v1, nullableField: 1 })
  i2: input(value: { field: "", nullableField: $v2 })
}
""", "", r'{"errors":[{"message":"Variable \"$v1\" of type \"String\" used in position expecting type \"String!\".","locations":[{"line":2,"column":29}]},{"message":"Variable \"$v2\" of type \"String\" used in position expecting type \"Int\".","locations":[{"line":3,"column":48}]}]}'),  #1683 (line in Coconut source)
    ("Input/objects/unknownField", """query UnknownField {
  i1: input( value: { moo: 1, field: "some field" })
  i2: input(value: { field: "v2" , recursive: { field: "v3" , recursive: { field: "bal" , unkField : "test Unkown" }  } })
}
""", "", r'{"errors":[{"message":"Argument \"value\" got invalid value. Unknown Field \"moo\".","locations":[{"line":2,"column":14}]},{"message":"Argument \"value\" got invalid value. in field \"recursive.recursive\": Unknown Field \"unkField\".","locations":[{"line":3,"column":13}]}]}'),  #1688 (line in Coconut source)
    ("Input/scalars/numbers/decodeFloat", """query ValidDecoding {
  one: testFloat(value: 1.00)
  negOne: testFloat(value: -1)
  negNummber: testFloat(value: -1.235)
  expNumber: testFloat(value: 0.3e5)
  negExpNumber: testFloat(value: - 0.12e-35)
}
""", "", r'{"data":{"one":1,"negOne":-1,"negNummber":-1.235,"expNumber":30000,"negExpNumber":-1.2e-36}}'),  #1696 (line in Coconut source)
    ("Input/scalars/numbers/decodeInt", """query ValidDecoding {
  one: testInt(value: 1)
  negOne: testInt(value: -1)
  negNummber: testInt(value: -1235)
  expNumber: testInt(value: 123e5)
  negExpNumber: testInt(value: - 123e5)
}
""", "", r'{"data":{"one":1,"negOne":-1,"negNummber":-1235,"expNumber":12300000,"negExpNumber":-12300000}}'),  #1704 (line in Coconut source)
    ("Input/scalars/strings/block", """query ValidDecoding {
  simple: testString(
    value: \"\"\"
    bla bla \\n
    \"\"\"
  )
  sophisticated: testString(
    value: \"\"\"
    ewrwe
        sdfd
        werte
      erqewr+

      this is some text

      bla
          bla
    \"\"\"
  )
}
""", "", r'{"data":{"simple":"\n    bla bla \\n\n    ","sophisticated":"\n    ewrwe\n        sdfd\n        werte\n      erqewr+\n\n      this is some text\n\n      bla\n          bla\n    "}}'),  #1725 (line in Coconut source)
    ("Input/scalars/strings/escaped", """query ValidDecoding {
  testString(value: " a b  \\n \\\\ / bla  ")
}
""", "", r'{"data":{"testString":" a b  \n \\ / bla  "}}'),  #1729 (line in Coconut source)
    ("Input/scalars/strings/regular", """query ValidDecoding {
  testString(value: "some string bla b jasd qweq ")
}
""", "", r'{"data":{"testString":"some string bla b jasd qweq "}}'),  #1733 (line in Coconut source)
    ("Input/scalars/strings/wrong-escaped", """query ValidDecoding {
  testString(value: " a b  \\k  / bla  ")
}
""", "", r"""{"errors":[{"message":"offset=50:\nunexpected 'k'\nexpecting '\"', '/', '\\', 'b', 'f', 'n', 'r', or 't'\n","locations":[{"line":2,"column":29}]}]}"""),  #1737 (line in Coconut source)
    ("Input/scalars/strings/wrong-newline", """query ValidDecoding {
  testString
    (value: 
      "some string bla b 
      jasd qweq "
    )
}
""", "", r'{"errors":[{"message":"offset=74:\nunexpected newline\n","locations":[{"line":5,"column":1}]}]}'),  #1745 (line in Coconut source)
    ("Input/variables/incompatibleType/equalType", """query invalidListVariable($v1: [[[Int!]!]]! ) {
  q1 {
    a2(argList: [],argNestedList: $v1)
  }
}""", "{\"v1\":[]}", r'{"data":{"q1":{"a2":1}}}'),  #1750 (line in Coconut source)
    ("Input/variables/incompatibleType/stricterType", """query invalidListVariable($v1: [[[Int!]!]!]! ) {
  q1 {
    a2(argList: [],argNestedList: $v1)
  }
}""", "{\"v1\":[]}", r'{"data":{"q1":{"a2":1}}}'),  #1755 (line in Coconut source)
    ("Input/variables/incompatibleType/weakerType1", """query invalidListVariable($v1: [[[Int]!]!]! ) {
  q1 {
    a2(argList: [],argNestedList: $v1)
  }
}""", "{\"v1\":[]}", r'{"errors":[{"message":"Variable \"$v1\" of type \"[[[Int]!]!]!\" used in position expecting type \"[[[Int!]!]]!\".","locations":[{"line":3,"column":35}]}]}'),  #1760 (line in Coconut source)
    ("Input/variables/incompatibleType/weakerType2", """query invalidListVariable($v1: [[[Int!]!]!] ) {
  q1 {
    a2(argList: [],argNestedList: $v1)
  }
}""", "{\"v1\":[]}", r'{"errors":[{"message":"Variable \"$v1\" of type \"[[[Int!]!]!]\" used in position expecting type \"[[[Int!]!]]!\".","locations":[{"line":3,"column":35}]}]}'),  #1765 (line in Coconut source)
    ("Input/variables/incompatibleType/weakerType3", """query invalidListVariable($v1: [[[Int!]]!]! ) {
  q1 {
    a2(argList: [],argNestedList: $v1)
  }
}""", "{\"v1\":[]}", r'{"errors":[{"message":"Variable \"$v1\" of type \"[[[Int!]]!]!\" used in position expecting type \"[[[Int!]!]]!\".","locations":[{"line":3,"column":35}]}]}'),  #1770 (line in Coconut source)
    ("Input/variables/invalidValue/invalidDefaultValue", """query invalidListVariable($v1: [[[Int!]!]]! = { id: "12" }) {
  q1 {
    a2(argList: [], argNestedList: $v1)
  }
}
""", "", r'{"errors":[{"message":"Variable \"$v1\" got invalid value. Expected type \"Int!\" found { id: \"12\" }.","locations":[{"line":1,"column":27}]}]}'),  #1776 (line in Coconut source)
    ("Input/variables/invalidValue/invalidDefaultValueButVariableProvided", """query invalidListVariable($v1: [[[Int!]!]]! = [["boo"]]) {
  q1 {
    a2(argList: [], argNestedList: $v1)
  }
}
""", "{\"v1\":[]}", r'{"errors":[{"message":"Variable \"$v1\" got invalid value. Expected type \"Int!\" found \"boo\".","locations":[{"line":1,"column":27}]}]}'),  #1782 (line in Coconut source)
    ("Input/variables/invalidValue/invalidListVariable", """query invalidListVariable($v1: [String!] ) {
  q1 {
    a2(argList: $v1)
  }
}
""", "{\"v1\":[null]}", r'{"errors":[{"message":"Variable \"$v1\" got invalid value. Expected type \"String!\" found null.","locations":[{"line":1,"column":27}]}]}'),  #1788 (line in Coconut source)
    ("Input/variables/invalidValue/nestedListNonNullListReceivedNull", """query NonNullListReceivedNull($v1: [[[Int!]!]]!) {
  q1 {
    a2(argNestedList: $v1)
  }
}
""", "{\"v1\":[[[1],null],null]}", r'{"errors":[{"message":"Variable \"$v1\" got invalid value. Expected type \"[Int!]!\" found null.","locations":[{"line":1,"column":31}]}]}'),  #1794 (line in Coconut source)
    ("Input/variables/nameCollision", """query variableNameCollision($v1: String!, $v1: String! ) {
  q1 {
    a2(argList: $v1)
  }
}
""", "{\"v1\":[\"a\"]}", r'{"errors":[{"message":"There can Be only One Variable Named \"v1\"","locations":[{"line":1,"column":29}]},{"message":"There can Be only One Variable Named \"v1\"","locations":[{"line":1,"column":43}]}]}'),  #1800 (line in Coconut source)
    ("Input/variables/nestedListNullableListReceivedNull", """query NullableListReceivedNull($v1: [[[Int!]!]]!) {
  q1 {
    a2(argNestedList: $v1, argList:[])
  }
}
""", "{\"v1\":[[[1]],null]}", r'{"data":{"q1":{"a2":1}}}'),  #1806 (line in Coconut source)
    ("Input/variables/nonInputTypeViolation", """query testUnknownType ($bo: A ){
  q1 {
      a1(arg1:$bo)
  }
}""", "", r'{"errors":[{"message":"Variable \"$bo\" cannot be non-input type \"A\".","locations":[{"line":1,"column":24}]}]}'),  #1811 (line in Coconut source)
    ("Input/variables/undefinedVariable", """query testUnknownType {
  q1 {
      a1(arg1:$bo)
  }
}""", "", r'{"errors":[{"message":"Variable \"bo\" is not defined by operation \"testUnknownType\".","locations":[{"line":3,"column":15}]}]}'),  #1816 (line in Coconut source)
    ("Input/variables/unknownType", """query testUnknownType ($bo: BA ){
  q1 {
      a1(arg1:$bo)
  }
}""", "", r'{"errors":[{"message":"Unknown type \"BA\".","locations":[{"line":1,"column":24}]}]}'),  #1821 (line in Coconut source)
    ("Input/variables/unusedVariable/unusedVariables", """query TestUnusedVariables ($v1: String, $v2: String, $v3: Int) {
  q1 {
    a1(arg1: $v1)
  }
}
""", "", r'{"errors":[{"message":"Variable \"$v2\" is never used in operation \"TestUnusedVariables\".","locations":[{"line":1,"column":41}]},{"message":"Variable \"$v3\" is never used in operation \"TestUnusedVariables\".","locations":[{"line":1,"column":54}]}]}'),  #1827 (line in Coconut source)
    ("Input/variables/unusedVariable/variableUsedInAlias", """query TestUsedVariable ($v1: String!) {
  q1 {
    x1:  a1(arg1: $v1)
  }
}
""", "{\"v1\":\"\"}", r'{"data":{"q1":{"x1":"a1Test"}}}'),  #1833 (line in Coconut source)
    ("Input/variables/unusedVariable/variableUsedInFragment", """query TestUsedVariable ($v1: String!) {
  q1 {
    ...F1
  }
}

fragment F1 on A {
  a1(arg1: $v1)
}
""", "{\"v1\":\"\"}", r'{"data":{"q1":{"a1":"a1Test"}}}'),  #1843 (line in Coconut source)
    ("Input/variables/unusedVariable/variableUsedInInlineFragment", """query TestUsedVariable ($v1: String!) {
  q1 {
    ...on A {
         a1(arg1: $v1)
     }
  }
}
""", "{\"v1\":\"\"}", r'{"data":{"q1":{"a1":"a1Test"}}}'),  #1851 (line in Coconut source)
    ("Input/variables/validListVariable", """query invalidListVariable($v1: [String!]!) {
  q1 {
    a2(argList: $v1, argNestedList: [])
  }
}
""", "{\"v1\":[\"a\"]}", r'{"data":{"q1":{"a2":1}}}'),  #1857 (line in Coconut source)
    ("Input/variables/valueNotProvided/nonNullVariable", """query TestNonNullVariable($i1: String!) {
  q1 {
    a1(arg1: $i1)
  }
}
""", "", r'{"errors":[{"message":"Variable \"$i1\" of required type \"String!\" was not provided.","locations":[{"line":1,"column":27}]}]}'),  #1863 (line in Coconut source)
    ("Input/variables/valueNotProvided/nonNullVariableWithDefaultValue", """query TestNonNullVariable($i1: String! = "hello world") {
  q1 {
    a1(arg1: $i1)
  }
}
""", "", r'{"data":{"q1":{"a1":"a1Test"}}}'),  #1869 (line in Coconut source)
    ("Input/variables/valueNotProvided/nullableVariable", """query TestNullableVariable($i1: Int) {
  q1 {
    a1(arg1:"",arg2: $i1)
  }
}
""", "", r'{"data":{"q1":{"a1":"a1Test"}}}'),  #1875 (line in Coconut source)
    ("Collision/category-collision-fail", """query Get__Type {
  __type(name: "Deity") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"errors":[{"message":"It appears that the type \"Deity\" was used as both input and output type, which is not allowed by GraphQL specifications.\n\n If you use \"InputTypeNamespace\" directive, you can override the default type names for \"Deity\" to solve this problem."}]}'),  #1882 (line in Coconut source)
    ("Collision/category-collision-success", """query Get__Type {
  type: __type(name: "Deity") {
    ...FullType
  }
  input: __type(name: "InputDeity") {
    ...FullType
  }
  query: __type(name: "Query") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"type":{"kind":"OBJECT","name":"Deity","fields":[{"name":"name","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"age","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Int","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null},"input":{"kind":"INPUT_OBJECT","name":"InputDeity","fields":null,"inputFields":[{"name":"name","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"defaultValue":null},{"name":"age","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Int","ofType":null}},"defaultValue":null}],"interfaces":null,"enumValues":null,"possibleTypes":null},"query":{"kind":"OBJECT","name":"Query","fields":[{"name":"deity","args":[{"name":"input","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"INPUT_OBJECT","name":"InputDeity","ofType":null}},"defaultValue":null}],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"Deity","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #1895 (line in Coconut source)
    ("Collision/name-collision", """{
  name
}
""", "", r'{"errors":[{"message":"There can Be only One TypeDefinition Named \"A\"."},{"message":"There can Be only One TypeDefinition Named \"A\"."}]}'),  #1899 (line in Coconut source)
    ("Inference/names/reserved-names-introspection", """{
  query: __type(name: "Query") {
    fields {
      name
      args {
        name
      }
    }
  }

  input: __type(name: "Input") {
    inputFields {
      name
    }
  }
}
""", "", r'{"data":{"query":{"fields":[{"name":"type","args":[{"name":"in"}]}]},"input":{"inputFields":[{"name":"data"}]}}}'),  #1916 (line in Coconut source)
    ("Inference/names/reserved-names-resolving", """{
  type(in: { data: "some data" })
}
""", "", r'{"data":{"type":"some data"}}'),  #1920 (line in Coconut source)
    ("Inference/object-and-enum/introspection", """query Get__Type {
  enum: __type(name: "MyEnum") {
    ...FullType
  }
  object: __type(name: "MyObject") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"enum":{"enumValues":[{"deprecationReason":null,"isDeprecated":false,"name":"MyEnum"}],"fields":null,"inputFields":null,"interfaces":null,"kind":"ENUM","name":"MyEnum","possibleTypes":null},"object":{"enumValues":null,"fields":[{"args":[],"deprecationReason":null,"isDeprecated":false,"name":"_0","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Int","ofType":null}}}],"inputFields":null,"interfaces":[],"kind":"OBJECT","name":"MyObject","possibleTypes":null}}}'),  #1930 (line in Coconut source)
    ("Inference/object-and-enum/resolving", """{
  enum
  object {
    _0
    __typename
  }
}
""", "", r'{"data":{"enum":"MyEnum","object":{"_0":0,"__typename":"MyObject"}}}'),  #1938 (line in Coconut source)
    ("Inference/tagged-arguments-fail/introspection", """query Get__Type {
  __type(name: "Query") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"errors":[{"message":"There can Be only One argument Named \"a2\""},{"message":"There can Be only One argument Named \"a2\""}]}'),  #1945 (line in Coconut source)
    ("Inference/tagged-arguments-fail/resolving", """query Get__Type {
  field1(a1: "f1", a2: 2, b1: "f3", c1: 4)
  field2(a1: "f1", a2: 2, b1: "f3", c1: 4)
}
""", "", r'{"errors":[{"message":"There can Be only One argument Named \"a2\""},{"message":"There can Be only One argument Named \"a2\""}]}'),  #1950 (line in Coconut source)
    ("Inference/tagged-arguments/introspection", """query Get__Type {
  __type(name: "Query") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"inputFields":null,"name":"Query","possibleTypes":null,"interfaces":[],"kind":"OBJECT","enumValues":null,"fields":[{"name":"field1","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"String","kind":"SCALAR","ofType":null}},"deprecationReason":null,"args":[{"name":"a1","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"String","kind":"SCALAR","ofType":null}},"defaultValue":null},{"name":"a2","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"Int","kind":"SCALAR","ofType":null}},"defaultValue":null},{"name":"b1","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"String","kind":"SCALAR","ofType":null}},"defaultValue":null},{"name":"c1","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"Int","kind":"SCALAR","ofType":null}},"defaultValue":null}],"isDeprecated":false},{"name":"field2","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"String","kind":"SCALAR","ofType":null}},"deprecationReason":null,"args":[{"name":"a1","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"String","kind":"SCALAR","ofType":null}},"defaultValue":null},{"name":"a2","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"Int","kind":"SCALAR","ofType":null}},"defaultValue":null},{"name":"b1","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"String","kind":"SCALAR","ofType":null}},"defaultValue":null},{"name":"c1","type":{"name":null,"kind":"NON_NULL","ofType":{"name":"Int","kind":"SCALAR","ofType":null}},"defaultValue":null}],"isDeprecated":false}]}}}'),  #1957 (line in Coconut source)
    ("Inference/tagged-arguments/resolving", """query Get__Type {
  field1(a1: "f1", a2: 2, b1: "f3", c1: 4)
  field2(a1: "f1", a2: 2, b1: "f3", c1: 4)
}
""", "", r'{"data":{"field1":"(A {a1 = \"f1\", a2 = 2},B {b1 = \"f3\"},C {c1 = 4})","field2":"(A {a1 = \"f1\", a2 = 2},Arg {argValue = \"f3\"},Arg {argValue = 4})"}}'),  #1962 (line in Coconut source)
    ("Inference/type-guards/introspection/interface", """query Get__Type {
  __type(name: "Character") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"INTERFACE","possibleTypes":[{"kind":"OBJECT","ofType":null,"name":"Creature"},{"kind":"OBJECT","ofType":null,"name":"Deity"}],"enumValues":null,"interfaces":null,"inputFields":null,"fields":[{"name":"name","deprecationReason":null,"isDeprecated":false,"type":{"kind":"NON_NULL","ofType":{"kind":"SCALAR","ofType":null,"name":"String"},"name":null},"args":[]},{"name":"age","deprecationReason":null,"isDeprecated":false,"type":{"kind":"NON_NULL","ofType":{"kind":"SCALAR","ofType":null,"name":"Int"},"name":null},"args":[]}],"name":"Character"}}}'),  #1969 (line in Coconut source)
    ("Inference/type-guards/introspection/objects", """query Get__Type {
  deity: __type(name: "Deity") {
    ...FullType
  }
  creature: __type(name: "Creature") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"deity":{"kind":"OBJECT","possibleTypes":null,"enumValues":null,"interfaces":[{"kind":"INTERFACE","ofType":null,"name":"Character"}],"inputFields":null,"fields":[{"name":"name","deprecationReason":null,"isDeprecated":false,"type":{"kind":"NON_NULL","ofType":{"kind":"SCALAR","ofType":null,"name":"String"},"name":null},"args":[]},{"name":"age","deprecationReason":null,"isDeprecated":false,"type":{"kind":"NON_NULL","ofType":{"kind":"SCALAR","ofType":null,"name":"Int"},"name":null},"args":[]},{"name":"power","deprecationReason":null,"isDeprecated":false,"type":{"kind":"NON_NULL","ofType":{"kind":"SCALAR","ofType":null,"name":"String"},"name":null},"args":[]}],"name":"Deity"},"creature":{"kind":"OBJECT","possibleTypes":null,"enumValues":null,"interfaces":[{"kind":"INTERFACE","ofType":null,"name":"Character"}],"inputFields":null,"fields":[{"name":"name","deprecationReason":null,"isDeprecated":false,"type":{"kind":"NON_NULL","ofType":{"kind":"SCALAR","ofType":null,"name":"String"},"name":null},"args":[]},{"name":"age","deprecationReason":null,"isDeprecated":false,"type":{"kind":"NON_NULL","ofType":{"kind":"SCALAR","ofType":null,"name":"Int"},"name":null},"args":[]}],"name":"Creature"}}}'),  #1979 (line in Coconut source)
    ("Inference/type-guards/resolving/fail", """{
  characters {
    name
    power
  }
}
""", "", r'{"errors":[{"message":"Cannot query field \"power\" on type \"Character\".","locations":[{"line":4,"column":5}]}]}'),  #1986 (line in Coconut source)
    ("Inference/type-guards/resolving/success/interface-fields", """{
  characters {
    __typename
    name
    age
  }
}
""", "", r'{"data":{"characters":[{"age":2000,"name":"Morpheus","__typename":"Deity"},{"age":205,"name":"Lamia","__typename":"Creature"}]}}'),  #1994 (line in Coconut source)
    ("Inference/type-guards/resolving/success/type-casting", """{
  characters {
    __typename
    name
    age
    ... on Deity {
      power
    }
  }
}
""", "", r'{"data":{"characters":[{"__typename":"Deity","name":"Morpheus","power":"Shapeshift","age":2000},{"__typename":"Creature","name":"Lamia","age":205}]}}'),  #2005 (line in Coconut source)
    ("Inference/type-inference/introspection/enum", """query Get__Type {
  __type(name: "Power") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"ENUM","name":"Power","fields":null,"inputFields":null,"interfaces":null,"enumValues":[{"name":"Thunderbolts","isDeprecated":false,"deprecationReason":null},{"name":"Shapeshift","isDeprecated":false,"deprecationReason":null},{"name":"Hurricanes","isDeprecated":false,"deprecationReason":null}],"possibleTypes":null}}}'),  #2012 (line in Coconut source)
    ("Inference/type-inference/introspection/input-union/empty", """query Get__Type {
  __type(name: "Unit") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"ENUM","name":"Unit","fields":null,"inputFields":null,"interfaces":null,"enumValues":[{"name":"Unit","isDeprecated":false,"deprecationReason":null}],"possibleTypes":null}}}'),  #2019 (line in Coconut source)
    ("Inference/type-inference/introspection/input-union/input-union", """query Get__Type {
  __type(name: "Monster") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"INPUT_OBJECT","name":"Monster","fields":null,"inputFields":[{"name":"Hydra","type":{"kind":"INPUT_OBJECT","name":"Hydra","ofType":null},"defaultValue":null},{"name":"Cerberus","type":{"kind":"INPUT_OBJECT","name":"Cerberus","ofType":null},"defaultValue":null},{"name":"UnidentifiedMonster","type":{"kind":"ENUM","name":"Unit","ofType":null},"defaultValue":null}],"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #2026 (line in Coconut source)
    ("Inference/type-inference/introspection/inputObject", """query Get__Type {
  __type(name: "Hydra") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"INPUT_OBJECT","name":"Hydra","fields":null,"inputFields":[{"name":"name","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"defaultValue":null},{"name":"age","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Int","ofType":null}},"defaultValue":null}],"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #2033 (line in Coconut source)
    ("Inference/type-inference/introspection/object", """query Get__Type {
  __type(name: "Deity") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"Deity","fields":[{"name":"name","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"power","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"ENUM","name":"Power","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2040 (line in Coconut source)
    ("Inference/type-inference/introspection/union/named-products", """query Get__Type {
  creature: __type(name: "Creature") {
    ...FullType
  }
  boxedDeity: __type(name: "BoxedDeity") {
    ...FullType
  }
  scalarRecord: __type(name: "ScalarRecord") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"creature":{"kind":"OBJECT","name":"Creature","fields":[{"name":"creatureName","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"creatureAge","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Int","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null},"boxedDeity":{"kind":"OBJECT","name":"BoxedDeity","fields":[{"name":"boxedDeity","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"Deity","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null},"scalarRecord":{"kind":"OBJECT","name":"ScalarRecord","fields":[{"name":"scalarText","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2053 (line in Coconut source)
    ("Inference/type-inference/introspection/union/nullary-constructors", """query Get__Type {
  zeus: __type(name: "Zeus") {
    ...FullType
  }
  cronus: __type(name: "Cronus") {
    ...FullType
  }
  empty: __type(name: "Unit") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"zeus":{"kind":"OBJECT","name":"Zeus","fields":[{"name":"_","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"ENUM","name":"Unit","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null},"cronus":{"kind":"OBJECT","name":"Cronus","fields":[{"name":"_","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"ENUM","name":"Unit","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null},"empty":{"kind":"ENUM","name":"Unit","fields":null,"inputFields":null,"interfaces":null,"enumValues":[{"name":"Unit","isDeprecated":false,"deprecationReason":null}],"possibleTypes":null}}}'),  #2066 (line in Coconut source)
    ("Inference/type-inference/introspection/union/positional-products", """query Get__Type {
  someDeity: __type(name: "SomeDeity") {
    ...FullType
  }
  someCompound: __type(name: "SomeCompound") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"someDeity":{"kind":"OBJECT","name":"SomeDeity","fields":[{"name":"_0","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"Deity","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null},"someCompound":{"kind":"OBJECT","name":"SomeCompound","fields":[{"name":"_0","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Int","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"_1","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2076 (line in Coconut source)
    ("Inference/type-inference/introspection/union/scalars", """query Get__Type {
  __type(name: "CharacterAge") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"CharacterAge","fields":[{"name":"_0","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Int","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2083 (line in Coconut source)
    ("Inference/type-inference/introspection/union/union", """query Get__Type {
  __type(name: "Character") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"UNION","name":"Character","fields":null,"inputFields":null,"interfaces":null,"enumValues":null,"possibleTypes":[{"kind":"OBJECT","name":"Deity","ofType":null},{"kind":"OBJECT","name":"Creature","ofType":null},{"kind":"OBJECT","name":"BoxedDeity","ofType":null},{"kind":"OBJECT","name":"ScalarRecord","ofType":null},{"kind":"OBJECT","name":"CharacterAge","ofType":null},{"kind":"OBJECT","name":"SomeDeity","ofType":null},{"kind":"OBJECT","name":"SomeCompound","ofType":null},{"kind":"OBJECT","name":"Zeus","ofType":null},{"kind":"OBJECT","name":"Cronus","ofType":null}]}}}'),  #2090 (line in Coconut source)
    ("Inference/type-inference/introspection/unit", """query Get__Type {
  unitType: __type(name: "Unit") {
    ...FullType
  }
  unitField: __type(name: "Query") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"unitField":{"enumValues":null,"fields":[{"args":[],"deprecationReason":null,"isDeprecated":false,"name":"deity","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"Deity","ofType":null}}},{"args":[],"deprecationReason":null,"isDeprecated":false,"name":"character","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"UNION","name":"Character","ofType":null}}}}},{"args":[{"defaultValue":null,"name":"monster","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"INPUT_OBJECT","name":"Monster","ofType":null}}}],"deprecationReason":null,"isDeprecated":false,"name":"showMonster","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}}},{"args":[],"deprecationReason":null,"isDeprecated":false,"name":"unitType","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"ENUM","name":"Unit","ofType":null}}}],"inputFields":null,"interfaces":[],"kind":"OBJECT","name":"Query","possibleTypes":null},"unitType":{"enumValues":[{"deprecationReason":null,"isDeprecated":false,"name":"Unit"}],"fields":null,"inputFields":null,"interfaces":null,"kind":"ENUM","name":"Unit","possibleTypes":null}}}'),  #2100 (line in Coconut source)
    ("Inference/type-inference/resolving/complexUnion", """{
  character {
    ## regular union
    __typename
    ... on Deity {
      name
    }

    ... on Creature {
      creatureName
      creatureAge
    }

    ... on BoxedDeity {
      boxedDeity {
        power
      }
    }

    ... on ScalarRecord {
      scalarText
    }

    ... on CharacterAge {
      _0
    }

    ... on SomeDeity {
      _0 {
        name
        power
      }
    }

    ... on SomeCompound {
      _0
      _1
    }

    ... on Zeus {
      _
    }
  }
}
""", "", r'{"data":{"character":[{"__typename":"Deity","name":"Morpheus"},{"__typename":"Creature","creatureName":"Lamia","creatureAge":205},{"__typename":"BoxedDeity","boxedDeity":{"power":"Shapeshift"}},{"__typename":"ScalarRecord","scalarText":"Some Text"},{"__typename":"SomeDeity","_0":{"name":"Morpheus","power":"Shapeshift"}},{"__typename":"CharacterAge","_0":12},{"__typename":"SomeCompound","_0":21,"_1":"some text"},{"__typename":"Zeus","_":"Unit"},{"__typename":"Cronus"}]}}'),  #2145 (line in Coconut source)
    ("Inference/type-inference/resolving/input/fail", """{
  empty: showMonster(monster: {})
  multiple: showMonster(
    monster: { Hydra: { name: "someName", age: 12 }, UnidentifiedMonster: Unit }
  )
}
""", "", r'{"errors":[{"message":"Argument \"monster\" got invalid value. Expected type \"Monster!\" found {}. Exclusive input objects must provide a value for at least one field.","locations":[{"line":2,"column":22}]},{"message":"Argument \"monster\" got invalid value. Expected type \"Monster!\" found { Hydra: { name: \"someName\", age: 12 }, UnidentifiedMonster: Unit }. Exclusive input objects are not allowed to provide values for multiple fields.","locations":[{"line":4,"column":5}]}]}'),  #2152 (line in Coconut source)
    ("Inference/type-inference/resolving/input/success", """{
  object: showMonster(monster: { Hydra: { name: "someName", age: 12 } })
  record: showMonster(monster: { Cerberus: { name: "someName" } })
  enum: showMonster(monster: { UnidentifiedMonster: Unit })
}
""", "", r'{"data":{"object":"MonsterHydra (Hydra {name = \"someName\", age = 12})","record":"Cerberus {name = \"someName\"}","enum":"UnidentifiedMonster"}}'),  #2158 (line in Coconut source)
    ("Inference/type-inference/resolving/object", """{
  deity {
    name
    power
  }
}
""", "", r'{"data":{"deity":{"name":"Morpheus","power":"Shapeshift"}}}'),  #2165 (line in Coconut source)
    ("Inference/union-type/cannotBeSpreadOnType", """{
  union {
    ...FC
  }
}

fragment FC on C {
  cText
}
""", "", r'{"errors":[{"message":"Fragment \"FC\" cannot be spread here as objects of type \"A\", \"B\" can never be of type \"C\".","locations":[{"line":3,"column":5}]}]}'),  #2175 (line in Coconut source)
    ("Inference/union-type/fragmentOnAAndB", """{
  union {
    __typename
    ...FA
    ...FB
  }
}

fragment FA on A {
  aText
}

fragment FB on B {
  bText
}""", "", r'{"data":{"union":[{"__typename":"A","aText":"at"},{"__typename":"B","bText":"bt"}]}}'),  #2190 (line in Coconut source)
    ("Inference/union-type/fragmentOnlyOnA", """{
  union {
    ...FA
  }
}

fragment FA on A {
  aText
}""", "", r'{"data":{"union":[{"aText":"at"},{}]}}'),  #2199 (line in Coconut source)
    ("Inference/union-type/inlineFragment/cannotBeSpreadOnType", """{
  union {
    ... on C {
      aText
    }
  }
}
""", "", r'{"errors":[{"message":"Fragment cannot be spread here as objects of type \"A\", \"B\" can never be of type \"C\".","locations":[{"line":3,"column":5}]}]}'),  #2207 (line in Coconut source)
    ("Inference/union-type/inlineFragment/fragmentOnAAndB", """{
  union {
    __typename
    ... on A {
      aText
    }
    ... on B {
      bText
    }
  }
}
""", "", r'{"data":{"union":[{"__typename":"A","aText":"at"},{"__typename":"B","bText":"bt"}]}}'),  #2219 (line in Coconut source)
    ("Inference/union-type/selectionWithoutFragmentNotAllowed", """{
  union {
    ...FA
    aText
  }
}

fragment FA on A {
  aText
}""", "", r'{"errors":[{"message":"Cannot query field \"aText\" on type \"Sum\".","locations":[{"line":4,"column":5}]}]}'),  #2229 (line in Coconut source)
    ("Inference/wrapped-type/ignoreMutationResolver", """query Get__Type {
  __type(name: "Mutation") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"Mutation","fields":[{"name":"mut1","args":[],"type":{"kind":"OBJECT","name":"WA","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"mut2","args":[],"type":{"kind":"OBJECT","name":"WrappedIntInt","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"mut3","args":[],"type":{"kind":"OBJECT","name":"WrappedWrappedTextIntText","ofType":null},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2236 (line in Coconut source)
    ("Inference/wrapped-type/ignoreQueryResolver", """query Get__Type {
  __type(name: "Query") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"Query","fields":[{"name":"a1","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"WA","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"a2","args":[],"type":{"kind":"OBJECT","name":"WrappedIntInt","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"a3","args":[],"type":{"kind":"OBJECT","name":"WrappedWrappedTextIntText","ofType":null},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2243 (line in Coconut source)
    ("Inference/wrapped-type/ignoreSubscriptionResolver", """query Get__Type {
  __type(name: "Subscription") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"Subscription","fields":[{"name":"sub1","args":[],"type":{"kind":"OBJECT","name":"WA","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"sub2","args":[],"type":{"kind":"OBJECT","name":"WrappedIntInt","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"sub3","args":[],"type":{"kind":"OBJECT","name":"WrappedWrappedTextIntText","ofType":null},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2250 (line in Coconut source)
    ("Inference/wrapped-type/validWrappedTypes", """{
  a1 {
    aText
  }
}
""", "", r'{"data":{"a1":{"aText":"test1"}}}'),  #2256 (line in Coconut source)
    ("Directive/definition/introspect-directive", """query Get__Type {
  __schema {
    directives {
      name
      description
      locations
      args {
        ...InputValue
      }
    }
  }
}

fragment InputValue on __InputValue {
  name
  type {
    ...TypeRef
  }
  defaultValue
}

fragment TypeRef on __Type {
  kind
  name
  ofType {
    kind
    name
    ofType {
      kind
      name
      ofType {
        kind
        name
        ofType {
          kind
          name
          ofType {
            kind
            name
            ofType {
              kind
              name
              ofType {
                kind
                name
              }
            }
          }
        }
      }
    }
  }
}
""", "", r'{"data":{"__schema":{"directives":[{"args":[{"defaultValue":null,"name":"name","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}}},{"defaultValue":null,"name":"isLimited","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Boolean","ofType":null}}}],"description":null,"locations":["OBJECT"],"name":"Power"},{"args":[{"defaultValue":null,"name":"reason","type":{"kind":"SCALAR","name":"String","ofType":null}}],"description":"\nMarks an element of a GraphQL schema as no longer supported.\n","locations":["FIELD_DEFINITION","ENUM_VALUE"],"name":"deprecated"},{"args":[{"defaultValue":null,"name":"if","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Boolean","ofType":null}}}],"description":"\nDirects the executor to include this field or fragment only when the `if` argument is true.\n","locations":["FIELD","FRAGMENT_SPREAD","INLINE_FRAGMENT"],"name":"include"},{"args":[{"defaultValue":null,"name":"if","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Boolean","ofType":null}}}],"description":"\nDirects the executor to skip this field or fragment when the `if` argument is true.\n","locations":["FIELD","FRAGMENT_SPREAD","INLINE_FRAGMENT"],"name":"skip"}]}}}'),  #2310 (line in Coconut source)
    ("Directive/definition/introspect-enum", """query Get__Type {
  city: __type(name: "City") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"city":{"enumValues":[{"deprecationReason":null,"isDeprecated":false,"name":"Athens"},{"deprecationReason":null,"isDeprecated":true,"name":"Sparta"},{"deprecationReason":null,"isDeprecated":false,"name":"Corinth"},{"deprecationReason":"oracle left the place","isDeprecated":true,"name":"Delphi"},{"deprecationReason":"for some reason","isDeprecated":true,"name":"Argos"}],"fields":null,"inputFields":null,"interfaces":null,"kind":"ENUM","name":"City","possibleTypes":null}}}'),  #2317 (line in Coconut source)
    ("Directive/definition/introspect-type", """query Get__Type {
  deity: __type(name: "Deity") {
    ...FullType
  }
  shouldBeNull: __type(name: "MythologyDeity") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"deity":{"enumValues":null,"fields":[{"args":[],"deprecationReason":null,"isDeprecated":false,"name":"deityName","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}}},{"args":[],"deprecationReason":null,"isDeprecated":true,"name":"deprecatedField","type":{"kind":"SCALAR","name":"String","ofType":null}},{"args":[],"deprecationReason":"this should be deprecated","isDeprecated":true,"name":"deprecatedFieldWithReason","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Boolean","ofType":null}}}],"inputFields":null,"interfaces":[],"kind":"OBJECT","name":"Deity","possibleTypes":null},"shouldBeNull":null}}'),  #2327 (line in Coconut source)
    ("Directive/enum-visitor/description", """query Get__Type {
  city: __type(name: "City") {
    name
    enumValues{
      description
    }
  }
}
""", "", r'{"data":{"city":{"enumValues":[{"description":null},{"description":"city of warriors"},{"description":null},{"description":"city of oracle"},{"description":"city of argonauts"}],"name":"City"}}}'),  #2336 (line in Coconut source)
    ("Directive/enum-visitor/name-decode", """query Get__Type {
  printCities(cities: [_athens, sparta, corinth, delphi, argos])
}
""", "", r'{"data":{"printCities":"[Athens,Sparta,CORINTH__UGLY_ENUM_NAME,Delphi,ARgos]"}}'),  #2340 (line in Coconut source)
    ("Directive/enum-visitor/name-encode", """query Get__Type {
  cities
}
""", "", r'{"data":{"cities":["_athens","sparta","corinth","delphi","argos"]}}'),  #2344 (line in Coconut source)
    ("Directive/enum-visitor/name-introspection", """query Get__Type {
  city: __type(name: "City") {
    name
    enumValues {
      name
    }
  }
}
""", "", r'{"data":{"city":{"enumValues":[{"name":"_athens"},{"name":"sparta"},{"name":"corinth"},{"name":"delphi"},{"name":"argos"}],"name":"City"}}}'),  #2353 (line in Coconut source)
    ("Directive/field-visitor/description", """query Get__Type {
  city: __type(name: "Deity") {
    kind
    name
    fields {
      description
    }
  }
}
""", "", r'{"data":{"city":{"fields":[{"description":"name of the deity"},{"description":"extraterrestrial ability"}],"kind":"OBJECT","name":"Deity"}}}'),  #2363 (line in Coconut source)
    ("Directive/field-visitor/name-decode", """query Get__Type {
  printDeity(deity: { name: "Zeus", power: "Shapeshifting" })
}
""", "", r'{"data":{"printDeity":"Deity {n = \"Zeus\", p = Just \"Shapeshifting\"}"}}'),  #2367 (line in Coconut source)
    ("Directive/field-visitor/name-encode", """query Get__Type {
  deity {
    name
    power
  }
}
""", "", r'{"data":{"deity":{"name":"Morpheus","power":"Shapeshifting"}}}'),  #2374 (line in Coconut source)
    ("Directive/field-visitor/name-introspection", """query Get__Type {
  city: __type(name: "Deity") {
    kind
    name
    fields {
      name
    }
  }
}
""", "", r'{"data":{"city":{"fields":[{"name":"name"},{"name":"power"}],"kind":"OBJECT","name":"Deity"}}}'),  #2384 (line in Coconut source)
    ("Directive/type-visitor/description", """query Get__Type {
  city: __type(name: "Deity") {
    kind
    name
    description
  }
}
""", "", r'{"data":{"city":{"description":"A supernatural being considered divine and sacred","kind":"OBJECT","name":"Deity"}}}')]  #2392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1464 (line in Coconut source)

NAMED: T.List[(_coconut.typing.Tuple[str, str, str, str])] = [  #2395 (line in Coconut source)
    ("NamedResolvers/tests/deities", """query {
  deities {
    name
    power
  }
}
""", "", r'{"data":{"deities":[{"name":"Zeus","power":["Thunderbolt"]},{"name":"Morpheus","power":["Shapeshifting"]}]}}'),  #2402 (line in Coconut source)
    ("NamedResolvers/tests/deities-ext", """query {
  deities {
    name
    power
    realm {
      name
    }
  }
}
""", "", r'{"data":{"deities":[{"name":"Zeus","realm":{"name":"Mount Olympus"},"power":["Thunderbolt"]},{"name":"Morpheus","realm":{"name":"Fictional world of dreams"},"power":["Shapeshifting"]}]}}'),  #2412 (line in Coconut source)
    ("NamedResolvers/tests/deity-by-id", """query {
  deity(id: "zeus") {
    name
    power
  }
}
""", "", r'{"data":{"deity":{"name":"Zeus","power":["Thunderbolt"]}}}'),  #2419 (line in Coconut source)
    ("NamedResolvers/tests/deity-ext-by-id", """query {
  deity(id: "zeus") {
    name
    power
    realm {
      name
    }
  }
}
""", "", r'{"data":{"deity":{"name":"Zeus","realm":{"name":"Mount Olympus"},"power":["Thunderbolt"]}}}'),  #2429 (line in Coconut source)
    ("NamedResolvers/tests/deity-scalars", """query {
  deities {
    description
  }
}
""", "", r'{"data":{"deities":[{"description":"the king of the gods"},{"description":"the god of dreams"}]}}'),  #2435 (line in Coconut source)
    ("NamedResolvers/tests/deity-simple", """query {
  deity(id: "") {
    name
    power
  }
}
""", "", r'{"data":{"deity":null}}'),  #2442 (line in Coconut source)
    ("NamedResolvers/tests/entities", """query {
  entities {
    ... on Realm {
      __typename
      name
      owner {
        name
        power
        realm {
          name
          owner {
            name
          }
        }
      }
    }
    ... on Deity {
      __typename
      name
      power
    }
  }
}
""", "", r'{"data":{"entities":[{"name":"Zeus","__typename":"Deity","power":["Thunderbolt"]},{"name":"Morpheus","__typename":"Deity","power":["Shapeshifting"]},{"owner":{"name":"Zeus","realm":{"owner":{"name":"Zeus"},"name":"Mount Olympus"},"power":["Thunderbolt"]},"name":"Mount Olympus","__typename":"Realm"},{"owner":{"name":"Morpheus","realm":{"owner":{"name":"Morpheus"},"name":"Fictional world of dreams"},"power":["Shapeshifting"]},"name":"Fictional world of dreams","__typename":"Realm"}]}}'),  #2466 (line in Coconut source)
    ("NamedResolvers/tests/entity-by-id", """query {
  zeus: entity(id: "zeus") {
    __typename
    ... on Deity {
      name
      power
    }
  }
  olympus: entity(id: "olympus") {
    __typename
    ... on Realm {
      name
      owner {
        name
      }
    }
  }
}
""", "", r'{"data":{"zeus":{"__typename":"Deity","name":"Zeus","power":["Thunderbolt"]},"olympus":{"__typename":"Realm","name":"Mount Olympus","owner":{"name":"Zeus"}}}}'),  #2485 (line in Coconut source)
    ("NamedResolvers/tests/entity-ext-by-id", """query {
  zeus: entity(id: "zeus") {
    ... on Deity {
      __typename
      name
      power
    }
  }
  olympus: entity(id: "olympus") {
    ... on Realm {
      name
      owner {
        name
        power
        realm {
          name
          owner {
            name
          }
        }
      }
    }
  }
}
""", "", r'{"data":{"zeus":{"__typename":"Deity","name":"Zeus","power":["Thunderbolt"]},"olympus":{"name":"Mount Olympus","owner":{"name":"Zeus","realm":{"name":"Mount Olympus","owner":{"name":"Zeus"}},"power":["Thunderbolt"]}}}}'),  #2510 (line in Coconut source)
    ("NamedResolvers/tests/realm-by-id", """query {
  realm(id: "olympus") {
    name
  }
}
""", "", r'{"data":{"realm":{"name":"Mount Olympus"}}}'),  #2516 (line in Coconut source)
    ("NamedResolvers/tests/realm-ext-by-id", """query {
  realm(id: "olympus") {
    name
    owner {
      name
      power
      realm {
        name
        owner {
          name
        }
      }
    }
  }
}
""", "", r'{"data":{"realm":{"owner":{"name":"Zeus","realm":{"owner":{"name":"Zeus"},"name":"Mount Olympus"},"power":["Thunderbolt"]},"name":"Mount Olympus"}}}'),  #2532 (line in Coconut source)
    ("NamedResolvers/tests/realm-scalars", """query {
  realms {
    description
  }
}
""", "", r'{"data":{"realms":[{"description":"Mountain"},{"description":"Dreams"}]}}'),  #2538 (line in Coconut source)
    ("NamedResolvers/tests/realm-simple", """query {
  realm(id: "") {
    name
  }
}
""", "", r'{"data":{"realm":null}}'),  #2544 (line in Coconut source)
    ("NamedResolvers/tests/realms", """query {
  realms {
    name
    owner {
      name
      power
      realm {
        name
        owner {
          name
        }
      }
    }
  }
}
""", "", r'{"data":{"realms":[{"owner":{"name":"Zeus","realm":{"owner":{"name":"Zeus"},"name":"Mount Olympus"},"power":["Thunderbolt"]},"name":"Mount Olympus"},{"owner":{"name":"Morpheus","realm":{"owner":{"name":"Morpheus"},"name":"Fictional world of dreams"},"power":["Shapeshifting"]},"name":"Fictional world of dreams"}]}}')]  #2560 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #2395 (line in Coconut source)

HOLISTIC: T.List[(_coconut.typing.Tuple[str, str, str, str])] = [  #2563 (line in Coconut source)
    ("holistic/arguments/nameConflict", """{
  user {
    address(comment: "", comment: "") {
      city
    }
  }
}
""", "", r'{"errors":[{"message":"There can Be only One Argument Named \"comment\"","locations":[{"line":3,"column":13}]},{"message":"There can Be only One Argument Named \"comment\"","locations":[{"line":3,"column":26}]}]}'),  #2571 (line in Coconut source)
    ("holistic/arguments/undefinedArgument", """{
  user {
    address {
      city
    }
  }
}""", "", r'{"errors":[{"message":"Field \"address\" argument \"coordinates\" is required but not provided.","locations":[{"line":3,"column":5}]}]}'),  #2578 (line in Coconut source)
    ("holistic/arguments/unknownArguments", """{
  user (name:bal , parent:sa ) {
    name
  }
}""", "", r'{"errors":[{"message":"Unknown Argument \"name\" on Field \"user\".","locations":[{"line":2,"column":9}]},{"message":"Unknown Argument \"parent\" on Field \"user\".","locations":[{"line":2,"column":20}]}]}'),  #2583 (line in Coconut source)
    ("holistic/failure/resolveFailure", """{
  fail1
  fail2
}
""", "", r'{"errors":[{"message":"Failure on Resolving Field \"fail1\": fail with Either","locations":[{"line":2,"column":3}]},{"message":"Failure on Resolving Field \"fail2\": fail with MonadFail","locations":[{"line":3,"column":3}]}]}'),  #2588 (line in Coconut source)
    ("holistic/fragment/cannotBeSpreadOnType", """{
  user {
    ...UserFragment
  }
}
fragment UserFragment on Address {
  houseNumber
}
""", "", r'{"errors":[{"message":"Fragment \"UserFragment\" cannot be spread here as objects of type \"User\", \"Person\" can never be of type \"Address\".","locations":[{"line":3,"column":5}]}]}'),  #2597 (line in Coconut source)
    ("holistic/fragment/conditionTypeViolation", """{
  user {
    ...MyFragment
  }
}
fragment MyFragment on Coordinates {
  latitude
}""", "", r'{"errors":[{"message":"Fragment \"MyFragment\" cannot condition on non composite type \"Coordinates\".","locations":[{"line":6,"column":10}]}]}'),  #2605 (line in Coconut source)
    ("holistic/fragment/inlineFragment", """{
  user {
    ... on User {
      name
    }
  }
}
""", "", r'{"data":{"user":{"name":"testName"}}}'),  #2613 (line in Coconut source)
    ("holistic/fragment/inlineFragmentTypeMismatch", """{
  user {
    ... on Address {
      name
    }
  }
}
""", "", r'{"errors":[{"message":"Fragment cannot be spread here as objects of type \"User\", \"Person\" can never be of type \"Address\".","locations":[{"line":3,"column":5}]}]}'),  #2621 (line in Coconut source)
    ("holistic/fragment/loopingFragment", """{
  user {
    email
  }
}

fragment A on User {
  ...D
  ...C
}

fragment B on User {
  ...C
}

fragment C on User {
  ...A
}

fragment D on User {
\tname
}""", "", r'{"errors":[{"message":"Fragment \"A\" is never used.","locations":[{"line":7,"column":10}]},{"message":"Cannot spread fragment \"C\" within itself via \"C\", \"B\", \"C\", \"A\".","locations":[{"line":9,"column":3},{"line":12,"column":10},{"line":13,"column":3},{"line":17,"column":3}]},{"message":"Cannot spread fragment \"C\" within itself via \"C\", \"C\", \"A\".","locations":[{"line":9,"column":3},{"line":16,"column":10},{"line":17,"column":3}]},{"message":"Fragment \"B\" is never used.","locations":[{"line":12,"column":10}]},{"message":"Fragment \"C\" is never used.","locations":[{"line":16,"column":10}]},{"message":"Cannot spread fragment \"A\" within itself via \"A\", \"A\", \"C\".","locations":[{"line":17,"column":3},{"line":7,"column":10},{"line":9,"column":3}]},{"message":"Fragment \"D\" is never used.","locations":[{"line":20,"column":10}]}]}'),  #2643 (line in Coconut source)
    ("holistic/fragment/nameCollision", """{
  user {
    email
    ...F
  }
}

fragment F on User {
  name
}

fragment F on User {
  name
}""", "", r'{"errors":[{"message":"There can be only one fragment named \"F\".","locations":[{"line":8,"column":10}]},{"message":"There can be only one fragment named \"F\".","locations":[{"line":12,"column":10}]}]}'),  #2657 (line in Coconut source)
    ("holistic/fragment/unknownConditionType", """{
  user {
    ...MyFragment
  }
}
fragment MyFragment on BjsK {
  name
}""", "", r'{"errors":[{"message":"Unknown type \"BjsK\".","locations":[{"line":6,"column":10}]}]}'),  #2665 (line in Coconut source)
    ("holistic/fragment/unknownTargetType", """{
  user {
    name
    ...Bo
  }
}

fragment Bo on XYZ {
  name
}
""", "", r'{"errors":[{"message":"Unknown type \"XYZ\".","locations":[{"line":8,"column":10}]}]}'),  #2676 (line in Coconut source)
    ("holistic/fragment/unusedFragment", """{
  user {
    email
    ...A
  }
}

fragment A on User {
  ...B
}

fragment B on User {
  name
}

fragment C on User {
  ...D
}

fragment D on User {
  email
}""", "", r'{"errors":[{"message":"Fragment \"C\" is never used.","locations":[{"line":16,"column":10}]},{"message":"Fragment \"D\" is never used.","locations":[{"line":20,"column":10}]}]}'),  #2698 (line in Coconut source)
    ("holistic/introspection/defaultTypes/Boolean", """query Get__Type {
  __type(name: "Boolean") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"SCALAR","name":"Boolean","fields":null,"inputFields":null,"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #2705 (line in Coconut source)
    ("holistic/introspection/defaultTypes/Float", """query Get__Type {
  __type(name: "Float") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"SCALAR","name":"Float","fields":null,"inputFields":null,"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #2712 (line in Coconut source)
    ("holistic/introspection/defaultTypes/ID", """query Get__Type {
  __type(name: "ID") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"SCALAR","name":"ID","fields":null,"inputFields":null,"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #2719 (line in Coconut source)
    ("holistic/introspection/defaultTypes/Int", """query Get__Type {
  __type(name: "Int") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"SCALAR","name":"Int","fields":null,"inputFields":null,"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #2726 (line in Coconut source)
    ("holistic/introspection/defaultTypes/String", """query Get__Type {
  __type(name: "String") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"SCALAR","name":"String","fields":null,"inputFields":null,"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #2733 (line in Coconut source)
    ("holistic/introspection/deprecated/enumValue", """{
  __type(name: "TestEnum") {
    enumValues {
      name
      isDeprecated
      deprecationReason
    }
  }
}
""", "", r'{"data":{"__type":{"enumValues":[{"name":"EnumA","isDeprecated":false,"deprecationReason":null},{"name":"EnumB","isDeprecated":true,"deprecationReason":"test deprecation enumValue"},{"name":"EnumC","isDeprecated":true,"deprecationReason":null}]}}}'),  #2743 (line in Coconut source)
    ("holistic/introspection/deprecated/field", """{
  __type(name: "Address") {
    fields {
      name
      isDeprecated
      deprecationReason
    }
  }
}
""", "", r'{"data":{"__type":{"fields":[{"name":"city","isDeprecated":true,"deprecationReason":"test deprecation field with reason"},{"name":"street","isDeprecated":true,"deprecationReason":null},{"name":"houseNumber","isDeprecated":false,"deprecationReason":null}]}}}'),  #2753 (line in Coconut source)
    ("holistic/introspection/description/enum", """{
  __type(name: "TestEnum") {
    description
    enumValues {
      name
      description
    }
  }
}
""", "", r'{"data":{"__type":{"description":"\ntype Description: TestEnum\n\nsome random enums for test\n","enumValues":[{"name":"EnumA","description":"\n  enumValue Description: EnumA\n  "},{"name":"EnumB","description":null},{"name":"EnumC","description":"\n  enumValue Description: EnumC\n  "}]}}}'),  #2763 (line in Coconut source)
    ("holistic/introspection/description/inputObject", """{
  __type(name: "Coordinates") {
    description
    inputFields {
      name
      description
    }
  }
}
""", "", r'{"data":{"__type":{"description":"\ntype Description: Coordinates\n\nsome random text\n","inputFields":[{"name":"latitude","description":"\n  inputValue Description: latitude\n  "},{"name":"longitude","description":"\n  inputValue Description: longitude\n  some random inputValue details\n  "}]}}}'),  #2773 (line in Coconut source)
    ("holistic/introspection/description/object", """{
  __type(name: "Address") {
    description
    fields {
      name
      description
      args {
        name
        description
      }
    }
  }
}
""", "", r'{"data":{"__type":{"description":"\ntype Description:\n\n  Address\n","fields":[{"name":"city","description":"\n  field Description: city\n  ","args":[]},{"name":"street","description":null,"args":[{"name":"argInputObject","description":"\n    argument Description: inputObject\n    "},{"name":"argMaybeString","description":null}]},{"name":"houseNumber","description":null,"args":[]}]}}}'),  #2787 (line in Coconut source)
    ("holistic/introspection/description/union", """{
  __type(name: "TestUnion") {
    description
  }
}
""", "", r'{"data":{"__type":{"description":"\ntype Description: TestUnion\n\nsome random text for union type\n"}}}'),  #2793 (line in Coconut source)
    ("holistic/introspection/directives/default", """# introspect directives
query Get__Type {
  __schema {
    directives {
      name
      description
      locations
      args {
        ...InputValue
      }
    }
  }
}

fragment InputValue on __InputValue {
  name
  type {
    ...TypeRef
  }
  defaultValue
}

fragment TypeRef on __Type {
  kind
  name
  ofType {
    kind
    name
    ofType {
      kind
      name
      ofType {
        kind
        name
        ofType {
          kind
          name
          ofType {
            kind
            name
            ofType {
              kind
              name
              ofType {
                kind
                name
              }
            }
          }
        }
      }
    }
  }
}
""", "", r'{"data":{"__schema":{"directives":[{"args":[{"defaultValue":null,"name":"text","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}}}],"description":null,"locations":["ENUM_VALUE","FIELD_DEFINITION","INPUT_FIELD_DEFINITION","OBJECT","ENUM","INPUT_OBJECT","UNION","SCALAR","INTERFACE","ARGUMENT_DEFINITION"],"name":"Describe"},{"args":[{"defaultValue":null,"name":"reason","type":{"kind":"SCALAR","name":"String","ofType":null}}],"description":"\nMarks an element of a GraphQL schema as no longer supported.\n","locations":["FIELD_DEFINITION","ENUM_VALUE"],"name":"deprecated"},{"args":[{"defaultValue":null,"name":"if","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Boolean","ofType":null}}}],"description":"\nDirects the executor to include this field or fragment only when the `if` argument is true.\n","locations":["FIELD","FRAGMENT_SPREAD","INLINE_FRAGMENT"],"name":"include"},{"args":[{"defaultValue":null,"name":"if","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Boolean","ofType":null}}}],"description":"\nDirects the executor to skip this field or fragment when the `if` argument is true.\n","locations":["FIELD","FRAGMENT_SPREAD","INLINE_FRAGMENT"],"name":"skip"}]}}}'),  #2848 (line in Coconut source)
    ("holistic/introspection/interface", """query Get__Type {
  person {
    name
  }
  interface: __type(name: "Person") {
    ...FullType
  }
  user: __type(name: "User") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"person":{"name":"test Person Name"},"interface":{"kind":"INTERFACE","name":"Person","fields":[{"name":"name","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":null,"enumValues":null,"possibleTypes":[{"kind":"OBJECT","name":"User","ofType":null}]},"user":{"kind":"OBJECT","name":"User","fields":[{"name":"name","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"email","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"address","args":[{"name":"coordinates","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"INPUT_OBJECT","name":"Coordinates","ofType":null}},"defaultValue":null},{"name":"comment","type":{"kind":"SCALAR","name":"String","ofType":null},"defaultValue":null}],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"Address","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"office","args":[{"name":"zipCode","type":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Int","ofType":null}}},"defaultValue":null},{"name":"cityID","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"ENUM","name":"TestEnum","ofType":null}},"defaultValue":null}],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"Address","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"friend","args":[],"type":{"kind":"OBJECT","name":"User","ofType":null},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[{"kind":"INTERFACE","name":"Person","ofType":null}],"enumValues":null,"possibleTypes":null}}}'),  #2861 (line in Coconut source)
    ("holistic/introspection/kinds/ENUM", """query Get__Type {
  __type(name: "TestEnum") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"ENUM","name":"TestEnum","fields":null,"inputFields":null,"interfaces":null,"enumValues":[{"name":"EnumA","isDeprecated":false,"deprecationReason":null},{"name":"EnumB","isDeprecated":true,"deprecationReason":"test deprecation enumValue"},{"name":"EnumC","isDeprecated":true,"deprecationReason":null}],"possibleTypes":null}}}'),  #2868 (line in Coconut source)
    ("holistic/introspection/kinds/INPUT_OBJECT", """query Get__Type {
  __type(name: "TestInputObject") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"INPUT_OBJECT","name":"TestInputObject","fields":null,"inputFields":[{"name":"fieldTestScalar","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"TestScalar","ofType":null}},"defaultValue":null},{"name":"fieldNestedInputObject","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"INPUT_OBJECT","name":"NestedInputObject","ofType":null}}},"defaultValue":null}],"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #2875 (line in Coconut source)
    ("holistic/introspection/kinds/OBJECT", """query Get__Type {
  __type(name: "Address") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"Address","fields":[{"name":"city","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":true,"deprecationReason":"test deprecation field with reason"},{"name":"street","args":[{"name":"argInputObject","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"INPUT_OBJECT","name":"TestInputObject","ofType":null}},"defaultValue":null},{"name":"argMaybeString","type":{"kind":"SCALAR","name":"String","ofType":null},"defaultValue":null}],"type":{"kind":"LIST","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String"}}}}}}}},"isDeprecated":true,"deprecationReason":null},{"name":"houseNumber","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Int","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2882 (line in Coconut source)
    ("holistic/introspection/kinds/SCALAR", """query Get__Type {
  __type(name: "TestScalar") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"SCALAR","name":"TestScalar","fields":null,"inputFields":null,"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #2889 (line in Coconut source)
    ("holistic/introspection/kinds/UNION", """query Get__Type {
  __type(name: "TestUnion") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"UNION","name":"TestUnion","fields":null,"inputFields":null,"interfaces":null,"enumValues":null,"possibleTypes":[{"kind":"OBJECT","name":"User","ofType":null},{"kind":"OBJECT","name":"Address","ofType":null}]}}}'),  #2896 (line in Coconut source)
    ("holistic/introspection/schemaTypes/__Directive", """query Get__Type {
  __type(name: "__Directive") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"__Directive","fields":[{"name":"name","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"description","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"locations","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"ENUM","name":"__DirectiveLocation","ofType":null}}}},"isDeprecated":false,"deprecationReason":null},{"name":"args","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__InputValue","ofType":null}}}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2903 (line in Coconut source)
    ("holistic/introspection/schemaTypes/__DirectiveLocation", """query Get__Type {
  __type(name: "__DirectiveLocation") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"ENUM","name":"__DirectiveLocation","fields":null,"inputFields":null,"interfaces":null,"enumValues":[{"name":"QUERY","isDeprecated":false,"deprecationReason":null},{"name":"MUTATION","isDeprecated":false,"deprecationReason":null},{"name":"SUBSCRIPTION","isDeprecated":false,"deprecationReason":null},{"name":"FIELD","isDeprecated":false,"deprecationReason":null},{"name":"FRAGMENT_DEFINITION","isDeprecated":false,"deprecationReason":null},{"name":"FRAGMENT_SPREAD","isDeprecated":false,"deprecationReason":null},{"name":"INLINE_FRAGMENT","isDeprecated":false,"deprecationReason":null},{"name":"SCHEMA","isDeprecated":false,"deprecationReason":null},{"name":"SCALAR","isDeprecated":false,"deprecationReason":null},{"name":"OBJECT","isDeprecated":false,"deprecationReason":null},{"name":"FIELD_DEFINITION","isDeprecated":false,"deprecationReason":null},{"name":"ARGUMENT_DEFINITION","isDeprecated":false,"deprecationReason":null},{"name":"INTERFACE","isDeprecated":false,"deprecationReason":null},{"name":"UNION","isDeprecated":false,"deprecationReason":null},{"name":"ENUM","isDeprecated":false,"deprecationReason":null},{"name":"ENUM_VALUE","isDeprecated":false,"deprecationReason":null},{"name":"INPUT_OBJECT","isDeprecated":false,"deprecationReason":null},{"name":"INPUT_FIELD_DEFINITION","isDeprecated":false,"deprecationReason":null}],"possibleTypes":null}}}'),  #2910 (line in Coconut source)
    ("holistic/introspection/schemaTypes/__EnumValue", """query Get__Type {
  __type(name: "__EnumValue") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"__EnumValue","fields":[{"name":"name","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"description","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"isDeprecated","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Boolean","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"deprecationReason","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2917 (line in Coconut source)
    ("holistic/introspection/schemaTypes/__Field", """query Get__Type {
  __type(name: "__Field") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"__Field","fields":[{"name":"name","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"description","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"args","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__InputValue","ofType":null}}}},"isDeprecated":false,"deprecationReason":null},{"name":"type","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__Type","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"isDeprecated","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"Boolean","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"deprecationReason","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2924 (line in Coconut source)
    ("holistic/introspection/schemaTypes/__InputValue", """query Get__Type {
  __type(name: "__InputValue") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"__InputValue","fields":[{"name":"name","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"description","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"type","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__Type","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"defaultValue","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2931 (line in Coconut source)
    ("holistic/introspection/schemaTypes/__Schema", """query Get__Type {
  __type(name: "__Schema") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"__Schema","fields":[{"name":"types","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__Type","ofType":null}}}},"isDeprecated":false,"deprecationReason":null},{"name":"queryType","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__Type","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"mutationType","args":[],"type":{"kind":"OBJECT","name":"__Type","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"subscriptionType","args":[],"type":{"kind":"OBJECT","name":"__Type","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"directives","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__Directive","ofType":null}}}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2938 (line in Coconut source)
    ("holistic/introspection/schemaTypes/__Type", """query Get__Type {
  __type(name: "__Type") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"OBJECT","name":"__Type","fields":[{"name":"kind","args":[],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"ENUM","name":"__TypeKind","ofType":null}},"isDeprecated":false,"deprecationReason":null},{"name":"name","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"description","args":[],"type":{"kind":"SCALAR","name":"String","ofType":null},"isDeprecated":false,"deprecationReason":null},{"name":"fields","args":[{"name":"includeDeprecated","type":{"kind":"SCALAR","name":"Boolean","ofType":null},"defaultValue":"false"}],"type":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__Field","ofType":null}}},"isDeprecated":false,"deprecationReason":null},{"name":"interfaces","args":[],"type":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__Type","ofType":null}}},"isDeprecated":false,"deprecationReason":null},{"name":"possibleTypes","args":[],"type":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__Type","ofType":null}}},"isDeprecated":false,"deprecationReason":null},{"name":"enumValues","args":[{"name":"includeDeprecated","type":{"kind":"SCALAR","name":"Boolean","ofType":null},"defaultValue":"false"}],"type":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__EnumValue","ofType":null}}},"isDeprecated":false,"deprecationReason":null},{"name":"inputFields","args":[],"type":{"kind":"LIST","name":null,"ofType":{"kind":"NON_NULL","name":null,"ofType":{"kind":"OBJECT","name":"__InputValue","ofType":null}}},"isDeprecated":false,"deprecationReason":null},{"name":"ofType","args":[],"type":{"kind":"OBJECT","name":"__Type","ofType":null},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #2945 (line in Coconut source)
    ("holistic/introspection/schemaTypes/__TypeKind", """query Get__Type {
  __type(name: "__TypeKind") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"__type":{"kind":"ENUM","name":"__TypeKind","fields":null,"inputFields":null,"interfaces":null,"enumValues":[{"name":"SCALAR","isDeprecated":false,"deprecationReason":null},{"name":"OBJECT","isDeprecated":false,"deprecationReason":null},{"name":"INTERFACE","isDeprecated":false,"deprecationReason":null},{"name":"UNION","isDeprecated":false,"deprecationReason":null},{"name":"ENUM","isDeprecated":false,"deprecationReason":null},{"name":"INPUT_OBJECT","isDeprecated":false,"deprecationReason":null},{"name":"LIST","isDeprecated":false,"deprecationReason":null},{"name":"NON_NULL","isDeprecated":false,"deprecationReason":null}],"possibleTypes":null}}}'),  #2952 (line in Coconut source)
    ("holistic/namespace/enum", """query {
  testEnum(enum: EnumB)
  __type(name: "CollidingEnum") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"testEnum":["EnumB","EnumA"],"__type":{"kind":"ENUM","name":"CollidingEnum","fields":null,"inputFields":null,"interfaces":null,"enumValues":[{"name":"EnumA","isDeprecated":false,"deprecationReason":null},{"name":"EnumB","isDeprecated":true,"deprecationReason":"test deprecation enumValue"},{"name":"EnumC","isDeprecated":true,"deprecationReason":null}],"possibleTypes":null}}}'),  #2960 (line in Coconut source)
    ("holistic/namespace/enum-fail-on-fullname", """query {
  testEnum(enum: CollidingEnumEnumB)
}
""", "", r'{"errors":[{"message":"Argument \"enum\" got invalid value. Expected type \"CollidingEnum!\" found CollidingEnumEnumB.","locations":[{"line":2,"column":12}]}]}'),  #2964 (line in Coconut source)
    ("holistic/parsing/AnonymousOperation/mutation", """mutation {
  createUser (userID:"")  {
    name
  }
}""", "", r'{"data":{"createUser":{"name":"testName"}}}'),  #2969 (line in Coconut source)
    ("holistic/parsing/AnonymousOperation/query", """query {
  user {
    name
  }
}""", "", r'{"data":{"user":{"name":"testName"}}}'),  #2974 (line in Coconut source)
    ("holistic/parsing/AnonymousOperation/subscription", """subscription {
  newUser {
    name
  }
}""", "", r'{"data":null}'),  #2979 (line in Coconut source)
    ("holistic/parsing/complex", """query GetUsers($v: [[[ID!]]!]) {
  bla: user {
    name
  }
  user {
    email2: email
    name
    address1: address(coordinates: {longitude: [null,[[], [{uid: "1"}]]] , latitude: "" }) {
      street
    }
    address2: address(coordinates: {longitude: [], latitude: ""}) {
      street: street
      street2: street
    }
    office(zipCode: $v, cityID: HH) {
      city
      houseNumber
      ... on Address {
        street
      }
      owner {
        name
      }
    }
    home
    un1: myUnion {
      __typename
      ...UInfo
      ...AInfo
      ...City
    }
    un2: myUnion {
      __typename
      ...UInfo
      ...AInfo
      ...City
    }
  }
}

fragment UInfo on User {
  name
  myUnion {
    ...City
    __typename
  }
}

fragment City on Address {
  city
}

fragment AInfo on Address {
  street
}
""", "", r'{"errors":[{"message":"Cannot query field \"myUnion\" on type \"User\".","locations":[{"line":43,"column":3}]},{"message":"Field \"street\" argument \"argInputObject\" is required but not provided.","locations":[{"line":54,"column":3}]}]}'),  #3035 (line in Coconut source)
    ("holistic/parsing/directive/notOnArgument", """query Foo {
    someField( someArgs: { value: "" } @goo @name(name: {id:1})  )
}
""", "", r"""{"errors":[{"message":"offset=51:\nunexpected '@'\nexpecting '#', ')', Argument, or IgnoredTokens\n","locations":[{"line":2,"column":40}]}]}"""),  #3039 (line in Coconut source)
    ("holistic/parsing/directive/notOnVariable", """query Foo ($name: Int @someDir ) {
    user {
      name
    }
}
""", "", r"""{"errors":[{"message":"offset=22:\nunexpected '@'\nexpecting '!', '#', ')', '=', IgnoredTokens, or VariableDefinition\n","locations":[{"line":1,"column":23}]}]}"""),  #3045 (line in Coconut source)
    ("holistic/parsing/directive/operation", """query Foo @someDirective(name: "testName") @test2 {
  user {
    name
  }
}
""", "", r'{"errors":[{"message":"Unknown Directive \"someDirective\".","locations":[{"line":1,"column":11}]},{"message":"Unknown Directive \"test2\".","locations":[{"line":1,"column":44}]}]}'),  #3051 (line in Coconut source)
    ("holistic/parsing/directive/selection", """query Foo {
  user {
    name @skip(if: false) @deprecated @do(id: 1)
    email @someDir
  }
}
""", "", r'{"errors":[{"message":"Directive \"deprecated\" may not to be used on FIELD","locations":[{"line":3,"column":27}]},{"message":"Unknown Directive \"do\".","locations":[{"line":3,"column":39}]},{"message":"Unknown Directive \"someDir\".","locations":[{"line":4,"column":11}]}]}'),  #3058 (line in Coconut source)
    ("holistic/parsing/duplicatedFields", """{ user { email, email } }

""", "", r'{"data":{"user":{"email":""}}}'),  #3061 (line in Coconut source)
    ("holistic/parsing/extraCommas", """{
    user {name,,,email}

    user {name, ,email}

    user {name , email , }

    user {
        name,
        email
    }

    user {
        name,email
    }

    user {
        name, email
    }

    user {
        name ,email
    }
}
""", "", r'{"data":{"user":{"name":"testName","email":""}}}'),  #3086 (line in Coconut source)
    ("holistic/parsing/generousSpaces", """
 query e1 ( $v1 : [ [ Int ! ] ] ) {

 q1 {
    a2 ( a : $v1 , b : 2 )
 }
     }
""", "", r'{"errors":[{"message":"Cannot query field \"q1\" on type \"Query\".","locations":[{"line":4,"column":2}]}]}'),  #3094 (line in Coconut source)
    ("holistic/parsing/inputListValues", """query GetUsers($v1: Int!, $v2: Int!, $v3: Int!) {
  newlines: user {
    office(
      zipCode: [
        $v1 # Comment to prevent formatting
        $v2 # Comment to prevent formatting
        $v3 # Comment to prevent formatting
      ]
      cityID: EnumA
    ) {
      houseNumber
    }
  }
  commas: user {
    office(zipCode: [$v1, $v2, $v3], cityID: EnumA) {
      houseNumber
    }
  }
}
""", "{\"v1\":1,\"v2\":2,\"v3\":3}", r'{"data":{"newlines":{"office":{"houseNumber":0}},"commas":{"office":{"houseNumber":0}}}}'),  #3114 (line in Coconut source)
    ("holistic/parsing/invalidFields", """{  user { address { street< }}}
""", "", r"""{"errors":[{"message":"offset=26:\nunexpected '<'\nexpecting '}', Arguments, Directives, IgnoredTokens, Selection, or SelectionContent\n","locations":[{"line":1,"column":27}]}]}"""),  #3116 (line in Coconut source)
    ("holistic/parsing/invalidNotNullOperator", """query q1($v1: [[[Int@]@]]@) {
  q1 {
    a2(argNestedList: $v1)
  }
}
""", "", r"""{"errors":[{"message":"offset=20:\nunexpected '@'\nexpecting '!', ']', or IgnoredTokens\n","locations":[{"line":1,"column":21}]}]}"""),  #3122 (line in Coconut source)
    ("holistic/parsing/missingCloseBrace", """query q1($v1: [[[Int!]!]]!) {
  q1 {
    a2(argNestedList: $v1)
}
""", "", r"""{"errors":[{"message":"offset=66:\nunexpected end of input\nexpecting '#', '}', IgnoredTokens, or Selection\n","locations":[{"line":5,"column":1}]}]}"""),  #3127 (line in Coconut source)
    ("holistic/parsing/notNullSpacing", """query q1($v1: [[[Int ! ] ! ]] ! ) {
  q1 {
    a2(argNestedList: $v1)
  }
}
""", "{\"v1\":[null]}", r'{"errors":[{"message":"Cannot query field \"q1\" on type \"Query\".","locations":[{"line":2,"column":3}]}]}'),  #3133 (line in Coconut source)
    ("holistic/parsing/numbers", """{
  negative1(num: -1)
  negative2(num: -20232)
  negative3(num: -5.0)
  exp1(num: 1.01e4)
  exp2(num: 6.0221413e23)
}
""", "", r'{"errors":[{"message":"Cannot query field \"negative1\" on type \"Query\".","locations":[{"line":2,"column":3}]},{"message":"Cannot query field \"negative2\" on type \"Query\".","locations":[{"line":3,"column":3}]},{"message":"Cannot query field \"negative3\" on type \"Query\".","locations":[{"line":4,"column":3}]},{"message":"Cannot query field \"exp1\" on type \"Query\".","locations":[{"line":5,"column":3}]},{"message":"Cannot query field \"exp2\" on type \"Query\".","locations":[{"line":6,"column":3}]}]}'),  #3141 (line in Coconut source)
    ("holistic/parsing/singleLineComments", """# starting Comment''
# starting Comment''
query # starting Comment''
# starting Comment''
GetUsers( # starting Comment'' # starting Comment''
  $v: [# starting Comment'' # starting Comment''
  Int!] # starting Comment'' # starting Comment''
) {
  user {
    # starting Comment''
    # %&%(//
    # %&%(//
    email2: email # starting Comment'' # %&%(// # starting Comment''
    name # starting Comment''
    # starting Comment''
    # starting Comment''
    # starting Comment''

    address( # starting Comment'' # %&%(//
      coordinates: {
        # %&%(//
        longitude: 0 # starting Comment''
        latitude: "" # starting Comment'' # starting Comment'' # starting Comment''
      }
    ) {
      # starting Comment''
      ...City
    }
    office(
      zipCode: $v # starting Comment''
      cityID: EnumA # starting Comment'' # starting Comment''
    ) {
      houseNumber # starting Comment''
      # starting Comment''

      ... on Address {
        # starting Comment''

        city # starting Comment''
        # starting Comment''
        # starting Comment''
      }
    }
    # starting Comment''
  }
  # starting Comment''
}
# starting Comment''
# starting Comment''

fragment City on Address {
  # starting Comment''
  # starting Comment''
  city # starting Comment''
}
# starting Comment''
# starting Comment''
""", "", r'{"data":{"user":{"email2":"","name":"testName","address":{"city":""},"office":{"houseNumber":0,"city":""}}}}'),  #3199 (line in Coconut source)
    ("holistic/reservedNames", """{
  type(in: { data: "some data" })

  query: __type(name: "Query") {
    fields {
      name
      args {
        name
      }
    }
  }

  input: __type(name: "TypeInput") {
    inputFields {
      name
    }
  }
}
""", "", r'{"data":{"type":"some data","query":{"fields":[{"name":"user","args":[]},{"name":"testUnion","args":[]},{"name":"person","args":[]},{"name":"testEnum","args":[{"name":"enum"}]},{"name":"fail1","args":[]},{"name":"fail2","args":[]},{"name":"type","args":[{"name":"in"}]}]},"input":{"inputFields":[{"name":"data"}]}}}'),  #3218 (line in Coconut source)
    ("holistic/selection/AliasResolve", """{
  user {
    name1: name
    name2 : name
  }
}""", "", r'{"data":{"user":{"name1":"testName","name2":"testName"}}}'),  #3224 (line in Coconut source)
    ("holistic/selection/AliasUnknownField", """{
  user {
    myAlias: bla
  }
}
""", "", r'{"errors":[{"message":"Cannot query field \"bla\" on type \"User\".","locations":[{"line":3,"column":5}]}]}'),  #3230 (line in Coconut source)
    ("holistic/selection/__typename", """{
  user {
    __typename
  }
}
""", "", r'{"data":{"user":{"__typename":"User"}}}'),  #3236 (line in Coconut source)
    ("holistic/selection/directives/default/requiredArgument", """{
  user {
    name @include
    name2: name @skip
  }
}
""", "", r'{"errors":[{"message":"Directive \"include\" argument \"if\" is required but not provided.","locations":[{"line":3,"column":10}]},{"message":"Directive \"skip\" argument \"if\" is required but not provided.","locations":[{"line":4,"column":17}]}]}'),  #3243 (line in Coconut source)
    ("holistic/selection/directives/default/resolve", """{
  user {
    no_directives: name

    include_false: name @include(if: false)
    include_true: name @include(if: true)

    skip_false: name @skip(if: false)
    skip_true: name @skip(if: true)

    skip_true_include_true: name @skip(if: true) @include(if: true)
    skip_true_include_false: name @skip(if: true) @include(if: false)

    skip_false_include_true: name @skip(if: false) @include(if: true)
    skip_false_include_false: name @skip(if: false) @include(if: false)
  }
}
""", "", r'{"data":{"user":{"no_directives":"testName","include_true":"testName","skip_false":"testName","skip_false_include_true":"testName"}}}'),  #3261 (line in Coconut source)
    ("holistic/selection/directives/default/resolve_and_merge", """{
  user {
    no_directives: name

    include_false: name @include(if: false)
    include_true: name @include(if: true)

    skip_false: name @skip(if: false)
    skip_true: name @skip(if: true)

    skip_true_include_true: name @skip(if: true) @include(if: true)
    skip_true_include_false: name @skip(if: true) @include(if: false)

    skip_false_include_true: name @skip(if: false) @include(if: true)
    skip_false_include_false: name @skip(if: false) @include(if: false)
  }
}
""", "", r'{"data":{"user":{"no_directives":"testName","include_true":"testName","skip_false":"testName","skip_false_include_true":"testName"}}}'),  #3279 (line in Coconut source)
    ("holistic/selection/directives/default/variablesOnFragment", """query TestFragments($x: Boolean! = false, $y: Boolean! = false) {
  user {
    name
    ...UserName @skip(if: $x)
    ... on User @include(if: $y) {
      name2: name
    }
  }
}

fragment UserName on User {
  name1: name
}
""", "", r'{"data":{"user":{"name":"testName","name1":"testName"}}}'),  #3293 (line in Coconut source)
    ("holistic/selection/directives/default/withMerge", """query bla($x: Boolean! = false, $y: Boolean! = true) {
  user @skip(if: $x) {
    case1: name
  }
  user @include(if: $x) {
    case2: name
  }

  user2: user @skip(if: $y) {
    case1: name
  }
  user2: user @include(if: $y) {
    case2: name
  }
}
""", "", r'{"data":{"user":{"case1":"testName"},"user2":{"case2":"testName"}}}'),  #3309 (line in Coconut source)
    ("holistic/selection/directives/default/withVariable", """query bla($x: Boolean! = true, $y: Boolean! = false, $z: Boolean! = true) {
  user1: user {
    case1: name @skip(if: $x)
    case2: name @include(if: $x)
  }

  user2: user {
    case1: name @skip(if: $y)
    case2: name @include(if: $y)
  }

  user3: user @skip(if: $z) {
    case1: name
  }
}
""", "", r'{"data":{"user1":{"case2":"testName"},"user2":{"case1":"testName"}}}'),  #3325 (line in Coconut source)
    ("holistic/selection/directives/default/wrongArgumentType", """{
  user {
    testNull: name @include(if: null)
    testNoolean: name @include(if: true)
    testInt: name @include(if: 232)
    tetsFloat: name @include(if: 232.1324)
    testString: name @include(if: "some string")
    testEnum: name @include(if: SomeEnum)
    testObject: name @include(if: {})
    testList: name @include(if: [])
  }
}
""", "", r'{"errors":[{"message":"Argument \"if\" got invalid value. Expected type \"Boolean!\" found null.","locations":[{"line":3,"column":29}]},{"message":"Argument \"if\" got invalid value. Expected type \"Boolean!\" found 232.","locations":[{"line":5,"column":28}]},{"message":"Argument \"if\" got invalid value. Expected type \"Boolean!\" found 232.1324.","locations":[{"line":6,"column":30}]},{"message":"Argument \"if\" got invalid value. Expected type \"Boolean!\" found \"some string\".","locations":[{"line":7,"column":31}]},{"message":"Argument \"if\" got invalid value. Expected type \"Boolean!\" found SomeEnum.","locations":[{"line":8,"column":29}]},{"message":"Argument \"if\" got invalid value. Expected type \"Boolean!\" found {}.","locations":[{"line":9,"column":31}]},{"message":"Argument \"if\" got invalid value. Expected type \"Boolean!\" found [].","locations":[{"line":10,"column":29}]}]}'),  #3338 (line in Coconut source)
    ("holistic/selection/directives/validation/invalidPlace/field", """query bla($x: Boolean! = false, $y: Boolean! = true) {
  user @skip(if: $x) {
    case1: name
  }
  user @include(if: $x) @deprecated {
    case2: name
  }

  user2: user @skip(if: $y) @deprecated {
    case1: name
  }
  user2: user @include(if: $y) {
    case2: name
  }
}
""", "", r'{"errors":[{"message":"Directive \"deprecated\" may not to be used on FIELD","locations":[{"line":5,"column":25}]},{"message":"Directive \"deprecated\" may not to be used on FIELD","locations":[{"line":9,"column":29}]}]}'),  #3354 (line in Coconut source)
    ("holistic/selection/directives/validation/invalidPlace/fragmentSpread", """query {
  user {
    ...UserName @deprecated @include(if: false) @skip(if: true)
  }
}

fragment UserName on User {
  name
}
""", "", r'{"errors":[{"message":"Directive \"deprecated\" may not to be used on FRAGMENT_SPREAD","locations":[{"line":3,"column":17}]}]}'),  #3364 (line in Coconut source)
    ("holistic/selection/directives/validation/invalidPlace/inlineFragment", """query {
  user {
    ... on User @deprecated @include(if: false) @skip(if: true) {
      name
    }
  }
}
""", "", r'{"errors":[{"message":"Directive \"deprecated\" may not to be used on INLINE_FRAGMENT","locations":[{"line":3,"column":17}]}]}'),  #3372 (line in Coconut source)
    ("holistic/selection/directives/validation/invalidPlace/mutation", """mutation SomeMutation @deprecated @skip(if: true) @include(if: true) {
  createUser(userID: "test_id") {
    name
  }
}
""", "", r'{"errors":[{"message":"Directive \"deprecated\" may not to be used on MUTATION","locations":[{"line":1,"column":23}]},{"message":"Directive \"skip\" may not to be used on MUTATION","locations":[{"line":1,"column":35}]},{"message":"Directive \"include\" may not to be used on MUTATION","locations":[{"line":1,"column":51}]}]}'),  #3378 (line in Coconut source)
    ("holistic/selection/directives/validation/invalidPlace/query", """query SomeQUery @deprecated @skip(if: true) @include(if: true) {
  user {
    name
  }
}
""", "", r'{"errors":[{"message":"Directive \"deprecated\" may not to be used on QUERY","locations":[{"line":1,"column":17}]},{"message":"Directive \"skip\" may not to be used on QUERY","locations":[{"line":1,"column":29}]},{"message":"Directive \"include\" may not to be used on QUERY","locations":[{"line":1,"column":45}]}]}'),  #3384 (line in Coconut source)
    ("holistic/selection/directives/validation/invalidPlace/subscription", """subscription SomeSubscription @deprecated @skip(if: true) @include(if: true) {
  newUser {
    name
  }
}
""", "", r'{"errors":[{"message":"Directive \"deprecated\" may not to be used on SUBSCRIPTION","locations":[{"line":1,"column":31}]},{"message":"Directive \"skip\" may not to be used on SUBSCRIPTION","locations":[{"line":1,"column":43}]},{"message":"Directive \"include\" may not to be used on SUBSCRIPTION","locations":[{"line":1,"column":59}]}]}'),  #3390 (line in Coconut source)
    ("holistic/selection/hasNoSubFields", """{
  user {
    name {
      id
    }
  }
}""", "", r'{"errors":[{"message":"Field \"name\" must not have a selection since type \"String\" has no subfields.","locations":[{"line":3,"column":5}]}]}'),  #3397 (line in Coconut source)
    ("holistic/selection/mergeConflict/alias", """{
  user {
    bla: email
    email
    bla: email
    address(coordinates: { latitude: "", longitude: 1 }) {
      city
      bla: city
    }
  }
  user {
    address(coordinates: { latitude: "", longitude: 1 }) {
      bla: houseNumber
    }
    bla: email
  }
}
""", "", r'{"errors":[{"message":"Fields \"user\" conflict because subfields \"address\" conflict because \"city\" and \"houseNumber\" are different fields. Use different aliases on the fields to fetch both if this was intentional.","locations":[{"line":2,"column":3},{"line":6,"column":5},{"line":8,"column":7},{"line":13,"column":7}]}]}'),  #3415 (line in Coconut source)
    ("holistic/selection/mergeConflict/arguments", """{
  user {
    bla: email
    email
    bla: email
    address(coordinates: {latitude:"", longitude: 3}) {
      city
\t\t\thouseNumber
    }
  }
  user {
    address(coordinates: {latitude:"", longitude: 2}) {
      city
      bla: houseNumber
    }
    name
    bla: email
  }
}
""", "", r'{"errors":[{"message":"Fields \"user\" conflict because subfields \"address\" conflict because they have differing arguments. Use different aliases on the fields to fetch both if this was intentional.","locations":[{"line":2,"column":3},{"line":6,"column":5},{"line":6,"column":5},{"line":12,"column":5}]}]}'),  #3435 (line in Coconut source)
    ("holistic/selection/mergeConflict/union", """{
  testUnion {
    ... on User {
      name
      email
      address(coordinates: { latitude: "", longitude: 1 }) {
        city: houseNumber
      }
    }
  }
  
  testUnion {
    ... on User {
      name: email
      address(coordinates: { latitude: "", longitude: 1 }) {
        city
      }
    }
  }
}
""", "", r'{"errors":[{"message":"Fields \"testUnion\" conflict because \"name\" and \"email\" are different fields. Use different aliases on the fields to fetch both if this was intentional.","locations":[{"line":2,"column":3},{"line":4,"column":7},{"line":14,"column":7}]},{"message":"Fields \"testUnion\" conflict because subfields \"address\" conflict because \"houseNumber\" and \"city\" are different fields. Use different aliases on the fields to fetch both if this was intentional.","locations":[{"line":2,"column":3},{"line":6,"column":7},{"line":7,"column":9},{"line":16,"column":9}]}]}'),  #3456 (line in Coconut source)
    ("holistic/selection/mergeSelection", """{
  user {
    name
    name
    name
    name2 : name
    name2 : name
    name2 : name
    name: name
  }
  user { 
    name
    name2 : name
  }
  user {
    bla: email
    email
    bla: email
    address(coordinates: {latitude:"", longitude: 2}) {
      city
\t\t\thouseNumber
    }
  }
  user {
    address(coordinates: {latitude:"", longitude: 2}) {
      city
      bla: houseNumber
    }
    name
    bla: email
  }
}
""", "", r'{"data":{"user":{"name":"testName","name2":"testName","bla":"","email":"","address":{"city":"","houseNumber":0,"bla":0}}}}'),  #3489 (line in Coconut source)
    ("holistic/selection/mergeUnionSelection", """{
  testUnion {
    ... on User {
      name
      email
    }
  }
  
  testUnion {
    ... on User {
      name
      email2: email
      address(coordinates: { latitude: "", longitude: 1 }) {
        city
      }
    }
  }
}

""", "", r'{"data":{"testUnion":{"name":"testName","email":"","email2":"","address":{"city":""}}}}'),  #3509 (line in Coconut source)
    ("holistic/selection/mustHaveSubFields", """{
  user
}
""", "", r'{"errors":[{"message":"Field \"user\" of type \"User\" must have a selection of subfields","locations":[{"line":2,"column":3}]}]}'),  #3513 (line in Coconut source)
    ("holistic/selection/subscription/singleTopLevelField/fail", """subscription SomeTestSubscription {
  newUser {
    name
  }
  newAddress {
    houseNumber
  }
}
""", "", r'{"errors":[{"message":"Subscription \"SomeTestSubscription\" must select only one top level field.","locations":[{"line":5,"column":3}]}]}'),  #3522 (line in Coconut source)
    ("holistic/selection/subscription/singleTopLevelField/failAnonymous", """subscription {
  newUser {
    name
  }
  newAddress {
    houseNumber
  }
  address2: newAddress {
    houseNumber
  }
}
""", "", r'{"errors":[{"message":"Anonymous Subscription must select only one top level field.","locations":[{"line":5,"column":3}]},{"message":"Anonymous Subscription must select only one top level field.","locations":[{"line":8,"column":3}]}]}'),  #3534 (line in Coconut source)
    ("holistic/selection/unknownField", """{
  user {
    bla
  }
}
""", "", r'{"errors":[{"message":"Cannot query field \"bla\" on type \"User\".","locations":[{"line":3,"column":5}]}]}')]  #3540 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #2563 (line in Coconut source)

DEFAULTS: T.List[(_coconut.typing.Tuple[str, str, str, str])] = [  #3543 (line in Coconut source)
    ("default-values/intorspection/arguments", """query Get__Type {
  type2: __type(name: "User") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"type2":{"kind":"OBJECT","name":"User","fields":[{"name":"inputs","args":[{"name":"inputCompound","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"INPUT_OBJECT","name":"InputCompound","ofType":null}},"defaultValue":"{ inputField2: \"value from argument inputCompound\", inputField3: [{ fieldWithDefault: \"value2 from inputField3\", simpleField: EnumA }, { fieldWithDefault: \"value from fieldWithDefault\", simpleField: EnumA }], inputField4: [{ fieldWithDefault: \"value from fieldWithDefault\", simpleField: EnumB }] }"},{"name":"input","type":{"kind":"INPUT_OBJECT","name":"InputSimple","ofType":null},"defaultValue":null},{"name":"comment","type":{"kind":"SCALAR","name":"String","ofType":null},"defaultValue":"\"test string\""}],"type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"isDeprecated":false,"deprecationReason":null}],"inputFields":null,"interfaces":[],"enumValues":null,"possibleTypes":null}}}'),  #3550 (line in Coconut source)
    ("default-values/intorspection/input-compound", """query Get__Type {
  type2: __type(name: "InputCompound") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"type2":{"kind":"INPUT_OBJECT","name":"InputCompound","fields":null,"inputFields":[{"name":"inputField2","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"String","ofType":null}},"defaultValue":"\"value from inputField2\""},{"name":"inputField3","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"INPUT_OBJECT","name":"InputSimple","ofType":null}}},"defaultValue":"[{ fieldWithDefault: \"value2 from inputField3\", simpleField: EnumA }, { fieldWithDefault: \"value from fieldWithDefault\", simpleField: EnumA }]"},{"name":"inputField4","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"LIST","name":null,"ofType":{"kind":"INPUT_OBJECT","name":"InputSimple","ofType":null}}},"defaultValue":"[{ fieldWithDefault: \"value from fieldWithDefault\", simpleField: EnumB }]"}],"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #3557 (line in Coconut source)
    ("default-values/intorspection/input-simple", """query Get__Type {
  type2: __type(name: "InputSimple") {
    ...FullType
  }
}

""" + FULL_TYPE, "", r'{"data":{"type2":{"kind":"INPUT_OBJECT","name":"InputSimple","fields":null,"inputFields":[{"name":"fieldWithDefault","type":{"kind":"NON_NULL","name":null,"ofType":{"kind":"SCALAR","name":"ID","ofType":null}},"defaultValue":"\"value from fieldWithDefault\""},{"name":"simpleField","type":{"kind":"ENUM","name":"TestEnum","ofType":null},"defaultValue":null}],"interfaces":null,"enumValues":null,"possibleTypes":null}}}'),  #3564 (line in Coconut source)
    ("default-values/resolving/compound", """query Compound {
  user {
    inputs(input: { simpleField: EnumA })
  }
}
""", "", r'{"data":{"user":{"inputs":"UserInputsArgs (InputCompound \"value from argument inputCompound\" [InputSimple (ID {unpackID = \"value2 from inputField3\"}) EnumA,InputSimple (ID {unpackID = \"value from fieldWithDefault\"}) EnumA] [InputSimple (ID {unpackID = \"value from fieldWithDefault\"}) EnumB]) (InputSimple (ID {unpackID = \"value from fieldWithDefault\"}) EnumA) \"test string\""}}}'),  #3570 (line in Coconut source)
    ("default-values/resolving/simple", """query Simple {
  testSimple(i1: { simpleField: EnumA })
}
""", "", r'{"data":{"testSimple":"QueryTestSimpleArgs (InputSimple (ID {unpackID = \"value from fieldWithDefault\"}) EnumA) \"test string\""}}')]  #3574 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #3543 (line in Coconut source)
