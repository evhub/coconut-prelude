#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14853936

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_lucius.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Text.Lucius, Text.Cassius, and their Ordered versions (the
shakespeare package's own, in Haskell, and more).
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from fractions import Fraction  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude.base.classes import mappend  #11 (line in Coconut source)
from prelude.base.classes import mempty  #11 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
import prelude.Data.List as L  # NOQA (templates use it)  #13 (line in Coconut source)
from prelude.Text.Cassius import cassius  #14 (line in Coconut source)
from prelude.Text.Cassius import cassiusFile  #14 (line in Coconut source)
from prelude.Text.Cassius import cassiusFileReload  #14 (line in Coconut source)
from prelude.Text.Cassius import cassiusMixin  #14 (line in Coconut source)
from prelude.Text.Cassius.Ordered import cassius as cassiusOrdered  #15 (line in Coconut source)
from prelude.Text.Cassius.Ordered import cassiusFile as cassiusFileOrdered  #15 (line in Coconut source)
from prelude.Text.Cassius.Ordered import cassiusMixin as cassiusMixinOrdered  #15 (line in Coconut source)
from prelude.Text.IndentToBrace import i2b  #20 (line in Coconut source)
from prelude.Text.Lucius import absoluteSize  #21 (line in Coconut source)
from prelude.Text.Lucius import Centimeter  #21 (line in Coconut source)
from prelude.Text.Lucius import Color  #21 (line in Coconut source)
from prelude.Text.Lucius import colorBlack  #21 (line in Coconut source)
from prelude.Text.Lucius import colorRed  #21 (line in Coconut source)
from prelude.Text.Lucius import CssUrl  #21 (line in Coconut source)
from prelude.Text.Lucius import EmSize  #21 (line in Coconut source)
from prelude.Text.Lucius import Inch  #21 (line in Coconut source)
from prelude.Text.Lucius import lucius  #21 (line in Coconut source)
from prelude.Text.Lucius import luciusFile  #21 (line in Coconut source)
from prelude.Text.Lucius import luciusFileReload  #21 (line in Coconut source)
from prelude.Text.Lucius import luciusMixin  #21 (line in Coconut source)
from prelude.Text.Lucius import luciusRT  #21 (line in Coconut source)
from prelude.Text.Lucius import luciusRT_  #21 (line in Coconut source)
from prelude.Text.Lucius import luciusRTMinified  #21 (line in Coconut source)
from prelude.Text.Lucius import luciusRTMixin  #21 (line in Coconut source)
from prelude.Text.Lucius import luciusUsedIdentifiers  #21 (line in Coconut source)
from prelude.Text.Lucius import Millimeter  #21 (line in Coconut source)
from prelude.Text.Lucius import Mixin  #21 (line in Coconut source)
from prelude.Text.Lucius import mkSize  #21 (line in Coconut source)
from prelude.Text.Lucius import parseTopLevels  #21 (line in Coconut source)
from prelude.Text.Lucius import percentageSize  #21 (line in Coconut source)
from prelude.Text.Lucius import PixelSize  #21 (line in Coconut source)
from prelude.Text.Lucius import Point  #21 (line in Coconut source)
from prelude.Text.Lucius import renderCssUrl  #21 (line in Coconut source)
from prelude.Text.Lucius import RTVMixin  #21 (line in Coconut source)
from prelude.Text.Lucius import RTVRaw  #21 (line in Coconut source)
import prelude.Text.Lucius as Plain  #50 (line in Coconut source)
import prelude.Text.Lucius.Ordered as Ordered  #51 (line in Coconut source)
from prelude.Text.Parsec import parse  #52 (line in Coconut source)
from prelude.Text.Shakespeare import VTPlain  #53 (line in Coconut source)
from prelude.Text.Shakespeare import VTUrl  #53 (line in Coconut source)
from prelude.tests.helpers import raised  #54 (line in Coconut source)
from prelude.tests.test_hamlet import Home  #55 (line in Coconut source)
from prelude.tests.test_hamlet import render  #55 (line in Coconut source)
from prelude.tests.test_hamlet import Sub  #55 (line in Coconut source)
from prelude.tests.test_hamlet import SubUrl  #55 (line in Coconut source)


_scope = {  #58 (line in Coconut source)
    "Home": Home,  #59 (line in Coconut source)
    "Sub": Sub,  #60 (line in Coconut source)
    "SubUrl": SubUrl,  #61 (line in Coconut source)
    "L": L,  #62 (line in Coconut source)
    "Color": Color,  #63 (line in Coconut source)
    "colorRed": colorRed,  #64 (line in Coconut source)
    "colorBlack": colorBlack,  #65 (line in Coconut source)
    "foo": "foo",  #66 (line in Coconut source)
    "dub": 3.14,  #67 (line in Coconut source)
    "int": -5,  #68 (line in Coconut source)
    "val": (1, (2, 3)),  #69 (line in Coconut source)
    "charset": "mycharset",  #70 (line in Coconut source)
    "var": "var",  #71 (line in Coconut source)
    "selector": "foo",  #72 (line in Coconut source)
    "urlp": (Home(), [("p", "q"),])}  #73 (line in Coconut source)

_ordered: T.Dict[T.Any, T.Any] = {  #76 (line in Coconut source)
    lucius: Ordered.lucius,  #77 (line in Coconut source)
    cassius: cassiusOrdered,  #78 (line in Coconut source)
    luciusMixin: Ordered.luciusMixin,  #79 (line in Coconut source)
    cassiusMixin: cassiusMixinOrdered}  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def css(template: CssUrl[T.Any]) -> str:  #84 (line in Coconut source)
    return _coconut_tail_call_of(renderCssUrl)(render, template)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(css)  #84 (line in Coconut source)


CASES: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any, str])] = [  #87 (line in Coconut source)
    ("", cassius, "/* this is a comment */\n/* another comment */\n/*a third one*/"),  #88 (line in Coconut source)
    ("foo{bar:baz}", cassius, "\nfoo\n\n    bar: baz\n\n"),  #89 (line in Coconut source)
    ("h1{color:green }", cassius, "\n    h1\n        color: green \n    "), (  #90 (line in Coconut source)
        "h1:hover{color:green ;font-family:sans-serif}",  #92 (line in Coconut source)
        cassius,  #93 (line in Coconut source)
        "\n    h1:hover\n        color: green \n        font-family:sans-serif\n    "), (  #94 (line in Coconut source)
        "h1:hover{color:green ;font-family:sans-serif}",  #97 (line in Coconut source)
        cassius,  #98 (line in Coconut source)
        "\n    h1:hover /* Please ignore this */\n        color: green /* This is a comment. */\n        /* Obviously this is ignored too. */\n        font-family:sans-serif\n    "),  #99 (line in Coconut source)
    ("foo bar{baz:bin}", cassius, "\n    foo\n        bar\n            baz: bin\n    "), (  #101 (line in Coconut source)
        "foo bar{baz:bin}",  #103 (line in Coconut source)
        cassius,  #104 (line in Coconut source)
        "\n    @binvar: bin\n    foo\n        bar\n            baz: #{binvar}\n    "), (  #105 (line in Coconut source)
        "foo bar{baz:bin}",  #108 (line in Coconut source)
        cassius,  #109 (line in Coconut source)
        "\n    @binvar: bin\n    foo\n        bar\n            baz: #{binvar};\n    "), (  #110 (line in Coconut source)
        "sel{bar:oof oof 3.14 -5}",  #113 (line in Coconut source)
        cassius,  #114 (line in Coconut source)
        "\nsel\n    bar: #{Data.List.reverse foo} #{L.reverse foo} #{show dub} #{show int}\n"),  #115 (line in Coconut source)
    ("sel{att:$@^}", cassius, "\nsel\n    att: $@^\n"),  #117 (line in Coconut source)
    ("sel{att:2}", cassius, "\nsel\n    att: #{ show $ fst $ snd val }\n"),  #118 (line in Coconut source)
    ("sel{att:2}", cassius, "\nsel\n    att: #{ show $ fst $ snd $ val}\n"),  #119 (line in Coconut source)
    ("sel{att:///}", cassius, "\nsel\n    att: ///\n"),  #120 (line in Coconut source)
    ("foo{bar:baz;bar:bin}", cassius, "\nfoo\n    bar: baz\n    bar: bin\n"), (  #121 (line in Coconut source)
        "foo bar{baz:bin}",  #123 (line in Coconut source)
        lucius,  #124 (line in Coconut source)
        "\n        foo {\n            bar {\n                baz: bin;\n            }\n        }\n        "), (  #125 (line in Coconut source)
        "foo1 bar,foo2 bar{baz:bin}",  #128 (line in Coconut source)
        lucius,  #129 (line in Coconut source)
        "\n        foo1, foo2 {\n            bar {\n                baz: bin;\n            }\n        }\n        "), (  #130 (line in Coconut source)
        "@media only screen{foo bar{baz:bin}}",  #133 (line in Coconut source)
        lucius,  #134 (line in Coconut source)
        "\n        @media only screen{\n            foo {\n                bar {\n                    baz: bin;\n                }\n            }\n        }\n        "), (  #135 (line in Coconut source)
        "@supports only screen    {hana,dul{set:net;dasut:yeosut}}",  #138 (line in Coconut source)
        lucius,  #139 (line in Coconut source)
        "\n        @supports only screen    {\n            hana, dul {\n                set: net;\n                dasut: yeosut;\n            }\n        }\n        "),  #140 (line in Coconut source)
    ("foo{bar:baz}", lucius, "foo{bar:baz;}/* ignored*/"),  #142 (line in Coconut source)
    ("foo{bar:baz}", lucius, "\n@myvar: baz;\nfoo {\n    bar: #{myvar};\n}\n"),  #143 (line in Coconut source)
    ("*{a:b}", lucius, "\n<!-- --> <!--\n* {\n  a: b;\n}\n-->\n"),  #144 (line in Coconut source)
    ("@import url(\"bla.css\");", lucius, "\n@import url(\"bla.css\");\n"),  #145 (line in Coconut source)
    ("*{a:test}", lucius, "\n* {\n  a: t\\65 st;\n}\n"),  #146 (line in Coconut source)
    ("*{a:teft}", lucius, "\n* {\n  a: t\\000065ft;\n}\n"),  #147 (line in Coconut source)
    ("@media foo {}", lucius, "\n@MeDIa foo {\n}\n"),  #148 (line in Coconut source)
    ("@page :right{a:b;c:d}", lucius, "\n@page :right {\na:b;\nc:d;\n}\n"),  #149 (line in Coconut source)
    ("@font-face{a:b;c:d}", lucius, "\n@font-face {\na:b;\nc:d;\n}\n"),  #150 (line in Coconut source)
    ("foo{foo:XbarY}", lucius, "\n@bar: bar;\nfoo { foo:X#{bar}Y; }\n"), (  #151 (line in Coconut source)
        "@media (max-width: 400px){foo{color:red}}",  #153 (line in Coconut source)
        lucius,  #154 (line in Coconut source)
        "\n@mobileWidth: 400px;\n@media (max-width: #{mobileWidth}){ foo { color: red; } }\n"), (  #155 (line in Coconut source)
        "@supports ((perspective: 1px)\n           and (not (-webkit-overflow-scrolling: touch))) {html,body{overflow:hidden;height:100%}body{transform:translateZ(0px)}}",  #158 (line in Coconut source)
        lucius,  #159 (line in Coconut source)
        "\n@perspectiveTestValue: 1px;\n@supports ((perspective: #{perspectiveTestValue})\n           and (not (-webkit-overflow-scrolling: touch))) {\n    html, body {\n        overflow: hidden;\n        height:100%;\n    }\n    body {\n        transform: translateZ(0px);\n    }\n}\n"),  #160 (line in Coconut source)
    ("@import url(\"suburl\");", lucius, "\n@import url(\"@{Sub SubUrl}\");\n"),  #162 (line in Coconut source)
    ("@charset mycharset;", lucius, "\n@charset #{charset};\n"), (  #163 (line in Coconut source)
        "@keyframes mymove {from{top:0px}to{top:200px}}",  #165 (line in Coconut source)
        lucius,  #166 (line in Coconut source)
        "\n@keyframes mymove {\n    from {\n        top: 0px;\n    }\n    to {\n        top: 200px;\n    }\n}\n"), (  #167 (line in Coconut source)
        "@-webkit-keyframes mymove {from{top:0px}to{top:200px}}",  #170 (line in Coconut source)
        lucius,  #171 (line in Coconut source)
        "\n@-webkit-keyframes mymove {\n    from {\n        top: 0px;\n    }\n    to {\n        top: 200px;\n    }\n}\n"), (  #172 (line in Coconut source)
        "foo:bar{baz:bin}",  #175 (line in Coconut source)
        lucius,  #176 (line in Coconut source)
        "\n            foo {\n                &:bar {\n                    baz: bin;\n                }\n            }\n        "), (  #177 (line in Coconut source)
        "@font-face{font-family:myFirstFont;src:url(sansation_light.woff)}",  #180 (line in Coconut source)
        lucius,  #181 (line in Coconut source)
        "\n                @font-face {\n                    font-family: myFirstFont;\n                    src: url(sansation_light.woff);\n                }\n            "), (  #182 (line in Coconut source)
        "@font-face{font-family:myFirstFont;src:url(sansation_light.woff)}",  #185 (line in Coconut source)
        cassius,  #186 (line in Coconut source)
        "\n                @font-face\n                    font-family: myFirstFont\n                    src: url(sansation_light.woff)\n            "),  #187 (line in Coconut source)
    ("a:visited{color:blue}", cassius, "\na:visited\n    color: blue\n")]  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(CASES)))  #193 (line in Coconut source)
