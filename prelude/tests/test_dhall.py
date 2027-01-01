#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xec482ba7

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_dhall.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Dhall: parsing, printing, evaluating, checking, encoding, and importing expressions."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import ntpath  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from types import SimpleNamespace  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import Just  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude.Codec.CBOR import decodeTerm  #10 (line in Coconut source)
from prelude.Codec.CBOR import encodeTerm  #10 (line in Coconut source)
from prelude.Codec.CBOR import TSimple  #10 (line in Coconut source)
from prelude.Codec.CBOR import TTagged  #10 (line in Coconut source)
from prelude.Dhall.Binary import decodeExpression  #11 (line in Coconut source)
from prelude.Dhall.Binary import encodeExpression  #11 (line in Coconut source)
from prelude.Dhall.Binary import hashExpression  #11 (line in Coconut source)
from prelude.Dhall.Core import alphaNormalize  #12 (line in Coconut source)
from prelude.Dhall.Core import denote  #12 (line in Coconut source)
from prelude.Dhall.Core import isNormalized  #12 (line in Coconut source)
from prelude.Dhall.Core import judgmentallyEqual  #12 (line in Coconut source)
from prelude.Dhall.Core import normalize  #12 (line in Coconut source)
from prelude.Dhall.Core import pretty  #12 (line in Coconut source)
from prelude.Dhall.Core import throws  #12 (line in Coconut source)
from prelude.Dhall.Diff import diff  #21 (line in Coconut source)
from prelude.Dhall.Format import formatText  #22 (line in Coconut source)
from prelude.Dhall.Format import overExpression  #22 (line in Coconut source)
from prelude.Dhall.Freeze import AllImports  #23 (line in Coconut source)
from prelude.Dhall.Freeze import Cache  #23 (line in Coconut source)
from prelude.Dhall.Freeze import freezeExpression  #23 (line in Coconut source)
from prelude.Dhall.Freeze import OnlyRemoteImports  #23 (line in Coconut source)
from prelude.Dhall.Freeze import Secure  #23 (line in Coconut source)
from prelude.Dhall.Import import HashMismatch  #30 (line in Coconut source)
from prelude.Dhall.Import import load  #30 (line in Coconut source)
from prelude.Dhall.Import import loadWith  #30 (line in Coconut source)
from prelude.Dhall.Import import MissingImports  #30 (line in Coconut source)
from prelude.Dhall.Import import Status  #30 (line in Coconut source)
from prelude.Dhall.Import import statusAt  #30 (line in Coconut source)
import prelude.Dhall.Import as importing  #38 (line in Coconut source)
from prelude.Dhall.Lint import lint  #39 (line in Coconut source)
from prelude.Dhall.Lint import useToMap  #39 (line in Coconut source)
from prelude.Dhall.Parser import exprFromText  #40 (line in Coconut source)
from prelude.Dhall.Syntax import Embed  #41 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #41 (line in Coconut source)
from prelude.Dhall.Syntax import Import  #41 (line in Coconut source)
from prelude.Dhall.Syntax import Lam  #41 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalLit  #41 (line in Coconut source)
from prelude.Dhall.Syntax import Op  #41 (line in Coconut source)
from prelude.Dhall.Syntax import Remote  #41 (line in Coconut source)
from prelude.Dhall.Syntax import Var  #41 (line in Coconut source)
import prelude.Dhall.Syntax as D  #42 (line in Coconut source)
from prelude.Dhall.TypeCheck import typeOf  #43 (line in Coconut source)
from prelude.tests.helpers import raised  #44 (line in Coconut source)


@pytest.fixture(autouse=True)  #47 (line in Coconut source)
@_coconut_lazy_annotated  #48 (line in Coconut source)
def no_cache(monkeypatch, tmp_path) -> None:  #48 (line in Coconut source)
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "cache"))  #49 (line in Coconut source)
    monkeypatch.delenv("DHALL_HEADERS", raising=False)  #50 (line in Coconut source)



@_coconut_tco  #53 (line in Coconut source)
def parsed(text: str) -> Expr:  #53 (line in Coconut source)
    return _coconut_tail_call_of(denote)(throws(exprFromText("(input)", text)))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def evaluated(text: str) -> str:  #56 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(normalize(parsed(text)))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluated)  #56 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def type_of(text: str) -> str:  #59 (line in Coconut source)
    return _coconut_tail_call_of(pretty)(throws(typeOf(parsed(text))))  #59 (line in Coconut source)


