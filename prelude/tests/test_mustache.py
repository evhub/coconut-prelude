#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x54cd5694

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_mustache.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Mustache."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import do  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #8 (line in Coconut source)
from prelude.Data.Either import fromRight  #9 (line in Coconut source)
from prelude.Data.Scientific import scientific  #10 (line in Coconut source)
from prelude.Text.Mustache import automaticCompile  #11 (line in Coconut source)
from prelude.Text.Mustache import catchSubstitute  #11 (line in Coconut source)
from prelude.Text.Mustache import checkedSubstitute  #11 (line in Coconut source)
from prelude.Text.Mustache import compileTemplate  #11 (line in Coconut source)
from prelude.Text.Mustache import embedSingleTemplate  #11 (line in Coconut source)
from prelude.Text.Mustache import embedTemplate  #11 (line in Coconut source)
from prelude.Text.Mustache import mustache  #11 (line in Coconut source)
from prelude.Text.Mustache import object  #11 (line in Coconut source)
from prelude.Text.Mustache import _coconut_op_U7e_U3e  #11 (line in Coconut source)
from prelude.Text.Mustache import overText  #11 (line in Coconut source)
from prelude.Text.Mustache import substitute  #11 (line in Coconut source)
from prelude.Text.Mustache import substituteAST  #11 (line in Coconut source)
from prelude.Text.Mustache import toMustache  #11 (line in Coconut source)
from prelude.Text.Mustache.Compile import cacheFromList  #21 (line in Coconut source)
from prelude.Text.Mustache.Compile import getPartials  #21 (line in Coconut source)
from prelude.Text.Mustache.Parser import MustacheConf  #22 (line in Coconut source)
from prelude.Text.Mustache.Parser import parse  #22 (line in Coconut source)
from prelude.Text.Mustache.Parser import parseWithConf  #22 (line in Coconut source)
from prelude.Text.Mustache.Render import DirectlyRenderedValue  #23 (line in Coconut source)
from prelude.Text.Mustache.Render import InvalidImplicitSectionContextType  #23 (line in Coconut source)
from prelude.Text.Mustache.Render import PartialNotFound  #23 (line in Coconut source)
from prelude.Text.Mustache.Render import SectionTargetNotFound  #23 (line in Coconut source)
from prelude.Text.Mustache.Render import VariableNotFound  #23 (line in Coconut source)
from prelude.Text.Mustache.Render import search  #23 (line in Coconut source)
from prelude.Text.Mustache.Render import toString  #23 (line in Coconut source)
from prelude.Text.Mustache.Types import Array  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Bool  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Implicit  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import InvertedSection  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import NamedData  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Node  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Null  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Number  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Object  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Partial  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import STree  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Section  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import String  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import SubM  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import TemplateCache  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import TextBlock  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Value  #27 (line in Coconut source)
from prelude.Text.Mustache.Types import Variable  #27 (line in Coconut source)
from prelude.tests.helpers import raised  #31 (line in Coconut source)


# Parsing:

one_node: T.List[T.Any] = [  #36 (line in Coconut source)
    ("test12356p0--=-34{}jnv,\n", TextBlock("test12356p0--=-34{}jnv,\n")),  #37 (line in Coconut source)
    ("{{name}}", Variable(True, NamedData(["name",]))),  #38 (line in Coconut source)
    ("{{ name-of_it  }}", Variable(True, NamedData(["name-of_it",]))),  #39 (line in Coconut source)
    ("{{{name}}}", Variable(False, NamedData(["name",]))),  #40 (line in Coconut source)
    ("{{{  name     }}}", Variable(False, NamedData(["name",]))),  #41 (line in Coconut source)
    ("{{& name}}", Variable(False, NamedData(["name",]))),  #42 (line in Coconut source)
    ("{{>test}}", Partial(Just(""), "test")),  #43 (line in Coconut source)
    ("  {{>  test  }}", Partial(Just("  "), "test")),  #44 (line in Coconut source)
    ("{{# name }}{{/name}}", Section(NamedData(["name",]), [])),  #45 (line in Coconut source)
    ("{{^name}}a{{/ name }}", InvertedSection(NamedData(["name",]), [TextBlock("a"),])),  #46 (line in Coconut source)
    ("{{#.}}{{.}}{{/.}}", Section(Implicit(), [Variable(True, Implicit()),])),  #47 (line in Coconut source)
    ("{{=<< >>=}}<<name>>", Variable(True, NamedData(["name",]))),  #48 (line in Coconut source)
    ("{{=<< >>=}}<<= -- -- =>>--name--", Variable(True, NamedData(["name",]))),  #49 (line in Coconut source)
    ("{{ name.val }}", Variable(True, NamedData(["name", "val"]))),  #50 (line in Coconut source)
    ("{{ val space }}", Variable(True, NamedData(["val space",]))),  #51 (line in Coconut source)
    ("{{! not here }}{{name}}", Variable(True, NamedData(["name",])))]  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