@_coconut_lazy_annotated  #194 (line in Coconut source)
def test_templates(i: int) -> None:  #194 (line in Coconut source)
    expected, func, template = CASES[i]  #195 (line in Coconut source)
    assert css(func(template, _scope)) == expected  #196 (line in Coconut source)
    assert css(_ordered[func](template, _scope)) == expected  #197 (line in Coconut source)



CASSIUS = """
#{selector}
    background: #{colorBlack}
    bar: baz
    color: #{colorRed}
bin
        background-image: url(@{Home})
        bar: bar
        color: #{(((Color 127) 100) 5)}
        f#{var}x: someval
        unicode-test: שלום
        urlp: url(@?{urlp})
"""  #212 (line in Coconut source)

LUCIUS = """
foo {
    background: #{colorBlack};
    bar: baz;
    color: #{colorRed};
}
bin {
        background-image: url(@{Home});
        bar: bar;
        color: #{(((Color 127) 100) 5)};
        f#{var}x: someval;
        unicode-test: שלום;
        urlp: url(@?{urlp});
}
"""  #228 (line in Coconut source)

SHORT = (  #230 (line in Coconut source)
    "foo{background:#000;bar:baz;color:#F00}bin{background-image:url(url);"  #231 (line in Coconut source)
    + "bar:bar;color:#7F6405;fvarx:someval;unicode-test:שלום;urlp:url(url?p=q)}")  #232 (line in Coconut source)

