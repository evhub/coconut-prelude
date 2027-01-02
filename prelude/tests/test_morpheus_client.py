#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d5dee3e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_morpheus_client.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Data.Morpheus.Client: the types that are made from schemas, what becomes of
responses (as morpheus-graphql-client's own tests have it), and asking a server."""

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



import json  #4 (line in Coconut source)

if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import seqM  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #13 (line in Coconut source)
from prelude.Data.Aeson import encode  #14 (line in Coconut source)
from prelude.Data.Morpheus import RootResolver  #15 (line in Coconut source)
from prelude.Data.Morpheus import deriveApp  #15 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import SubscriptionField  #16 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import publish  #16 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import subscribe  #16 (line in Coconut source)
from prelude.Data.Morpheus.Client import ClientObject  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import FetchErrorNoResult  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import FetchErrorParseFailure  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import FetchErrorProducedErrors  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import GQLClient  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import fetch  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import forEach  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import request  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import requestType  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import single  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client import withHeaders  #21 (line in Coconut source)
from prelude.Data.Morpheus.Client.Generate import generateTypes  #26 (line in Coconut source)
from prelude.Data.Morpheus.Client.Generate import printTypes  #26 (line in Coconut source)
from prelude.Data.Morpheus.Client.Schema import GQL  #27 (line in Coconut source)
from prelude.Data.Morpheus.Client.Schema import JSON  #27 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import Position  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Failure  #29 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #29 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions import Event  #30 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions import httpPubApp  #30 (line in Coconut source)
from prelude.Data.Morpheus.Subscriptions import webSocketsApp  #30 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #31 (line in Coconut source)
from prelude.System.Timeout import timeout  #32 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #33 (line in Coconut source)
from prelude.Network.Wai import strictRequestBody  #33 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import testWithApplication as withApplication  #34 (line in Coconut source)
from prelude.Network.Wai.Handler.WebSockets import websocketsOr  #35 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #36 (line in Coconut source)
from prelude.tests.helpers import compiled  #37 (line in Coconut source)


def answering(x: T.Any) -> _coconut.typing.Callable[[bytes], T.Any]:  #40 (line in Coconut source)
    return lambda _: pure(json.dumps(x).encode("utf-8"))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(answering)  #40 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def generated(monkeypatch: T.Any, schema: str, *queries: str) -> T.Mapping[str, T.Any]:  #44 (line in Coconut source)
    _coconut_case_match_to_0 = printTypes(GQL(schema.encode("utf-8")), queries)  #45 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #46 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #46 (line in Coconut source)
        text = _coconut.unmatched  #46 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #46 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 2)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #46 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_0[0]  #46 (line in Coconut source)
            _coconut_case_match_check_0 = True  #46 (line in Coconut source)
    if _coconut_case_match_check_0:  #46 (line in Coconut source)
        text = _coconut_match_set_name_text  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #46 (line in Coconut source)
        return _coconut_tail_call_of(compiled)(monkeypatch, text)  #46 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #47 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #47 (line in Coconut source)
            errors = _coconut.unmatched  #47 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #47 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #47 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_1[0]  #47 (line in Coconut source)
                _coconut_case_match_check_0 = True  #47 (line in Coconut source)
        if _coconut_case_match_check_0:  #47 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #47 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #47 (line in Coconut source)
            return {"errors": [_coconut_obj.message for _coconut_obj in errors]}  #47 (line in Coconut source)


    # Interfaces:


    if _coconut_case_match_check_0 is False:  #45 (line in Coconut source)
        if TYPE_CHECKING:  #45 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #45 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Success, 2)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #45 (line in Coconut source)
                _coconut.match_already_handled()  #45 (line in Coconut source)
            else:  #45 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #45 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #45 (line in Coconut source)

    raise _coconut_MatchError('match printTypes(GQL(schema.encode("utf-8")), queries):', _coconut_case_match_to_0)  #45 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(generated)  #44 (line in Coconut source)


CHARACTERS = """
interface Character { name: String! lastName: String }
interface Supernatural { power: String! }
type Hero implements Character { name: String! hobby: String! lastName: String }
type Deity implements Character & Supernatural { name: String! power: String! lastName: String }
type Query { character: [Character!]! }
"""  #59 (line in Coconut source)


def test_interfaces(monkeypatch) -> None:  #62 (line in Coconut source)
    made = generated(monkeypatch, CHARACTERS, """query MyQuery {
      character { __typename name ... on Deity { power } ... on Hero { hobby } }
      character2: character { name1: name name }
      character4: character { ... on Hero { __typename hobby } }
    }""")  #67 (line in Coconut source)
    MyQuery = made["MyQuery"]  #68 (line in Coconut source)
    response = {  #69 (line in Coconut source)
        "character": [  #70 (line in Coconut source)
            {"__typename": "Deity", "name": "a", "power": "b"},  #71 (line in Coconut source)
            {"__typename": "Other", "name": "c"},  #72 (line in Coconut source)
            {"__typename": "Hero", "name": "d", "hobby": "e"}],  #73 (line in Coconut source)
        "character2": [{"name1": "f", "name": "g"},],  #75 (line in Coconut source)
        "character4": [{},  #76 (line in Coconut source)
            {"__typename": "Hero", "hobby": "h"},  #78 (line in Coconut source)
            {"__typename": "Deity"}]}  #79 (line in Coconut source)
    found = fetch(MyQuery, answering({"data": response}), ()).val  #82 (line in Coconut source)
    assert found == Right(MyQuery([  #83 (line in Coconut source)
            made["MyQueryCharacterDeity"]("Deity", "a", "b"),  #85 (line in Coconut source)
            made["MyQueryCharacterCharacter"]("Other", "c"),  #86 (line in Coconut source)
            made["MyQueryCharacterHero"]("Hero", "d", "e")],  #87 (line in Coconut source)
        [made["MyQueryCharacter2"]("f", "g"),], [  #89 (line in Coconut source)
            made["MyQueryCharacter4Other"](),  #91 (line in Coconut source)
            made["MyQueryCharacter4Hero"]("Hero", "h"),  #92 (line in Coconut source)
            made["MyQueryCharacter4Other"]()]))  #93 (line in Coconut source)
    assert [type(x).__name__ for x in found.x.character4] == [  #96 (line in Coconut source)
        "MyQueryCharacter4Other", "MyQueryCharacter4Hero", "MyQueryCharacter4Other"]  #97 (line in Coconut source)
    # a Deity without all of its fields isn't one of the others
    broken = {**response, "character": [{"__typename": "Deity", "name": "a"},]}  #100 (line in Coconut source)
    assert (isinstance)(fetch(MyQuery, answering({"data": broken}), ()).val, Left)  #101 (line in Coconut source)
    assert json.loads(encode(found.x))["character"] == response["character"]  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interfaces)  #62 (line in Coconut source)