# Parsing and printing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(type_of)  #59 (line in Coconut source)


def test_parse() -> None:  #65 (line in Coconut source)
    assert parsed(r"\(x : Natural) -> x + 1") == Lam(  #66 (line in Coconut source)
        "x", D.Natural, Op("+", Var("x"), NaturalLit(1)))  #67 (line in Coconut source)
    assert parsed("λ(x : Natural) → x + 1 -- a comment") == parsed(  #69 (line in Coconut source)
        r"\(x : Natural) -> {- another {- one -} -} x + 1")  #70 (line in Coconut source)
    assert parsed("1 + 2 * 3") == Op(  #72 (line in Coconut source)
        "+", NaturalLit(1), Op("*", NaturalLit(2), NaturalLit(3)))  #73 (line in Coconut source)
    assert parsed('"a${"b"}\\u0063"') == D.TextLit((("a", D.TextLit((), "b")),), "c")  #75 (line in Coconut source)
    assert parsed("''\n  one\n    two ''${x}\n  ''") == D.TextLit(  #76 (line in Coconut source)
        (), "one\n  two ${x}\n")  #77 (line in Coconut source)
    assert parsed("{ a.b = 1, a.c = 2 }") == parsed("{ a = { b = 1 } /\\ { c = 2 } }")  #79 (line in Coconut source)
    assert parsed("x@1.y.{ z }") == D.Project(D.Field(Var("x", 1), "y"), ("z",))  #80 (line in Coconut source)
    assert parsed("0x0F") == NaturalLit(15) and parsed("-0x10") == D.IntegerLit(-16)  #81 (line in Coconut source)
    assert T.cast(D.RecordLit, parsed("2020-02-29T01:02:03.5+01:00")).fields.keys() == {  #82 (line in Coconut source)
        "date", "time", "timeZone"}  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse)  #65 (line in Coconut source)


@pytest.mark.parametrize("text", [  #87 (line in Coconut source)
    "",  #88 (line in Coconut source)
    "1 +",  #89 (line in Coconut source)
    "let x = 1",  #90 (line in Coconut source)
    "{ a = 1",  #91 (line in Coconut source)
    "\\(x) -> x",  #92 (line in Coconut source)
    "if True then 1",  #93 (line in Coconut source)
    "2021-02-29",  #94 (line in Coconut source)
    "[ 1, 2",  #95 (line in Coconut source)
    "'' no newline ''",  #96 (line in Coconut source)
    "in",  #97 (line in Coconut source)
    "x : "])  #98 (line in Coconut source)
@_coconut_lazy_annotated  #100 (line in Coconut source)
def test_parse_failure(text: str) -> None:  #100 (line in Coconut source)
    assert (isinstance)(exprFromText("(input)", text), Left)  #101 (line in Coconut source)



def test_parse_error() -> None:  #104 (line in Coconut source)
    err = exprFromText("point.dhall", "{ x = 1\n, y 2 }").x  #105 (line in Coconut source)
    assert "point.dhall:2:4" in str(err)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_error)  #104 (line in Coconut source)


def test_pretty() -> None:  #109 (line in Coconut source)
    assert pretty(parsed("\\(x : Natural)->x")) == "λ(x : Natural) → x"  #110 (line in Coconut source)
    assert pretty(parsed("{a=1,b=[True,False]}")) == "{ a = 1, b = [ True, False ] }"  #111 (line in Coconut source)
    assert pretty(parsed("(1 + 2) * 3")) == "(1 + 2) * 3"  #112 (line in Coconut source)
    assert pretty(parsed("let x = 1 let y = 2 in x")) == "let x = 1 let y = 2 in x"  #113 (line in Coconut source)
    assert (  #114 (line in Coconut source)
        pretty(D.RecordLit({"if": NaturalLit(1), "a b": NaturalLit(2)}))  #115 (line in Coconut source)
        == "{ `if` = 1, `a b` = 2 }")  #116 (line in Coconut source)
    long = pretty(  #118 (line in Coconut source)
        parsed(  #119 (line in Coconut source)
            "[ "  #120 (line in Coconut source)
            + ", ".join([f"{{ name = \"person{i}\", age = {i} }}" for i in range(4)])  #121 (line in Coconut source)
            + " ]"))  #122 (line in Coconut source)
    assert long.split("\n")[:2] == [  #125 (line in Coconut source)
        '[ { name = "person0", age = 0 }', ', { name = "person1", age = 1 }']  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty)  #109 (line in Coconut source)


