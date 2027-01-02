#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9eb6d710

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_aeson_diff.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Data.Aeson.Diff, Patch, and Pointer (aeson-diff), Data.Aeson.Encode.Pretty
(aeson-pretty), and Data.Vector.Distance (edit-distance-vector).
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



import json  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import EQ  #14 (line in Coconut source)
from prelude.base.types import GT  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import LT  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Data.Aeson import Bool  #15 (line in Coconut source)
from prelude.Data.Aeson import decode  #15 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #15 (line in Coconut source)
from prelude.Data.Aeson import encode  #15 (line in Coconut source)
from prelude.Data.Aeson import Error  #15 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #15 (line in Coconut source)
from prelude.Data.Aeson import Null  #15 (line in Coconut source)
from prelude.Data.Aeson import Number  #15 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #15 (line in Coconut source)
from prelude.Data.Aeson import String  #15 (line in Coconut source)
from prelude.Data.Aeson import Success  #15 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #15 (line in Coconut source)
from prelude.Data.Aeson import Value  #15 (line in Coconut source)
from prelude.Data.Aeson.Diff import Config  #19 (line in Coconut source)
from prelude.Data.Aeson.Diff import diff  #19 (line in Coconut source)
from prelude.Data.Aeson.Diff import diff_  #19 (line in Coconut source)
from prelude.Data.Aeson.Diff import patch  #19 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import Config as PrettyConfig  #20 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import Custom  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import Decimal  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import defConfig  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import encodePretty  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import encodePretty_  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import encodePrettyToTextBuilder  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import keyOrder  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import Scientific  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import Spaces  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import Tab  #21 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import compare  #21 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Aeson.Patch")  # NOQA (all of it is tested)  #34 (line in Coconut source)
from prelude.Data.Aeson.Patch import *  # NOQA (all of it is tested)  #34 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #34 (line in Coconut source)
from prelude.Data.Aeson.Text import encodeToLazyText  #35 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Data.Aeson.Pointer")  # NOQA (all of it is tested)  #36 (line in Coconut source)
from prelude.Data.Aeson.Pointer import *  # NOQA (all of it is tested)  #36 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #36 (line in Coconut source)
from prelude.Data.Either import fromRight  #37 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #38 (line in Coconut source)
from prelude.Data.Monoid import Sum  #39 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import toLazyText  #40 (line in Coconut source)
from prelude.Data.Vector.Distance import allChanges  #41 (line in Coconut source)
from prelude.Data.Vector.Distance import leastChanges  #41 (line in Coconut source)
from prelude.Data.Vector.Distance import strParams  #41 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #42 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #42 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #42 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #42 (line in Coconut source)
from prelude.Text.Read import readMaybe  #48 (line in Coconut source)