def test_fragments(monkeypatch) -> None:  #105 (line in Coconut source)
    made = generated(monkeypatch, CHARACTERS, """query MyQuery {
      character { ...DEITY ...HERO }
      person: character { ...Person }
      hero: character { ...HERO }
    }
    fragment Person on Character { name lastName }
    fragment DEITY on Deity { __typename name power }
    fragment HERO on Hero { __typename name hobby }""")  #113 (line in Coconut source)
    hero = {"__typename": "Hero", "name": "a", "hobby": "b"}  #114 (line in Coconut source)
    found = fetch(made["MyQuery"], answering({"data": {  #115 (line in Coconut source)
        "character": [hero,], "person": [{"name": "c"},], "hero": [hero, {}]}})  #116 (line in Coconut source)
        , ()).val  #117 (line in Coconut source)
    its = made["FragmentHERO"]("Hero", "a", "b")  #118 (line in Coconut source)
    assert found == Right(made["MyQuery"](  #119 (line in Coconut source)
        [its,], [made["FragmentPerson"]("c", None),], [its, made["MyQueryHeroOther"]()]))  #120 (line in Coconut source)


# Inputs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fragments)  #105 (line in Coconut source)


CITIES = """
enum City { Athens Sparta Corinth Delphi }
input UserInput { name: ID! home: City near: [City!] from: Int = 3 }
scalar Date
type User { name: String! home: City born: Date! }
type Query { city(city: City!): City! cities: [City!]! user(user: UserInput!): User }
"""  #133 (line in Coconut source)