def test_format() -> None:  #130 (line in Coconut source)
    assert formatText("-- a point\n{x=1,y=2}") == Right("-- a point\n{ x = 1, y = 2 }\n")  #131 (line in Coconut source)
    assert formatText("\\(a : Type) -> a") == Right("\\(a : Type) -> a\n")  #132 (line in Coconut source)
    assert formatText("λ(a : Type) -> a") == Right("λ(a : Type) → a\n")  #133 (line in Coconut source)
    assert (isinstance)(formatText("{"), Left)  #134 (line in Coconut source)


# Evaluating:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_format)  #130 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #140 (line in Coconut source)
    ("1 + 2 * 3", "7"),  #141 (line in Coconut source)
    ("Natural/fold 3 Text (\\(t : Text) -> t ++ \"a\") \"\"", '"aaa"'),  #142 (line in Coconut source)
    ("Natural/subtract 3 5", "2"),  #143 (line in Coconut source)
    ("[ 1 ] # [ 2, 3 ]", "[ 1, 2, 3 ]"),  #144 (line in Coconut source)
    ("List/indexed Bool [ True ]", "[ { index = 0, value = True } ]"), (  #145 (line in Coconut source)
        "List/fold Natural [ 1, 2, 3 ] Natural (\\(x : Natural) -> \\(y : Natural) -> x + y) 0",  #147 (line in Coconut source)
        "6"),  #148 (line in Coconut source)
    ("if True then 1 else 2", "1"),  #150 (line in Coconut source)
    ("{ a = 1, b = 2 }.{ a }", "{ a = 1 }"),  #151 (line in Coconut source)
    ("{ a = 1 } // { a = 2, b = 3 }", "{ a = 2, b = 3 }"),  #152 (line in Coconut source)
    ("{ a = { b = 1 } } with a.c = 2", "{ a = { b = 1, c = 2 } }"),  #153 (line in Coconut source)
    ("(Some 1) with ? = 2", "Some 2"),  #154 (line in Coconut source)
    ("merge { A = \\(n : Natural) -> n + 1, B = 0 } (< A : Natural | B >.A 4)", "5"), (  #155 (line in Coconut source)
        "toMap { a = 1, b = 2 }",  #157 (line in Coconut source)
        '[ { mapKey = "a", mapValue = 1 }, { mapKey = "b", mapValue = 2 } ]'),  #158 (line in Coconut source)
    ("showConstructor < A | B >.B", '"B"'), (  #160 (line in Coconut source)
        "let T = { Type = { a : Natural, b : Bool }, default.b = False } in T::{ a = 1 }",  #162 (line in Coconut source)
        "{ a = 1, b = False }"),  #163 (line in Coconut source)
    ('Text/replace "a" "b" "banana"', '"bbnbnb"'),  #165 (line in Coconut source)
    ('Text/show "a\\n$"', '"\\"a\\\\n\\\\u0024\\""'),  #166 (line in Coconut source)
    ("\\(x : Bool) -> x && True", "λ(x : Bool) → x"), (  #167 (line in Coconut source)
        "\\(x : Natural) -> \\(x : Natural) -> x@1 + 0",  #169 (line in Coconut source)
        "λ(x : Natural) → λ(x : Natural) → x@1"),  #170 (line in Coconut source)
    ("Integer/toDouble -3", "-3.0"),  #172 (line in Coconut source)
    ("Date/show 2020-01-02", '"2020-01-02"')])  #173 (line in Coconut source)
@_coconut_lazy_annotated  #175 (line in Coconut source)
def test_normalize(text: str, expected: str) -> None:  #175 (line in Coconut source)
    assert evaluated(text) == expected  #176 (line in Coconut source)
    assert isNormalized(normalize(parsed(text)))  #177 (line in Coconut source)