LONG = (  #235 (line in Coconut source)
    "foo {\n    background: #000;\n    bar: baz;\n    color: #F00;\n}\n"  #236 (line in Coconut source)
    + "bin {\n    background-image: url(url);\n    bar: bar;\n    color: #7F6405;\n"  #237 (line in Coconut source)
    + "    fvarx: someval;\n    unicode-test: שלום;\n    urlp: url(url?p=q);\n}\n")  #238 (line in Coconut source)


def test_everything(tmp_path: T.Any) -> None:  #242 (line in Coconut source)
    assert css(cassius(CASSIUS, _scope)) == SHORT  #243 (line in Coconut source)
    assert css(lucius(LUCIUS, _scope)) == SHORT  #244 (line in Coconut source)
    c, l = (str(tmp_path / name) for name in ("a.cassius", "a.lucius"))  #245 (line in Coconut source)
    (tmp_path / "a.cassius").write_text(CASSIUS, encoding="utf-8")  #246 (line in Coconut source)
    (tmp_path / "a.lucius").write_text(LUCIUS, encoding="utf-8")  #247 (line in Coconut source)
    assert [  #248 (line in Coconut source)
        css(func(path, _scope))  #249 (line in Coconut source)
        for func, path in [  #250 (line in Coconut source)
            (cassiusFile, c),  #251 (line in Coconut source)
            (cassiusFileOrdered, c),  #252 (line in Coconut source)
            (luciusFile, l),  #253 (line in Coconut source)
            (Ordered.luciusFile, l)]  #254 (line in Coconut source)
        ] == [SHORT,] * 4  #256 (line in Coconut source)
    reloading = luciusFileReload(l, _scope)  #257 (line in Coconut source)
    assert css(reloading) == LONG  #258 (line in Coconut source)
    assert css(cassiusFileReload(c, _scope)) == LONG  #259 (line in Coconut source)
    (tmp_path / "a.lucius").write_text("foo{#{var}: 1}", encoding="utf-8")  #260 (line in Coconut source)
    assert css(reloading) == "foo {\n    var: 1;\n}\n"  #261 (line in Coconut source)
    (tmp_path / "a.cassius").write_text("@import url(@{Home})", encoding="utf-8")  #262 (line in Coconut source)
    assert css(cassiusFileReload(c, _scope)) == "@import url(url);\n"  #263 (line in Coconut source)
    (tmp_path / "a.lucius").write_text(  #264 (line in Coconut source)
        "@media only screen{\n  foo { bar { baz: bin; } } }", encoding="utf-8")  #265 (line in Coconut source)
    assert css(reloading) == (  #267 (line in Coconut source)
        "@media only screen {\n    foo bar {\n        baz: bin;\n    }\n}\n")  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_everything)  #242 (line in Coconut source)