def test_inputs(monkeypatch) -> None:  #136 (line in Coconut source)
    made = generated(  #137 (line in Coconut source)
        monkeypatch,  #138 (line in Coconut source)
        CITIES,  #139 (line in Coconut source)
        "query GetCities($inputCity: City!) { city(city: $inputCity) cities }",  #140 (line in Coconut source)
        "query GetUser($user: UserInput!) { user(user: $user) { name home born } }")  #141 (line in Coconut source)
    athens, sparta = made["CityAthens"](), made["CitySparta"]()  #143 (line in Coconut source)
    sent = []  #144 (line in Coconut source)

    @_coconut_tco  #146 (line in Coconut source)
    def asked(body: bytes) -> T.Any:  #146 (line in Coconut source)
        sent.append(json.loads(body))  # NOQA (what was asked)  #147 (line in Coconut source)
        return _coconut_tail_call_of(answering({"data": {"city": "Athens", "cities": ["Athens", "Sparta"]}}))(  #148 (line in Coconut source)
            body)  #149 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"bytes": lambda: bytes, "T": lambda: T})  #146 (line in Coconut source)


    assert fetch(made["GetCities"], asked, made["GetCitiesArgs"](athens)).val == Right(  #152 (line in Coconut source)
        made["GetCities"](athens, [athens, sparta]))  #153 (line in Coconut source)
    assert sent == [{  #155 (line in Coconut source)
        "operationName": "GetCities",  #156 (line in Coconut source)
        "query": "query GetCities($inputCity: City!) { city(city: $inputCity) cities }",  #157 (line in Coconut source)
        "variables": {"inputCity": "Athens"}},]  #158 (line in Coconut source)
    user = made["UserInput"]("odysseus", from_=5)  #160 (line in Coconut source)
    assert json.loads(encode(made["GetUserArgs"](user))) == {  #161 (line in Coconut source)
        "user": {"name": "odysseus", "from": 5}}  #162 (line in Coconut source)
    found = fetch(  #164 (line in Coconut source)
        made["GetUser"],  #165 (line in Coconut source)
        answering({"data": {"user": {"name": "a", "home": None, "born": [1,]}}}),  #166 (line in Coconut source)
        made["GetUserArgs"](user)  #167 (line in Coconut source)
        ).val.x.user  #168 (line in Coconut source)
    assert (found.name, found.home, json.loads(encode(found.born))) == ("a", None, [1,])  #169 (line in Coconut source)
    wrong = fetch(made["GetCities"], answering({"data": {"city": "Rome"}}), ()).val  #170 (line in Coconut source)
    assert wrong == Left(FetchErrorParseFailure(  #171 (line in Coconut source)
        "Error in $.data.city: Rome is Not Valid Union Constructor"))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_inputs)  #136 (line in Coconut source)


def test_problems_with_queries(monkeypatch) -> None:  #176 (line in Coconut source)
    assert generated(monkeypatch, CITIES, "query X { towns }")["errors"] == [  #177 (line in Coconut source)
        'Cannot query field "towns" on type "Query".',]  #178 (line in Coconut source)
    assert generated(monkeypatch, CITIES, "{ cities }")["errors"] == [  #180 (line in Coconut source)
        "a query needs a name, for its type to have",]  #181 (line in Coconut source)
    found = printTypes(  #183 (line in Coconut source)
        GQL(CHARACTERS.encode("utf-8")),  #184 (line in Coconut source)
        ["query X { character { ... on Hero { hobby } } }",])  #185 (line in Coconut source)
    assert (isinstance)(found, Success)  #187 (line in Coconut source)
    assert (  #188 (line in Coconut source)
        ['missing "__typename" for selection Hero' in x.message for x in found.warnings]  #189 (line in Coconut source)
        == [True,])  #190 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_problems_with_queries)  #176 (line in Coconut source)


@requestType("query SimpleQuery { queryTypeName }")  #197 (line in Coconut source)
class SimpleQuery(_coconut.NamedTuple("SimpleQuery", [("queryTypeName", '_coconut.typing.Optional[str]')]), ClientObject):  #198 (line in Coconut source)
    __slots__ = ()  #198 (line in Coconut source)
    _coconut_is_data = True  #198 (line in Coconut source)
    __match_args__ = ('queryTypeName',)  #198 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #198 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #198 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #198 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #198 (line in Coconut source)
    def __eq__(self, other):  #198 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #198 (line in Coconut source)
    def __hash__(self):  #198 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #198 (line in Coconut source)
    if not TYPE_CHECKING:  #198 (line in Coconut source)
        queryTypeName: _coconut.typing.Optional[str]  #198 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #198 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #198 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #198 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #198 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #198 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (queryTypeName,) = _coconut.data_field_getters(1)  #198 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #198 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #198 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #198 (line in Coconut source)
        __iter_getitem__ = None  #198 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('queryTypeName',))  #198 (line in Coconut source)