def test_judgmentally_equal() -> None:  #180 (line in Coconut source)
    assert judgmentallyEqual(  #181 (line in Coconut source)
        parsed("\\(a : Bool) -> a || False"), parsed("\\(b : Bool) -> b"))  #182 (line in Coconut source)
    assert not judgmentallyEqual(  #184 (line in Coconut source)
        parsed("\\(a : Bool) -> a"), parsed("\\(b : Bool) -> True"))  #185 (line in Coconut source)
    assert (  #187 (line in Coconut source)
        pretty(alphaNormalize(parsed("\\(a : Type) -> \\(x : a) -> x")))  #188 (line in Coconut source)
        == "λ(_ : Type) → λ(_ : _) → _")  #189 (line in Coconut source)


# Checking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_judgmentally_equal)  #180 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #196 (line in Coconut source)
    ("\\(a : Type) -> \\(x : a) -> [ x ]", "∀(a : Type) → ∀(x : a) → List a"),  #197 (line in Coconut source)
    ("{ a = 1, b = Some \"x\" }", "{ a : Natural, b : Optional Text }"),  #198 (line in Coconut source)
    ("< A : Natural | B >.A", "∀(A : Natural) → < A : Natural | B >"), (  #199 (line in Coconut source)
        "Natural/fold",  #201 (line in Coconut source)
        "Natural → ∀(natural : Type) → ∀(succ : natural → natural) → ∀(zero : natural) → natural"),  #202 (line in Coconut source)
    ("assert : 1 + 1 === 2", "1 + 1 ≡ 2"),  #204 (line in Coconut source)
    ("Type", "Kind")])  #205 (line in Coconut source)
@_coconut_lazy_annotated  #207 (line in Coconut source)
def test_type_of(text: str, expected: str) -> None:  #207 (line in Coconut source)
    assert type_of(text) == pretty(parsed(expected)) or judgmentallyEqual(  #208 (line in Coconut source)
        throws(typeOf(parsed(text))), parsed(expected))  #209 (line in Coconut source)



@pytest.mark.parametrize("text", [  #213 (line in Coconut source)
    "1 + True",  #214 (line in Coconut source)
    "[ 1, True ]",  #215 (line in Coconut source)
    "x",  #216 (line in Coconut source)
    "if 1 then 2 else 3",  #217 (line in Coconut source)
    "{ a = 1 }.b",  #218 (line in Coconut source)
    "assert : 1 === 2",  #219 (line in Coconut source)
    "\\(x : 1) -> x",  #220 (line in Coconut source)
    "Natural/even 1 2",  #221 (line in Coconut source)
    "merge { A = 1 } < A | B >.A",  #222 (line in Coconut source)
    "{ a = 1 } /\\ { a = 2 }",  #223 (line in Coconut source)
    "[] : Natural",  #224 (line in Coconut source)
    "Sort",  #225 (line in Coconut source)
    "Some Type",  #226 (line in Coconut source)
    "1 : Text",  #227 (line in Coconut source)
    "if True then 1 else \"\""])  #228 (line in Coconut source)
@_coconut_lazy_annotated  #230 (line in Coconut source)
def test_type_error(text: str) -> None:  #230 (line in Coconut source)
    result = typeOf(parsed(text))  #231 (line in Coconut source)
    assert (isinstance)(result, Left) and str(result.x)  #232 (line in Coconut source)


# Encoding:



def test_cbor() -> None:  #238 (line in Coconut source)
    assert encodeTerm({"a": [1, 2.5, None]}) == b"\xa1aa\x83\x01\xf9A\x00\xf6"  #239 (line in Coconut source)
    terms = [  #240 (line in Coconut source)
        0,  #241 (line in Coconut source)
        23,  #242 (line in Coconut source)
        24,  #243 (line in Coconut source)
        1 << 40,  #244 (line in Coconut source)
        1 << 70,  #245 (line in Coconut source)
        -1,  #246 (line in Coconut source)
        -(1 << 70),  #247 (line in Coconut source)
        1.1,  #248 (line in Coconut source)
        "é" * 30,  #249 (line in Coconut source)
        b"ab", [[],],  #250 (line in Coconut source)
        {"x": True},  #252 (line in Coconut source)
        TTagged(4, [1,]),  #253 (line in Coconut source)
        TSimple(23)]  #254 (line in Coconut source)
    assert [decodeTerm(encodeTerm(x)) for x in terms] == [Right(x) for x in terms]  #256 (line in Coconut source)
    assert (  #257 (line in Coconut source)
        decodeTerm(b"\x9f\x01\xff") == Right([1,]) and  #258 (line in Coconut source)
        (isinstance)(decodeTerm(b"\x82\x01"), Left))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cbor)  #238 (line in Coconut source)


