#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9ab4e6cb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Text/Blaze/Html4/Strict/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Blaze.Html4.Strict (the blaze-html package): the elements of HTML 4.01 Strict, as
functions from what's inside them. See prelude.Text.Blaze for how to use them, and
prelude.Text.Blaze.Html4.Strict.Attributes for the attributes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
    '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN"\n'  #21 (line in Coconut source)
    + '    "http://www.w3.org/TR/html4/strict.dtd">\n')  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def docTypeHtml(*children: T.Any) -> Html:  #26 (line in Coconut source)
    """
    docTypeHtml :: Html -> Html
    -- html, with the docType before it
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(docType.__mappend__)(html(*children))  #31 (line in Coconut source)


# Elements (p :: Html -> Html):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(docTypeHtml)  #26 (line in Coconut source)


a = element("a")  #37 (line in Coconut source)
abbr = element("abbr")  #38 (line in Coconut source)
acronym = element("acronym")  #39 (line in Coconut source)
address = element("address")  #40 (line in Coconut source)
b = element("b")  #41 (line in Coconut source)
bdo = element("bdo")  #42 (line in Coconut source)
big = element("big")  #43 (line in Coconut source)
blockquote = element("blockquote")  #44 (line in Coconut source)
body = element("body")  #45 (line in Coconut source)
button = element("button")  #46 (line in Coconut source)
caption = element("caption")  #47 (line in Coconut source)
cite = element("cite")  #48 (line in Coconut source)
code = element("code")  #49 (line in Coconut source)
colgroup = element("colgroup")  #50 (line in Coconut source)
dd = element("dd")  #51 (line in Coconut source)
del_ = element("del")  #52 (line in Coconut source)
dfn = element("dfn")  #53 (line in Coconut source)
div = element("div")  #54 (line in Coconut source)
dl = element("dl")  #55 (line in Coconut source)
dt = element("dt")  #56 (line in Coconut source)
em = element("em")  #57 (line in Coconut source)
fieldset = element("fieldset")  #58 (line in Coconut source)
form = element("form")  #59 (line in Coconut source)
h1 = element("h1")  #60 (line in Coconut source)
h2 = element("h2")  #61 (line in Coconut source)
h3 = element("h3")  #62 (line in Coconut source)
h4 = element("h4")  #63 (line in Coconut source)
h5 = element("h5")  #64 (line in Coconut source)
h6 = element("h6")  #65 (line in Coconut source)
head = element("head")  #66 (line in Coconut source)
html = element("html")  #67 (line in Coconut source)
i = element("i")  #68 (line in Coconut source)
ins = element("ins")  #69 (line in Coconut source)
kbd = element("kbd")  #70 (line in Coconut source)
label = element("label")  #71 (line in Coconut source)
legend = element("legend")  #72 (line in Coconut source)
li = element("li")  #73 (line in Coconut source)
map = element("map")  #74 (line in Coconut source)
noscript = element("noscript")  #75 (line in Coconut source)
object = element("object")  #76 (line in Coconut source)
ol = element("ol")  #77 (line in Coconut source)
optgroup = element("optgroup")  #78 (line in Coconut source)
option = element("option")  #79 (line in Coconut source)
p = element("p")  #80 (line in Coconut source)
pre = element("pre")  #81 (line in Coconut source)
q = element("q")  #82 (line in Coconut source)
samp = element("samp")  #83 (line in Coconut source)
script = external_element("script")  #84 (line in Coconut source)
select = element("select")  #85 (line in Coconut source)
small = element("small")  #86 (line in Coconut source)
span = element("span")  #87 (line in Coconut source)
strong = element("strong")  #88 (line in Coconut source)
style = external_element("style")  #89 (line in Coconut source)
sub = element("sub")  #90 (line in Coconut source)
sup = element("sup")  #91 (line in Coconut source)
table = element("table")  #92 (line in Coconut source)
tbody = element("tbody")  #93 (line in Coconut source)
td = element("td")  #94 (line in Coconut source)
textarea = element("textarea")  #95 (line in Coconut source)
tfoot = element("tfoot")  #96 (line in Coconut source)
th = element("th")  #97 (line in Coconut source)
thead = element("thead")  #98 (line in Coconut source)
title = element("title")  #99 (line in Coconut source)
tr = element("tr")  #100 (line in Coconut source)
tt = element("tt")  #101 (line in Coconut source)
ul = element("ul")  #102 (line in Coconut source)
var = element("var")  #103 (line in Coconut source)


# Elements with nothing in them (br :: Html):


area = leaf("area", False)  #109 (line in Coconut source)
br = leaf("br", False)  #110 (line in Coconut source)
col = leaf("col", False)  #111 (line in Coconut source)
hr = leaf("hr", False)  #112 (line in Coconut source)
img = leaf("img", False)  #113 (line in Coconut source)
input = leaf("input", False)  #114 (line in Coconut source)
link = leaf("link", False)  #115 (line in Coconut source)
meta = leaf("meta", False)  #116 (line in Coconut source)
param = leaf("param", False)  #117 (line in Coconut source)


__all__ = [  #120 (line in Coconut source)
    "docType",  #121 (line in Coconut source)
    "docTypeHtml",  #122 (line in Coconut source)
    "a",  #123 (line in Coconut source)
    "abbr",  #124 (line in Coconut source)
    "acronym",  #125 (line in Coconut source)
    "address",  #126 (line in Coconut source)
    "b",  #127 (line in Coconut source)
    "bdo",  #128 (line in Coconut source)
    "big",  #129 (line in Coconut source)
    "blockquote",  #130 (line in Coconut source)
    "body",  #131 (line in Coconut source)
    "button",  #132 (line in Coconut source)
    "caption",  #133 (line in Coconut source)
    "cite",  #134 (line in Coconut source)
    "code",  #135 (line in Coconut source)
    "colgroup",  #136 (line in Coconut source)
    "dd",  #137 (line in Coconut source)
    "del_",  #138 (line in Coconut source)
    "dfn",  #139 (line in Coconut source)
    "div",  #140 (line in Coconut source)
    "dl",  #141 (line in Coconut source)
    "dt",  #142 (line in Coconut source)
    "em",  #143 (line in Coconut source)
    "fieldset",  #144 (line in Coconut source)
    "form",  #145 (line in Coconut source)
    "h1",  #146 (line in Coconut source)
    "h2",  #147 (line in Coconut source)
    "h3",  #148 (line in Coconut source)
    "h4",  #149 (line in Coconut source)
    "h5",  #150 (line in Coconut source)
    "h6",  #151 (line in Coconut source)
    "head",  #152 (line in Coconut source)
    "html",  #153 (line in Coconut source)
    "i",  #154 (line in Coconut source)
    "ins",  #155 (line in Coconut source)
    "kbd",  #156 (line in Coconut source)
    "label",  #157 (line in Coconut source)
    "legend",  #158 (line in Coconut source)
    "li",  #159 (line in Coconut source)
    "map",  #160 (line in Coconut source)
    "noscript",  #161 (line in Coconut source)
    "object",  #162 (line in Coconut source)
    "ol",  #163 (line in Coconut source)
    "optgroup",  #164 (line in Coconut source)
    "option",  #165 (line in Coconut source)
    "p",  #166 (line in Coconut source)
    "pre",  #167 (line in Coconut source)
    "q",  #168 (line in Coconut source)
    "samp",  #169 (line in Coconut source)
    "script",  #170 (line in Coconut source)
    "select",  #171 (line in Coconut source)
    "small",  #172 (line in Coconut source)
    "span",  #173 (line in Coconut source)
    "strong",  #174 (line in Coconut source)
    "style",  #175 (line in Coconut source)
    "sub",  #176 (line in Coconut source)
    "sup",  #177 (line in Coconut source)
    "table",  #178 (line in Coconut source)
    "tbody",  #179 (line in Coconut source)
    "td",  #180 (line in Coconut source)
    "textarea",  #181 (line in Coconut source)
    "tfoot",  #182 (line in Coconut source)
    "th",  #183 (line in Coconut source)
    "thead",  #184 (line in Coconut source)
    "title",  #185 (line in Coconut source)
    "tr",  #186 (line in Coconut source)
    "tt",  #187 (line in Coconut source)
    "ul",  #188 (line in Coconut source)
    "var",  #189 (line in Coconut source)
    "area",  #190 (line in Coconut source)
    "br",  #191 (line in Coconut source)
    "col",  #192 (line in Coconut source)
    "hr",  #193 (line in Coconut source)
    "img",  #194 (line in Coconut source)
    "input",  #195 (line in Coconut source)
    "link",  #196 (line in Coconut source)
    "meta",  #197 (line in Coconut source)
    "param"]  #198 (line in Coconut source)
__all__.extend(_Html.__all__)  # NOQA (re-exported; pyright reads this form)  #200 (line in Coconut source)
