#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb6492ea6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_clay.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Clay (CSS)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from fractions import Fraction  #4 (line in Coconut source)

from prelude import do  #6 (line in Coconut source)
from prelude import mconcat  #6 (line in Coconut source)
from prelude import over  #6 (line in Coconut source)
from prelude import Clay as C  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.Clay import a  #9 (line in Coconut source)
from prelude.Clay import attrBegins  #9 (line in Coconut source)
from prelude.Clay import auto  #9 (line in Coconut source)
from prelude.Clay import background  #9 (line in Coconut source)
from prelude.Clay import backgroundImage  #9 (line in Coconut source)
from prelude.Clay import black  #9 (line in Coconut source)
from prelude.Clay import blue  #9 (line in Coconut source)
from prelude.Clay import body  #9 (line in Coconut source)
from prelude.Clay import boxShadow  #9 (line in Coconut source)
from prelude.Clay import bold  #9 (line in Coconut source)
from prelude.Clay import bsColor  #9 (line in Coconut source)
from prelude.Clay import bsInset  #9 (line in Coconut source)
from prelude.Clay import byClass  #9 (line in Coconut source)
from prelude.Clay import checked  #9 (line in Coconut source)
from prelude.Clay import children  #9 (line in Coconut source)
from prelude.Clay import color  #9 (line in Coconut source)
from prelude.Clay import commenting  #9 (line in Coconut source)
from prelude.Clay import compact  #9 (line in Coconut source)
from prelude.Clay import Css  #9 (line in Coconut source)
from prelude.Clay import deg  #9 (line in Coconut source)
from prelude.Clay import display  #9 (line in Coconut source)
from prelude.Clay import em  #9 (line in Coconut source)
from prelude.Clay import fontFace  #9 (line in Coconut source)
from prelude.Clay import fontFaceSrc  #9 (line in Coconut source)
from prelude.Clay import FontFaceSrcLocal  #9 (line in Coconut source)
from prelude.Clay import FontFaceSrcUrl  #9 (line in Coconut source)
from prelude.Clay import fontFamily  #9 (line in Coconut source)
from prelude.Clay import gridArea  #9 (line in Coconut source)
from prelude.Clay import gridColumn  #9 (line in Coconut source)
from prelude.Clay import gridRow  #9 (line in Coconut source)
from prelude.Clay import h1  #9 (line in Coconut source)
from prelude.Clay import height  #9 (line in Coconut source)
from prelude.Clay import hover  #9 (line in Coconut source)
from prelude.Clay import href  #9 (line in Coconut source)
from prelude.Clay import hsl  #9 (line in Coconut source)
from prelude.Clay import important  #9 (line in Coconut source)
from prelude.Clay import importUrl  #9 (line in Coconut source)
from prelude.Clay import inherit  #9 (line in Coconut source)
from prelude.Clay import itself  #9 (line in Coconut source)
from prelude.Clay import keyframesFromTo  #9 (line in Coconut source)
from prelude.Clay import li  #9 (line in Coconut source)
from prelude.Clay import linearGradient  #9 (line in Coconut source)
from prelude.Clay import margin  #9 (line in Coconut source)
from prelude.Clay import nav  #9 (line in Coconut source)
from prelude.Clay import none  #9 (line in Coconut source)
from prelude.Clay import not_  #9 (line in Coconut source)
from prelude.Clay import nthChild  #9 (line in Coconut source)
from prelude.Clay import p  #9 (line in Coconut source)
from prelude.Clay import parse  #9 (line in Coconut source)
from prelude.Clay import pct  #9 (line in Coconut source)
from prelude.Clay import pop  #9 (line in Coconut source)
from prelude.Clay import px  #9 (line in Coconut source)
from prelude.Clay import query  #9 (line in Coconut source)
from prelude.Clay import red  #9 (line in Coconut source)
from prelude.Clay import render  #9 (line in Coconut source)
from prelude.Clay import renderSelector  #9 (line in Coconut source)
from prelude.Clay import renderWith  #9 (line in Coconut source)
from prelude.Clay import rgba  #9 (line in Coconut source)
from prelude.Clay import root  #9 (line in Coconut source)
from prelude.Clay import sansSerif  #9 (line in Coconut source)
from prelude.Clay import serif  #9 (line in Coconut source)
from prelude.Clay import shadow  #9 (line in Coconut source)
from prelude.Clay import shadowWithBlur  #9 (line in Coconut source)
from prelude.Clay import span_  #9 (line in Coconut source)
from prelude.Clay import star  #9 (line in Coconut source)
from prelude.Clay import sym  #9 (line in Coconut source)
from prelude.Clay import sym2  #9 (line in Coconut source)
from prelude.Clay import sym3  #9 (line in Coconut source)
from prelude.Clay import transition  #9 (line in Coconut source)
from prelude.Clay import transitions  #9 (line in Coconut source)
from prelude.Clay import ul  #9 (line in Coconut source)
from prelude.Clay import vGradient  #9 (line in Coconut source)
from prelude.Clay import width  #9 (line in Coconut source)
from prelude.Clay import WOFF  #9 (line in Coconut source)
from prelude.Clay import Media  #85 (line in Coconut source)
from prelude.Clay.Filter import blur  #86 (line in Coconut source)
from prelude.Clay.Filter import dropShadow  #86 (line in Coconut source)
from prelude.Clay.Filter import opacity  #86 (line in Coconut source)
from prelude.Clay import _coconut_op_U7c_U2b  #87 (line in Coconut source)
from prelude.Clay import _coconut_op_U7c_U7e  #87 (line in Coconut source)
from prelude.Clay.Render import htmlInline  #88 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #89 (line in Coconut source)
from prelude.tests.helpers import raised  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def short(*css: T.Any) -> str:  #93 (line in Coconut source)
    return _coconut_tail_call_of(renderWith)(compact, [], *css)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(short)  #93 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def inline(*css: T.Any) -> str:  #96 (line in Coconut source)
    return _coconut_tail_call_of(renderWith)(htmlInline, [], *css)  #96 (line in Coconut source)