#: the package's examples, most of which are RFC 6902's: a value, a patch, and the result (or
#: an error)
_examples: T.List[(_coconut.typing.Tuple[str, str, str, str])] = [(  #52 (line in Coconut source)
        "cases-case1",  #54 (line in Coconut source)
        '[[0,1,2,3],["a","b","c"]]',  #55 (line in Coconut source)
        '[{"path":"/0/0","op":"remove"},{"path":"/0/0","op":"remove"},{"value":null,"path":"/0/0","op":"add"},{"path":"/1","value":true,"op":"add"}]',  #56 (line in Coconut source)
        '[[null,2,3],true,["a","b","c"]]'), (  #57 (line in Coconut source)
        "cases-case2",  #60 (line in Coconut source)
        '[[[null],[]],{"":[-1]},{"wut":{"":-1}}]',  #61 (line in Coconut source)
        '[{"op":"replace","path":"/0/0","value":{}},{"op":"remove","path":"/0/1"},{"op":"replace","path":"/1","value":[]},{"op":"add","path":"/2/hello","value":[0]},{"op":"replace","path":"/2/wut","value":[false]}]',  #62 (line in Coconut source)
        '[[{}],[],{"wut":[false],"hello":[0]}]'), (  #63 (line in Coconut source)
        "cases-case3",  #66 (line in Coconut source)
        '{}',  #67 (line in Coconut source)
        '{"name":"Hello"}',  #68 (line in Coconut source)
        'Error in $: Could not parse patch: expected Array, but encountered Object'), (  #69 (line in Coconut source)
        "cases-case4",  #72 (line in Coconut source)
        '{"a":1}',  #73 (line in Coconut source)
        '[{"op":"remove","path":"/missing"}]',  #74 (line in Coconut source)
        'Cannot delete missing object member at index "missing" in pointer "/missing".'), (  #75 (line in Coconut source)
        "cases-case5",  #78 (line in Coconut source)
        '["hello"]',  #79 (line in Coconut source)
        '[{"op":"remove","path":"/1"}]',  #80 (line in Coconut source)
        'Cannot delete missing array member at index 1 in pointer "/1".'), (  #81 (line in Coconut source)
        "rfc6902-a1",  #84 (line in Coconut source)
        '{"foo":"bar"}',  #85 (line in Coconut source)
        '[{"op":"add","path":"/baz","value":"qux"}]',  #86 (line in Coconut source)
        '{"baz":"qux","foo":"bar"}'), (  #87 (line in Coconut source)
        "rfc6902-a10",  #90 (line in Coconut source)
        '{"foo":"bar"}',  #91 (line in Coconut source)
        '[{"op":"add","path":"/child","value":{"grandchild":{}}}]',  #92 (line in Coconut source)
        '{"child":{"grandchild":{}},"foo":"bar"}'), (  #93 (line in Coconut source)
        "rfc6902-a11",  #96 (line in Coconut source)
        '{"foo":"bar"}',  #97 (line in Coconut source)
        '[{"op":"add","path":"/baz","value":"qux","xyz":123}]',  #98 (line in Coconut source)
        '{"baz":"qux","foo":"bar"}'), (  #99 (line in Coconut source)
        "rfc6902-a12",  #102 (line in Coconut source)
        '{"foo":"bar"}',  #103 (line in Coconut source)
        '[{"op":"add","path":"/baz/bat","value":"qux"}]',  #104 (line in Coconut source)
        'Cannot insert missing object member at index "baz" in pointer "/baz/bat".'), (  #105 (line in Coconut source)
        "rfc6902-a14",  #108 (line in Coconut source)
        '{"/":9,"~1":10}',  #109 (line in Coconut source)
        '[{"op":"test","path":"/~01","value":10}]',  #110 (line in Coconut source)
        '{"/":9,"~1":10}'), (  #111 (line in Coconut source)
        "rfc6902-a15",  #114 (line in Coconut source)
        '{"/":9,"~1":10}',  #115 (line in Coconut source)
        '[{"op":"test","path":"/~01","value":"10"}]',  #116 (line in Coconut source)
        'Element at "/~01" fails test.'), (  #117 (line in Coconut source)
        "rfc6902-a16",  #120 (line in Coconut source)
        '{"foo":["bar"]}',  #121 (line in Coconut source)
        '[{"op":"add","path":"/foo/-","value":["abc","def"]}]',  #122 (line in Coconut source)
        '{"foo":["bar",["abc","def"]]}'), (  #123 (line in Coconut source)
        "rfc6902-a2",  #126 (line in Coconut source)
        '{"foo":["bar","baz"]}',  #127 (line in Coconut source)
        '[{"op":"add","path":"/foo/1","value":"qux"}]',  #128 (line in Coconut source)
        '{"foo":["bar","qux","baz"]}'), (  #129 (line in Coconut source)
        "rfc6902-a3",  #132 (line in Coconut source)
        '{"baz":"qux","foo":"bar"}',  #133 (line in Coconut source)
        '[{"op":"remove","path":"/baz"}]',  #134 (line in Coconut source)
        '{"foo":"bar"}'), (  #135 (line in Coconut source)
        "rfc6902-a4",  #138 (line in Coconut source)
        '{"foo":["bar","qux","baz"]}',  #139 (line in Coconut source)
        '[{"op":"remove","path":"/foo/1"}]',  #140 (line in Coconut source)
        '{"foo":["bar","baz"]}'), (  #141 (line in Coconut source)
        "rfc6902-a5",  #144 (line in Coconut source)
        '{"baz":"qux","foo":"bar"}',  #145 (line in Coconut source)
        '[{"op":"replace","path":"/baz","value":"boo"}]',  #146 (line in Coconut source)
        '{"baz":"boo","foo":"bar"}'), (  #147 (line in Coconut source)
        "rfc6902-a6",  #150 (line in Coconut source)
        '{"foo":{"bar":"baz","waldo":"fred"},"qux":{"corge":"grault"}}',  #151 (line in Coconut source)
        '[{"from":"/foo/waldo","op":"move","path":"/qux/thud"}]',  #152 (line in Coconut source)
        '{"foo":{"bar":"baz"},"qux":{"corge":"grault","thud":"fred"}}'), (  #153 (line in Coconut source)
        "rfc6902-a7",  #156 (line in Coconut source)
        '{"foo":["all","grass","cows","eat"]}',  #157 (line in Coconut source)
        '[{"from":"/foo/1","op":"move","path":"/foo/3"}]',  #158 (line in Coconut source)
        '{"foo":["all","cows","eat","grass"]}'), (  #159 (line in Coconut source)
        "rfc6902-a8",  #162 (line in Coconut source)
        '{"baz":"qux","foo":["a",2,"c"]}',  #163 (line in Coconut source)
        '[{"op":"test","path":"/baz","value":"qux"},{"op":"test","path":"/foo/1","value":2}]',  #164 (line in Coconut source)
        '{"baz":"qux","foo":["a",2,"c"]}'), (  #165 (line in Coconut source)
        "rfc6902-a9",  #168 (line in Coconut source)
        '{"baz":"qux"}',  #169 (line in Coconut source)
        '[{"op":"test","path":"/baz","value":"bar"}]',  #170 (line in Coconut source)
        'Element at "/baz" fails test.')]  #171 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