def test_responses() -> None:  #201 (line in Coconut source)
    ask = lambda x: fetch(SimpleQuery, answering(x), ()).val  #202 (line in Coconut source)
    assert ask({"data": {"queryTypeName": "a"}}) == Right(SimpleQuery("a"))  #203 (line in Coconut source)
    assert ask({"data": {}}) == Right(SimpleQuery(None))  #204 (line in Coconut source)
    assert ask({"data": {"queryTypeName": 123}}) == Left(FetchErrorParseFailure(  #205 (line in Coconut source)
        "Error in $.data.queryTypeName: parsing Text failed, expected String, but encountered Number"))  #206 (line in Coconut source)
    assert ask({}) == Left(FetchErrorNoResult())  #208 (line in Coconut source)
    failure = ask({  #209 (line in Coconut source)
        "data": {"queryTypeName": "a"},  #210 (line in Coconut source)
        "errors": [{  #211 (line in Coconut source)
            "message": "Failure",  #212 (line in Coconut source)
            "locations": [{"line": 3, "column": 7},],  #213 (line in Coconut source)
            "path": ["queryTypeName", 0],  #214 (line in Coconut source)
            "extensions": {"type": "QUERY_BAD"}},]})  #215 (line in Coconut source)
    assert (isinstance)(failure, Left) and (isinstance)(failure.x, FetchErrorProducedErrors)  #218 (line in Coconut source)
    [err] = failure.x.errors  #219 (line in Coconut source)
    assert failure.x.result == Just(SimpleQuery("a"))  #220 (line in Coconut source)
    assert (err.message, maybe([], list, err.locations), maybe([], list, err.path)) == (  #221 (line in Coconut source)
        "Failure", [Position(3, 7),], ["queryTypeName", 0])  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_responses)  #201 (line in Coconut source)


def test_introspection() -> None:  #226 (line in Coconut source)
    string = {"kind": "SCALAR", "name": "String"}  #227 (line in Coconut source)
    thing = {"kind": "OBJECT", "name": "Thing", "interfaces": [], "fields": [  #228 (line in Coconut source)
        {"name": "id", "args": [], "type": {"kind": "NON_NULL", "ofType": string}},]}  #229 (line in Coconut source)
    query = {"kind": "OBJECT", "name": "Root", "fields": [{  #231 (line in Coconut source)
        "name": "things",  #232 (line in Coconut source)
        "args": [{"name": "like", "type": string},],  #233 (line in Coconut source)
        "type": {"kind": "LIST", "ofType": {"kind": "NON_NULL", "ofType": {  #234 (line in Coconut source)
            "kind": "OBJECT", "name": "Thing"}}}},]}  #235 (line in Coconut source)
    schema = {"data": {"__schema": {  #238 (line in Coconut source)
        "types": [string, {"kind": "SCALAR", "name": "Boolean"}, thing, query],  #239 (line in Coconut source)
        "queryType": {"name": "Root"}}}}  #240 (line in Coconut source)
    found = printTypes(  #242 (line in Coconut source)
        JSON(json.dumps(schema).encode("utf-8")),  #243 (line in Coconut source)
        ["query Get($like: String) { things(like: $like) { id } }",])  #244 (line in Coconut source)
    assert found == Success('''"""Types of GraphQL requests."""

from prelude.Data.Morpheus.Client import ClientObject, requestType


data GetArgs(like: str? = None) from ClientObject


data GetThings(id: str) from ClientObject


@requestType("query Get($like: String) { things(like: $like) { id } }", GetArgs)
data Get(things: GetThings[]?) from ClientObject
''')  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_introspection)  #226 (line in Coconut source)