# Rendering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inline)  #96 (line in Coconut source)


def test_pretty():  #102 (line in Coconut source)
    css = body(  #103 (line in Coconut source)
        margin(px(0), auto, px(0), auto), color(black), a(color(red), hover(color(blue))))  #104 (line in Coconut source)
    assert render(css) == """
body
{
  margin : 0px auto 0px auto;
  color  : #000000;
}

body a
{
  color : #ff0000;
}

body a:hover
{
  color : #0000ff;
}


/* Generated with Clay, http://fvisser.nl/clay */"""  #124 (line in Coconut source)



def test_compact():  #127 (line in Coconut source)
    assert short(body(color(red), width(px(3)))) == "body{color:#ff0000;width:3px}"  #128 (line in Coconut source)
    assert inline(color(red), width(px(3))) == "color:#ff0000;width:3px"  #129 (line in Coconut source)
    assert short() == ""  #130 (line in Coconut source)



def test_put_css(capsys: T.Any):  #133 (line in Coconut source)
    unIO(C.putCss(a(color(red))))  #134 (line in Coconut source)
    assert capsys.readouterr().out == render(a(color(red)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_put_css)  #133 (line in Coconut source)


def test_styles_are_a_monad():  #138 (line in Coconut source)
    @do  #139 (line in Coconut source)
    async def styles() -> Css:  #140 (line in Coconut source)
        await color(red)  #141 (line in Coconut source)
        await a(color(blue))  #142 (line in Coconut source)
        return width(px(1))  #143 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(styles, None, lambda: {"Css": lambda: Css})  #139 (line in Coconut source)


    joined = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(color(red), a(color(blue))), width(px(1)))  #145 (line in Coconut source)
    together = short(color(red), a(color(blue)), width(px(1)))  #146 (line in Coconut source)
    assert short(styles()) == short(joined) == short(mconcat([joined,])) == together  #147 (line in Coconut source)
    assert together == "{color:#ff0000;width:1px}a{color:#0000ff}", TYPE_CHECKING or _coconut_assert_msg('together == "{color:#ff0000;width:1px}a{color:#0000ff}"', 'together', together)  #148 (line in Coconut source)



