#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4511a3c8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_mustache.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.Mustache."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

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
from prelude.Text.Mustache.Types import Array  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Bool  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Implicit  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import InvertedSection  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import NamedData  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Node  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Null  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Number  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Object  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Partial  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import STree  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Section  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import String  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import SubM  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import TemplateCache  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import TextBlock  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Value  #30 (line in Coconut source)
from prelude.Text.Mustache.Types import Variable  #30 (line in Coconut source)
from prelude.tests.helpers import raised  #46 (line in Coconut source)


# Parsing:

one_node: T.List[T.Any] = [  #51 (line in Coconut source)
    ("test12356p0--=-34{}jnv,\n", TextBlock("test12356p0--=-34{}jnv,\n")),  #52 (line in Coconut source)
    ("{{name}}", Variable(True, NamedData(["name",]))),  #53 (line in Coconut source)
    ("{{ name-of_it  }}", Variable(True, NamedData(["name-of_it",]))),  #54 (line in Coconut source)
    ("{{{name}}}", Variable(False, NamedData(["name",]))),  #55 (line in Coconut source)
    ("{{{  name     }}}", Variable(False, NamedData(["name",]))),  #56 (line in Coconut source)
    ("{{& name}}", Variable(False, NamedData(["name",]))),  #57 (line in Coconut source)
    ("{{>test}}", Partial(Just(""), "test")),  #58 (line in Coconut source)
    ("  {{>  test  }}", Partial(Just("  "), "test")),  #59 (line in Coconut source)
    ("{{# name }}{{/name}}", Section(NamedData(["name",]), [])),  #60 (line in Coconut source)
    ("{{^name}}a{{/ name }}", InvertedSection(NamedData(["name",]), [TextBlock("a"),])),  #61 (line in Coconut source)
    ("{{#.}}{{.}}{{/.}}", Section(Implicit(), [Variable(True, Implicit()),])),  #62 (line in Coconut source)
    ("{{=<< >>=}}<<name>>", Variable(True, NamedData(["name",]))),  #63 (line in Coconut source)
    ("{{=<< >>=}}<<= -- -- =>>--name--", Variable(True, NamedData(["name",]))),  #64 (line in Coconut source)
    ("{{ name.val }}", Variable(True, NamedData(["name", "val"]))),  #65 (line in Coconut source)
    ("{{ val space }}", Variable(True, NamedData(["val space",]))),  #66 (line in Coconut source)
    ("{{! not here }}{{name}}", Variable(True, NamedData(["name",])))]  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


@pytest.mark.parametrize("text, node", one_node)  #71 (line in Coconut source)
@_coconut_lazy_annotated  #72 (line in Coconut source)
def test_parse(text: str, node: Node) -> None:  #72 (line in Coconut source)
    assert parse("test", text) == Right([node,])  #73 (line in Coconut source)



def test_parse_errors() -> None:  #76 (line in Coconut source)
    errors = {  #77 (line in Coconut source)
        "{{#&}}": "unexpected",  #78 (line in Coconut source)
        "{{#a}}": 'Unclosed section "a"',  #79 (line in Coconut source)
        "{{#a}}{{/b.c}}": 'Expected closing sequence for "a" got "b.c".',  #80 (line in Coconut source)
        "{{/a}}": 'Encountered closing sequence for "a" which has never been opened.',  #81 (line in Coconut source)
        "{{^.}}{{/.}}": "Inverted Sections can not be implicit.",  #82 (line in Coconut source)
        "{{=  <<=}}": ""}  #83 (line in Coconut source)
    assert (  #85 (line in Coconut source)
        [text for text, msg in errors.items() if msg not in str(parse("file", text).x)]  #86 (line in Coconut source)
        == [])  #87 (line in Coconut source)
    assert all(((isinstance)(parse("file", text), Left) for text in errors))  #89 (line in Coconut source)
    assert "Parse error in mustache template" in str(raised(lambda: mustache("{{#a}}")))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_errors)  #76 (line in Coconut source)


def test_parse_with_other_delimiters() -> None:  #93 (line in Coconut source)
    assert parseWithConf(MustacheConf(("<%", "%>")), "", "{{<%a%>") == Right([  #94 (line in Coconut source)
        TextBlock("{{"), Variable(True, NamedData(["a",]))])  #95 (line in Coconut source)


# Filling in (these are like the ones of mustache's specification):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse_with_other_delimiters)  #93 (line in Coconut source)


