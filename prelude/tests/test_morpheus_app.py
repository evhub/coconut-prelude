#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6c203a6b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_morpheus_app.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Data.Morpheus.App: APIs whose schema comes first, which find values by name."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import json  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import lift  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.State import modify  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #12 (line in Coconut source)
from prelude.Data.Aeson import encode  #13 (line in Coconut source)
from prelude.Data.Morpheus.App import App  #14 (line in Coconut source)
from prelude.Data.Morpheus.App import disableIntrospection  #14 (line in Coconut source)
from prelude.Data.Morpheus.App import mkApp  #14 (line in Coconut source)
from prelude.Data.Morpheus.App import runApp  #14 (line in Coconut source)
from prelude.Data.Morpheus.App import withConstraint  #14 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import getArgument  #21 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.Resolver import resolveAll  #21 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import OperationResolvers  #22 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import jsonResolvers  #22 (line in Coconut source)
from prelude.Data.Morpheus.App.Internal.ResolverValue import mkObject  #22 (line in Coconut source)
from prelude.Data.Morpheus.App.NamedResolvers import enum  #25 (line in Coconut source)
from prelude.Data.Morpheus.App.NamedResolvers import nullRes  #25 (line in Coconut source)
from prelude.Data.Morpheus.App.NamedResolvers import object_  #25 (line in Coconut source)
from prelude.Data.Morpheus.App.NamedResolvers import queryResolvers  #25 (line in Coconut source)
from prelude.Data.Morpheus.App.NamedResolvers import ref  #25 (line in Coconut source)
from prelude.Data.Morpheus.App.NamedResolvers import refs  #25 (line in Coconut source)
from prelude.Data.Morpheus.App.NamedResolvers import variant  #25 (line in Coconut source)
from prelude.Data.Morpheus.Core import GQLRequest  #28 (line in Coconut source)
from prelude.Data.Morpheus.Core import parseSchema  #28 (line in Coconut source)
from prelude.Data.Morpheus.Core import render  #28 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #29 (line in Coconut source)


DEITIES = """
enum Power { Shapeshifting Thunderbolt }
type Deity { name: String! power: [String!] }
type Query { deities: [Deity!]! deity(id: ID): Deity }
"""  #36 (line in Coconut source)

REALMS = """
type Realm { name: String! owner: Deity! }
type Deity { realm: Realm! }
type Query { realms: [Realm!]! realm(id: ID): Realm }
"""  #42 (line in Coconut source)

ENTITIES = """
union Entity = Deity | Realm
type Query { entity(id: ID): Entity entities: [Entity!]! }
"""  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def api(schema: str, resolvers: T.Any) -> App:  #50 (line in Coconut source)
    _coconut_case_match_to_0 = parseSchema(schema.encode("utf-8"))  #51 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #52 (line in Coconut source)
        found = _coconut.unmatched  #52 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #52 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #52 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[0]  #52 (line in Coconut source)
            _coconut_case_match_check_0 = True  #52 (line in Coconut source)
    if _coconut_case_match_check_0:  #52 (line in Coconut source)
        found = _coconut_match_set_name_found  #52 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
        return _coconut_tail_call_of(mkApp)(found, resolvers)  #52 (line in Coconut source)
    return _coconut_tail_call_of(error)("the schema isn't valid")  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(api)  #50 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def ask(app: App, query: str) -> T.Any:  #56 (line in Coconut source)
    return _coconut_tail_call_of(json.loads)(encode(runApp(app, GQLRequest(query)).val))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #56 (line in Coconut source)


def nameOf(x: T.Any) -> T.Any:  #60 (line in Coconut source)
    return x.value  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameOf)  #60 (line in Coconut source)


def eachOf(func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #63 (line in Coconut source)
    """What finds the values of several arguments, one at a time."""  #64 (line in Coconut source)
    return lambda args: resolveAll(map(func, args))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eachOf)  #63 (line in Coconut source)