@pytest.mark.parametrize(  #176 (line in Coconut source)
    "original, changes, expected",  #177 (line in Coconut source)
    [e[1:] for e in _examples],  #178 (line in Coconut source)
    ids=[e[0] for e in _examples])  #179 (line in Coconut source)
@_coconut_lazy_annotated  #181 (line in Coconut source)
def test_examples(original: str, changes: str, expected: str) -> None:  #181 (line in Coconut source)
    parsed = eitherDecode(Patch, changes)  #182 (line in Coconut source)
    if (isinstance)(parsed, Left):  #183 (line in Coconut source)
        assert parsed == Left(expected)  #184 (line in Coconut source)
    else:  #185 (line in Coconut source)
        applied = patch(parsed.x, json.loads(original))  #186 (line in Coconut source)
        assert applied == (  #187 (line in Coconut source)
            Success(toJSON(json.loads(expected)))  #188 (line in Coconut source)
            if expected[0] in "[{"  #189 (line in Coconut source)
            else Error(expected))  #190 (line in Coconut source)



def _applies(old: Value, new: Value) -> bool:  #194 (line in Coconut source)
    return patch(diff(old, new), old) == Success(new)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applies)  #194 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _arrays_apply(old: T.List[Value], new: T.List[Value]) -> bool:  #197 (line in Coconut source)
    return _coconut_tail_call_of(_applies)(toJSON(old), toJSON(new))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arrays_apply)  #197 (line in Coconut source)


def _tests_first(old: Value, new: Value) -> bool:  #201 (line in Coconut source)
    """Every removal has a test of the same place just before it."""  #202 (line in Coconut source)
    _coconut_where_ops_0 = diff_(Config(configTstBeforeRem=True), old, new).patchOperations  #207 (line in Coconut source)


    return all(  #203 (line in Coconut source)
        (op.changePointer == before.changePointer and isTst(before)  #204 (line in Coconut source)
        for before, op in zip(_coconut_where_ops_0, _coconut_where_ops_0[1:]) if isRem(op))) and not (  #205 (line in Coconut source)
        _coconut_where_ops_0 and isRem(_coconut_where_ops_0[0]))  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tests_first)  #201 (line in Coconut source)


def _pretty_is_the_same(value: Value) -> bool:  #210 (line in Coconut source)
    # (a number above 1e19 would be in scientific notation otherwise, and be read as a float)
    _coconut_where_conf_0 = defConfig._replace(confNumFormat=Custom(encodeToLazyText))  #213 (line in Coconut source)


    # (the arrays inside two arrays are all compared with each other)
    return decode(Value, encodePretty_(_coconut_where_conf_0, value)) == Just(value)  #212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_is_the_same)  #210 (line in Coconut source)