person = {  #101 (line in Coconut source)
    "name": "Ada",  #102 (line in Coconut source)
    "langs": [{"lang": "Analytical"}, {"lang": "Engine"}],  #103 (line in Coconut source)
    "age": 36,  #104 (line in Coconut source)
    "ok": True,  #105 (line in Coconut source)
    "no": False}  #106 (line in Coconut source)

filled: T.List[T.Any] = [  #109 (line in Coconut source)
    ("Hello, {{name}}!", {"name": "world"}, "Hello, world!"), (  #110 (line in Coconut source)
        "{{x}} {{{x}}} {{&x}}",  #112 (line in Coconut source)
        {"x": "\" ' < > &"},  #113 (line in Coconut source)
        "&quot; &#39; &lt; &gt; &amp; \" ' < > & \" ' < > &"), (  #114 (line in Coconut source)
        "{{a}} {{b}} {{c}} {{d}}",  #117 (line in Coconut source)
        {"a": 85, "b": 1.21, "c": 2.0, "d": scientific(125, -2)},  #118 (line in Coconut source)
        "85 1.21 2 1.25"),  #119 (line in Coconut source)
    ("({{gone}}) ({{none}})", {}, "() ()"),  #121 (line in Coconut source)
    ("{{a.b.c}}{{#a}}{{b.c}}{{/a}}", {"a": {"b": {"c": "x"}}, "b": {"c": "y"}}, "xx"),  #122 (line in Coconut source)
    ("[{{a.b}}]", {"a": {}, "b": "no"}, "[]"), (  #123 (line in Coconut source)
        "{{#langs}}{{name}}: {{lang}}. {{/langs}}",  #125 (line in Coconut source)
        person,  #126 (line in Coconut source)
        "Ada: Analytical. Ada: Engine. "), (  #127 (line in Coconut source)
        "{{#ok}}yes{{/ok}}{{#no}}no{{/no}}{{^no}}!{{/no}}{{^gone}}?{{/gone}}{{^ok}}.{{/ok}}",  #130 (line in Coconut source)
        person,  #131 (line in Coconut source)
        "yes!?"),  #132 (line in Coconut source)
    ("{{#xs}}({{.}}){{/xs}}", {"xs": [1, "b", 2.5]}, "(1)(b)(2.5)"),  #134 (line in Coconut source)
    ("{{#xs}}{{.}}{{{.}}}{{/xs}}", {"xs": ["<",]}, "&lt;<"),  #135 (line in Coconut source)
    ("{{#xs}}({{#.}}{{.}}{{/.}}){{/xs}}", {"xs": [[1, 2], [3,]]}, "(12)(3)"),  #136 (line in Coconut source)
    ("{{^xs}}none{{/xs}}{{#xs}}some{{/xs}}", {"xs": []}, "none"),  #137 (line in Coconut source)
    ("{{#xs}}{{y}}{{/xs}}", {"xs": [None, nothing, Just({"y": "z"})], "y": "o"}, "ooz"),  #138 (line in Coconut source)
    # tags on a line of their own leave nothing of it, except for variables
    ("| a\n  {{#ok}}  \n| b\n  {{/ok}}\n| c", person, "| a\n| b\n| c"),  #140 (line in Coconut source)
    ("a\r\n{{! no }}\r\nb", {}, "a\r\nb"),  #141 (line in Coconut source)
    ("{{#ok}} \n{{/ok}}\n/", person, "/"),  #142 (line in Coconut source)
    (" {{name}}\n", person, " Ada\n"),  #143 (line in Coconut source)
    (" {{#ok}} a {{/ok}}\n", person, "  a \n"),  #144 (line in Coconut source)
    ("{{=| |=}}\n|name|\n|={{ }}=| {{name}}", person, "Ada\n Ada")]  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)


@pytest.mark.parametrize("text, data, expected", filled)  #149 (line in Coconut source)
@_coconut_lazy_annotated  #150 (line in Coconut source)
def test_substitute(text: str, data: T.Any, expected: str) -> None:  #150 (line in Coconut source)
    assert substitute(mustache(text), data) == expected  #151 (line in Coconut source)