def test_comments() -> None:  #272 (line in Coconut source)
    assert css(cassius("\n  /*\n  this is a comment\n  */\n  ")) == ""  #273 (line in Coconut source)
    assert css(  #274 (line in Coconut source)
        cassius(  #275 (line in Coconut source)
            "\n  /*\n  a comment\n  */\n  sel1\n    foo: bar\n  sel2\n    baz: bin\n  ")  #276 (line in Coconut source)
        ) == "sel1{foo:bar}sel2{baz:bin}"  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_comments)  #272 (line in Coconut source)


def test_charset_and_nesting() -> None:  #281 (line in Coconut source)
    template = """
@charset "utf-8";
#content ul
{
    list-style: none;
    padding: 0 5em;
    li
    {
        padding: 1em 0;
        a
        {
            color: #419a56;
            font-family: 'TeXGyreHerosBold',helvetica,arial,sans-serif;
        }
    }
}
"""  #298 (line in Coconut source)
    assert css(lucius(template)) == (  #299 (line in Coconut source)
        "@charset \"utf-8\";#content ul{list-style:none;padding:0 5em}"  #300 (line in Coconut source)
        + "#content ul li{padding:1em 0}#content ul li a{color:#419a56;"  #301 (line in Coconut source)
        + "font-family:'TeXGyreHerosBold',helvetica,arial,sans-serif}")  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_charset_and_nesting)  #281 (line in Coconut source)