@pytest.mark.parametrize("text, node", one_node)  #56 (line in Coconut source)
def test_parse(text: str, node: Node) -> None:  #57 (line in Coconut source)
    assert parse("test", text) == Right([node,])  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse)  #56 (line in Coconut source)


def test_parse_errors() -> None:  #61 (line in Coconut source)
    errors = {  #62 (line in Coconut source)
        "{{#&}}": "unexpected",  #63 (line in Coconut source)
        "{{#a}}": 'Unclosed section "a"',  #64 (line in Coconut source)
        "{{#a}}{{/b.c}}": 'Expected closing sequence for "a" got "b.c".',  #65 (line in Coconut source)
        "{{/a}}": 'Encountered closing sequence for "a" which has never been opened.',  #66 (line in Coconut source)
        "{{^.}}{{/.}}": "Inverted Sections can not be implicit.",  #67 (line in Coconut source)
        "{{=  <<=}}": ""}  #68 (line in Coconut source)
    assert [text for text, msg in errors.items() if msg not in str(parse("file", text).x)] == []  #70 (line in Coconut source)
    assert all(((isinstance)(parse("file", text), Left) for text in errors))  #71 (line in Coconut source)
    assert "Parse error in mustache template" in str(raised(lambda: mustache("{{#a}}")))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_errors)  #61 (line in Coconut source)


def test_parse_with_other_delimiters() -> None:  #75 (line in Coconut source)
    assert parseWithConf(MustacheConf(("<%", "%>")), "", "{{<%a%>") == Right([  #76 (line in Coconut source)
        TextBlock("{{"), Variable(True, NamedData(["a",]))])  #77 (line in Coconut source)


# Filling in (these are like the ones of mustache's specification):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_with_other_delimiters)  #75 (line in Coconut source)


person = {"name": "Ada", "langs": [{"lang": "Analytical"}, {"lang": "Engine"}], "age": 36, "ok": True, "no": False}  #83 (line in Coconut source)

filled: T.List[T.Any] = [  #85 (line in Coconut source)
    ("Hello, {{name}}!", {"name": "world"}, "Hello, world!"),  #86 (line in Coconut source)
    ("{{x}} {{{x}}} {{&x}}", {"x": "\" ' < > &"}, "&quot; &#39; &lt; &gt; &amp; \" ' < > & \" ' < > &"),  #87 (line in Coconut source)
    ("{{a}} {{b}} {{c}} {{d}}", {"a": 85, "b": 1.21, "c": 2.0, "d": scientific(125, -2)}, "85 1.21 2 1.25"),  #88 (line in Coconut source)
    ("({{gone}}) ({{none}})", {}, "() ()"),  #89 (line in Coconut source)
    ("{{a.b.c}}{{#a}}{{b.c}}{{/a}}", {"a": {"b": {"c": "x"}}, "b": {"c": "y"}}, "xx"),  #90 (line in Coconut source)
    ("[{{a.b}}]", {"a": {}, "b": "no"}, "[]"),  #91 (line in Coconut source)
    ("{{#langs}}{{name}}: {{lang}}. {{/langs}}", person, "Ada: Analytical. Ada: Engine. "),  #92 (line in Coconut source)
    ("{{#ok}}yes{{/ok}}{{#no}}no{{/no}}{{^no}}!{{/no}}{{^gone}}?{{/gone}}{{^ok}}.{{/ok}}", person, "yes!?"),  #93 (line in Coconut source)
    ("{{#xs}}({{.}}){{/xs}}", {"xs": [1, "b", 2.5]}, "(1)(b)(2.5)"),  #94 (line in Coconut source)
    ("{{#xs}}{{.}}{{{.}}}{{/xs}}", {"xs": ["<",]}, "&lt;<"),  #95 (line in Coconut source)
    ("{{#xs}}({{#.}}{{.}}{{/.}}){{/xs}}", {"xs": [[1, 2], [3,]]}, "(12)(3)"),  #96 (line in Coconut source)
    ("{{^xs}}none{{/xs}}{{#xs}}some{{/xs}}", {"xs": []}, "none"),  #97 (line in Coconut source)
    ("{{#xs}}{{y}}{{/xs}}", {"xs": [None, nothing, Just({"y": "z"})], "y": "o"}, "ooz"),  #98 (line in Coconut source)
    ("| a\n  {{#ok}}  \n| b\n  {{/ok}}\n| c", person, "| a\n| b\n| c"),  #100 (line in Coconut source)
    ("a\r\n{{! no }}\r\nb", {}, "a\r\nb"),  #101 (line in Coconut source)
    ("{{#ok}} \n{{/ok}}\n/", person, "/"),  #102 (line in Coconut source)
    (" {{name}}\n", person, " Ada\n"),  #103 (line in Coconut source)
    (" {{#ok}} a {{/ok}}\n", person, "  a \n"),  #104 (line in Coconut source)
    ("{{=| |=}}\n|name|\n|={{ }}=| {{name}}", person, "Ada\n Ada")]  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