def test_files(tmp_path) -> None:  #262 (line in Coconut source)
    (tmp_path / "a.gql").write_text(CITIES, encoding="utf-8")  #263 (line in Coconut source)
    (tmp_path / "b.gql").write_text(  #264 (line in Coconut source)
        "query Dates { user(user: {name: 1}) { born } }", encoding="utf-8")  #265 (line in Coconut source)
    unIO(generateTypes(  #267 (line in Coconut source)
        str(tmp_path / "a.gql"),  #268 (line in Coconut source)
        [str(tmp_path / "b.gql"),],  #269 (line in Coconut source)
        str(tmp_path / "c.coco"),  #270 (line in Coconut source)
        {"Date": "str"}))  #271 (line in Coconut source)
    assert "data DatesUser(born: str) from" in (tmp_path / "c.coco").read_text(  #273 (line in Coconut source)
        encoding="utf-8")  #274 (line in Coconut source)


# A server:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #262 (line in Coconut source)


class Query(_coconut.NamedTuple("Query", [("hello", 'str')])):  #281 (line in Coconut source)
    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ('hello',)  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        hello: str  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hello,) = _coconut.data_field_getters(1)  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hello',))  #281 (line in Coconut source)


class SaidArgs(_coconut.NamedTuple("SaidArgs", [("words", 'str')])):  #284 (line in Coconut source)
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('words',)  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        words: str  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (words,) = _coconut.data_field_getters(1)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('words',))  #284 (line in Coconut source)


class Mutation(_coconut.NamedTuple("Mutation", [("say", '_coconut.typing.Callable[[SaidArgs], Monadic[int]]')])):  #287 (line in Coconut source)
    __slots__ = ()  #287 (line in Coconut source)
    _coconut_is_data = True  #287 (line in Coconut source)
    __match_args__ = ('say',)  #287 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #287 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #287 (line in Coconut source)
    def __eq__(self, other):  #287 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #287 (line in Coconut source)
    def __hash__(self):  #287 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #287 (line in Coconut source)
    if not TYPE_CHECKING:  #287 (line in Coconut source)
        say: _coconut.typing.Callable[[SaidArgs], Monadic[int]]  #287 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #287 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #287 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #287 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #287 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #287 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (say,) = _coconut.data_field_getters(1)  #287 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #287 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('say',))  #287 (line in Coconut source)


class Subscription(_coconut.NamedTuple("Subscription", [("said", 'SubscriptionField[str, Monadic[str]]')])):  #290 (line in Coconut source)
    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ('said',)  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        said: SubscriptionField[str, Monadic[str]]  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (said,) = _coconut.data_field_getters(1)  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('said',))  #290 (line in Coconut source)


app = deriveApp(RootResolver(  #293 (line in Coconut source)
    Query("world"),  #294 (line in Coconut source)
    Mutation(  #295 (line in Coconut source)
        lambda args: (seqM)(publish([Event(["said",], args.words),]), pure(len(args.words)))),  #296 (line in Coconut source)
    Subscription(subscribe("said", pure(lambda event: pure(event.content))))))  #298 (line in Coconut source)


@requestType("query Hello { hello }")  #302 (line in Coconut source)
class Hello(_coconut.NamedTuple("Hello", [("hello", 'str')]), ClientObject):  #303 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)
    _coconut_is_data = True  #303 (line in Coconut source)
    __match_args__ = ('hello',)  #303 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #303 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #303 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #303 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #303 (line in Coconut source)
    def __eq__(self, other):  #303 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #303 (line in Coconut source)
    def __hash__(self):  #303 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #303 (line in Coconut source)
    if not TYPE_CHECKING:  #303 (line in Coconut source)
        hello: str  #303 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #303 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #303 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #303 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #303 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #303 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hello,) = _coconut.data_field_getters(1)  #303 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #303 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #303 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #303 (line in Coconut source)
        __iter_getitem__ = None  #303 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hello',))  #303 (line in Coconut source)


class SayArgs(_coconut.NamedTuple("SayArgs", [("words", 'str')]), ClientObject):  #306 (line in Coconut source)
    __slots__ = ()  #306 (line in Coconut source)
    _coconut_is_data = True  #306 (line in Coconut source)
    __match_args__ = ('words',)  #306 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #306 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #306 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #306 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #306 (line in Coconut source)
    def __eq__(self, other):  #306 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #306 (line in Coconut source)
    def __hash__(self):  #306 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #306 (line in Coconut source)
    if not TYPE_CHECKING:  #306 (line in Coconut source)
        words: str  #306 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #306 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #306 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #306 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #306 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #306 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (words,) = _coconut.data_field_getters(1)  #306 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #306 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #306 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #306 (line in Coconut source)
        __iter_getitem__ = None  #306 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('words',))  #306 (line in Coconut source)


