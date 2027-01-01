#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xed737674

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_shakespeare.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Text.Shakespeare, its Text, and Text.Julius (the shakespeare
package's own, in Haskell, and more).
"""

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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import os  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #14 (line in Coconut source)
import prelude.Data.List as L  # NOQA (templates use it)  #15 (line in Coconut source)
from prelude.Text.Coffee import coffee  #16 (line in Coconut source)
from prelude.Text.Julius import JavascriptUrl  #17 (line in Coconut source)
from prelude.Text.Julius import julius  #17 (line in Coconut source)
from prelude.Text.Julius import juliusFile  #17 (line in Coconut source)
from prelude.Text.Julius import juliusFileReload  #17 (line in Coconut source)
from prelude.Text.Julius import rawJS  #17 (line in Coconut source)
from prelude.Text.Julius import renderJavascriptUrl  #17 (line in Coconut source)
from prelude.Text.Shakespeare import defaultShakespeareSettings  #25 (line in Coconut source)
from prelude.Text.Shakespeare import Id  #25 (line in Coconut source)
from prelude.Text.Shakespeare import PreConvert  #25 (line in Coconut source)
from prelude.Text.Shakespeare import preFilter  #25 (line in Coconut source)
from prelude.Text.Shakespeare import ReadProcess  #25 (line in Coconut source)
from prelude.Text.Shakespeare import shakespeare  #25 (line in Coconut source)
from prelude.Text.Shakespeare import shakespeareUsedIdentifiers  #25 (line in Coconut source)
from prelude.Text.Shakespeare import VTMixin  #25 (line in Coconut source)
from prelude.Text.Shakespeare import VTPlain  #25 (line in Coconut source)
from prelude.Text.Shakespeare import VTUrl  #25 (line in Coconut source)
from prelude.Text.Shakespeare import VTUrlParam  #25 (line in Coconut source)
from prelude.Text.Shakespeare import WrapInsertion  #25 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import defMakeMessageOpts  #39 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import mkMessage  #39 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import mkMessageFor  #39 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import mkMessageOpts  #39 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import renderMessage  #39 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import setConPrefix  #39 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import setUseRecordCons  #39 (line in Coconut source)
from prelude.Text.Shakespeare.I18N import SomeMessage  #39 (line in Coconut source)
from prelude.Text.Shakespeare.Text import codegen  #49 (line in Coconut source)
from prelude.Text.Shakespeare.Text import lbt  #49 (line in Coconut source)
from prelude.Text.Shakespeare.Text import renderTextUrl  #49 (line in Coconut source)
from prelude.Text.Shakespeare.Text import sbt  #49 (line in Coconut source)
from prelude.Text.Shakespeare.Text import stext  #49 (line in Coconut source)
from prelude.Text.Shakespeare.Text import stextFile  #49 (line in Coconut source)
from prelude.Text.Shakespeare.Text import text  #49 (line in Coconut source)
from prelude.Text.Shakespeare.Text import textFile  #49 (line in Coconut source)
from prelude.Text.Shakespeare.Text import textFileReload  #49 (line in Coconut source)
from prelude.Text.Shakespeare.Text import TextUrl  #49 (line in Coconut source)
from prelude.Text.TypeScript import tsc  #61 (line in Coconut source)
from prelude.Text.TypeScript import tscJSX  #61 (line in Coconut source)
from prelude.tests.helpers import needs_sh  #62 (line in Coconut source)
from prelude.tests.helpers import raised  #62 (line in Coconut source)
from prelude.tests.test_hamlet import ARecord  #63 (line in Coconut source)
from prelude.tests.test_hamlet import Home  #63 (line in Coconut source)
from prelude.tests.test_hamlet import render  #63 (line in Coconut source)


_scope = {**globals(), "rawJS": rawJS, "toJSON": toJSON}  #66 (line in Coconut source)
_urls = {"var": "var", "urlp": (Home(), [("p", "q"),]), "foo": "foo"}  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def plain(template: TextUrl[T.Any]) -> str:  #70 (line in Coconut source)
    return _coconut_tail_call_of(renderTextUrl)(render, template)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #70 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def js(template: JavascriptUrl[T.Any]) -> str:  #73 (line in Coconut source)
    return _coconut_tail_call_of(renderJavascriptUrl)(render, template)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(js)  #73 (line in Coconut source)


TEMPLATE = "שלום\n#{var}\n@{Home}\n@?{urlp}\n^{jmixin}\n"  #76 (line in Coconut source)


def test_text(tmp_path: T.Any) -> None:  #79 (line in Coconut source)
    names = _urls | {"jmixin": text("var x;")}  #80 (line in Coconut source)
    expected = "שלום\nvar\nurl\nurl?p=q\nvar x;\n"  #81 (line in Coconut source)
    assert plain(text(TEMPLATE, names, _scope)) == expected  #82 (line in Coconut source)
    path = tmp_path / "a.text"  #83 (line in Coconut source)
    path.write_text(TEMPLATE, encoding="utf-8")  #84 (line in Coconut source)
    assert plain(textFile(str(path), names, _scope)) == expected  #85 (line in Coconut source)
    reloading = textFileReload(str(path), names, _scope)  #86 (line in Coconut source)
    assert plain(reloading) == expected  #87 (line in Coconut source)
    path.write_text("var #{var} = 1;", encoding="utf-8")  #88 (line in Coconut source)
    assert plain(reloading) == "var var = 1;"  #89 (line in Coconut source)
    assert stextFile(str(path), var="somevar") == "var somevar = 1;"  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text)  #79 (line in Coconut source)


EXPRESSIONS: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])] = [(  #93 (line in Coconut source)
        "oof oof 3.14 -5",  #95 (line in Coconut source)
        "#{Data.List.reverse foo} #{L.reverse foo} #{show 3.14} #{show -5}"),  #96 (line in Coconut source)
    ("$@^", "$@^"),  #98 (line in Coconut source)
    ("#{@{^{", "#\\{@\\{^\\{"),  #99 (line in Coconut source)
    ("2", "#{ show $ fst $ snd val }"),  #100 (line in Coconut source)
    ("2", "#{ show $ fst $ snd $ val}"),  #101 (line in Coconut source)
    ("221", "#{z.field1}#{fromEnum z.field2}"),  #102 (line in Coconut source)
    ("", ""),  #103 (line in Coconut source)
    ("7", "#{n}")]  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(EXPRESSIONS)))  #108 (line in Coconut source)
@_coconut_lazy_annotated  #109 (line in Coconut source)
def test_expressions(i: int) -> None:  #109 (line in Coconut source)
    expected, template = EXPRESSIONS[i]  #110 (line in Coconut source)
    names = {"val": (1, (2, 3)), "z": ARecord(22, True), "n": 7, **_urls}  #111 (line in Coconut source)
    assert stext(template, names, _scope) == expected  #112 (line in Coconut source)
    assert plain(text(template, names, _scope)) == expected  #113 (line in Coconut source)



def test_bars() -> None:  #116 (line in Coconut source)
    template = "hoge\n    |#{show val}\n    |1\n    |"  #117 (line in Coconut source)
    assert sbt(template, val=3) == "hoge\n3\n1\n"  #118 (line in Coconut source)
    assert lbt(template, val=3) == "hoge\n3\n1\n"  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bars)  #116 (line in Coconut source)


def test_codegen() -> None:  #122 (line in Coconut source)
    assert codegen("#{x} @{y} ^{z} ~{x} &{y}", x="1", y="2") == "#{x} @{y} ^{z} 1 2"  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_codegen)  #122 (line in Coconut source)


def test_other_types() -> None:  #126 (line in Coconut source)
    assert "no ToText instance" in str(raised(lambda: stext("#{x}", x=1.5)))  #127 (line in Coconut source)
    assert "can't have URLs" in str(raised(lambda: stext("@{1}")))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_types)  #126 (line in Coconut source)


def test_used_identifiers() -> None:  #131 (line in Coconut source)
    used = shakespeareUsedIdentifiers(defaultShakespeareSettings, TEMPLATE)  #132 (line in Coconut source)
    assert [kind for _, kind in used] == [VTPlain(), VTUrl(), VTUrlParam(), VTMixin()]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_used_identifiers)  #131 (line in Coconut source)


def test_julius(tmp_path: T.Any) -> None:  #136 (line in Coconut source)
    names = {**_urls, "var": "x=2", "jmixin": julius("f(2)")}  #137 (line in Coconut source)
    assert js(  #138 (line in Coconut source)
        julius(  #139 (line in Coconut source)
            "['שלום', @{Home}, #{rawJS var}, '@?{urlp}', ^{jmixin} ]", names, _scope)  #140 (line in Coconut source)
        ) == "['שלום', url, x=2, 'url?p=q', f(2) ]"  #142 (line in Coconut source)
    path = tmp_path / "a.julius"  #143 (line in Coconut source)
    path.write_text(TEMPLATE.replace("{var}", "{rawJS var}"), encoding="utf-8")  #144 (line in Coconut source)
    assert [  #145 (line in Coconut source)
        js(read(str(path), names, _scope)) for read in (juliusFile, juliusFileReload)  #146 (line in Coconut source)
        ] == ["שלום\nx=2\nurl\nurl?p=q\nf(2)\n",] * 2  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_julius)  #136 (line in Coconut source)


SCRIPTS: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])] = [(  #150 (line in Coconut source)
        "[oof, oof, 3.14, -5]",  #152 (line in Coconut source)
        "[#{rawJS $ Data.List.reverse foo}, #{rawJS $ L.reverse foo}, #{rawJS $ show 3.14}, #{rawJS $ show -5}]"),  #153 (line in Coconut source)
    ("$@^", "$@^"),  #155 (line in Coconut source)
    ("#{@{^{", "#\\{@\\{^\\{"),  #156 (line in Coconut source)
    ("", ""),  #157 (line in Coconut source)
    ('"Hello \\"World!\\""', '#{toJSON "Hello \\"World!\\""}'),  #158 (line in Coconut source)
    ('"\\u003c"', '#{toJSON "<"}'),  #159 (line in Coconut source)
    ('"\\u003e"', '#{toJSON ">"}'),  #160 (line in Coconut source)
    ('"\\u0026"', '#{toJSON "&"}'), (  #161 (line in Coconut source)
        "true false true false true false",  #163 (line in Coconut source)
        "#{True} #{False} #{toJSON True} #{toJSON False} #{rawJS True} #{rawJS False}"),  #164 (line in Coconut source)
    ("var re = /[^\\r]/;", "var re = /[^\\r]/;"),  #166 (line in Coconut source)
    ("var re = /[^{]/;", "var re = /[^\\{]/;"),  #167 (line in Coconut source)
    ('"yay"', '#{"yay"}'),  #168 (line in Coconut source)
    ('{"a":[1,2.5,null,15000000000,1.0e-3]}', "#{toJSON value}"),  #169 (line in Coconut source)
    ('"\\u0001\\n\\t\\\'"', "#{odd}")]  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(SCRIPTS)))  #174 (line in Coconut source)
@_coconut_lazy_annotated  #175 (line in Coconut source)
def test_scripts(i: int) -> None:  #175 (line in Coconut source)
    expected, template = SCRIPTS[i]  #176 (line in Coconut source)
    names = {"value": {"a": [1, 2.5, None, 1.5e10, 0.001]}, "odd": "\x01\n\t'"}  #177 (line in Coconut source)
    assert js(julius(template, names, _urls, _scope)) == expected  #178 (line in Coconut source)



_wrapping = WrapInsertion(Just("  "), "(", ", ", ") =>\n", "", False)  #181 (line in Coconut source)
_converting = PreConvert(Id(), "'\"`", "#", Just(_wrapping))  #182 (line in Coconut source)
_settings = defaultShakespeareSettings._replace(  #183 (line in Coconut source)
    varChar="%", preConversion=Just(_converting))  #184 (line in Coconut source)


def test_conversion() -> None:  #188 (line in Coconut source)
    template = "# a %{comment}\nf %{x y}, '%{z}', @?{url}"  #189 (line in Coconut source)
    assert unIO(preFilter(nothing, _settings, template)) == (  #190 (line in Coconut source)
        "(shakespeare_var_xy, shakespeare_var_url) =>\n  # a %{comment}\n"  #191 (line in Coconut source)
        + "  f shakespeare_var_xy, '%{z}', shakespeare_var_url(%{x y}, @?{url});\n")  #192 (line in Coconut source)
    assert unIO(preFilter(nothing, _settings, "f 1")) == "f 1"  #194 (line in Coconut source)
    assert unIO(preFilter(nothing, _settings, "  ")) == "  "  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conversion)  #188 (line in Coconut source)


@needs_sh  #198 (line in Coconut source)
@_coconut_lazy_annotated  #199 (line in Coconut source)
def test_conversion_by_a_command() -> None:  #199 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def converted(*args: str) -> T.Any:  #200 (line in Coconut source)
        return _coconut_tail_call_of(shakespeare(  #200 (line in Coconut source)
            _settings._replace(  #201 (line in Coconut source)
                preConversion=Just(_converting._replace(preConvert=ReadProcess("sh", args)))),  #202 (line in Coconut source)
            "f %{x}",  #204 (line in Coconut source)
            x="1")  #205 (line in Coconut source)
            )(render)  #206 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(converted, None, lambda: {"str": lambda: str, "T": lambda: T})  #200 (line in Coconut source)


    assert converted("-c", "tr a-z A-Z") == (  #208 (line in Coconut source)
        "(SHAKESPEARE_VAR_X) =>\n  F SHAKESPEARE_VAR_X(1);\n")  #209 (line in Coconut source)
    assert "exit code 3" in str(raised(lambda: converted("-c", "exit 3")))  #211 (line in Coconut source)


# Text.Shakespeare.I18N:



ENGLISH = """
# What the site says
NotAnAdmin: You must be an administrator to access this page.

EntryCreated title@Text: Your new blog post, #{title}, has been created
Count n@Int: #{plural n "entry" "entries"}: #{show n}
"""  #223 (line in Coconut source)

SPANISH = """
EntryCreated title: Tu nueva entrada, #{title}, ha sido creada
"""  #227 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _folder(tmp_path: T.Any, **files: str) -> str:  #230 (line in Coconut source)
    """A folder of messages in some languages."""  #231 (line in Coconut source)
    (tmp_path / "es").mkdir()  #232 (line in Coconut source)
    consume(  #233 (line in Coconut source)
        ((tmp_path / name).write_text(s, encoding="utf-8")  #234 (line in Coconut source)
        for name, s in {  #235 (line in Coconut source)
            "en.msg": ENGLISH,  #236 (line in Coconut source)
            "es/all.msg": SPANISH,  #237 (line in Coconut source)
            "notes.txt": "x",  #238 (line in Coconut source)
            **files  #239 (line in Coconut source)
        }.items()))  #240 (line in Coconut source)
    return _coconut_tail_call_of(str)(tmp_path)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folder)  #230 (line in Coconut source)


def _plural(n: int, one: str, many: str) -> str:  #245 (line in Coconut source)
    return one if n == 1 else many  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plural)  #245 (line in Coconut source)


def test_messages(tmp_path: T.Any) -> None:  #248 (line in Coconut source)
    folder = _folder(tmp_path)  #249 (line in Coconut source)
    Msg = mkMessage("SubApp", folder, "en", plural=_plural)  #250 (line in Coconut source)
    created = Msg.MsgEntryCreated(subAppMessageTitle="foo")  #251 (line in Coconut source)
    assert renderMessage(None, [], created) == (  #252 (line in Coconut source)
        "Your new blog post, foo, has been created")  #253 (line in Coconut source)
    assert renderMessage(None, ["fr", "es", "en"], created) == (  #255 (line in Coconut source)
        "Tu nueva entrada, foo, ha sido creada")  #256 (line in Coconut source)
    assert renderMessage(None, ["es",], Msg.MsgCount(2)) == "entries: 2"  #258 (line in Coconut source)
    assert renderMessage(None, ["es",], SomeMessage(Msg.MsgCount(1))) == "entry: 1"  #259 (line in Coconut source)
    assert renderMessage(None, ["es",], "text") == "text"  #260 (line in Coconut source)
    assert created == Msg.MsgEntryCreated("foo") != Msg.MsgCount(1)  #261 (line in Coconut source)
    assert (isinstance)(created, Msg)  #262 (line in Coconut source)
    assert show(created) == 'MsgEntryCreated "foo"'  #263 (line in Coconut source)
    opts = setConPrefix("MsgNR", setUseRecordCons(False, defMakeMessageOpts))  #264 (line in Coconut source)
    Short = mkMessageOpts(opts, "App", "App", folder, "en", plural=_plural)  #265 (line in Coconut source)
    assert renderMessage(None, [], Short.MsgNREntryCreated(title="bar")) == (  #266 (line in Coconut source)
        "Your new blog post, bar, has been created")  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages)  #248 (line in Coconut source)


class _coconut_union_Reply(_coconut.union_base):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    if TYPE_CHECKING:  #271 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NotAnAdmin], _coconut.typing.Type[EntryCreated], _coconut.typing.Type[Count]], ...]]'  #271 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Reply]]'  #271 (line in Coconut source)
    else:  #271 (line in Coconut source)
        _coconut_union_variants = ('NotAnAdmin', 'EntryCreated', 'Count')  #271 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Reply = _coconut.class_named(_coconut_py_str('Reply'))(_coconut_union_Reply)  #271 (line in Coconut source)
class NotAnAdmin(_coconut_union_Reply, _coconut.collections.namedtuple("NotAnAdmin", ()), _coconut.union_variant):  #272 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ()  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)

class EntryCreated(_coconut_union_Reply, _coconut.NamedTuple("EntryCreated", [("title", 'str')]), _coconut.union_variant):  #273 (line in Coconut source)
    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('title',)  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        title: str  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title,) = _coconut.data_field_getters(1)  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title',))  #273 (line in Coconut source)
class Count(_coconut_union_Reply, _coconut.NamedTuple("Count", [("n", 'int')]), _coconut.union_variant):  #274 (line in Coconut source)
    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ('n',)  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        n: int  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #274 (line in Coconut source)


if TYPE_CHECKING:  #271 (line in Coconut source)
    Reply: _coconut.typing.TypeAlias = NotAnAdmin | EntryCreated | Count  #271 (line in Coconut source)
else:  #271 (line in Coconut source)
    _coconut_union_Reply.__union_variants__ = (NotAnAdmin, EntryCreated, Count)  #271 (line in Coconut source)
    _coconut_union_Reply.__union__ = _coconut_union_Reply  #271 (line in Coconut source)
    Reply = _coconut_union_Reply  #271 (line in Coconut source)

def test_messages_for_a_type(tmp_path: T.Any) -> None:  #277 (line in Coconut source)
    folder = _folder(tmp_path)  #278 (line in Coconut source)
    mkMessageFor("App", Reply, folder, "en", plural=_plural)  #279 (line in Coconut source)
    assert renderMessage(None, ["es",], EntryCreated("x")) == (  #280 (line in Coconut source)
        "Tu nueva entrada, x, ha sido creada")  #281 (line in Coconut source)
    assert renderMessage(None, [], Count(1)) == "entry: 1"  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages_for_a_type)  #277 (line in Coconut source)


MISTAKES: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])] = [  #286 (line in Coconut source)
    ("Other: x", "Extra message constructor: Other"),  #287 (line in Coconut source)
    ("EntryCreated name: x", "Mismatched variable names"),  #288 (line in Coconut source)
    ("EntryCreated title@Int: x", "Mismatched variable types"),  #289 (line in Coconut source)
    ("EntryCreated: x", "Mismatched variable count"),  #290 (line in Coconut source)
    ("EntryCreated", "Missing colon"),  #291 (line in Coconut source)
    (": x", "Missing constructor")]  #292 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(MISTAKES)))  #296 (line in Coconut source)
@_coconut_lazy_annotated  #297 (line in Coconut source)
def test_mistakes_in_messages(i: int, tmp_path: T.Any) -> None:  #297 (line in Coconut source)
    wrong, message = MISTAKES[i]  #298 (line in Coconut source)
    folder = _folder(tmp_path, **{"fr.msg": wrong})  #299 (line in Coconut source)
    assert message in str(raised(lambda: mkMessage("App", folder, "en")))  #300 (line in Coconut source)



def test_missing_languages(tmp_path: T.Any) -> None:  #303 (line in Coconut source)
    folder = _folder(tmp_path)  #304 (line in Coconut source)
    assert "main language file: de" in str(raised(lambda: mkMessage("App", folder, "de")))  #305 (line in Coconut source)
    assert "missing type" in str(raised(lambda: mkMessage("App", folder, "es")))  #306 (line in Coconut source)


# Text.Coffee and Text.TypeScript, with commands that stand in for the compilers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_missing_languages)  #303 (line in Coconut source)


@needs_sh  #312 (line in Coconut source)
@_coconut_lazy_annotated  #313 (line in Coconut source)
def test_compiled_languages(tmp_path: T.Any, monkeypatch: T.Any) -> None:  #313 (line in Coconut source)
    def command(name: str, script: str) -> None:  #314 (line in Coconut source)
        path = tmp_path / name  #315 (line in Coconut source)
        path.write_text("#!/bin/sh\n" + script)  #316 (line in Coconut source)
        path.chmod(0o755)  #317 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(command, None, lambda: {"str": lambda: str})  #314 (line in Coconut source)


    command("coffee", "cat")  #319 (line in Coconut source)
    command(  #320 (line in Coconut source)
        "tsc",  #321 (line in Coconut source)
        'for last; do :; done\nwhile [ "$1" != --out ]; do shift; done\ncat "$last" > "$2"')  #322 (line in Coconut source)
    monkeypatch.setenv("PATH", str(tmp_path) + ":" + os.environ["PATH"])  #324 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #325 (line in Coconut source)
    assert js(coffee("alert %{x}", x="a")) == (  #326 (line in Coconut source)
        '(shakespeare_var_x) =>  alert shakespeare_var_x("a");\n')  #327 (line in Coconut source)
    assert [js(func("alert(#{x})", x=True)) for func in (tsc, tscJSX)] == [  #329 (line in Coconut source)
        ";(function(shakespeare_var_x){alert(shakespeare_var_x)})(true);\n",  #330 (line in Coconut source)
        ] * 2  #331 (line in Coconut source)