def test_nesting():  #151 (line in Coconut source)
    red_ = color(red)  #152 (line in Coconut source)
    assert short(nav(ul(li(red_)))) == "nav ul li{color:#ff0000}"  #153 (line in Coconut source)
    assert short(nav(itself(".active", red_))) == "nav.active{color:#ff0000}"  #154 (line in Coconut source)
    assert short(nav(children(li, red_))) == "nav > li{color:#ff0000}"  #155 (line in Coconut source)
    assert short(nav(ul(root("html", red_)))) == "html nav ul{color:#ff0000}"  #156 (line in Coconut source)
    assert short(nav(ul(pop(1, red_)))) == "nav ul{color:#ff0000}"  #157 (line in Coconut source)
    assert short(nav(ul(pop(2, red_)))) == "nav{color:#ff0000}"  #158 (line in Coconut source)
    assert short(((_coconut_op_U3c_U3e)(h1, p))(a(red_))) == "h1 a,p a{color:#ff0000}"  #159 (line in Coconut source)



def test_queries():  #162 (line in Coconut source)
    css = nav(query(Media.screen, [Media.maxWidth(px(600)), Media.color], color(red)))  #163 (line in Coconut source)
    assert short(css) == (  #164 (line in Coconut source)
        "@media screen and (max-width: 600px) and (color){nav{color:#ff0000}}")  #165 (line in Coconut source)
    dark = [Media.prefersColorScheme(Media.dark), Media.aspectRatio((4, 3))]  #167 (line in Coconut source)
    assert short(C.queryNot(Media.print, dark, color(red))) == (  #168 (line in Coconut source)
        "@media not print and (prefers-color-scheme: dark) and (aspect-ratio: 4/3)"  #169 (line in Coconut source)
        + "{{color:#ff0000}}")  #170 (line in Coconut source)
    assert (  #172 (line in Coconut source)
        short(C.queryOnly(Media.tv, [], color(red))) == "@media only tv{{color:#ff0000}}")  #173 (line in Coconut source)



def test_keyframes():  #177 (line in Coconut source)
    out = short(keyframesFromTo("fade", color(red), color(blue)))  #178 (line in Coconut source)
    frames = "keyframes fade{0% {color:#ff0000}100% {color:#0000ff}}"  #179 (line in Coconut source)
    assert out == "".join(  #180 (line in Coconut source)
        (f"@{x}{frames}" for x in ["-webkit-", "-moz-", "-ms-", "-o-", ""]))  #181 (line in Coconut source)



def test_faces_and_imports():  #185 (line in Coconut source)
    face = fontFace(  #186 (line in Coconut source)
        fontFamily(["My Font",], []),  #187 (line in Coconut source)
        fontFaceSrc([FontFaceSrcLocal("My Font"), FontFaceSrcUrl("a.woff", WOFF())]))  #188 (line in Coconut source)
    assert short(face, importUrl("b.css")) == (  #190 (line in Coconut source)
        '@import url(b.css);@font-face{font-family:"My Font";'  #191 (line in Coconut source)
        + 'src:local("My Font"),url("a.woff") format("woff")}')  #192 (line in Coconut source)



def test_important_and_comments():  #196 (line in Coconut source)
    both = a(important(color(red), width(px(1))), height(px(2)))  #197 (line in Coconut source)
    assert short(both) == "a{color:#ff0000 !important;width:1px !important;height:2px}"  #198 (line in Coconut source)
    # (as in Haskell, not what's nested)
    assert short(important(important(color(red)), a(color(red)))) == (  #200 (line in Coconut source)
        "{color:#ff0000 !important}a{color:#ff0000}")  #201 (line in Coconut source)
    noted = commenting("why", commenting("what", color(red)))  #203 (line in Coconut source)
    assert "color : #ff0000 /* what; why */;" in render(noted)  #204 (line in Coconut source)
    assert short(noted) == "{color:#ff0000}"  #205 (line in Coconut source)


# Selectors:



def test_selectors():  #211 (line in Coconut source)
    assert [renderSelector(s) for s in (  #212 (line in Coconut source)
        star,  #213 (line in Coconut source)
        a,  #214 (line in Coconut source)
        "a",  #215 (line in Coconut source)
        "#x",  #216 (line in Coconut source)
        (ul & ".menu") >> li,  #217 (line in Coconut source)
        nav**"a",  #218 (line in Coconut source)
        nav >> "a", (_coconut_op_U7c_U2b)(  #219 (line in Coconut source)
        h1, p), (_coconut_op_U7c_U7e)(  #220 (line in Coconut source)
        h1, p), (_coconut_op_U3c_U3e)(  #221 (line in Coconut source)
        h1, p),  #222 (line in Coconut source)
        a & hover & ".b" & "#c",  #223 (line in Coconut source)
        star & byClass("d"),  #224 (line in Coconut source)
        a & ((attrBegins)(href, "http")),  #225 (line in Coconut source)
        a & "@rel", a & ((C.attrVal)(C.title, "t")), li & nthChild("2n+1"),  #226 (line in Coconut source)
        C.input & not_(checked), p & not_(".x"), p & not_(a), ((_coconut_op_U3c_U3e)(h1, p))**((_coconut_op_U3c_U3e)(a, li))  #227 (line in Coconut source)
        )] == [  #228 (line in Coconut source)
        "*", "a", "a", "#x", "ul.menu > li", "nav a", "nav > a", "h1 + p", "h1 ~ p",  #229 (line in Coconut source)
        "h1,p", "a#c.b:hover", ".d", "a[href^='http']",  #230 (line in Coconut source)
        "a[rel]", "a[title='t']", "li:nth-child(2n+1)",  #231 (line in Coconut source)
        "input:not(:checked)", "p:not(.x)", "p:not(a)", "h1 a,h1 li,p a,p li"]  #232 (line in Coconut source)
    assert (isinstance)(raised(lambda: a & T.cast(T.Any, 3)), TypeError)  #234 (line in Coconut source)
    assert (isinstance)(raised(lambda: (C.attrVal)(".x", "y")), TypeError)  #235 (line in Coconut source)


# Values:



def test_sizes():  #241 (line in Coconut source)
    assert inline(width(px(1.5))) == "width:1.5px"  #242 (line in Coconut source)
    assert inline(width(12)) == "width:12px"  #243 (line in Coconut source)
    assert inline(width(em(Fraction(1, 3)))) == "width:0.33333em"  #244 (line in Coconut source)
    assert inline(width(pct(100) - 20)).endswith(";width:calc(100% - 20px)")  #245 (line in Coconut source)
    worked_out = inline(width((em(1) + px(2)) * 3 / 4))  #246 (line in Coconut source)
    assert worked_out.endswith(";width:calc((3 * (1em + 2px)) / 4)")  #247 (line in Coconut source)
    assert inline(width(auto), height(inherit)) == "width:auto;height:inherit"  #248 (line in Coconut source)
    assert inline(sym(margin, 1)) == "margin:1px 1px 1px 1px"  #249 (line in Coconut source)
    assert inline(sym2(margin, 1, 2)) == "margin:1px 2px 1px 2px"  #250 (line in Coconut source)
    assert inline(sym3(margin, 1, 2, 3)) == "margin:1px 2px 1px 3px"  #251 (line in Coconut source)



def test_colors():  #254 (line in Coconut source)
    assert [inline(color(c)) for c in (  #255 (line in Coconut source)
        red,  #256 (line in Coconut source)
        "#123",  #257 (line in Coconut source)
        rgba(1, 2, 3, 0.5),  #258 (line in Coconut source)
        hsl(120, 50, 25),  #259 (line in Coconut source)
        red - 15,  #260 (line in Coconut source)
        parse("#12345680"),  #261 (line in Coconut source)
        none  #262 (line in Coconut source)
        )] == ["color:" + c for c in (  #263 (line in Coconut source)
        "#ff0000", "#123", "rgba(1,2,3,0.5)", "hsl(120,50.0000%,25.0000%)", "#f00000",  #264 (line in Coconut source)
        "rgba(18,52,86,0.5019)", "none")]  #265 (line in Coconut source)
    assert parse("#123") == parse("#112233") == C.rgb(17, 34, 51)  #267 (line in Coconut source)
    assert (isinstance)(raised(lambda: parse("#12")), ValueError)  #268 (line in Coconut source)
    assert C.toHsla(red) == hsl(0, 100, 50)  #269 (line in Coconut source)
    assert C.toRgba(hsl(120, 100, 50)) == C.lime  #270 (line in Coconut source)
    # (every color comes back, except that its hue is a whole number of degrees)
    assert all(  #272 (line in Coconut source)
        (abs(x - y) <= 5  #273 (line in Coconut source)
        for c in (C.tomato, C.teal, C.gold, C.navy, C.plum, C.gray)  #274 (line in Coconut source)
        for x, y in zip(C.toRgba(C.toHsla(c)), c)))  #275 (line in Coconut source)
    assert C.lighten(0.5, black) == C.rgb(127, 127, 127)  #277 (line in Coconut source)
    assert C.darken(1, red) == black  #278 (line in Coconut source)
    assert C.setA(0.5, red) == rgba(255, 0, 0, 0.5)  #279 (line in Coconut source)