def test_mixins() -> None:  #306 (line in Coconut source)
    bins = luciusMixin("\n  bin:bin2;\n  foo2 {\n    x: y;\n  }\n")  #307 (line in Coconut source)
    assert css(lucius("foo { bar: baz; ^{bins} }", bins=bins)) == (  #308 (line in Coconut source)
        "foo{bar:baz;bin:bin2}foo foo2{x:y}")  #309 (line in Coconut source)
    indented = cassiusMixin("\n  bin:bin2\n  bin3:bin4\n\n  foo2\n    x:y\n")  #311 (line in Coconut source)
    assert css(lucius("foo { bar: baz; ^{bins} }", bins=indented)) == (  #312 (line in Coconut source)
        "foo{bar:baz;bin:bin2;bin3:bin4}foo foo2{x:y}")  #313 (line in Coconut source)
    transition = lambda val: luciusMixin(  #315 (line in Coconut source)
        "-webkit-transition: #{val};\ntransition: #{val};", val=val)  #316 (line in Coconut source)
    assert css(lucius(".a { ^{transition \"all 4s ease\"} }", transition=transition)) == (  #318 (line in Coconut source)
        ".a{-webkit-transition:all 4s ease;transition:all 4s ease}")  #319 (line in Coconut source)
    inner = luciusMixin("bar { bin:baz; }")  #321 (line in Coconut source)
    outer = luciusMixin("foo { ^{bar} }", bar=inner)  #322 (line in Coconut source)
    assert css(lucius("selector { ^{foo} }", foo=outer)) == "selector foo bar{bin:baz}"  #323 (line in Coconut source)
    hover = luciusMixin("&:hover { bin:baz; }")  #324 (line in Coconut source)
    assert css(lucius("foo, a { ^{hover} }", hover=hover)) == "foo,a:hover{bin:baz}"  #325 (line in Coconut source)
    some = luciusMixin("foo:bar")  #326 (line in Coconut source)
    assert css(lucius("baz { ^{some}; }", some=some)) == "baz{foo:bar}"  #327 (line in Coconut source)
    assert css(cassius("baz\n  ^{some}", some=some)) == "baz{foo:bar}"  #328 (line in Coconut source)
    assert (mappend)(some, hover) == Mixin(some.mixinAttrs, hover.mixinBlocks)  #329 (line in Coconut source)
    assert (mappend)(some, mempty) == some  #330 (line in Coconut source)
    assert "can't have URLs" in str(raised(lambda: luciusMixin("a: @{1};")))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mixins)  #306 (line in Coconut source)