NAMES = {"zeus": "Zeus", "morpheus": "Morpheus"}  #68 (line in Coconut source)
POWERS = {"zeus": "Thunderbolt", "morpheus": "Shapeshifting"}  #69 (line in Coconut source)
HOMES = {"zeus": "olympus", "morpheus": "dreams"}  #70 (line in Coconut source)
PLACES = {"olympus": "Mount Olympus", "dreams": "World of dreams"}  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def deity(x: T.Any) -> T.Any:  #74 (line in Coconut source)
    if x.value in NAMES:  #76 (line in Coconut source)
        return _coconut_tail_call_of(object_)([("name", NAMES[x.value]), ("power", [enum(POWERS[x.value]),])])  #75 (line in Coconut source)
    return nullRes  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deity)  #74 (line in Coconut source)


def query(one: str, many: str, tp: str, names: _coconut.typing.Sequence[str]) -> T.Any:  #80 (line in Coconut source)
    return ("Query", eachOf(lambda _: object_([  #81 (line in Coconut source)
        (one, getArgument("id").__fmap__(_coconut_partial(ref, tp))), (many, refs(tp, names))])))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #80 (line in Coconut source)


deities = api(DEITIES, queryResolvers([  #86 (line in Coconut source)
    query("deity", "deities", "Deity", list(NAMES)), ("Deity", eachOf(deity))]))  #87 (line in Coconut source)
realms = api(REALMS, queryResolvers([  #89 (line in Coconut source)
    query("realm", "realms", "Realm", list(PLACES)),  #90 (line in Coconut source)
    ("Deity", eachOf(lambda x: (  #91 (line in Coconut source)
        object_([("realm", ref("Realm", HOMES[x.value])),])  #92 (line in Coconut source)
        if x.value in HOMES  #93 (line in Coconut source)
        else nullRes))),  #94 (line in Coconut source)
    ("Realm", eachOf(lambda x: object_([  #96 (line in Coconut source)
        ("name", PLACES[x.value]),  #97 (line in Coconut source)
        ("owner", ref("Deity", next((k for k, v in HOMES.items() if v == x.value))))])))]))  #98 (line in Coconut source)
entities = api(ENTITIES, queryResolvers([  #101 (line in Coconut source)
    query("entity", "entities", "Entity", [*NAMES, *PLACES]),  #102 (line in Coconut source)
    ("Entity", eachOf(lambda x: variant("Deity" if x.value in NAMES else "Realm", x)))]))  #103 (line in Coconut source)


def test_joined() -> None:  #107 (line in Coconut source)
    joined = deities.__mappend__(realms).__mappend__(entities)  #108 (line in Coconut source)
    # each part knows some of a Deity
    assert ask(joined, '{ deity(id: "zeus") { name power realm { name owner { name } } } }') == {  #110 (line in Coconut source)
        "data": {"deity": {  #111 (line in Coconut source)
            "name": "Zeus",  #112 (line in Coconut source)
            "power": ["Thunderbolt",],  #113 (line in Coconut source)
            "realm": {"name": "Mount Olympus", "owner": {"name": "Zeus"}}}}}  #114 (line in Coconut source)
    assert ask(  #117 (line in Coconut source)
        joined,  #118 (line in Coconut source)
        "{ entities { __typename ... on Deity { realm { name } } ... on Realm { owner { name } } } }"  #119 (line in Coconut source)
        ) == {"data": {"entities": [  #120 (line in Coconut source)
        {"__typename": "Deity", "realm": {"name": "Mount Olympus"}},  #121 (line in Coconut source)
        {"__typename": "Deity", "realm": {"name": "World of dreams"}},  #122 (line in Coconut source)
        {"__typename": "Realm", "owner": {"name": "Zeus"}},  #123 (line in Coconut source)
        {"__typename": "Realm", "owner": {"name": "Morpheus"}}]}}  #124 (line in Coconut source)
    assert ask(joined, '{ deity(id: "pan") { name } }') == {"data": {"deity": None}}  #126 (line in Coconut source)
    assert ask(deities, "{ realms { name } }")["errors"][0]["message"] == (  #127 (line in Coconut source)
        'Cannot query field "realms" on type "Query".')  #128 (line in Coconut source)
    shown = joined.__renderGQL__()  #130 (line in Coconut source)
    assert "type Deity {\n  name: String!\n  power: [String!]\n  realm: Realm!\n}" in shown, TYPE_CHECKING or _coconut_assert_msg('"type Deity {\\n  name: String!\\n  power: [String!]\\n  realm: Realm!\\n}" in shown', 'shown', shown)  #131 (line in Coconut source)
    assert shown.count("type Query") == 1  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_joined)  #107 (line in Coconut source)


