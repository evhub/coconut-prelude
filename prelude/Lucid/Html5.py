#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f917929

# Compiled with Coconut version 3.4.0-post_dev16
# This file was compiled from ../../prelude-source/Lucid/Html5.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Lucid.Html5 (the lucid package): HTML's elements and attributes, as functions
that end in an underscore: p_, a_, table_, class_, href_, ...

    p_("some text")
    a_([href_("/"), title_("The first page")], "Home")
    ul_(*map(li_, ["one", "two"]))
    img_([src_("cat.png"), alt_("A cat")])

An element takes a list of its attributes, if it has any, and then what's
inside. The elements that share their names with attributes (title_, style_,
label_, form_, cite_, span_, summary_, ...) can be used as either.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev16', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)

from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Lucid.Base import Attribute  #18 (line in Coconut source)
from prelude.Lucid.Base import HtmlT  #18 (line in Coconut source)
from prelude.Lucid.Base import makeAttribute  #18 (line in Coconut source)
from prelude.Lucid.Base import term  #18 (line in Coconut source)
from prelude.Lucid.Base import termRaw  #18 (line in Coconut source)
from prelude.Lucid.Base import toHtmlRaw  #18 (line in Coconut source)
from prelude.Lucid.Base import voidElement  #18 (line in Coconut source)


# The whole page:


#: doctype_ :: Applicative m => HtmlT m ()
doctype_: HtmlT[T.Any, Unit] = toHtmlRaw("<!DOCTYPE HTML>")  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def doctypehtml_(*children: T.Any) -> HtmlT[T.Any, T.Any]:  #28 (line in Coconut source)
    """
    doctypehtml_ :: Applicative m => HtmlT m a -> HtmlT m a
    -- html_, with the doctype before it
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(doctype_.__mappend__)(html_(*children))  #33 (line in Coconut source)


# Elements (p_ :: Term arg result => arg -> result):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doctypehtml_)  #28 (line in Coconut source)


a_ = _coconut_partial(term, "a")  #39 (line in Coconut source)
abbr_ = _coconut_partial(term, "abbr")  #40 (line in Coconut source)
address_ = _coconut_partial(term, "address")  #41 (line in Coconut source)
article_ = _coconut_partial(term, "article")  #42 (line in Coconut source)
aside_ = _coconut_partial(term, "aside")  #43 (line in Coconut source)
audio_ = _coconut_partial(term, "audio")  #44 (line in Coconut source)
b_ = _coconut_partial(term, "b")  #45 (line in Coconut source)
bdo_ = _coconut_partial(term, "bdo")  #46 (line in Coconut source)
blockquote_ = _coconut_partial(term, "blockquote")  #47 (line in Coconut source)
body_ = _coconut_partial(term, "body")  #48 (line in Coconut source)
button_ = _coconut_partial(term, "button")  #49 (line in Coconut source)
canvas_ = _coconut_partial(term, "canvas")  #50 (line in Coconut source)
caption_ = _coconut_partial(term, "caption")  #51 (line in Coconut source)
cite_ = _coconut_partial(term, "cite")  #52 (line in Coconut source)
code_ = _coconut_partial(term, "code")  #53 (line in Coconut source)
colgroup_ = _coconut_partial(term, "colgroup")  #54 (line in Coconut source)
command_ = _coconut_partial(term, "command")  #55 (line in Coconut source)
datalist_ = _coconut_partial(term, "datalist")  #56 (line in Coconut source)
dd_ = _coconut_partial(term, "dd")  #57 (line in Coconut source)
del_ = _coconut_partial(term, "del")  #58 (line in Coconut source)
details_ = _coconut_partial(term, "details")  #59 (line in Coconut source)
dfn_ = _coconut_partial(term, "dfn")  #60 (line in Coconut source)
div_ = _coconut_partial(term, "div")  #61 (line in Coconut source)
dl_ = _coconut_partial(term, "dl")  #62 (line in Coconut source)
dt_ = _coconut_partial(term, "dt")  #63 (line in Coconut source)
em_ = _coconut_partial(term, "em")  #64 (line in Coconut source)
fieldset_ = _coconut_partial(term, "fieldset")  #65 (line in Coconut source)
figcaption_ = _coconut_partial(term, "figcaption")  #66 (line in Coconut source)
figure_ = _coconut_partial(term, "figure")  #67 (line in Coconut source)
footer_ = _coconut_partial(term, "footer")  #68 (line in Coconut source)
form_ = _coconut_partial(term, "form")  #69 (line in Coconut source)
h1_ = _coconut_partial(term, "h1")  #70 (line in Coconut source)
h2_ = _coconut_partial(term, "h2")  #71 (line in Coconut source)
h3_ = _coconut_partial(term, "h3")  #72 (line in Coconut source)
h4_ = _coconut_partial(term, "h4")  #73 (line in Coconut source)
h5_ = _coconut_partial(term, "h5")  #74 (line in Coconut source)
h6_ = _coconut_partial(term, "h6")  #75 (line in Coconut source)
head_ = _coconut_partial(term, "head")  #76 (line in Coconut source)
header_ = _coconut_partial(term, "header")  #77 (line in Coconut source)
hgroup_ = _coconut_partial(term, "hgroup")  #78 (line in Coconut source)
html_ = _coconut_partial(term, "html")  #79 (line in Coconut source)
i_ = _coconut_partial(term, "i")  #80 (line in Coconut source)
iframe_ = _coconut_partial(term, "iframe")  #81 (line in Coconut source)
ins_ = _coconut_partial(term, "ins")  #82 (line in Coconut source)
kbd_ = _coconut_partial(term, "kbd")  #83 (line in Coconut source)
label_ = _coconut_partial(term, "label")  #84 (line in Coconut source)
legend_ = _coconut_partial(term, "legend")  #85 (line in Coconut source)
li_ = _coconut_partial(term, "li")  #86 (line in Coconut source)
map_ = _coconut_partial(term, "map")  #87 (line in Coconut source)
main_ = _coconut_partial(term, "main")  #88 (line in Coconut source)
mark_ = _coconut_partial(term, "mark")  #89 (line in Coconut source)
menu_ = _coconut_partial(term, "menu")  #90 (line in Coconut source)
meter_ = _coconut_partial(term, "meter")  #91 (line in Coconut source)
nav_ = _coconut_partial(term, "nav")  #92 (line in Coconut source)
noscript_ = _coconut_partial(term, "noscript")  #93 (line in Coconut source)
object_ = _coconut_partial(term, "object")  #94 (line in Coconut source)
ol_ = _coconut_partial(term, "ol")  #95 (line in Coconut source)
optgroup_ = _coconut_partial(term, "optgroup")  #96 (line in Coconut source)
option_ = _coconut_partial(term, "option")  #97 (line in Coconut source)
output_ = _coconut_partial(term, "output")  #98 (line in Coconut source)
p_ = _coconut_partial(term, "p")  #99 (line in Coconut source)
svg_ = _coconut_partial(term, "svg")  #100 (line in Coconut source)
pre_ = _coconut_partial(term, "pre")  #101 (line in Coconut source)
progress_ = _coconut_partial(term, "progress")  #102 (line in Coconut source)
q_ = _coconut_partial(term, "q")  #103 (line in Coconut source)
rp_ = _coconut_partial(term, "rp")  #104 (line in Coconut source)
rt_ = _coconut_partial(term, "rt")  #105 (line in Coconut source)
ruby_ = _coconut_partial(term, "ruby")  #106 (line in Coconut source)
samp_ = _coconut_partial(term, "samp")  #107 (line in Coconut source)
section_ = _coconut_partial(term, "section")  #108 (line in Coconut source)
select_ = _coconut_partial(term, "select")  #109 (line in Coconut source)
small_ = _coconut_partial(term, "small")  #110 (line in Coconut source)
span_ = _coconut_partial(term, "span")  #111 (line in Coconut source)
strong_ = _coconut_partial(term, "strong")  #112 (line in Coconut source)
sub_ = _coconut_partial(term, "sub")  #113 (line in Coconut source)
summary_ = _coconut_partial(term, "summary")  #114 (line in Coconut source)
sup_ = _coconut_partial(term, "sup")  #115 (line in Coconut source)
table_ = _coconut_partial(term, "table")  #116 (line in Coconut source)
tbody_ = _coconut_partial(term, "tbody")  #117 (line in Coconut source)
td_ = _coconut_partial(term, "td")  #118 (line in Coconut source)
textarea_ = _coconut_partial(term, "textarea")  #119 (line in Coconut source)
tfoot_ = _coconut_partial(term, "tfoot")  #120 (line in Coconut source)
th_ = _coconut_partial(term, "th")  #121 (line in Coconut source)
template_ = _coconut_partial(term, "template")  #122 (line in Coconut source)
thead_ = _coconut_partial(term, "thead")  #123 (line in Coconut source)
time_ = _coconut_partial(term, "time")  #124 (line in Coconut source)
title_ = _coconut_partial(term, "title")  #125 (line in Coconut source)
tr_ = _coconut_partial(term, "tr")  #126 (line in Coconut source)
ul_ = _coconut_partial(term, "ul")  #127 (line in Coconut source)
var_ = _coconut_partial(term, "var")  #128 (line in Coconut source)
video_ = _coconut_partial(term, "video")  #129 (line in Coconut source)


# Elements whose text isn't escaped (style_ :: TermRaw arg result => arg -> result):


script_ = _coconut_partial(termRaw, "script")  #135 (line in Coconut source)
style_ = _coconut_partial(termRaw, "style")  #136 (line in Coconut source)


# Elements with nothing inside (br_ :: Applicative m => [Attribute] -> HtmlT m ()):


area_ = _coconut_partial(voidElement, "area")  #142 (line in Coconut source)
base_ = _coconut_partial(voidElement, "base")  #143 (line in Coconut source)
br_ = _coconut_partial(voidElement, "br")  #144 (line in Coconut source)
col_ = _coconut_partial(voidElement, "col")  #145 (line in Coconut source)
embed_ = _coconut_partial(voidElement, "embed")  #146 (line in Coconut source)
hr_ = _coconut_partial(voidElement, "hr")  #147 (line in Coconut source)
img_ = _coconut_partial(voidElement, "img")  #148 (line in Coconut source)
input_ = _coconut_partial(voidElement, "input")  #149 (line in Coconut source)
keygen_ = _coconut_partial(voidElement, "keygen")  #150 (line in Coconut source)
link_ = _coconut_partial(voidElement, "link")  #151 (line in Coconut source)
menuitem_ = _coconut_partial(voidElement, "menuitem")  #152 (line in Coconut source)
meta_ = _coconut_partial(voidElement, "meta")  #153 (line in Coconut source)
param_ = _coconut_partial(voidElement, "param")  #154 (line in Coconut source)
source_ = _coconut_partial(voidElement, "source")  #155 (line in Coconut source)
track_ = _coconut_partial(voidElement, "track")  #156 (line in Coconut source)
wbr_ = _coconut_partial(voidElement, "wbr")  #157 (line in Coconut source)


# Attributes (class_ :: Text -> Attribute):


accept_ = _coconut_partial(makeAttribute, "accept")  #163 (line in Coconut source)
acceptCharset_ = _coconut_partial(makeAttribute, "accept-charset")  #164 (line in Coconut source)
accesskey_ = _coconut_partial(makeAttribute, "accesskey")  #165 (line in Coconut source)
action_ = _coconut_partial(makeAttribute, "action")  #166 (line in Coconut source)
alt_ = _coconut_partial(makeAttribute, "alt")  #167 (line in Coconut source)
async_ = _coconut_partial(makeAttribute, "async")  #168 (line in Coconut source)
autocomplete_ = _coconut_partial(makeAttribute, "autocomplete")  #169 (line in Coconut source)
autofocus_ = makeAttribute("autofocus", "")  #170 (line in Coconut source)
autoplay_ = _coconut_partial(makeAttribute, "autoplay")  #171 (line in Coconut source)
challenge_ = _coconut_partial(makeAttribute, "challenge")  #172 (line in Coconut source)
charset_ = _coconut_partial(makeAttribute, "charset")  #173 (line in Coconut source)
checked_ = makeAttribute("checked", "")  #174 (line in Coconut source)
class_ = _coconut_partial(makeAttribute, "class")  #175 (line in Coconut source)
cols_ = _coconut_partial(makeAttribute, "cols")  #176 (line in Coconut source)
colspan_ = _coconut_partial(makeAttribute, "colspan")  #177 (line in Coconut source)
content_ = _coconut_partial(makeAttribute, "content")  #178 (line in Coconut source)
contenteditable_ = _coconut_partial(makeAttribute, "contenteditable")  #179 (line in Coconut source)
contextmenu_ = _coconut_partial(makeAttribute, "contextmenu")  #180 (line in Coconut source)
controls_ = _coconut_partial(makeAttribute, "controls")  #181 (line in Coconut source)
coords_ = _coconut_partial(makeAttribute, "coords")  #182 (line in Coconut source)
crossorigin_ = _coconut_partial(makeAttribute, "crossorigin")  #183 (line in Coconut source)
datetime_ = _coconut_partial(makeAttribute, "datetime")  #184 (line in Coconut source)
defer_ = _coconut_partial(makeAttribute, "defer")  #185 (line in Coconut source)
dir_ = _coconut_partial(makeAttribute, "dir")  #186 (line in Coconut source)
disabled_ = _coconut_partial(makeAttribute, "disabled")  #187 (line in Coconut source)
download_ = _coconut_partial(makeAttribute, "download")  #188 (line in Coconut source)
draggable_ = _coconut_partial(makeAttribute, "draggable")  #189 (line in Coconut source)
enctype_ = _coconut_partial(makeAttribute, "enctype")  #190 (line in Coconut source)
for_ = _coconut_partial(makeAttribute, "for")  #191 (line in Coconut source)
formaction_ = _coconut_partial(makeAttribute, "formaction")  #192 (line in Coconut source)
formenctype_ = _coconut_partial(makeAttribute, "formenctype")  #193 (line in Coconut source)
formmethod_ = _coconut_partial(makeAttribute, "formmethod")  #194 (line in Coconut source)
formnovalidate_ = _coconut_partial(makeAttribute, "formnovalidate")  #195 (line in Coconut source)
formtarget_ = _coconut_partial(makeAttribute, "formtarget")  #196 (line in Coconut source)
headers_ = _coconut_partial(makeAttribute, "headers")  #197 (line in Coconut source)
height_ = _coconut_partial(makeAttribute, "height")  #198 (line in Coconut source)
hidden_ = _coconut_partial(makeAttribute, "hidden")  #199 (line in Coconut source)
high_ = _coconut_partial(makeAttribute, "high")  #200 (line in Coconut source)
href_ = _coconut_partial(makeAttribute, "href")  #201 (line in Coconut source)
hreflang_ = _coconut_partial(makeAttribute, "hreflang")  #202 (line in Coconut source)
httpEquiv_ = _coconut_partial(makeAttribute, "http-equiv")  #203 (line in Coconut source)
icon_ = _coconut_partial(makeAttribute, "icon")  #204 (line in Coconut source)
id_ = _coconut_partial(makeAttribute, "id")  #205 (line in Coconut source)
integrity_ = _coconut_partial(makeAttribute, "integrity")  #206 (line in Coconut source)
ismap_ = _coconut_partial(makeAttribute, "ismap")  #207 (line in Coconut source)
item_ = _coconut_partial(makeAttribute, "item")  #208 (line in Coconut source)
itemprop_ = _coconut_partial(makeAttribute, "itemprop")  #209 (line in Coconut source)
keytype_ = _coconut_partial(makeAttribute, "keytype")  #210 (line in Coconut source)
lang_ = _coconut_partial(makeAttribute, "lang")  #211 (line in Coconut source)
list_ = _coconut_partial(makeAttribute, "list")  #212 (line in Coconut source)
loading_ = _coconut_partial(makeAttribute, "loading")  #213 (line in Coconut source)
loop_ = _coconut_partial(makeAttribute, "loop")  #214 (line in Coconut source)
low_ = _coconut_partial(makeAttribute, "low")  #215 (line in Coconut source)
manifest_ = _coconut_partial(makeAttribute, "manifest")  #216 (line in Coconut source)
max_ = _coconut_partial(makeAttribute, "max")  #217 (line in Coconut source)
maxlength_ = _coconut_partial(makeAttribute, "maxlength")  #218 (line in Coconut source)
media_ = _coconut_partial(makeAttribute, "media")  #219 (line in Coconut source)
method_ = _coconut_partial(makeAttribute, "method")  #220 (line in Coconut source)
min_ = _coconut_partial(makeAttribute, "min")  #221 (line in Coconut source)
minlength_ = _coconut_partial(makeAttribute, "minlength")  #222 (line in Coconut source)
multiple_ = _coconut_partial(makeAttribute, "multiple")  #223 (line in Coconut source)
name_ = _coconut_partial(makeAttribute, "name")  #224 (line in Coconut source)
novalidate_ = _coconut_partial(makeAttribute, "novalidate")  #225 (line in Coconut source)
onbeforeonload_ = _coconut_partial(makeAttribute, "onbeforeonload")  #226 (line in Coconut source)
onbeforeprint_ = _coconut_partial(makeAttribute, "onbeforeprint")  #227 (line in Coconut source)
onblur_ = _coconut_partial(makeAttribute, "onblur")  #228 (line in Coconut source)
oncanplay_ = _coconut_partial(makeAttribute, "oncanplay")  #229 (line in Coconut source)
oncanplaythrough_ = _coconut_partial(makeAttribute, "oncanplaythrough")  #230 (line in Coconut source)
onchange_ = _coconut_partial(makeAttribute, "onchange")  #231 (line in Coconut source)
onclick_ = _coconut_partial(makeAttribute, "onclick")  #232 (line in Coconut source)
oncontextmenu_ = _coconut_partial(makeAttribute, "oncontextmenu")  #233 (line in Coconut source)
ondblclick_ = _coconut_partial(makeAttribute, "ondblclick")  #234 (line in Coconut source)
ondrag_ = _coconut_partial(makeAttribute, "ondrag")  #235 (line in Coconut source)
ondragend_ = _coconut_partial(makeAttribute, "ondragend")  #236 (line in Coconut source)
ondragenter_ = _coconut_partial(makeAttribute, "ondragenter")  #237 (line in Coconut source)
ondragleave_ = _coconut_partial(makeAttribute, "ondragleave")  #238 (line in Coconut source)
ondragover_ = _coconut_partial(makeAttribute, "ondragover")  #239 (line in Coconut source)
ondragstart_ = _coconut_partial(makeAttribute, "ondragstart")  #240 (line in Coconut source)
ondrop_ = _coconut_partial(makeAttribute, "ondrop")  #241 (line in Coconut source)
ondurationchange_ = _coconut_partial(makeAttribute, "ondurationchange")  #242 (line in Coconut source)
onemptied_ = _coconut_partial(makeAttribute, "onemptied")  #243 (line in Coconut source)
onended_ = _coconut_partial(makeAttribute, "onended")  #244 (line in Coconut source)
onerror_ = _coconut_partial(makeAttribute, "onerror")  #245 (line in Coconut source)
onfocus_ = _coconut_partial(makeAttribute, "onfocus")  #246 (line in Coconut source)
onformchange_ = _coconut_partial(makeAttribute, "onformchange")  #247 (line in Coconut source)
onforminput_ = _coconut_partial(makeAttribute, "onforminput")  #248 (line in Coconut source)
onhaschange_ = _coconut_partial(makeAttribute, "onhaschange")  #249 (line in Coconut source)
oninput_ = _coconut_partial(makeAttribute, "oninput")  #250 (line in Coconut source)
oninvalid_ = _coconut_partial(makeAttribute, "oninvalid")  #251 (line in Coconut source)
onkeydown_ = _coconut_partial(makeAttribute, "onkeydown")  #252 (line in Coconut source)
onkeyup_ = _coconut_partial(makeAttribute, "onkeyup")  #253 (line in Coconut source)
onload_ = _coconut_partial(makeAttribute, "onload")  #254 (line in Coconut source)
onloadeddata_ = _coconut_partial(makeAttribute, "onloadeddata")  #255 (line in Coconut source)
onloadedmetadata_ = _coconut_partial(makeAttribute, "onloadedmetadata")  #256 (line in Coconut source)
onloadstart_ = _coconut_partial(makeAttribute, "onloadstart")  #257 (line in Coconut source)
onmessage_ = _coconut_partial(makeAttribute, "onmessage")  #258 (line in Coconut source)
onmousedown_ = _coconut_partial(makeAttribute, "onmousedown")  #259 (line in Coconut source)
onmousemove_ = _coconut_partial(makeAttribute, "onmousemove")  #260 (line in Coconut source)
onmouseout_ = _coconut_partial(makeAttribute, "onmouseout")  #261 (line in Coconut source)
onmouseover_ = _coconut_partial(makeAttribute, "onmouseover")  #262 (line in Coconut source)
onmouseup_ = _coconut_partial(makeAttribute, "onmouseup")  #263 (line in Coconut source)
onmousewheel_ = _coconut_partial(makeAttribute, "onmousewheel")  #264 (line in Coconut source)
ononline_ = _coconut_partial(makeAttribute, "ononline")  #265 (line in Coconut source)
onpagehide_ = _coconut_partial(makeAttribute, "onpagehide")  #266 (line in Coconut source)
onpageshow_ = _coconut_partial(makeAttribute, "onpageshow")  #267 (line in Coconut source)
onpause_ = _coconut_partial(makeAttribute, "onpause")  #268 (line in Coconut source)
onplay_ = _coconut_partial(makeAttribute, "onplay")  #269 (line in Coconut source)
onplaying_ = _coconut_partial(makeAttribute, "onplaying")  #270 (line in Coconut source)
onprogress_ = _coconut_partial(makeAttribute, "onprogress")  #271 (line in Coconut source)
onpropstate_ = _coconut_partial(makeAttribute, "onpropstate")  #272 (line in Coconut source)
onratechange_ = _coconut_partial(makeAttribute, "onratechange")  #273 (line in Coconut source)
onreadystatechange_ = _coconut_partial(makeAttribute, "onreadystatechange")  #274 (line in Coconut source)
onredo_ = _coconut_partial(makeAttribute, "onredo")  #275 (line in Coconut source)
onresize_ = _coconut_partial(makeAttribute, "onresize")  #276 (line in Coconut source)
onscroll_ = _coconut_partial(makeAttribute, "onscroll")  #277 (line in Coconut source)
onseeked_ = _coconut_partial(makeAttribute, "onseeked")  #278 (line in Coconut source)
onseeking_ = _coconut_partial(makeAttribute, "onseeking")  #279 (line in Coconut source)
onselect_ = _coconut_partial(makeAttribute, "onselect")  #280 (line in Coconut source)
onstalled_ = _coconut_partial(makeAttribute, "onstalled")  #281 (line in Coconut source)
onstorage_ = _coconut_partial(makeAttribute, "onstorage")  #282 (line in Coconut source)
onsubmit_ = _coconut_partial(makeAttribute, "onsubmit")  #283 (line in Coconut source)
onsuspend_ = _coconut_partial(makeAttribute, "onsuspend")  #284 (line in Coconut source)
ontimeupdate_ = _coconut_partial(makeAttribute, "ontimeupdate")  #285 (line in Coconut source)
onundo_ = _coconut_partial(makeAttribute, "onundo")  #286 (line in Coconut source)
onunload_ = _coconut_partial(makeAttribute, "onunload")  #287 (line in Coconut source)
onvolumechange_ = _coconut_partial(makeAttribute, "onvolumechange")  #288 (line in Coconut source)
onwaiting_ = _coconut_partial(makeAttribute, "onwaiting")  #289 (line in Coconut source)
open_ = _coconut_partial(makeAttribute, "open")  #290 (line in Coconut source)
optimum_ = _coconut_partial(makeAttribute, "optimum")  #291 (line in Coconut source)
pattern_ = _coconut_partial(makeAttribute, "pattern")  #292 (line in Coconut source)
ping_ = _coconut_partial(makeAttribute, "ping")  #293 (line in Coconut source)
placeholder_ = _coconut_partial(makeAttribute, "placeholder")  #294 (line in Coconut source)
poster_ = _coconut_partial(makeAttribute, "poster")  #295 (line in Coconut source)
preload_ = _coconut_partial(makeAttribute, "preload")  #296 (line in Coconut source)
pubdate_ = _coconut_partial(makeAttribute, "pubdate")  #297 (line in Coconut source)
radiogroup_ = _coconut_partial(makeAttribute, "radiogroup")  #298 (line in Coconut source)
readonly_ = _coconut_partial(makeAttribute, "readonly")  #299 (line in Coconut source)
rel_ = _coconut_partial(makeAttribute, "rel")  #300 (line in Coconut source)
required_ = _coconut_partial(makeAttribute, "required")  #301 (line in Coconut source)
reversed_ = _coconut_partial(makeAttribute, "reversed")  #302 (line in Coconut source)
role_ = _coconut_partial(makeAttribute, "role")  #303 (line in Coconut source)
rows_ = _coconut_partial(makeAttribute, "rows")  #304 (line in Coconut source)
rowspan_ = _coconut_partial(makeAttribute, "rowspan")  #305 (line in Coconut source)
sandbox_ = _coconut_partial(makeAttribute, "sandbox")  #306 (line in Coconut source)
scope_ = _coconut_partial(makeAttribute, "scope")  #307 (line in Coconut source)
scoped_ = _coconut_partial(makeAttribute, "scoped")  #308 (line in Coconut source)
seamless_ = _coconut_partial(makeAttribute, "seamless")  #309 (line in Coconut source)
selected_ = _coconut_partial(makeAttribute, "selected")  #310 (line in Coconut source)
shape_ = _coconut_partial(makeAttribute, "shape")  #311 (line in Coconut source)
size_ = _coconut_partial(makeAttribute, "size")  #312 (line in Coconut source)
sizes_ = _coconut_partial(makeAttribute, "sizes")  #313 (line in Coconut source)
spellcheck_ = _coconut_partial(makeAttribute, "spellcheck")  #314 (line in Coconut source)
src_ = _coconut_partial(makeAttribute, "src")  #315 (line in Coconut source)
srcdoc_ = _coconut_partial(makeAttribute, "srcdoc")  #316 (line in Coconut source)
start_ = _coconut_partial(makeAttribute, "start")  #317 (line in Coconut source)
step_ = _coconut_partial(makeAttribute, "step")  #318 (line in Coconut source)
subject_ = _coconut_partial(makeAttribute, "subject")  #319 (line in Coconut source)
tabindex_ = _coconut_partial(makeAttribute, "tabindex")  #320 (line in Coconut source)
target_ = _coconut_partial(makeAttribute, "target")  #321 (line in Coconut source)
type_ = _coconut_partial(makeAttribute, "type")  #322 (line in Coconut source)
usemap_ = _coconut_partial(makeAttribute, "usemap")  #323 (line in Coconut source)
value_ = _coconut_partial(makeAttribute, "value")  #324 (line in Coconut source)
width_ = _coconut_partial(makeAttribute, "width")  #325 (line in Coconut source)
wrap_ = _coconut_partial(makeAttribute, "wrap")  #326 (line in Coconut source)
xmlns_ = _coconut_partial(makeAttribute, "xmlns")  #327 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def classes_(names: _coconut.typing.Iterable[str]) -> Attribute:  #330 (line in Coconut source)
    """
    classes_ :: [Text] -> Attribute
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(class_)(" ".join(names))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(classes_)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def data_(name: str, value: str) -> Attribute:  #337 (line in Coconut source)
    """
    data_ :: Text -> Text -> Attribute
    -- data_("size", "3") is data-size="3"
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(makeAttribute)("data-" + name, value)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(data_)  #337 (line in Coconut source)


__all__ = ["doctype_", "doctypehtml_", "a_", "abbr_", "address_", "article_", "aside_", "audio_", "b_", "bdo_", "blockquote_", "body_", "button_", "canvas_", "caption_", "cite_", "code_", "colgroup_", "command_", "datalist_", "dd_", "del_", "details_", "dfn_", "div_", "dl_", "dt_", "em_", "fieldset_", "figcaption_", "figure_", "footer_", "form_", "h1_", "h2_", "h3_", "h4_", "h5_", "h6_", "head_", "header_", "hgroup_", "html_", "i_", "iframe_", "ins_", "kbd_", "label_", "legend_", "li_", "map_", "main_", "mark_", "menu_", "meter_", "nav_", "noscript_", "object_", "ol_", "optgroup_", "option_", "output_", "p_", "svg_", "pre_", "progress_", "q_", "rp_", "rt_", "ruby_", "samp_", "section_", "select_", "small_", "span_", "strong_", "sub_", "summary_", "sup_", "table_", "tbody_", "td_", "textarea_", "tfoot_", "th_", "template_", "thead_", "time_", "title_", "tr_", "ul_", "var_", "video_", "script_", "style_", "area_", "base_", "br_", "col_", "embed_", "hr_", "img_", "input_", "keygen_", "link_", "menuitem_", "meta_", "param_", "source_", "track_", "wbr_", "accept_", "acceptCharset_", "accesskey_", "action_", "alt_", "async_", "autocomplete_", "autofocus_", "autoplay_", "challenge_", "charset_", "checked_", "class_", "cols_", "colspan_", "content_", "contenteditable_", "contextmenu_", "controls_", "coords_", "crossorigin_", "datetime_", "defer_", "dir_", "disabled_", "download_", "draggable_", "enctype_", "for_", "formaction_", "formenctype_", "formmethod_", "formnovalidate_", "formtarget_", "headers_", "height_", "hidden_", "high_", "href_", "hreflang_", "httpEquiv_", "icon_", "id_", "integrity_", "ismap_", "item_", "itemprop_", "keytype_", "lang_", "list_", "loading_", "loop_", "low_", "manifest_", "max_", "maxlength_", "media_", "method_", "min_", "minlength_", "multiple_", "name_", "novalidate_", "onbeforeonload_", "onbeforeprint_", "onblur_", "oncanplay_", "oncanplaythrough_", "onchange_", "onclick_", "oncontextmenu_", "ondblclick_", "ondrag_", "ondragend_", "ondragenter_", "ondragleave_", "ondragover_", "ondragstart_", "ondrop_", "ondurationchange_", "onemptied_", "onended_", "onerror_", "onfocus_", "onformchange_", "onforminput_", "onhaschange_", "oninput_", "oninvalid_", "onkeydown_", "onkeyup_", "onload_", "onloadeddata_", "onloadedmetadata_", "onloadstart_", "onmessage_", "onmousedown_", "onmousemove_", "onmouseout_", "onmouseover_", "onmouseup_", "onmousewheel_", "ononline_", "onpagehide_", "onpageshow_", "onpause_", "onplay_", "onplaying_", "onprogress_", "onpropstate_", "onratechange_", "onreadystatechange_", "onredo_", "onresize_", "onscroll_", "onseeked_", "onseeking_", "onselect_", "onstalled_", "onstorage_", "onsubmit_", "onsuspend_", "ontimeupdate_", "onundo_", "onunload_", "onvolumechange_", "onwaiting_", "open_", "optimum_", "pattern_", "ping_", "placeholder_", "poster_", "preload_", "pubdate_", "radiogroup_", "readonly_", "rel_", "required_", "reversed_", "role_", "rows_", "rowspan_", "sandbox_", "scope_", "scoped_", "seamless_", "selected_", "shape_", "size_", "sizes_", "spellcheck_", "src_", "srcdoc_", "start_", "step_", "subject_", "tabindex_", "target_", "type_", "usemap_", "value_", "width_", "wrap_", "xmlns_", "classes_", "data_"]  #345 (line in Coconut source)