@pytest.mark.parametrize("ordered", [False, True])  #334 (line in Coconut source)
@_coconut_lazy_annotated  #335 (line in Coconut source)
def test_where_mixins_go(ordered: bool) -> None:  #335 (line in Coconut source)
    func = cassiusMixinOrdered if ordered else cassiusMixin  #336 (line in Coconut source)
    bins = func("\n  bin:bin2\n  bin3:bin4\n")  #337 (line in Coconut source)
    bams = func("\n  bam:bam2\n  ^{bins}\n  bam3:bam4\n", bins=bins)  #338 (line in Coconut source)
    template = "foo { bar:bar2; ^{bams} bar3: bar4; }"  #339 (line in Coconut source)
    assert css((Ordered.lucius if ordered else lucius)(template, bams=bams)) == (  #340 (line in Coconut source)
        "foo{bar:bar2;bam:bam2;bin:bin2;bin3:bin4;bam3:bam4;bar3:bar4}"  #341 (line in Coconut source)
        if ordered  #342 (line in Coconut source)
        else "foo{bar:bar2;bar3:bar4;bam:bam2;bam3:bam4;bin:bin2;bin3:bin4}")  #343 (line in Coconut source)



BIG: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any, str, str, str, str, str])] = [(  #347 (line in Coconut source)
        Plain.lucius,  #349 (line in Coconut source)
        Plain.luciusMixin,  #350 (line in Coconut source)
        "bar1:bar2;\n^{bim}\n&:hover {\n^{bim}\njam1:jam2;\n^{bam}\n}\n\nram {\nram1:ram2;\n^{bim}\n^{bam}\n}\n^{bam}\nbar3:bar4;",  #351 (line in Coconut source)
        "bim1:bim2;\nbim-block1 {\nbim3:bim4;\nbim5:bim6;\n}\nbim-block2 {\nbim7:bim8;\nbim9:bim10;\n}",  #352 (line in Coconut source)
        "bam1:bam2;\nbam-block1 {\nbam3:bam4;\nbam5:bam6;\n}\nbam-block2 {\nbam7:bam8;\nbam9:bam10;\n}",  #353 (line in Coconut source)
        "foo {\nfoo1:foo2;\n^{bar}\nfoo-block1 {\n^{bar}\n}\nfoo-block2 {\n^{bar}\n}\nfoo3:foo4;\n}",  #354 (line in Coconut source)
        "foo{foo1:foo2;foo3:foo4;bar1:bar2;bar3:bar4;bim1:bim2;bam1:bam2}" + "foo foo-block1{bar1:bar2;bar3:bar4;bim1:bim2;bam1:bam2}" + "foo foo-block1:hover{jam1:jam2;bim1:bim2;bam1:bam2}" + "foo foo-block1:hover bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block1:hover bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block1:hover bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block1:hover bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block1 ram{ram1:ram2;bim1:bim2;bam1:bam2}" + "foo foo-block1 ram bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block1 ram bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block1 ram bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block1 ram bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block1 bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block1 bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block1 bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block1 bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block2{bar1:bar2;bar3:bar4;bim1:bim2;bam1:bam2}" + "foo foo-block2:hover{jam1:jam2;bim1:bim2;bam1:bam2}" + "foo foo-block2:hover bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block2:hover bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block2:hover bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block2:hover bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block2 ram{ram1:ram2;bim1:bim2;bam1:bam2}" + "foo foo-block2 ram bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block2 ram bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block2 ram bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block2 ram bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block2 bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block2 bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block2 bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block2 bam-block2{bam7:bam8;bam9:bam10}" + "foo:hover{jam1:jam2;bim1:bim2;bam1:bam2}" + "foo:hover bim-block1{bim3:bim4;bim5:bim6}" + "foo:hover bim-block2{bim7:bim8;bim9:bim10}" + "foo:hover bam-block1{bam3:bam4;bam5:bam6}" + "foo:hover bam-block2{bam7:bam8;bam9:bam10}" + "foo ram{ram1:ram2;bim1:bim2;bam1:bam2}" + "foo ram bim-block1{bim3:bim4;bim5:bim6}" + "foo ram bim-block2{bim7:bim8;bim9:bim10}" + "foo ram bam-block1{bam3:bam4;bam5:bam6}" + "foo ram bam-block2{bam7:bam8;bam9:bam10}" + "foo bim-block1{bim3:bim4;bim5:bim6}" + "foo bim-block2{bim7:bim8;bim9:bim10}" + "foo bam-block1{bam3:bam4;bam5:bam6}" + "foo bam-block2{bam7:bam8;bam9:bam10}"), (  #355 (line in Coconut source)
        Ordered.lucius,  #358 (line in Coconut source)
        Ordered.luciusMixin,  #359 (line in Coconut source)
        "bar1:bar2;\n^{bim}\n&:hover {\n^{bim}\njam1:jam2;\n^{bam}\n}\n\nram {\n^{bim}\nram1:ram2;\n^{bam}\n}\n^{bam}\nbar3:bar4;",  #360 (line in Coconut source)
        "bim1:bim2;\nbim-block1 {\nbim3:bim4;\nbim5:bim6;\n}\nbim-block2 {\nbim7:bim8;\nbim9:bim10;\n}",  #361 (line in Coconut source)
        "bam1:bam2;\nbam-block1 {\nbam3:bam4;\nbam5:bam6;\n}\nbam-block2 {\nbam7:bam8;\nbam9:bam10;\n}",  #362 (line in Coconut source)
        "foo {\nfoo1:foo2;\n^{bar}\nfoo-block1 {\n^{bar}\n}\nfoo-block2 {\n^{bar}\n}\nfoo3:foo4;\n}",  #363 (line in Coconut source)
        "foo{foo1:foo2;bar1:bar2;bim1:bim2;bam1:bam2;bar3:bar4;foo3:foo4}" + "foo foo-block1{bar1:bar2;bim1:bim2;bam1:bam2;bar3:bar4}" + "foo foo-block1:hover{bim1:bim2;jam1:jam2;bam1:bam2}" + "foo foo-block1:hover bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block1:hover bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block1:hover bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block1:hover bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block1 ram{bim1:bim2;ram1:ram2;bam1:bam2}" + "foo foo-block1 ram bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block1 ram bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block1 ram bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block1 ram bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block1 bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block1 bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block1 bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block1 bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block2{bar1:bar2;bim1:bim2;bam1:bam2;bar3:bar4}" + "foo foo-block2:hover{bim1:bim2;jam1:jam2;bam1:bam2}" + "foo foo-block2:hover bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block2:hover bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block2:hover bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block2:hover bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block2 ram{bim1:bim2;ram1:ram2;bam1:bam2}" + "foo foo-block2 ram bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block2 ram bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block2 ram bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block2 ram bam-block2{bam7:bam8;bam9:bam10}" + "foo foo-block2 bim-block1{bim3:bim4;bim5:bim6}" + "foo foo-block2 bim-block2{bim7:bim8;bim9:bim10}" + "foo foo-block2 bam-block1{bam3:bam4;bam5:bam6}" + "foo foo-block2 bam-block2{bam7:bam8;bam9:bam10}" + "foo:hover{bim1:bim2;jam1:jam2;bam1:bam2}" + "foo:hover bim-block1{bim3:bim4;bim5:bim6}" + "foo:hover bim-block2{bim7:bim8;bim9:bim10}" + "foo:hover bam-block1{bam3:bam4;bam5:bam6}" + "foo:hover bam-block2{bam7:bam8;bam9:bam10}" + "foo ram{bim1:bim2;ram1:ram2;bam1:bam2}" + "foo ram bim-block1{bim3:bim4;bim5:bim6}" + "foo ram bim-block2{bim7:bim8;bim9:bim10}" + "foo ram bam-block1{bam3:bam4;bam5:bam6}" + "foo ram bam-block2{bam7:bam8;bam9:bam10}" + "foo bim-block1{bim3:bim4;bim5:bim6}" + "foo bim-block2{bim7:bim8;bim9:bim10}" + "foo bam-block1{bam3:bam4;bam5:bam6}" + "foo bam-block2{bam7:bam8;bam9:bam10}")]  #364 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #347 (line in Coconut source)