def test_prefixes():  #282 (line in Coconut source)
    gradient = inline(  #283 (line in Coconut source)
        backgroundImage(linearGradient(C.angular(deg(45)), [(red, 0), (blue, 100)])))  #284 (line in Coconut source)
    shown = "linear-gradient(45deg,#ff0000 0%,#0000ff 100%)"  #286 (line in Coconut source)
    assert gradient == ";".join(  #287 (line in Coconut source)
        (f"background-image:{x}{shown}" for x in ["-webkit-", "-moz-", "-ms-", "-o-", ""]))  #288 (line in Coconut source)
    # A value and a key that both have prefixes go together
    masked = inline(C.maskImage(vGradient(red, blue)))  #291 (line in Coconut source)
    assert masked.startswith("-webkit-mask-image:-webkit-linear-gradient(top,")  #292 (line in Coconut source)
    assert masked.endswith(";mask-image:linear-gradient(top,#ff0000 0%,#0000ff 100%)")  #293 (line in Coconut source)
    assert inline(C.position(C.sticky)) == "position:-webkit-sticky;position:sticky"  #294 (line in Coconut source)



def test_properties():  #297 (line in Coconut source)
    cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[Css, str])] = [  #298 (line in Coconut source)
        (display(C.block), "display:block"),  #299 (line in Coconut source)
        (display(C.displayTable), "display:table"),  #300 (line in Coconut source)
        (background([C.url("x.png"), red]), 'background:url("x.png"),#ff0000'),  #301 (line in Coconut source)
        (background((red, C.noRepeat)), "background:#ff0000 no-repeat"),  #302 (line in Coconut source)
        (C.backgroundSize(C.by(auto, px(3))), "background-size:auto 3px"),  #303 (line in Coconut source)
        (C.font(C.Required(px(12), None, ["A B",], [serif,])), 'font:12px "A B",serif'), (  #304 (line in Coconut source)
            C.font((C.Optional(bold), C.Required(pct(120), em(1), [], [sansSerif,]))),  #306 (line in Coconut source)
            "font:bold   120%/1em sans-serif"),  #307 (line in Coconut source)
        (fontFamily(["A", "B"], [serif,]), 'font-family:"A","B", serif'),  #309 (line in Coconut source)
        (C.aspectRatio(over(4, 3)), "aspect-ratio:4/3"),  #310 (line in Coconut source)
        (C.aspectRatio(auto), "aspect-ratio:auto"),  #311 (line in Coconut source)
        (C.aspectRatio((C.withFallback)(auto, over(4, 3))), "aspect-ratio:auto 4/3"),  #312 (line in Coconut source)
        (C.hyphenateCharacter("~"), 'hyphenate-character:"~"'),  #313 (line in Coconut source)
        (C.hyphenateCharacter(auto), "hyphenate-character:auto"),  #314 (line in Coconut source)
        (C.hyphenateLimitChars(14, auto, auto), "hyphenate-limit-chars:14 auto auto"), (  #315 (line in Coconut source)
            C.textIndent(C.eachLine(C.hanging(C.indent(px(3))))),  #317 (line in Coconut source)
            "text-indent:3px hanging each-line"),  #318 (line in Coconut source)
        (C.content(C.stringContent('"')), 'content:"\\""'),  #320 (line in Coconut source)
        (transitions([]), "transition:none"),  #321 (line in Coconut source)
        (C.transitionDurations([1, C.ms(20)]), "transition-duration:1.0s,20.0ms"),  #322 (line in Coconut source)
        (C.order(2), "order:2"),  #323 (line in Coconut source)
        (C.zIndex(3), "z-index:3"),  #324 (line in Coconut source)
        (C.key("scroll-snap-type", "x", "mandatory"), "scroll-snap-type:x mandatory"),  #325 (line in Coconut source)
        (C.fontWeight(C.weight(500)), "font-weight:500"),  #326 (line in Coconut source)
        (C.lineHeight(C.unitless(1.5)), "line-height:1.5")]  #327 (line in Coconut source)
    assert [inline(css) for css, _ in cases] == [expected for _, expected in cases]  #329 (line in Coconut source)



