#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x21d09127

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Text/Blaze/Html4/Strict/Attributes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Blaze.Html4.Strict.Attributes (the blaze-html package): the attributes of
HTML 4.01 Strict, as functions from their values, which are anything that
prelude.Text.Blaze's toValue takes: class_("note"), colspan(2).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from prelude.Text.Blaze.Internal import attribute_  #7 (line in Coconut source)


abbr = attribute_("abbr")  #10 (line in Coconut source)
accept = attribute_("accept")  #11 (line in Coconut source)
accesskey = attribute_("accesskey")  #12 (line in Coconut source)
action = attribute_("action")  #13 (line in Coconut source)
align = attribute_("align")  #14 (line in Coconut source)
alt = attribute_("alt")  #15 (line in Coconut source)
archive = attribute_("archive")  #16 (line in Coconut source)
axis = attribute_("axis")  #17 (line in Coconut source)
border = attribute_("border")  #18 (line in Coconut source)
cellpadding = attribute_("cellpadding")  #19 (line in Coconut source)
cellspacing = attribute_("cellspacing")  #20 (line in Coconut source)
char = attribute_("char")  #21 (line in Coconut source)
charoff = attribute_("charoff")  #22 (line in Coconut source)
charset = attribute_("charset")  #23 (line in Coconut source)
checked = attribute_("checked")  #24 (line in Coconut source)
cite = attribute_("cite")  #25 (line in Coconut source)
class_ = attribute_("class")  #26 (line in Coconut source)
classid = attribute_("classid")  #27 (line in Coconut source)
codebase = attribute_("codebase")  #28 (line in Coconut source)
codetype = attribute_("codetype")  #29 (line in Coconut source)
cols = attribute_("cols")  #30 (line in Coconut source)
colspan = attribute_("colspan")  #31 (line in Coconut source)
content = attribute_("content")  #32 (line in Coconut source)
coords = attribute_("coords")  #33 (line in Coconut source)
data_ = attribute_("data")  #34 (line in Coconut source)
datetime = attribute_("datetime")  #35 (line in Coconut source)
declare = attribute_("declare")  #36 (line in Coconut source)
defer = attribute_("defer")  #37 (line in Coconut source)
dir = attribute_("dir")  #38 (line in Coconut source)
disabled = attribute_("disabled")  #39 (line in Coconut source)
enctype = attribute_("enctype")  #40 (line in Coconut source)
for_ = attribute_("for")  #41 (line in Coconut source)
frame = attribute_("frame")  #42 (line in Coconut source)
headers = attribute_("headers")  #43 (line in Coconut source)
height = attribute_("height")  #44 (line in Coconut source)
href = attribute_("href")  #45 (line in Coconut source)
hreflang = attribute_("hreflang")  #46 (line in Coconut source)
httpEquiv = attribute_("http-equiv")  #47 (line in Coconut source)
id = attribute_("id")  #48 (line in Coconut source)
label = attribute_("label")  #49 (line in Coconut source)
lang = attribute_("lang")  #50 (line in Coconut source)
maxlength = attribute_("maxlength")  #51 (line in Coconut source)
media = attribute_("media")  #52 (line in Coconut source)
method = attribute_("method")  #53 (line in Coconut source)
multiple = attribute_("multiple")  #54 (line in Coconut source)
name = attribute_("name")  #55 (line in Coconut source)
nohref = attribute_("nohref")  #56 (line in Coconut source)
onabort = attribute_("onabort")  #57 (line in Coconut source)
onblur = attribute_("onblur")  #58 (line in Coconut source)
onchange = attribute_("onchange")  #59 (line in Coconut source)
onclick = attribute_("onclick")  #60 (line in Coconut source)
ondblclick = attribute_("ondblclick")  #61 (line in Coconut source)
onfocus = attribute_("onfocus")  #62 (line in Coconut source)
onkeydown = attribute_("onkeydown")  #63 (line in Coconut source)
onkeypress = attribute_("onkeypress")  #64 (line in Coconut source)
onkeyup = attribute_("onkeyup")  #65 (line in Coconut source)
onload = attribute_("onload")  #66 (line in Coconut source)
onmousedown = attribute_("onmousedown")  #67 (line in Coconut source)
onmousemove = attribute_("onmousemove")  #68 (line in Coconut source)
onmouseout = attribute_("onmouseout")  #69 (line in Coconut source)
onmouseover = attribute_("onmouseover")  #70 (line in Coconut source)
onmouseup = attribute_("onmouseup")  #71 (line in Coconut source)
onreset = attribute_("onreset")  #72 (line in Coconut source)
onselect = attribute_("onselect")  #73 (line in Coconut source)
onsubmit = attribute_("onsubmit")  #74 (line in Coconut source)
onunload = attribute_("onunload")  #75 (line in Coconut source)
profile = attribute_("profile")  #76 (line in Coconut source)
readonly = attribute_("readonly")  #77 (line in Coconut source)
rel = attribute_("rel")  #78 (line in Coconut source)
rev = attribute_("rev")  #79 (line in Coconut source)
rows = attribute_("rows")  #80 (line in Coconut source)
rowspan = attribute_("rowspan")  #81 (line in Coconut source)
rules = attribute_("rules")  #82 (line in Coconut source)
scheme = attribute_("scheme")  #83 (line in Coconut source)
scope = attribute_("scope")  #84 (line in Coconut source)
selected = attribute_("selected")  #85 (line in Coconut source)
shape = attribute_("shape")  #86 (line in Coconut source)
size = attribute_("size")  #87 (line in Coconut source)
span = attribute_("span")  #88 (line in Coconut source)
src = attribute_("src")  #89 (line in Coconut source)
standby = attribute_("standby")  #90 (line in Coconut source)
style = attribute_("style")  #91 (line in Coconut source)
summary = attribute_("summary")  #92 (line in Coconut source)
tabindex = attribute_("tabindex")  #93 (line in Coconut source)
title = attribute_("title")  #94 (line in Coconut source)
type_ = attribute_("type")  #95 (line in Coconut source)
usemap = attribute_("usemap")  #96 (line in Coconut source)
valign = attribute_("valign")  #97 (line in Coconut source)
value = attribute_("value")  #98 (line in Coconut source)
valuetype = attribute_("valuetype")  #99 (line in Coconut source)
width = attribute_("width")  #100 (line in Coconut source)