_small = stdArgs._replace(maxSize=30, chatty=False)  #217 (line in Coconut source)


def _coconut_lambda_0(value: Value):  #222 (line in Coconut source)
    return diff(value, value) == Patch([])  #222 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #220 (line in Coconut source)



# (which needn't be equal, since a key like "7" is read as an index)
def _coconut_lambda_1(old: Value, new: Value):  #225 (line in Coconut source)
    return decode(Patch, encode(diff(old, new))).__fmap__(  #225 (line in Coconut source)
                _coconut_complex_partial(patch, {1: old}, 2, ())  #226 (line in Coconut source)
            ) == Just(Success(new))  #227 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1)  #220 (line in Coconut source)



@pytest.mark.parametrize("law", [  #220 (line in Coconut source)
    _applies, _arrays_apply, _tests_first, _pretty_is_the_same,  #221 (line in Coconut source)
    (_coconut_lambda_0), (_coconut_lambda_1)])  #222 (line in Coconut source)
@_coconut_lazy_annotated  #230 (line in Coconut source)
def test_laws(law: T.Any) -> None:  #230 (line in Coconut source)
    assert isSuccess(unIO(quickCheckWithResult(_small, law)))  #231 (line in Coconut source)



def test_keys_that_look_like_numbers() -> None:  #234 (line in Coconut source)
    old, new = {"7": 0, "07": 1, "\u0663": 2}, {"7": [1,], "07": 3}  #235 (line in Coconut source)
    read = fromJust(decode(Patch, encode(diff(old, new))))  #236 (line in Coconut source)
    assert patch(read, old) == Success(toJSON(new))  #237 (line in Coconut source)
    assert parsePointer("/7/07") == Right(Pointer([AKey(7), OKey("07")]))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_keys_that_look_like_numbers)  #234 (line in Coconut source)


def test_diff() -> None:  #241 (line in Coconut source)
    old = {"a": 1, "b": [1, 2, {"c": 3}], "d": None}  #242 (line in Coconut source)
    new = {"b": [0, 1, {"c": 4, "e": "x"}], "d": True}  #243 (line in Coconut source)
    assert encode(diff(old, new)) == (  #244 (line in Coconut source)
        b'[{"op":"remove","path":"/a"},{"op":"add","path":"/b/0","value":0},'  #245 (line in Coconut source)
        + b'{"op":"replace","path":"/b/2","value":{"c":4,"e":"x"}},'  #246 (line in Coconut source)
        + b'{"op":"remove","path":"/b/3"},{"op":"replace","path":"/d","value":true}]')  #247 (line in Coconut source)
    assert patch(diff(old, new), old) == Success(toJSON(new))  #249 (line in Coconut source)
    # (whichever is the cheapest)
    assert diff([[1, 2, 3], 5], [5,]).patchOperations == [Rem(Pointer([AKey(0),])),]  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_diff)  #241 (line in Coconut source)