def test_errors() -> None:  #154 (line in Coconut source)
    errors, text = checkedSubstitute(  #155 (line in Coconut source)
        mustache("{{a}}{{#b.c}}{{/b.c}}{{#n}}{{#.}}{{/.}}{{/n}}{{>p}}{{o}}"),  #156 (line in Coconut source)
        {"n": 1, "o": {}})  #157 (line in Coconut source)
    assert errors == [  #159 (line in Coconut source)
        VariableNotFound(["a",]),  #160 (line in Coconut source)
        SectionTargetNotFound(["b", "c"]),  #161 (line in Coconut source)
        InvalidImplicitSectionContextType("Number"),  #162 (line in Coconut source)
        PartialNotFound("p"),  #163 (line in Coconut source)
        DirectlyRenderedValue(Object({}))]  #164 (line in Coconut source)
    assert text == "fromList []", TYPE_CHECKING or _coconut_assert_msg('text == "fromList []"', 'text', text)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #154 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def partials(**texts: str) -> TemplateCache:  #169 (line in Coconut source)
    return _coconut_tail_call_of(cacheFromList)(  #169 (line in Coconut source)
        (fromRight(mustache(""), compileTemplate(name, text)) for name, text in texts.items()))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partials)  #169 (line in Coconut source)


def test_partials() -> None:  #174 (line in Coconut source)
    fill = lambda text, data, **texts: substitute(  #175 (line in Coconut source)
        mustache(text)._replace(partials=partials(**texts)), data)  #176 (line in Coconut source)
    assert fill("[{{>p}}]", {"x": 1}, p="{{x}}") == "[1]"  #178 (line in Coconut source)
    tree = {"x": "a", "kids": [{"x": "b", "kids": []},]}  #179 (line in Coconut source)
    assert fill("{{>node}}", tree, node="{{x}}<{{#kids}}{{>node}}{{/kids}}>") == "a<b<>>"  #180 (line in Coconut source)
    # a partial on a line of its own is indented like it
    assert fill("a\n  {{>p}}\nb", {}, p="1\n2\n") == "a\n  1\n  2\nb"  #182 (line in Coconut source)
    assert fill(" {{>p}}\n>", {"x": "<\n->"}, p="|\n{{{x}}}\n|\n") == " |\n <\n->\n |\n>"  #183 (line in Coconut source)
    assert fill("\t{{>p}}", {}, p="{{>q}}\n", q="x\ny\n") == "\tx\n\ty\n"  #184 (line in Coconut source)
    # (all of its lines, whatever they're made of)
    p = "{{#ok}}\n{{>q}}\n1\n{{/ok}}\n{{x}}{{x}}\n{{#ok}}{{x}}{{/ok}}\n{{^no}}\n\n{{/no}}\n{{>q}}\n2"  #186 (line in Coconut source)
    assert fill(" {{>p}}\n", {"ok": [1, 2], "x": "\n"}, p=p, q="a\n") == (  #187 (line in Coconut source)
        " a\n 1\n a\n 1\n \n\n\n \n\n\n \n a\n 2")  #188 (line in Coconut source)
    assert getPartials(mustache("{{>a}}{{#x}}{{^y}}{{>b}}{{/y}}{{/x}}").ast) == [  #190 (line in Coconut source)
        "a", "b"]  #191 (line in Coconut source)


# Lambdas:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_partials)  #174 (line in Coconut source)


def test_lambdas() -> None:  #198 (line in Coconut source)
    shout = mustache("{{#f}}hi {{name}}{{/f}}")  #199 (line in Coconut source)
    fill = lambda f: substitute(shout, {"name": "Ada", "f": f})  #200 (line in Coconut source)
    assert fill(overText(str.upper)) == "HI ADA"  #201 (line in Coconut source)
    assert fill(lambda body: [*body, *body]) == "hi Adahi Ada"  #202 (line in Coconut source)
    assert fill(lambda _: "{{no}}") == "{{no}}"  #203 (line in Coconut source)
    assert fill(lambda body: pure(body[:1])) == "hi "  #204 (line in Coconut source)
    assert fill(lambda ctx, body: str(len(ctx.focus.fields)) + str(len(body))) == "22"  #205 (line in Coconut source)
    assert substitute(mustache("{{f}}!"), {"f": lambda _: "<T>"}) == "&lt;T&gt;!"  #206 (line in Coconut source)

    @do  #208 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"STree": lambda: not TYPE_CHECKING and STree, "SubM": lambda: not TYPE_CHECKING and SubM, "str": lambda: not TYPE_CHECKING and str})  #209 (line in Coconut source)
    async def twice(body: STree) -> SubM[str]:  #209 (line in Coconut source)
        await substituteAST(body)  #210 (line in Coconut source)
        found = await search(["name",])  #211 (line in Coconut source)
        _, text = await catchSubstitute(substituteAST(body))  #212 (line in Coconut source)
        number = await toString(Number(3))  #213 (line in Coconut source)
        return pure(f" ({(found == Just(String('Ada')))}, {text}, {number})")  #214 (line in Coconut source)


    assert fill(twice) == "hi Ada (True, hi Ada, 3)"  #216 (line in Coconut source)