@pytest.mark.parametrize("text, data, expected", filled)  #109 (line in Coconut source)
def test_substitute(text: str, data: T.Any, expected: str) -> None:  #110 (line in Coconut source)
    assert substitute(mustache(text), data) == expected  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_substitute)  #109 (line in Coconut source)


def test_errors() -> None:  #114 (line in Coconut source)
    errors, text = checkedSubstitute(  #115 (line in Coconut source)
        mustache("{{a}}{{#b.c}}{{/b.c}}{{#n}}{{#.}}{{/.}}{{/n}}{{>p}}{{o}}"), {"n": 1, "o": {}})  #116 (line in Coconut source)
    assert errors == [  #118 (line in Coconut source)
        VariableNotFound(["a",]),  #119 (line in Coconut source)
        SectionTargetNotFound(["b", "c"]),  #120 (line in Coconut source)
        InvalidImplicitSectionContextType("Number"),  #121 (line in Coconut source)
        PartialNotFound("p"),  #122 (line in Coconut source)
        DirectlyRenderedValue(Object({}))]  #123 (line in Coconut source)
    assert text == "fromList []", _coconut_assert_msg('text == "fromList []"', 'text', text)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #114 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def partials(**texts: str) -> TemplateCache:  #128 (line in Coconut source)
    return _coconut_tail_call_of(cacheFromList)(  #128 (line in Coconut source)
        (fromRight(mustache(""), compileTemplate(name, text)) for name, text in texts.items()))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partials)  #128 (line in Coconut source)


def test_partials() -> None:  #133 (line in Coconut source)
    fill = lambda text, data, **texts: substitute(mustache(text)._replace(partials=partials(**texts)), data)  #134 (line in Coconut source)
    assert fill("[{{>p}}]", {"x": 1}, p="{{x}}") == "[1]"  #135 (line in Coconut source)
    tree = {"x": "a", "kids": [{"x": "b", "kids": []},]}  #136 (line in Coconut source)
    assert fill("{{>node}}", tree, node="{{x}}<{{#kids}}{{>node}}{{/kids}}>") == "a<b<>>"  #137 (line in Coconut source)
# a partial on a line of its own is indented like it
    assert fill("a\n  {{>p}}\nb", {}, p="1\n2\n") == "a\n  1\n  2\nb"  #139 (line in Coconut source)
    assert fill(" {{>p}}\n>", {"x": "<\n->"}, p="|\n{{{x}}}\n|\n") == " |\n <\n->\n |\n>"  #140 (line in Coconut source)
    assert fill("\t{{>p}}", {}, p="{{>q}}\n", q="x\ny\n") == "\tx\n\ty\n"  #141 (line in Coconut source)
# (all of its lines, whatever they're made of)
    p = "{{#ok}}\n{{>q}}\n1\n{{/ok}}\n{{x}}{{x}}\n{{#ok}}{{x}}{{/ok}}\n{{^no}}\n\n{{/no}}\n{{>q}}\n2"  #143 (line in Coconut source)
    assert fill(" {{>p}}\n", {"ok": [1, 2], "x": "\n"}, p=p, q="a\n") == (  #144 (line in Coconut source)
        " a\n 1\n a\n 1\n \n\n\n \n\n\n \n a\n 2")  #145 (line in Coconut source)
    assert getPartials(mustache("{{>a}}{{#x}}{{^y}}{{>b}}{{/y}}{{/x}}").ast) == ["a", "b"]  #147 (line in Coconut source)


# Lambdas:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_partials)  #133 (line in Coconut source)