def test_pointers() -> None:  #254 (line in Coconut source)
    cases = [  #255 (line in Coconut source)
        ("", []), ("/", [OKey(""),]), ("/a~1b/~0c", [OKey("a/b"), OKey("~c")]),  #256 (line in Coconut source)
        ("/~01/12", [OKey("~1"), AKey(12)]), ("/-", [OKey("-"),])]  #257 (line in Coconut source)
    assert [parsePointer(text) for text, _ in cases] == [  #259 (line in Coconut source)
        Right(Pointer(p)) for _, p in cases]  #260 (line in Coconut source)
    assert [formatPointer(Pointer(path)) for _, path in cases] == [  #262 (line in Coconut source)
        text for text, _ in cases]  #263 (line in Coconut source)
    value = toJSON({"xs": [3, {"5": "found"}]})  #265 (line in Coconut source)
    found = [("", value), ("/xs/0", Number(3)), ("/xs/1/5", String("found"))]  #266 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    def _coconut_lambda_2(text: str):  #267 (line in Coconut source)
        return _coconut_tail_call_of(get)(fromRight(Pointer([]), parsePointer(text)), value)  #267 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"str": lambda: str})  #267 (line in Coconut source)



    of = _coconut_lambda_2  #267 (line in Coconut source)
    assert [of(text) for text, _ in found] == [Success(v) for _, v in found]  #268 (line in Coconut source)
    assert of("/xs/7") == of("/ys") == Error("")  #269 (line in Coconut source)
    assert of("/xs/a") == Error(  #270 (line in Coconut source)
        'Cannot follow pointer ["a"]. Expected object but got [3,{"5":"found"}]')  #271 (line in Coconut source)
    assert of("/xs/0/1") == Error("Cannot follow pointer [1]. Expected array but got 3")  #273 (line in Coconut source)
    assert (isinstance)(pointerFailure(Pointer([]), value), Error)  #274 (line in Coconut source)
    pointer = Pointer([OKey("a"), AKey(1)])  #275 (line in Coconut source)
    assert decode(Pointer, encode(pointer)) == Just(pointer)  #276 (line in Coconut source)
    assert readMaybe(show(pointer), Pointer) == Just(pointer)  #277 (line in Coconut source)
    assert parseJSON(Pointer, Number(1)) == Left(  #278 (line in Coconut source)
        "Could not parse JSON pointer: A JSON pointer must be a string.")  #279 (line in Coconut source)
    assert [parseJSON(Key, v) for v in (String("a"), Number(2))] == [  #281 (line in Coconut source)
        Right(OKey("a")),  #282 (line in Coconut source)
        Right(AKey(2))]  #283 (line in Coconut source)
    assert all(((isinstance)(parseJSON(Key, v), Left) for v in (Number(1.5), Null())))  #285 (line in Coconut source)
    assert Pointer([AKey(1),]) < Pointer([AKey(2),]) and toAesonKey(AKey(3)) == "3"  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pointers)  #254 (line in Coconut source)


def test_patches() -> None:  #289 (line in Coconut source)
    at = Pointer([OKey("a"),])  #290 (line in Coconut source)
    ops: T.List[Operation] = [  #291 (line in Coconut source)
        Add(at, Null()),  #292 (line in Coconut source)
        Cpy(at, at),  #293 (line in Coconut source)
        Mov(at, at),  #294 (line in Coconut source)
        Rem(at),  #295 (line in Coconut source)
        Rep(at, Bool(True)),  #296 (line in Coconut source)
        Tst(at, Null())]  #297 (line in Coconut source)
    tests = [isAdd, isCpy, isMov, isRem, isRep, isTst]  #299 (line in Coconut source)
    assert [[test(op) for test in tests] for op in ops] == [  #300 (line in Coconut source)
        [i == j for j in range(6)] for i in range(6)]  #301 (line in Coconut source)
    whole = Patch(ops)  #303 (line in Coconut source)
    assert decode(Patch, encode(whole)) == Just(whole) == readMaybe(show(whole), Patch)  #304 (line in Coconut source)
    assert Patch(ops[:2]).__mappend__(Patch(ops[2:])) == whole  #305 (line in Coconut source)
    moved = modifyPointers(Pointer([AKey(0),]).__mappend__, whole)  #306 (line in Coconut source)
    assert (  #307 (line in Coconut source)
        [formatPointer(op.changePointer) for op in moved.patchOperations] == ["/0/a",] * 6)  #308 (line in Coconut source)
    assert moved.patchOperations[1] == Cpy(*[Pointer([AKey(0), OKey("a")]),] * 2)  #310 (line in Coconut source)
    assert modifyPointer(const(Pointer([])), Rem(at)) == Rem(Pointer([]))  #311 (line in Coconut source)
    assert eitherDecode(Patch, b'[{"op":"jump"}]') == Left(  #312 (line in Coconut source)
        "Error in $[0]: Could not parse patch: Expected a JSON patch operation, encountered: "  #313 (line in Coconut source)
        + '{"op":"jump"}')  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_patches)  #289 (line in Coconut source)