@pytest.mark.parametrize("text", [  #263 (line in Coconut source)
    "\\(x : Natural) -> x@0 + 1",  #264 (line in Coconut source)
    "{ a = [ 1 ], b = None Bool }",  #265 (line in Coconut source)
    "< A : Natural | B >.B",  #266 (line in Coconut source)
    '"a${"b"}c"',  #267 (line in Coconut source)
    "[] : List Natural",  #268 (line in Coconut source)
    "let x : Bool = True in x && x",  #269 (line in Coconut source)
    "merge { A = 1 } < A >.A",  #270 (line in Coconut source)
    "1.5",  #271 (line in Coconut source)
    "NaN",  #272 (line in Coconut source)
    "Some +3",  #273 (line in Coconut source)
    "./a/b.dhall sha256:" + "ab" * 32 + " as Text",  #274 (line in Coconut source)
    "https://example.com/x?y using [ { mapKey = \"a\", mapValue = \"b\" } ]",  #275 (line in Coconut source)
    "env:HOME ? missing",  #276 (line in Coconut source)
    "x.(Natural)",  #277 (line in Coconut source)
    "2020-01-02T03:04:05Z",  #278 (line in Coconut source)
    "toMap { a = 1 }", "assert : 1 === 1", "{ a = 1 } with a.b.? = 2", "0x\"0AFF\""])  #279 (line in Coconut source)
@_coconut_lazy_annotated  #281 (line in Coconut source)
def test_binary(text: str) -> None:  #281 (line in Coconut source)
    decoded = throws(decodeExpression(encodeExpression(parsed(text))))  #282 (line in Coconut source)
    assert (  #283 (line in Coconut source)
        pretty(decoded) == pretty(parsed(text))  #284 (line in Coconut source)
        and encodeExpression(decoded) == encodeExpression(parsed(text)))  #285 (line in Coconut source)



def test_hash() -> None:  #289 (line in Coconut source)
    assert (  #290 (line in Coconut source)
        hashExpression(parsed("True")).hex()  #291 (line in Coconut source)
        == "27abdeddfe8503496adeb623466caa47da5f63abd2bc6fa19f6cfcb73ecfed70")  #292 (line in Coconut source)
    assert (  #294 (line in Coconut source)
        (isinstance)(decodeExpression(b"\x82"), Left) and  #295 (line in Coconut source)
        (isinstance)(decodeExpression(b"\x99\xff"), Left))  #296 (line in Coconut source)


# Importing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hash)  #289 (line in Coconut source)


FILES: T.Mapping[str, str] = {  #303 (line in Coconut source)
    "/id.dhall": "\\(a : Type) -> \\(x : a) -> x",  #304 (line in Coconut source)
    "/lib/package.dhall": "{ id = ../id.dhall, two = ./two.dhall }",  #305 (line in Coconut source)
    "/lib/two.dhall": "1 + 1",  #306 (line in Coconut source)
    "/env.dhall": "env:HOME as Text"}  #307 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)


def fake_web(url: Remote, _headers) -> (_coconut.typing.Tuple[bytes, _coconut.typing.Sequence[str]]):  #311 (line in Coconut source)
    path = "/" + "/".join(url.path)  #312 (line in Coconut source)
    if path not in FILES:  #313 (line in Coconut source)
        raise OSError(f"{path} isn't there")  #314 (line in Coconut source)
    return (FILES[path].encode(), [])  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fake_web)  #311 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def web() -> Status:  #318 (line in Coconut source)
    return _coconut_tail_call_of(statusAt)(".", True, fake_web)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(web)  #318 (line in Coconut source)