def test_prefixed_properties():  #332 (line in Coconut source)
    cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[Css, str])] = [  #333 (line in Coconut source)
        (transition("color", 0.5, C.ease, 0), "transition:color 0.5s ease 0.0s"),  #334 (line in Coconut source)
        (boxShadow(shadow(1, 2)), "box-shadow:1px 2px"), (  #335 (line in Coconut source)
            boxShadow(  #337 (line in Coconut source)
                shadowWithBlur(em(2), em(1), 0), bsInset(bsColor(red, shadow(1, 2)))),  #338 (line in Coconut source)
            "box-shadow:2em 1em 0px,inset 1px 2px #ff0000"),  #340 (line in Coconut source)
        (C.transform(C.rotate(20)), "transform:rotate(20deg)"), (  #342 (line in Coconut source)
            C.transforms([C.scale(2, 0.5), C.translate(pct(50), 3)]),  #344 (line in Coconut source)
            "transform:scale(2,0.5) translate(50%,3px)"), (  #345 (line in Coconut source)
            C.filter(dropShadow(1, 2, 3, red)),  #348 (line in Coconut source)
            "filter:drop-shadow(1px 2px 3px #ff0000)"),  #349 (line in Coconut source)
        (C.filters([blur(3), opacity(50)]), "filter:blur(3px) opacity(50%)"), (  #351 (line in Coconut source)
            C.animation("spin", 1, C.linear, 0, C.infinite, C.reverse, C.forwards),  #353 (line in Coconut source)
            "animation:spin 1.0s linear 0.0s infinite reverse forwards")]  #354 (line in Coconut source)
    assert [inline(css) for css, _ in cases] == [  #357 (line in Coconut source)
        ";".join((x + expected for x in ["-webkit-", "-moz-", "-ms-", "-o-", ""]))  #358 (line in Coconut source)
        for _, expected in cases]  #359 (line in Coconut source)



def test_grid():  #363 (line in Coconut source)
    cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[Css, str])] = [(  #364 (line in Coconut source)
            C.gridTemplateColumns([C.fr(1), px(20), auto]),  #366 (line in Coconut source)
            "grid-template-columns:1fr 20px auto"),  #367 (line in Coconut source)
        (gridArea("area"), "grid-area:area"),  #369 (line in Coconut source)
        (gridArea(("a", 4), ("b", 2)), "grid-area:a 4 / b 2"),  #370 (line in Coconut source)
        (gridArea(1, 3, 4), "grid-area:1 / 3 / 4"),  #371 (line in Coconut source)
        (gridColumn(span_(("area", 5))), "grid-column:span area 5"),  #372 (line in Coconut source)
        (gridColumn(span_(3), 6), "grid-column:span 3 / 6"),  #373 (line in Coconut source)
        (gridRow(auto), "grid-row:auto"),  #374 (line in Coconut source)
        (C.gridRowStart(-2), "grid-row-start:-2"),  #375 (line in Coconut source)
        (C.gridRowEnd(span_("area")), "grid-row-end:span area")]  #376 (line in Coconut source)
    assert [inline(css) for css, _ in cases] == [expected for _, expected in cases]  #378 (line in Coconut source)
    bad: _coconut.typing.Sequence[T.Any] = [0, "span", "--x", "-1a", "1a", "", span_(0)]  #379 (line in Coconut source)
    assert (  #380 (line in Coconut source)
        [(isinstance)(raised(lambda: C.gridRowEnd(x)), ValueError) for x in bad]  #381 (line in Coconut source)
        == [True,] * 7)  #382 (line in Coconut source)
    assert (isinstance)(raised(lambda: gridRow(1, 2, 3)), TypeError)  #384 (line in Coconut source)