__all__ = [  #103 (line in Coconut source)
    "abbr",  #104 (line in Coconut source)
    "accept",  #105 (line in Coconut source)
    "accesskey",  #106 (line in Coconut source)
    "action",  #107 (line in Coconut source)
    "align",  #108 (line in Coconut source)
    "alt",  #109 (line in Coconut source)
    "archive",  #110 (line in Coconut source)
    "axis",  #111 (line in Coconut source)
    "border",  #112 (line in Coconut source)
    "cellpadding",  #113 (line in Coconut source)
    "cellspacing",  #114 (line in Coconut source)
    "char",  #115 (line in Coconut source)
    "charoff",  #116 (line in Coconut source)
    "charset",  #117 (line in Coconut source)
    "checked",  #118 (line in Coconut source)
    "cite",  #119 (line in Coconut source)
    "class_",  #120 (line in Coconut source)
    "classid",  #121 (line in Coconut source)
    "codebase",  #122 (line in Coconut source)
    "codetype",  #123 (line in Coconut source)
    "cols",  #124 (line in Coconut source)
    "colspan",  #125 (line in Coconut source)
    "content",  #126 (line in Coconut source)
    "coords",  #127 (line in Coconut source)
    "data_",  #128 (line in Coconut source)
    "datetime",  #129 (line in Coconut source)
    "declare",  #130 (line in Coconut source)
    "defer",  #131 (line in Coconut source)
    "dir",  #132 (line in Coconut source)
    "disabled",  #133 (line in Coconut source)
    "enctype",  #134 (line in Coconut source)
    "for_",  #135 (line in Coconut source)
    "frame",  #136 (line in Coconut source)
    "headers",  #137 (line in Coconut source)
    "height",  #138 (line in Coconut source)
    "href",  #139 (line in Coconut source)
    "hreflang",  #140 (line in Coconut source)
    "httpEquiv",  #141 (line in Coconut source)
    "id",  #142 (line in Coconut source)
    "label",  #143 (line in Coconut source)
    "lang",  #144 (line in Coconut source)
    "maxlength",  #145 (line in Coconut source)
    "media",  #146 (line in Coconut source)
    "method",  #147 (line in Coconut source)
    "multiple",  #148 (line in Coconut source)
    "name",  #149 (line in Coconut source)
    "nohref",  #150 (line in Coconut source)
    "onabort",  #151 (line in Coconut source)
    "onblur",  #152 (line in Coconut source)
    "onchange",  #153 (line in Coconut source)
    "onclick",  #154 (line in Coconut source)
    "ondblclick",  #155 (line in Coconut source)
    "onfocus",  #156 (line in Coconut source)
    "onkeydown",  #157 (line in Coconut source)
    "onkeypress",  #158 (line in Coconut source)
    "onkeyup",  #159 (line in Coconut source)
    "onload",  #160 (line in Coconut source)
    "onmousedown",  #161 (line in Coconut source)
    "onmousemove",  #162 (line in Coconut source)
    "onmouseout",  #163 (line in Coconut source)
    "onmouseover",  #164 (line in Coconut source)
    "onmouseup",  #165 (line in Coconut source)
    "onreset",  #166 (line in Coconut source)
    "onselect",  #167 (line in Coconut source)
    "onsubmit",  #168 (line in Coconut source)
    "onunload",  #169 (line in Coconut source)
    "profile",  #170 (line in Coconut source)
    "readonly",  #171 (line in Coconut source)
    "rel",  #172 (line in Coconut source)
    "rev",  #173 (line in Coconut source)
    "rows",  #174 (line in Coconut source)
    "rowspan",  #175 (line in Coconut source)
    "rules",  #176 (line in Coconut source)
    "scheme",  #177 (line in Coconut source)
    "scope",  #178 (line in Coconut source)
    "selected",  #179 (line in Coconut source)
    "shape",  #180 (line in Coconut source)
    "size",  #181 (line in Coconut source)
    "span",  #182 (line in Coconut source)
    "src",  #183 (line in Coconut source)
    "standby",  #184 (line in Coconut source)
    "style",  #185 (line in Coconut source)
    "summary",  #186 (line in Coconut source)
    "tabindex",  #187 (line in Coconut source)
    "title",  #188 (line in Coconut source)
    "type_",  #189 (line in Coconut source)
    "usemap",  #190 (line in Coconut source)
    "valign",  #191 (line in Coconut source)
    "value",  #192 (line in Coconut source)
    "valuetype",  #193 (line in Coconut source)
    "width"]  #194 (line in Coconut source)