def test_import_files(tmp_path, monkeypatch) -> None:  #321 (line in Coconut source)
    (tmp_path / "lib").mkdir()  #322 (line in Coconut source)
    (tmp_path / "lib" / "a.dhall").write_text("./b.dhall + 1")  #323 (line in Coconut source)
    (tmp_path / "lib" / "b.dhall").write_text("env:DHALL_TEST_N")  #324 (line in Coconut source)
    (tmp_path / "loop.dhall").write_text("./loop.dhall")  #325 (line in Coconut source)
    monkeypatch.setenv("DHALL_TEST_N", "41")  #326 (line in Coconut source)
    status = statusAt(str(tmp_path))  #327 (line in Coconut source)
    assert unIO(loadWith(status, parsed("./lib/a.dhall"))) == NaturalLit(42)  #328 (line in Coconut source)
    assert unIO(loadWith(status, parsed("./nothing.dhall ? 5"))) == NaturalLit(5)  #329 (line in Coconut source)
    assert unIO(loadWith(status, parsed("./lib/b.dhall as Text"))) == D.TextLit(  #330 (line in Coconut source)
        (), "env:DHALL_TEST_N")  #331 (line in Coconut source)
    assert pretty(unIO(loadWith(status, parsed("./lib/a.dhall as Location")))).endswith(  #333 (line in Coconut source)
        'a.dhall"')  #334 (line in Coconut source)
    assert (  #336 (line in Coconut source)
        (isinstance)(  #338 (line in Coconut source)
        raised(lambda: unIO(loadWith(status, parsed("./loop.dhall")))),  #337 (line in Coconut source)
        MissingImports))  #338 (line in Coconut source)
    assert (  #340 (line in Coconut source)
        (isinstance)(  #342 (line in Coconut source)
        raised(lambda: unIO(loadWith(status, parsed("./nothing.dhall")))),  #341 (line in Coconut source)
        MissingImports))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_import_files)  #321 (line in Coconut source)


def test_paths_with_drives(monkeypatch) -> None:  #346 (line in Coconut source)
    path = D.Local("", ("C:", "Users", "a.dhall"))  #347 (line in Coconut source)
    monkeypatch.setattr(importing, "_os", SimpleNamespace(path=ntpath, sep="\\"))  #348 (line in Coconut source)
    assert importing._path_of(path) == r"C:\Users\a.dhall"  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths_with_drives)  #346 (line in Coconut source)


def test_import_web() -> None:  #352 (line in Coconut source)
    e = unIO(loadWith(web(), parsed("https://example.com/lib/package.dhall")))  #353 (line in Coconut source)
    assert pretty(normalize(e)) == "{ id = λ(a : Type) → λ(x : a) → x, two = 2 }"  #354 (line in Coconut source)
    assert (  #355 (line in Coconut source)
        (isinstance)(  #357 (line in Coconut source)
        raised(lambda: unIO(loadWith(web(), parsed("https://example.com/env.dhall")))),  #356 (line in Coconut source)
        MissingImports))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_import_web)  #352 (line in Coconut source)


def test_import_hash() -> None:  #361 (line in Coconut source)
    two = hashExpression(NaturalLit(2)).hex()  #362 (line in Coconut source)
    url = "https://example.com/lib/two.dhall"  #363 (line in Coconut source)
    assert unIO(loadWith(web(), parsed(f"{url} sha256:{two}"))) == NaturalLit(2)  #364 (line in Coconut source)
    assert unIO(load(parsed(f"missing sha256:{two}"))) == NaturalLit(2)  # from the cache  #365 (line in Coconut source)
    wrong = raised(lambda: unIO(loadWith(web(), parsed(f"{url} sha256:{'00' * 32}"))))  #366 (line in Coconut source)
    assert (  #367 (line in Coconut source)
        (isinstance)(wrong, MissingImports) and  #368 (line in Coconut source)
        (isinstance)(wrong.errors[0].nested, HashMismatch))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_import_hash)  #361 (line in Coconut source)


def test_freeze() -> None:  #373 (line in Coconut source)
    two = hashExpression(NaturalLit(2)).hex()  #374 (line in Coconut source)
    url = "https://example.com/lib/two.dhall"  #375 (line in Coconut source)

    def frozen(text: str, scope: T.Any, intent: T.Any) -> str:  #377 (line in Coconut source)
        return (" ".join(  #379 (line in Coconut source)
            pretty(unIO(freezeExpression(parsed(text), scope, intent, web()))).split()))  #378 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(frozen, None, lambda: {"str": lambda: str, "T": lambda: T})  #377 (line in Coconut source)


    secure = f"{url} sha256:{two}"  #382 (line in Coconut source)
    cached = f"missing sha256:{two} ? {url}"  #383 (line in Coconut source)
    assert frozen(url, OnlyRemoteImports(), Secure()) == secure  #384 (line in Coconut source)
    assert ([  #385 (line in Coconut source)
            frozen(text, AllImports(), Secure())  #387 (line in Coconut source)
            for text in (secure, cached, f"{url} sha256:{'00' * 32}")]  #388 (line in Coconut source)
        == [secure,] * 3)  #390 (line in Coconut source)
    assert (  #392 (line in Coconut source)
        [frozen(text, AllImports(), Cache()) for text in (url, secure, cached)]  #393 (line in Coconut source)
        == [cached,] * 3)  #394 (line in Coconut source)
    assert frozen("./x.dhall", OnlyRemoteImports(), Secure()) == "./x.dhall"  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_freeze)  #373 (line in Coconut source)


