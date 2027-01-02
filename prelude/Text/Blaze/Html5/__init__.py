#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd019be8e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/Blaze/Html5/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Blaze.Html5 (the blaze-html package): the elements of HTML 5, as
functions from what's inside them. See prelude.Text.Blaze for how to use them, and
prelude.Text.Blaze.Html5.Attributes for the attributes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

import prelude.Text.Blaze.Html as _Html  #9 (line in Coconut source)
from prelude.Text.Blaze.Internal import preEscapedText  #10 (line in Coconut source)
from prelude.Text.Blaze.Internal import element  #10 (line in Coconut source)
from prelude.Text.Blaze.Internal import external_element  #10 (line in Coconut source)
from prelude.Text.Blaze.Internal import leaf  #10 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Blaze.Html")  # type: ignore  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import *  # type: ignore  # NOQA (re-exported)  #16 (line in Coconut source)
_coconut_star_import_0.finish()  # type: ignore  # NOQA (re-exported)  #16 (line in Coconut source)


#: docType :: Html
docType: Html = preEscapedText(  #20 (line in Coconut source)
    "<!DOCTYPE HTML>\n")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def docTypeHtml(*children: T.Any) -> Html:  #25 (line in Coconut source)
    """
    docTypeHtml :: Html -> Html
    -- html, with the docType before it
    """  #29 (line in Coconut source)
    return _coconut_tail_call_of(docType.__mappend__)(html(*children))  #30 (line in Coconut source)


# Elements (p :: Html -> Html):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docTypeHtml)  #25 (line in Coconut source)


a = element("a")  #36 (line in Coconut source)
abbr = element("abbr")  #37 (line in Coconut source)
address = element("address")  #38 (line in Coconut source)
article = element("article")  #39 (line in Coconut source)
aside = element("aside")  #40 (line in Coconut source)
audio = element("audio")  #41 (line in Coconut source)
b = element("b")  #42 (line in Coconut source)
bdi = element("bdi")  #43 (line in Coconut source)
bdo = element("bdo")  #44 (line in Coconut source)
blockquote = element("blockquote")  #45 (line in Coconut source)
body = element("body")  #46 (line in Coconut source)
button = element("button")  #47 (line in Coconut source)
canvas = element("canvas")  #48 (line in Coconut source)
caption = element("caption")  #49 (line in Coconut source)
cite = element("cite")  #50 (line in Coconut source)
code = element("code")  #51 (line in Coconut source)
colgroup = element("colgroup")  #52 (line in Coconut source)
command = element("command")  #53 (line in Coconut source)
data_ = element("data")  #54 (line in Coconut source)
datalist = element("datalist")  #55 (line in Coconut source)
dd = element("dd")  #56 (line in Coconut source)
del_ = element("del")  #57 (line in Coconut source)
details = element("details")  #58 (line in Coconut source)
dfn = element("dfn")  #59 (line in Coconut source)
dialog = element("dialog")  #60 (line in Coconut source)
div = element("div")  #61 (line in Coconut source)
dl = element("dl")  #62 (line in Coconut source)
dt = element("dt")  #63 (line in Coconut source)
em = element("em")  #64 (line in Coconut source)
fieldset = element("fieldset")  #65 (line in Coconut source)
figcaption = element("figcaption")  #66 (line in Coconut source)
figure = element("figure")  #67 (line in Coconut source)
footer = element("footer")  #68 (line in Coconut source)
form = element("form")  #69 (line in Coconut source)
h1 = element("h1")  #70 (line in Coconut source)
h2 = element("h2")  #71 (line in Coconut source)
h3 = element("h3")  #72 (line in Coconut source)
h4 = element("h4")  #73 (line in Coconut source)
h5 = element("h5")  #74 (line in Coconut source)
h6 = element("h6")  #75 (line in Coconut source)
head = element("head")  #76 (line in Coconut source)
header = element("header")  #77 (line in Coconut source)
hgroup = element("hgroup")  #78 (line in Coconut source)
html = element("html")  #79 (line in Coconut source)
i = element("i")  #80 (line in Coconut source)
iframe = element("iframe")  #81 (line in Coconut source)
ins = element("ins")  #82 (line in Coconut source)
kbd = element("kbd")  #83 (line in Coconut source)
label = element("label")  #84 (line in Coconut source)
legend = element("legend")  #85 (line in Coconut source)
li = element("li")  #86 (line in Coconut source)
main = element("main")  #87 (line in Coconut source)
map = element("map")  #88 (line in Coconut source)
mark = element("mark")  #89 (line in Coconut source)
menu = element("menu")  #90 (line in Coconut source)
meter = element("meter")  #91 (line in Coconut source)
nav = element("nav")  #92 (line in Coconut source)
noscript = element("noscript")  #93 (line in Coconut source)
object = element("object")  #94 (line in Coconut source)
ol = element("ol")  #95 (line in Coconut source)
optgroup = element("optgroup")  #96 (line in Coconut source)
option = element("option")  #97 (line in Coconut source)
output = element("output")  #98 (line in Coconut source)
p = element("p")  #99 (line in Coconut source)
picture = element("picture")  #100 (line in Coconut source)
pre = element("pre")  #101 (line in Coconut source)
progress = element("progress")  #102 (line in Coconut source)
q = element("q")  #103 (line in Coconut source)
rp = element("rp")  #104 (line in Coconut source)
rt = element("rt")  #105 (line in Coconut source)
ruby = element("ruby")  #106 (line in Coconut source)
s = element("s")  #107 (line in Coconut source)
samp = element("samp")  #108 (line in Coconut source)
script = external_element("script")  #109 (line in Coconut source)
search = element("search")  #110 (line in Coconut source)
section = element("section")  #111 (line in Coconut source)
select = element("select")  #112 (line in Coconut source)
slot = element("slot")  #113 (line in Coconut source)
small = element("small")  #114 (line in Coconut source)
span = element("span")  #115 (line in Coconut source)
strong = element("strong")  #116 (line in Coconut source)
style = external_element("style")  #117 (line in Coconut source)
sub = element("sub")  #118 (line in Coconut source)
summary = element("summary")  #119 (line in Coconut source)
sup = element("sup")  #120 (line in Coconut source)
table = element("table")  #121 (line in Coconut source)
tbody = element("tbody")  #122 (line in Coconut source)
td = element("td")  #123 (line in Coconut source)
template = element("template")  #124 (line in Coconut source)
textarea = element("textarea")  #125 (line in Coconut source)
tfoot = element("tfoot")  #126 (line in Coconut source)
th = element("th")  #127 (line in Coconut source)
thead = element("thead")  #128 (line in Coconut source)
time = element("time")  #129 (line in Coconut source)
title = element("title")  #130 (line in Coconut source)
tr = element("tr")  #131 (line in Coconut source)
u = element("u")  #132 (line in Coconut source)
ul = element("ul")  #133 (line in Coconut source)
var = element("var")  #134 (line in Coconut source)
video = element("video")  #135 (line in Coconut source)