def test_whole_documents() -> None:  #318 (line in Coconut source)
    root = Pointer([])  #319 (line in Coconut source)
    ops = [Rep(root, Number(1)), Add(root, Number(2)), Tst(root, Number(2)), Rem(root)]  #320 (line in Coconut source)
    results = [patch(Patch(ops[:i]), None) for i in range(5)]  #321 (line in Coconut source)
    assert results == [Success(toJSON(x)) for x in (None, 1, 2, 2, None)]  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_whole_documents)  #318 (line in Coconut source)


def test_result() -> None:  #325 (line in Coconut source)
    parsed = fromJSON(int, Number(3))  #326 (line in Coconut source)
    assert parsed.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == Success(4) == parsed.__bind__(lambda x: Success(x + 1))  #327 (line in Coconut source)
    failed = fromJSON(int, String("x"))  #328 (line in Coconut source)
    assert failed.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))) == failed and (isinstance)(failed, Error)  #329 (line in Coconut source)
    assert failed.__alt__(parsed) == parsed == parsed.__alt__(failed)  #330 (line in Coconut source)
    assert (list(parsed.__toList__()), list(failed.__toList__())) == ([3,], [])  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_result)  #325 (line in Coconut source)


def test_pretty() -> None:  #334 (line in Coconut source)
    value = {"name": "Al", "xs": [1, [], {}, 2.5], "é": {"n": None}}  #335 (line in Coconut source)
    assert encodePretty(value).decode("utf-8") == json.dumps(  #336 (line in Coconut source)
        value, indent=4, ensure_ascii=False)  #337 (line in Coconut source)
    assert toLazyText(encodePrettyToTextBuilder([1,])) == "[\n    1\n]"  #339 (line in Coconut source)
    of = defConfig._replace  #340 (line in Coconut source)
    tabs = of(confIndent=Tab(), confTrailingNewline=True)  #341 (line in Coconut source)
    assert encodePretty_(tabs, {"a": [1,]}) == b'{\n\t"a": [\n\t\t1\n\t]\n}\n'  #342 (line in Coconut source)
    flat = of(confIndent=Spaces(0))  #343 (line in Coconut source)
    assert encodePretty_(flat, value) == encode(value)  #344 (line in Coconut source)
    assert (  #345 (line in Coconut source)
        encodePretty_(flat._replace(confCompare=compare), {"b": 1, "a": 2})  #346 (line in Coconut source)
        == b'{"a":2,"b":1}')  #347 (line in Coconut source)
    ordered = flat._replace(confCompare=keyOrder(["z", "y"]))  #349 (line in Coconut source)
    assert (  #350 (line in Coconut source)
        encodePretty_(ordered, {"b": 1, "y": 2, "a": 3, "z": 4})  #351 (line in Coconut source)
        == b'{"z":4,"y":2,"b":1,"a":3}')  #352 (line in Coconut source)
    order = keyOrder(["z", "y"])  #354 (line in Coconut source)
    assert [order("z", "y"), order("a", "z"), order("a", "b")] == [LT(), GT(), EQ()]  #355 (line in Coconut source)
    assert defConfig == PrettyConfig(Spaces(4), mempty, defConfig.confNumFormat, False)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty)  #334 (line in Coconut source)


def test_numbers() -> None:  #359 (line in Coconut source)
    numbers = [1, 0.05, 2 * 10**19]  #360 (line in Coconut source)
    @_coconut_tco  #361 (line in Coconut source)
    def _coconut_lambda_3(style: T.Any):  #361 (line in Coconut source)
        return _coconut_tail_call_of(encodePretty_)(  #361 (line in Coconut source)
            defConfig._replace(confIndent=Spaces(0), confNumFormat=style), numbers)  #362 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"T": lambda: T})  #361 (line in Coconut source)



    written = _coconut_lambda_3  #361 (line in Coconut source)
    assert (  #364 (line in Coconut source)
        encodePretty_(defConfig._replace(confIndent=Spaces(0)), numbers)  #365 (line in Coconut source)
        == b"[1,0.05,2.0e19]")  #366 (line in Coconut source)
    assert written(Scientific()) == b"[1.0e0,5.0e-2,2.0e19]"  #368 (line in Coconut source)
    assert written(Decimal()) == b"[1.0,0.05,20000000000000000000.0]"  #369 (line in Coconut source)
    assert written(Custom(lambda n: f"{n:.1f}")) == b"[1.0,0.1,20000000000000000000.0]"  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_numbers)  #359 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def _run(  #373 (line in Coconut source)
    changes: T.List[(_coconut.typing.Tuple[str, int, str])],  #374 (line in Coconut source)
    text: str  #375 (line in Coconut source)
    ) -> str:  #376 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(_change, changes, text)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #373 (line in Coconut source)