@requestType("mutation Say($words: String!) { say(words: $words) }", SayArgs)  #309 (line in Coconut source)
class Say(_coconut.NamedTuple("Say", [("say", 'int')]), ClientObject):  #310 (line in Coconut source)
    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('say',)  #310 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #310 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #310 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        say: int  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (say,) = _coconut.data_field_getters(1)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #310 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #310 (line in Coconut source)
        __iter_getitem__ = None  #310 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('say',))  #310 (line in Coconut source)


@requestType("subscription Said { said }")  #313 (line in Coconut source)
class Said(_coconut.NamedTuple("Said", [("said", 'str')]), ClientObject):  #314 (line in Coconut source)
    __slots__ = ()  #314 (line in Coconut source)
    _coconut_is_data = True  #314 (line in Coconut source)
    __match_args__ = ('said',)  #314 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #314 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #314 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #314 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #314 (line in Coconut source)
    def __eq__(self, other):  #314 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #314 (line in Coconut source)
    def __hash__(self):  #314 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        said: str  #314 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #314 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #314 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #314 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #314 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #314 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (said,) = _coconut.data_field_getters(1)  #314 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #314 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #314 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #314 (line in Coconut source)
        __iter_getitem__ = None  #314 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('said',))  #314 (line in Coconut source)


def test_server() -> None:  #317 (line in Coconut source)
    @do  #318 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #319 (line in Coconut source)
    async def serve() -> IO[T.Any]:  #319 (line in Coconut source)
        sockets, publishEvent = await webSocketsApp(app)  #320 (line in Coconut source)

        @do  #322 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #323 (line in Coconut source)
        async def answer(req: T.Any, respond: T.Any) -> IO[T.Any]:  #323 (line in Coconut source)
            body = await strictRequestBody(req)  #324 (line in Coconut source)
            found = await httpPubApp([publishEvent,], app, body)  #325 (line in Coconut source)
            return respond(responseLBS(status200, [], found))  #326 (line in Coconut source)


        return withApplication(  #328 (line in Coconut source)
            pure(websocketsOr(defaultConnectionOptions, sockets, answer)), asked)  #329 (line in Coconut source)


    @do  #332 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #333 (line in Coconut source)
    async def asked(port: int) -> IO[T.Any]:  #333 (line in Coconut source)
        client = withHeaders(GQLClient(f"http://127.0.0.1:{port}/"), [("X-Test", "1"),])  #334 (line in Coconut source)
        socket = GQLClient(f"ws://127.0.0.1:{port}/")  #335 (line in Coconut source)
        hello = await single(request(Hello, client, ()))  #336 (line in Coconut source)
        heard = await newEmptyMVar  #337 (line in Coconut source)

        # (until it's been heard, since it may not have been subscribed yet)
        @_coconut_tco  #340 (line in Coconut source)
        def saying(words: str) -> IO[T.Any]:  #340 (line in Coconut source)
            return _coconut_tail_call_of(single)(  #340 (line in Coconut source)
                request(Say, client, SayArgs(words)))  #341 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(saying, None, lambda: {"str": lambda: str, "IO": lambda: IO, "T": lambda: T})  #340 (line in Coconut source)


        @do  #344 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #345 (line in Coconut source)
        async def until_heard(n: int) -> IO[T.Any]:  #345 (line in Coconut source)
            said = await saying("x" * n)  #346 (line in Coconut source)
            got = await timeout(200000, takeMVar(heard))  #347 (line in Coconut source)
            return until_heard(n + 1) if got == nothing else pure((said, got))  #348 (line in Coconut source)


        (said, got) = await withAsync(  #350 (line in Coconut source)
            forEach(_coconut_partial(putMVar, heard), request(Said, socket, ())), const(until_heard(1)))  #351 (line in Coconut source)
        return pure((hello, said, got))  #353 (line in Coconut source)


    (hello, said, got) = unIO(serve())  #355 (line in Coconut source)
    assert hello == Right(Hello("world"))  #356 (line in Coconut source)
    assert got == Just(Right(Said("x" * said.x.say)))  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_server)  #317 (line in Coconut source)