def test_lint() -> None:  #399 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    def linted(text: str) -> str:  #400 (line in Coconut source)
        return _coconut_tail_call_of(throws)(overExpression(lint, text))  #400 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(linted, None, lambda: {"str": lambda: str})  #400 (line in Coconut source)


    assert linted("let x = 1 let y = 2 in y") == "let y = 2 in y\n"  #401 (line in Coconut source)
    assert linted("let x = 1 let y = x in 3") == "3\n"  #402 (line in Coconut source)
    assert linted("let test = 1 ≡ 1 in 2") == "let test = assert : 1 ≡ 1 in 2\n"  #403 (line in Coconut source)
    assert linted("./../x.dhall") == "../x.dhall\n"  #404 (line in Coconut source)
    assert (  #405 (line in Coconut source)
        linted("https://prelude.dhall-lang.org/v23.1.0/List/map")  #406 (line in Coconut source)
        == "https://prelude.dhall-lang.org/v23.1.0/List/map.dhall\n")  #407 (line in Coconut source)
    assert useToMap(parsed('[ { mapKey = "a", mapValue = 1 } ]')) == Just(  #409 (line in Coconut source)
        parsed("toMap { a = 1 }"))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lint)  #399 (line in Coconut source)


def test_embeds() -> None:  #414 (line in Coconut source)
    assert parsed("./a.dhall") == Embed(Import(D.Local(".", ("a.dhall",))))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_embeds)  #414 (line in Coconut source)


@pytest.mark.parametrize("expected, actual, difference", [  #418 (line in Coconut source)
    ("Natural", "Natural", "…"),  #419 (line in Coconut source)
    ("Natural", "Text", "- Natural\n+ Text"), (  #420 (line in Coconut source)
        "{ a : Bool, b : Text }",  #422 (line in Coconut source)
        "{ a : Bool, b : Natural }",  #423 (line in Coconut source)
        "{ b : - Text\n      + Natural\n, …\n}"),  #424 (line in Coconut source)
    ("{ a : Bool }", "{ b : Bool }", "{ - a : Bool\n, + b : Bool\n}"),  #426 (line in Coconut source)
    ("< A | B : Bool >", "< A | B >", "< - B : Bool\n  + B\n| …\n>"),  #427 (line in Coconut source)
    ("[ 1, 2 ]", "[ 1, 3 ]", "[ …\n, - 2\n  + 3\n]"), (  #428 (line in Coconut source)
        "List (Optional Bool)",  #430 (line in Coconut source)
        "List (Optional Text)",  #431 (line in Coconut source)
        "List Optional - Bool\n              + Text"),  #432 (line in Coconut source)
    ("forall (a : Type) -> a", "forall (b : Type) -> b", "…"),  #434 (line in Coconut source)
    ("Bool -> Text", "Bool -> Bool", "  …\n→ - Text\n  + Bool")])  #435 (line in Coconut source)
@_coconut_lazy_annotated  #437 (line in Coconut source)
def test_diff(expected: str, actual: str, difference: str) -> None:  #437 (line in Coconut source)
    assert diff(normalize(parsed(expected)), normalize(parsed(actual))) == difference  #438 (line in Coconut source)



def test_diff_in_error() -> None:  #441 (line in Coconut source)
    err = typeOf(parsed("(\\(x : { a : Bool, b : Text }) -> x.a) { a = True, b = 1 }")).x  #442 (line in Coconut source)
    assert "{ b : - Text\n      + Natural\n, …\n}" in str(err)  #443 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_diff_in_error)  #441 (line in Coconut source)