def test_batches() -> None:  #137 (line in Coconut source)
    # all of a type's values with the same fields are asked for together, and each only once
    def together(wanted: _coconut.typing.Iterable[str], func: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[T.Any], T.Any]):  #139 (line in Coconut source)
        return lambda args: (  #140 (line in Coconut source)
            eachOf(func)(args) if {render(x) for x in args} == frozenset(wanted)  #141 (line in Coconut source)
            else throwError("they weren't together"))  #142 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(together, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "T": lambda: T})  #139 (line in Coconut source)


    app = api(DEITIES, queryResolvers([  #145 (line in Coconut source)
        query("deity", "deities", "Deity", list(NAMES)),  #146 (line in Coconut source)
        ("Deity", together(['"zeus"', '"morpheus"', '"pan"'], deity))]))  #147 (line in Coconut source)
    assert ask(app, """{
      deities { name }
      again: deities { name }
      pan: deity(id: "pan") { name }
      zeus: deity(id: "zeus") { name }
    }""") == {"data": {  #154 (line in Coconut source)
        "deities": [{"name": "Zeus"}, {"name": "Morpheus"}],  #155 (line in Coconut source)
        "again": [{"name": "Zeus"}, {"name": "Morpheus"}],  #156 (line in Coconut source)
        "pan": None,  #157 (line in Coconut source)
        "zeus": {"name": "Zeus"}}}  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_batches)  #137 (line in Coconut source)


def test_actions_run_once() -> None:  #162 (line in Coconut source)
    @do  #163 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #164 (line in Coconut source)
    async def counted(name: T.Any) -> T.Any:  #164 (line in Coconut source)
        await lift(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #165 (line in Coconut source)
        return pure(mkObject("Deity", [("name", NAMES[name]),]))  #166 (line in Coconut source)


    app = api(DEITIES, OperationResolvers({  #168 (line in Coconut source)
        "deity": getArgument("id").__bind__(_coconut_base_compose(nameOf, (counted, 0, False))),  #169 (line in Coconut source)
        "deities": resolveAll(map(counted, NAMES))}))  #170 (line in Coconut source)

    def run(text: str) -> T.Any:  #173 (line in Coconut source)
        (_coconut_where_answer_0, _coconut_where_ran_0) = runStateT(runApp(app, GQLRequest(text)), 0).val  #175 (line in Coconut source)

        return (json.loads(encode(_coconut_where_answer_0)), _coconut_where_ran_0)  #174 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"str": lambda: str, "T": lambda: T})  #173 (line in Coconut source)


    zeus, morpheus = ({"name": x} for x in NAMES.values())  #177 (line in Coconut source)
    assert run('{ deity(id: "zeus") { name } }') == ({"data": {"deity": zeus}}, 1)  #178 (line in Coconut source)
    assert run("{ deities { name } }") == ({"data": {"deities": [zeus, morpheus]}}, 2)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_actions_run_once)  #162 (line in Coconut source)