def test_lambdas() -> None:  #153 (line in Coconut source)
    shout = mustache("{{#f}}hi {{name}}{{/f}}")  #154 (line in Coconut source)
    fill = lambda f: substitute(shout, {"name": "Ada", "f": f})  #155 (line in Coconut source)
    assert fill(overText(str.upper)) == "HI ADA"  #156 (line in Coconut source)
    assert fill(lambda body: [*body, *body]) == "hi Adahi Ada"  #157 (line in Coconut source)
    assert fill(lambda _: "{{no}}") == "{{no}}"  #158 (line in Coconut source)
    assert fill(lambda body: pure(body[:1])) == "hi "  #159 (line in Coconut source)
    assert fill(lambda ctx, body: str(len(ctx.focus.fields)) + str(len(body))) == "22"  #160 (line in Coconut source)
    assert substitute(mustache("{{f}}!"), {"f": lambda _: "<T>"}) == "&lt;T&gt;!"  #161 (line in Coconut source)

    @do  #163 (line in Coconut source)
    async def twice(body: STree) -> SubM[str]:  #164 (line in Coconut source)
        await substituteAST(body)  #165 (line in Coconut source)
        found = await search(["name",])  #166 (line in Coconut source)
        _, text = await catchSubstitute(substituteAST(body))  #167 (line in Coconut source)
        number = await toString(Number(3))  #168 (line in Coconut source)
        return pure(f" ({(found == Just(String('Ada')))}, {text}, {number})")  #169 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(twice, None, lambda: {"STree": lambda: STree, "SubM": lambda: SubM, "str": lambda: str})  #163 (line in Coconut source)


    assert fill(twice) == "hi Ada (True, hi Ada, 3)"  #171 (line in Coconut source)


# Data:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lambdas)  #153 (line in Coconut source)


class Address(_coconut.typing.NamedTuple("Address", [("street", 'str'), ("number", '_coconut.typing.Optional[int]')])):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('street', 'number')  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        street: str  #176 (line in Coconut source)
        number: _coconut.typing.Optional[int]  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (street, number,) = _coconut.data_field_getters(2)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('street', 'number'))  #176 (line in Coconut source)


class User(_coconut.typing.NamedTuple("User", [("name", 'str')])):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('name',)  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        name: str  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)

    @_coconut_tco  #180 (line in Coconut source)
    def __toMustache__(self) -> Value:  #180 (line in Coconut source)
        return _coconut_tail_call_of(object)([(_coconut_op_U7e_U3e)("name", self.name), (_coconut_op_U7e_U3e)("initial", self.name[0])])  #180 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #180 (line in Coconut source)

def test_toMustache() -> None:  #183 (line in Coconut source)
    assert toMustache("a") == String("a")  #184 (line in Coconut source)
    assert toMustache([1, None, (True, "b")]) == Array([Number(1), Null(), Array([Bool(True), String("b")])])  #185 (line in Coconut source)
    assert toMustache(toJSON({"a": [1,]})) == toMustache({"a": [1,]}) == object(a=[1,])  #186 (line in Coconut source)
    home = mustache("{{user.initial}}. {{home.street}} {{home.number}}")  #187 (line in Coconut source)
    assert substitute(home, {"user": User("Ada"), "home": Address("Main St", 5)}) == "A. Main St 5"  #188 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_toMustache)  #183 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #194 (line in Coconut source)
    write = lambda name, text: (tmp_path / name).write_text(text)  #195 (line in Coconut source)
    write("page.mustache", "{{>head.mustache}}{{>page2.mustache}}")  #196 (line in Coconut source)
    write("head.mustache", "<{{title}}>")  #197 (line in Coconut source)
    write("page2.mustache", "{{#next}}{{>page.mustache}}{{/next}}")  #198 (line in Coconut source)
    write("bad.mustache", "{{>gone.mustache}}")  #199 (line in Coconut source)
    folders = [str(tmp_path / "none"), str(tmp_path)]  #200 (line in Coconut source)
    template = fromRight(mustache(""), unIO(automaticCompile(folders, "page.mustache")))  #201 (line in Coconut source)
    assert sorted(template.partials) == ["head.mustache", "page.mustache", "page2.mustache"]  #202 (line in Coconut source)
    data = {"title": "a", "next": {"title": "b", "next": False}}  #203 (line in Coconut source)
    assert substitute(template, data) == substitute(embedTemplate(folders, "page.mustache"), data) == "<a><b>"  #204 (line in Coconut source)
    assert "'gone.mustache' not found" in str(unIO(automaticCompile(folders, "bad.mustache")).x)  #205 (line in Coconut source)
    assert embedSingleTemplate(str(tmp_path / "head.mustache")).ast == mustache("<{{title}}>").ast  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #194 (line in Coconut source)