# Data:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lambdas)  #198 (line in Coconut source)


class Address(_coconut.NamedTuple("Address", [("street", 'str'), ("number", '_coconut.typing.Optional[int]')])):  #221 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('street', 'number')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        street: str  #221 (line in Coconut source)
        number: _coconut.typing.Optional[int]  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (street, number,) = _coconut.data_field_getters(2)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('street', 'number'))  #221 (line in Coconut source)


class User(_coconut.NamedTuple("User", [("name", 'str')])):  #224 (line in Coconut source)
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('name',)  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        name: str  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)

    @_coconut_tco  #225 (line in Coconut source)
    def __toMustache__(self) -> Value:  #225 (line in Coconut source)
        return _coconut_tail_call_of(object)([(_coconut_op_U7e_U3e)(  #225 (line in Coconut source)
            "name", self.name), (_coconut_op_U7e_U3e)("initial", self.name[0])])  #226 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #225 (line in Coconut source)

def test_toMustache() -> None:  #230 (line in Coconut source)
    assert toMustache("a") == String("a")  #231 (line in Coconut source)
    assert toMustache([1, None, (True, "b")]) == Array(  #232 (line in Coconut source)
        [Number(1), Null(), Array([Bool(True), String("b")])])  #233 (line in Coconut source)
    assert toMustache(toJSON({"a": [1,]})) == toMustache({"a": [1,]}) == object(a=[1,])  #235 (line in Coconut source)
    home = mustache("{{user.initial}}. {{home.street}} {{home.number}}")  #236 (line in Coconut source)
    assert (  #237 (line in Coconut source)
        substitute(home, {"user": User("Ada"), "home": Address("Main St", 5)})  #238 (line in Coconut source)
        == "A. Main St 5")  #239 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_toMustache)  #230 (line in Coconut source)


def test_files(tmp_path: T.Any) -> None:  #246 (line in Coconut source)
    write = lambda name, text: (tmp_path / name).write_text(text)  #247 (line in Coconut source)
    write("page.mustache", "{{>head.mustache}}{{>page2.mustache}}")  #248 (line in Coconut source)
    write("head.mustache", "<{{title}}>")  #249 (line in Coconut source)
    write("page2.mustache", "{{#next}}{{>page.mustache}}{{/next}}")  #250 (line in Coconut source)
    write("bad.mustache", "{{>gone.mustache}}")  #251 (line in Coconut source)
    folders = [str(tmp_path / "none"), str(tmp_path)]  #252 (line in Coconut source)
    template = fromRight(mustache(""), unIO(automaticCompile(folders, "page.mustache")))  #253 (line in Coconut source)
    assert sorted(template.partials) == [  #254 (line in Coconut source)
        "head.mustache", "page.mustache", "page2.mustache"]  #255 (line in Coconut source)
    data = {"title": "a", "next": {"title": "b", "next": False}}  #257 (line in Coconut source)
    assert (  #258 (line in Coconut source)
        substitute(template, data)  #259 (line in Coconut source)
        == substitute(embedTemplate(folders, "page.mustache"), data)  #260 (line in Coconut source)
        == "<a><b>")  #261 (line in Coconut source)
    assert "'gone.mustache' not found" in str(  #263 (line in Coconut source)
        unIO(automaticCompile(folders, "bad.mustache")).x)  #264 (line in Coconut source)
    assert (  #266 (line in Coconut source)
        embedSingleTemplate(str(tmp_path / "head.mustache")).ast  #267 (line in Coconut source)
        == mustache("<{{title}}>").ast)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #246 (line in Coconut source)


def test_templates_are_utf8(tmp_path) -> None:  #272 (line in Coconut source)
    # (also where that isn't what files usually are, as on Windows)
    (tmp_path / "hello.mustache").write_bytes("Zoë: {{>name.mustache}}".encode("utf-8"))  #274 (line in Coconut source)
    (tmp_path / "name.mustache").write_bytes("{{name}} ✓".encode("utf-8"))  #275 (line in Coconut source)
    found = unIO(automaticCompile([str(tmp_path),], "hello.mustache"))  #276 (line in Coconut source)
    template = fromRight(mustache(""), found)  #277 (line in Coconut source)
    assert substitute(template, {"name": "é"}) == "Zoë: é ✓"  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_templates_are_utf8)  #272 (line in Coconut source)