CONSTRAINED = (  #182 (line in Coconut source)
    "type Query { success: String forbidden: String limited(num: Int): String }")  #183 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #187 (line in Coconut source)
    ("{ success }", {"data": {"success": "yes"}}),  #188 (line in Coconut source)
    ("{ limited(num: 4) }", {"data": {"limited": "little"}}),  #189 (line in Coconut source)
    ("{ limited(num: 7) }", {"errors": [{"message": "API Constraint: 7 is too many"},]}),  #190 (line in Coconut source)
    ("{ forbidden }", {"errors": [{"message": "API Constraint: that's forbidden"},]})])  #191 (line in Coconut source)
@_coconut_lazy_annotated  #193 (line in Coconut source)
def test_constraints(text, expected) -> None:  #193 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def allowed(_schema: T.Any, operation: T.Any) -> T.Any:  #194 (line in Coconut source)
        if any((x.selectionName == "forbidden" for x in operation.operationSelection)):  #196 (line in Coconut source)
            return _coconut_tail_call_of(Left)("that's forbidden")  #195 (line in Coconut source)
        return _coconut_tail_call_of(Right)(())  #197 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(allowed, None, lambda: {"T": lambda: T})  #194 (line in Coconut source)


    def few(_schema: T.Any, operation: T.Any) -> T.Any:  #200 (line in Coconut source)
        _coconut_where_numbers_0 = [  #202 (line in Coconut source)
            arg.argumentValue.value  #203 (line in Coconut source)
            for x in operation.operationSelection  #204 (line in Coconut source)
            for arg in x.selectionArguments.values()]  #205 (line in Coconut source)

        return next((Left(f"{n} is too many") for n in _coconut_where_numbers_0 if n > 5), Right(()))  #201 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(few, None, lambda: {"T": lambda: T})  #200 (line in Coconut source)


    app = api(CONSTRAINED, queryResolvers([("Query", eachOf(lambda _: object_([  #208 (line in Coconut source)
        ("success", "yes"), ("forbidden", "no"), ("limited", "little")]))),]))  #209 (line in Coconut source)
    assert ask((withConstraint)(few, ((withConstraint)(allowed, app))), text) == expected  #211 (line in Coconut source)



def test_json_and_introspection() -> None:  #214 (line in Coconut source)
    _coconut_case_match_to_1 = jsonResolvers(  #215 (line in Coconut source)
        {"query": {"deities": [{"name": "Pan", "power": None},], "deity": None}})  #216 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #218 (line in Coconut source)
    if TYPE_CHECKING:  #218 (line in Coconut source)
        _coconut_match_set_name_resolvers = _coconut.unmatched  #218 (line in Coconut source)
        resolvers = _coconut.unmatched  #218 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #218 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Success, 'Success', 2)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #218 (line in Coconut source)
            _coconut_match_set_name_resolvers = _coconut_match_temp_1[0]  #218 (line in Coconut source)
            _coconut_case_match_check_1 = True  #218 (line in Coconut source)
    if _coconut_case_match_check_1:  #218 (line in Coconut source)
        resolvers = _coconut_match_set_name_resolvers  #218 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #218 (line in Coconut source)
        app = api(DEITIES, resolvers)  #219 (line in Coconut source)
        assert ask(app, "{ deities { name power } deity { name } }") == {  #220 (line in Coconut source)
            "data": {"deities": [{"name": "Pan", "power": None},], "deity": None}}  #221 (line in Coconut source)
        meta = '{ __type(name: "Deity") { kind fields { name } } }'  #223 (line in Coconut source)
        assert ask(app, meta) == {"data": {"__type": {  #224 (line in Coconut source)
            "kind": "OBJECT", "fields": [{"name": "name"}, {"name": "power"}]}}}  #225 (line in Coconut source)
        assert ask(disableIntrospection(app), meta) == {"data": {"__type": None}}  #227 (line in Coconut source)
    else:  #228 (line in Coconut source)
        assert False  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_and_introspection)  #214 (line in Coconut source)