@pytest.mark.parametrize("i", range(2))  #369 (line in Coconut source)
@_coconut_lazy_annotated  #370 (line in Coconut source)
def test_an_insane_structure(i: int) -> None:  #370 (line in Coconut source)
    func, mixin, bar, bim, bam, template, expected = BIG[i]  #371 (line in Coconut source)
    names = {"bim": mixin(bim), "bam": mixin(bam)}  #372 (line in Coconut source)
    assert css(func(template, bar=mixin(bar, names))) == expected  #373 (line in Coconut source)



def test_runtime() -> None:  #376 (line in Coconut source)
    out = Right("foo {\n    bar: baz;\n}\n")  #377 (line in Coconut source)
    assert luciusRT("foo { bar: #{myvar}}", [("myvar", "baz"),]) == out  #378 (line in Coconut source)
    assert luciusRT(  #379 (line in Coconut source)
        "@dummy: dummy; @myvar: baz; @dummy2: dummy; foo { bar: #{myvar}}", []  #380 (line in Coconut source)
        ) == out  #381 (line in Coconut source)
    assert luciusRT("@media foo{bar{baz:bin;baz2:bin2}}", []) == Right(  #382 (line in Coconut source)
        "@media foo {\n    bar {\n        baz: bin;\n        baz2: bin2;\n    }\n}\n")  #383 (line in Coconut source)
    assert luciusRTMinified("foo { bar: #{x}}", [("x", "1"),]) == Right("foo{bar:1}")  #385 (line in Coconut source)
    assert luciusRT("foo { bar: #{x}}", []) == Left("Variable not in scope: x")  #386 (line in Coconut source)
    assert (isinstance)(luciusRT("foo { bar", []), Left)  #387 (line in Coconut source)
    assert len(T.cast(T.Any, luciusRT_("a{b:c}")).x([]).x) == 1  #388 (line in Coconut source)
    bins = luciusMixin("bin:bin2; foo2 { x: y; }")  #389 (line in Coconut source)
    assert luciusRTMixin(  #390 (line in Coconut source)
        "foo { bar: #{x}; ^{bins} }",  #391 (line in Coconut source)
        True,  #392 (line in Coconut source)
        [("bins", RTVMixin(bins)), ("x", RTVRaw("z"))]  #393 (line in Coconut source)
        ) == Right("foo{bar:z;bin:bin2}foo foo2{x:y}")  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_runtime)  #376 (line in Coconut source)