# Elements with nothing in them (br :: Html):


area = leaf("area", False)  #141 (line in Coconut source)
base = leaf("base", False)  #142 (line in Coconut source)
br = leaf("br", False)  #143 (line in Coconut source)
col = leaf("col", False)  #144 (line in Coconut source)
embed = leaf("embed", False)  #145 (line in Coconut source)
hr = leaf("hr", False)  #146 (line in Coconut source)
img = leaf("img", False)  #147 (line in Coconut source)
input = leaf("input", False)  #148 (line in Coconut source)
keygen = leaf("keygen", False)  #149 (line in Coconut source)
link = leaf("link", False)  #150 (line in Coconut source)
menuitem = leaf("menuitem", False)  #151 (line in Coconut source)
meta = leaf("meta", False)  #152 (line in Coconut source)
param = leaf("param", False)  #153 (line in Coconut source)
source = leaf("source", False)  #154 (line in Coconut source)
track = leaf("track", False)  #155 (line in Coconut source)
wbr = leaf("wbr", False)  #156 (line in Coconut source)


__all__ = [  #159 (line in Coconut source)
    "docType",  #160 (line in Coconut source)
    "docTypeHtml",  #161 (line in Coconut source)
    "a",  #162 (line in Coconut source)
    "abbr",  #163 (line in Coconut source)
    "address",  #164 (line in Coconut source)
    "article",  #165 (line in Coconut source)
    "aside",  #166 (line in Coconut source)
    "audio",  #167 (line in Coconut source)
    "b",  #168 (line in Coconut source)
    "bdi",  #169 (line in Coconut source)
    "bdo",  #170 (line in Coconut source)
    "blockquote",  #171 (line in Coconut source)
    "body",  #172 (line in Coconut source)
    "button",  #173 (line in Coconut source)
    "canvas",  #174 (line in Coconut source)
    "caption",  #175 (line in Coconut source)
    "cite",  #176 (line in Coconut source)
    "code",  #177 (line in Coconut source)
    "colgroup",  #178 (line in Coconut source)
    "command",  #179 (line in Coconut source)
    "data_",  #180 (line in Coconut source)
    "datalist",  #181 (line in Coconut source)
    "dd",  #182 (line in Coconut source)
    "del_",  #183 (line in Coconut source)
    "details",  #184 (line in Coconut source)
    "dfn",  #185 (line in Coconut source)
    "dialog",  #186 (line in Coconut source)
    "div",  #187 (line in Coconut source)
    "dl",  #188 (line in Coconut source)
    "dt",  #189 (line in Coconut source)
    "em",  #190 (line in Coconut source)
    "fieldset",  #191 (line in Coconut source)
    "figcaption",  #192 (line in Coconut source)
    "figure",  #193 (line in Coconut source)
    "footer",  #194 (line in Coconut source)
    "form",  #195 (line in Coconut source)
    "h1",  #196 (line in Coconut source)
    "h2",  #197 (line in Coconut source)
    "h3",  #198 (line in Coconut source)
    "h4",  #199 (line in Coconut source)
    "h5",  #200 (line in Coconut source)
    "h6",  #201 (line in Coconut source)
    "head",  #202 (line in Coconut source)
    "header",  #203 (line in Coconut source)
    "hgroup",  #204 (line in Coconut source)
    "html",  #205 (line in Coconut source)
    "i",  #206 (line in Coconut source)
    "iframe",  #207 (line in Coconut source)
    "ins",  #208 (line in Coconut source)
    "kbd",  #209 (line in Coconut source)
    "label",  #210 (line in Coconut source)
    "legend",  #211 (line in Coconut source)
    "li",  #212 (line in Coconut source)
    "main",  #213 (line in Coconut source)
    "map",  #214 (line in Coconut source)
    "mark",  #215 (line in Coconut source)
    "menu",  #216 (line in Coconut source)
    "meter",  #217 (line in Coconut source)
    "nav",  #218 (line in Coconut source)
    "noscript",  #219 (line in Coconut source)
    "object",  #220 (line in Coconut source)
    "ol",  #221 (line in Coconut source)
    "optgroup",  #222 (line in Coconut source)
    "option",  #223 (line in Coconut source)
    "output",  #224 (line in Coconut source)
    "p",  #225 (line in Coconut source)
    "picture",  #226 (line in Coconut source)
    "pre",  #227 (line in Coconut source)
    "progress",  #228 (line in Coconut source)
    "q",  #229 (line in Coconut source)
    "rp",  #230 (line in Coconut source)
    "rt",  #231 (line in Coconut source)
    "ruby",  #232 (line in Coconut source)
    "s",  #233 (line in Coconut source)
    "samp",  #234 (line in Coconut source)
    "script",  #235 (line in Coconut source)
    "search",  #236 (line in Coconut source)
    "section",  #237 (line in Coconut source)
    "select",  #238 (line in Coconut source)
    "slot",  #239 (line in Coconut source)
    "small",  #240 (line in Coconut source)
    "span",  #241 (line in Coconut source)
    "strong",  #242 (line in Coconut source)
    "style",  #243 (line in Coconut source)
    "sub",  #244 (line in Coconut source)
    "summary",  #245 (line in Coconut source)
    "sup",  #246 (line in Coconut source)
    "table",  #247 (line in Coconut source)
    "tbody",  #248 (line in Coconut source)
    "td",  #249 (line in Coconut source)
    "template",  #250 (line in Coconut source)
    "textarea",  #251 (line in Coconut source)
    "tfoot",  #252 (line in Coconut source)
    "th",  #253 (line in Coconut source)
    "thead",  #254 (line in Coconut source)
    "time",  #255 (line in Coconut source)
    "title",  #256 (line in Coconut source)
    "tr",  #257 (line in Coconut source)
    "u",  #258 (line in Coconut source)
    "ul",  #259 (line in Coconut source)
    "var",  #260 (line in Coconut source)
    "video",  #261 (line in Coconut source)
    "area",  #262 (line in Coconut source)
    "base",  #263 (line in Coconut source)
    "br",  #264 (line in Coconut source)
    "col",  #265 (line in Coconut source)
    "embed",  #266 (line in Coconut source)
    "hr",  #267 (line in Coconut source)
    "img",  #268 (line in Coconut source)
    "input",  #269 (line in Coconut source)
    "keygen",  #270 (line in Coconut source)
    "link",  #271 (line in Coconut source)
    "menuitem",  #272 (line in Coconut source)
    "meta",  #273 (line in Coconut source)
    "param",  #274 (line in Coconut source)
    "source",  #275 (line in Coconut source)
    "track",  #276 (line in Coconut source)
    "wbr"]  #277 (line in Coconut source)
__all__.extend(_Html.__all__)  # NOQA (re-exported; pyright reads this form)  #279 (line in Coconut source)