if TYPE_CHECKING:  #379 (line in Coconut source)
    def _change(text: str, change: (_coconut.typing.Tuple[str, int, str])) -> str:  #379 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #379 (line in Coconut source)
            if _coconut.isinstance(change, _coconut.tuple) and _coconut.len(change) == 3:  #379 (line in Coconut source)
                pass  #379 (line in Coconut source)
            else:  #379 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(change, change if not _coconut.isinstance(change, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #379 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((change,)))  #381 (line in Coconut source)
        if _coconut.isinstance(change, _coconut.abc.Sequence) and _coconut.len(change) == 3 and _coconut.bool():  #381 (line in Coconut source)
            _coconut_case_item_0 = change[0]  # pyright: ignore[reportGeneralTypeIssues]  #381 (line in Coconut source)
            assert _coconut_case_item_0 == "delete"  #381 (line in Coconut source)
            _coconut_case_i_0 = change[1]  # pyright: ignore[reportGeneralTypeIssues]  #381 (line in Coconut source)
            return text[:_coconut_case_i_0] + text[_coconut_case_i_0 + 1:]  #381 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((change,)))  #382 (line in Coconut source)
        if _coconut.isinstance(change, _coconut.abc.Sequence) and _coconut.len(change) == 3 and _coconut.bool():  #382 (line in Coconut source)
            _coconut_case_item_1 = change[0]  # pyright: ignore[reportGeneralTypeIssues]  #382 (line in Coconut source)
            assert _coconut_case_item_1 == "insert"  #382 (line in Coconut source)
            _coconut_case_i_1 = change[1]  # pyright: ignore[reportGeneralTypeIssues]  #382 (line in Coconut source)
            _coconut_case_c_0 = change[2]  # pyright: ignore[reportGeneralTypeIssues]  #382 (line in Coconut source)
            return text[:_coconut_case_i_1] + _coconut_case_c_0 + text[_coconut_case_i_1:]  #382 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((change,)))  #383 (line in Coconut source)
        if _coconut.isinstance(change, _coconut.abc.Sequence) and _coconut.len(change) == 3:  #383 (line in Coconut source)
            _coconut_case_i_2 = change[1]  # pyright: ignore[reportGeneralTypeIssues]  #383 (line in Coconut source)
            _coconut_case_c_1 = change[2]  # pyright: ignore[reportGeneralTypeIssues]  #383 (line in Coconut source)
            return text[:_coconut_case_i_2] + _coconut_case_c_1 + text[_coconut_case_i_2 + 1:]  #383 (line in Coconut source)


        raise _coconut.NotImplementedError  #379 (line in Coconut source)