def test_identifiers() -> None:  #397 (line in Coconut source)
    assert [  #398 (line in Coconut source)
        kind  #399 (line in Coconut source)
        for _, kind in luciusUsedIdentifiers("@a: b; c { #{a}: #{d}; e: @{f}; }")  #400 (line in Coconut source)
        ] == [VTPlain(), VTUrl()]  #401 (line in Coconut source)
    assert len(parse(parseTopLevels(), "", "@a: b; c { d: e; }").x) == 2  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_identifiers)  #397 (line in Coconut source)


def test_indent_to_brace() -> None:  #405 (line in Coconut source)
    assert i2b("a\n  b: c\n\n  d\n    e: f;\ng\n  h: i") == (  #406 (line in Coconut source)
        "a {\n  b: c;\n\n  d {\n    e: f;}}\ng {\n  h: i;}\n")  #407 (line in Coconut source)
    assert i2b("") == ""  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_indent_to_brace)  #405 (line in Coconut source)


def test_sizes() -> None:  #412 (line in Coconut source)
    assert list(  #413 (line in Coconut source)
        _coconut.map(  #414 (line in Coconut source)
            str,  #415 (line in Coconut source)
            map(  #416 (line in Coconut source)
                mkSize,  #417 (line in Coconut source)
                ["1.5em", "2ex", "12px", "50%", "2.54cm", "1in", "3pt", "1pc", "4mm"]))  #418 (line in Coconut source)
        ) == ["1.5em", "2.0ex", "12.0px", "50.0%", "2.54cm", "1.0in", "3.0pt", "1.0pc", "4.0mm"]  #421 (line in Coconut source)
    assert mkSize("1in") == absoluteSize(Centimeter(), Fraction("2.54"))  #422 (line in Coconut source)
    assert mkSize("1in") > mkSize("25mm")  #423 (line in Coconut source)
    assert str(absoluteSize(Inch(), 1) + absoluteSize(Point(), 72)) == "2.0in"  #424 (line in Coconut source)
    assert str(absoluteSize(Millimeter(), 1) - 0.05) == "0.5mm"  #425 (line in Coconut source)
    assert str(PixelSize(10) / 4 + 1) == "3.5px"  #426 (line in Coconut source)
    assert str(2 * EmSize(3)) == "6.0em"  #427 (line in Coconut source)
    assert str(1 - percentageSize(25)) == "75.0%"  #428 (line in Coconut source)
    assert css(lucius("a { b: #{size}; }", size=PixelSize(3))) == "a{b:3.0px}"  #429 (line in Coconut source)
    assert "invalid unit" in str(raised(lambda: mkSize("3qq")))  #430 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: EmSize(1) + PixelSize(1)), TypeError)  #431 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sizes)  #412 (line in Coconut source)