else:  #379 (line in Coconut source)
    @_coconut_match_params('2 text, change', {"text": 'str', "change": '(_coconut.typing.Tuple[str, int, str])', "return": 'str'})  #379 (line in Coconut source)
    def _change(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        if not _coconut_match_check_0:  #381 (line in Coconut source)
            if not TYPE_CHECKING:  #381 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #381 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #381 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("text" not in _coconut_match_kwargs):  #381 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_args[0]  #381 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #381 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 3) and (_coconut_match_temp_0[0] == "delete"):  #381 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_0[1]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_0 = True  #381 (line in Coconut source)
                if _coconut_match_check_0:  #381 (line in Coconut source)
                    text = _coconut_match_set_name_text  #381 (line in Coconut source)
                    i = _coconut_match_set_name_i  #381 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #381 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(text, ("delete", i, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #381 (line in Coconut source)

                    return text[:i] + text[i + 1:]  #381 (line in Coconut source)

        if not _coconut_match_check_0:  #382 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #382 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("text" not in _coconut_match_kwargs):  #382 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_args[0]  #382 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #382 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 3) and (_coconut_match_temp_1[0] == "insert"):  #382 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_1[1]  #382 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_1[2]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_0 = True  #382 (line in Coconut source)
                if _coconut_match_check_0:  #382 (line in Coconut source)
                    text = _coconut_match_set_name_text  #382 (line in Coconut source)
                    i = _coconut_match_set_name_i  #382 (line in Coconut source)
                    c = _coconut_match_set_name_c  #382 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #382 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(text, ("insert", i, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #382 (line in Coconut source)

                    return text[:i] + c + text[i:]  #382 (line in Coconut source)

        if not _coconut_match_check_0:  #383 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #383 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("text" not in _coconut_match_kwargs):  #383 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_args[0]  #383 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #383 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 3):  #383 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_2[1]  #383 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_2[2]  #383 (line in Coconut source)
                        if not _coconut_match_kwargs:  #383 (line in Coconut source)
                            _coconut_match_check_0 = True  #383 (line in Coconut source)
                if _coconut_match_check_0:  #383 (line in Coconut source)
                    text = _coconut_match_set_name_text  #383 (line in Coconut source)
                    i = _coconut_match_set_name_i  #383 (line in Coconut source)
                    c = _coconut_match_set_name_c  #383 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #383 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(text, (_, i, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #383 (line in Coconut source)

                    return text[:i] + c + text[i + 1:]  #383 (line in Coconut source)



        if _coconut_match_check_0 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _change', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)




def test_distance() -> None:  #386 (line in Coconut source)
    cases = [(  #387 (line in Coconut source)
            "sitting",  #389 (line in Coconut source)
            "kitten",  #390 (line in Coconut source)
            [("replace", 0, "k"), ("replace", 4, "e"), ("delete", 6, "g")]), (  #391 (line in Coconut source)
            "kitten",  #394 (line in Coconut source)
            "sitting",  #395 (line in Coconut source)
            [("replace", 0, "s"), ("replace", 4, "i"), ("insert", 6, "g")]), (  #396 (line in Coconut source)
            "Saturday",  #399 (line in Coconut source)
            "Sunday",  #400 (line in Coconut source)
            [("delete", 1, "a"), ("delete", 1, "t"), ("replace", 2, "n")]), (  #401 (line in Coconut source)
            "Sunday",  #404 (line in Coconut source)
            "Saturday",  #405 (line in Coconut source)
            [("insert", 1, "a"), ("insert", 2, "t"), ("replace", 4, "r")]),  #406 (line in Coconut source)
        ("abc", "", [("delete", 0, c) for c in "abc"]),  #408 (line in Coconut source)
        ("", "abc", [("insert", i, c) for i, c in enumerate("abc")])]  #409 (line in Coconut source)
    assert [leastChanges(strParams, a, b) for a, b, _ in cases] == [  #411 (line in Coconut source)
        (Sum(3), changes) for _, _, changes in cases]  #412 (line in Coconut source)
    assert leastChanges(strParams, "same", "same") == (mempty, [])  #414 (line in Coconut source)
    assert [len(changes) for _, changes in allChanges(strParams, "ab", "b")] == [  #415 (line in Coconut source)
        0,  #416 (line in Coconut source)
        1,  #417 (line in Coconut source)
        2,  #418 (line in Coconut source)
        1,  #419 (line in Coconut source)
        1,  #420 (line in Coconut source)
        1]  #421 (line in Coconut source)
    def _coconut_lambda_4(a: str, b: str):  #424 (line in Coconut source)
        return _run(leastChanges(strParams, a, b)[1], a) == b  #424 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None,  #423 (line in Coconut source)
        lambda: {"str": lambda: str})  #424 (line in Coconut source)



    assert isSuccess(unIO(quickCheckResult(_coconut_lambda_4)))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_distance)  #386 (line in Coconut source)


def test_read() -> None:  #428 (line in Coconut source)
    values = [toJSON(x) for x in ({"a": [1, None, {}]}, 1.5, 10**30, [], "x", True)]  #429 (line in Coconut source)
    assert [readMaybe(show(v), Value) for v in values] == [Just(v) for v in values]  #430 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_read)  #428 (line in Coconut source)
