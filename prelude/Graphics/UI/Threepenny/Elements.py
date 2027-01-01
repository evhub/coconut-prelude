#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4f3a8cd

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/Elements.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny.Elements (the threepenny-gui package): an action for
each kind of HTML element, which makes a new one each time that it's done.

    UI.div |> set$(text, "Hello!")
    UI.ul +> [UI.li +> [string("one")], UI.li +> [string("two")]]
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import attr  #10 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import element  #10 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import getHead  #10 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import _coconut_op_U2b_U3e  #10 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import set  #10 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Element  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import mkElement  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import UI  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Window  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def addStyleSheet(window: Window, filename: str) -> UI[Unit]:  #16 (line in Coconut source)
    """
    addStyleSheet :: Window -> FilePath -> UI ()
    -- use a file in the folder css of the folder that's served at /static
    """  #20 (line in Coconut source)
    return _coconut_tail_call_of(((set)(attr("href"), "/static/css/" + filename,  #21 (line in Coconut source)
        (set)(attr("type"), "text/css",  #24 (line in Coconut source)
        (set)(attr("rel"), "stylesheet",  #23 (line in Coconut source)
        mkElement("link"))))  #22 (line in Coconut source)
        ).__bind__(lambda link: (_coconut_op_U2b_U3e)(getHead(window), [element(link),])).__fmap__)(const(()))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addStyleSheet)  #16 (line in Coconut source)


address: UI[Element] = mkElement("address")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)
anchor: UI[Element] = mkElement("a")  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)
a = anchor  #31 (line in Coconut source)
applet: UI[Element] = mkElement("applet")  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
area: UI[Element] = mkElement("area")  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
audio: UI[Element] = mkElement("audio")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
basefont: UI[Element] = mkElement("basefont")  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
big: UI[Element] = mkElement("big")  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
blockquote: UI[Element] = mkElement("blockquote")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
body: UI[Element] = mkElement("body")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
bold: UI[Element] = mkElement("b")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
br: UI[Element] = mkElement("br")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
button: UI[Element] = mkElement("button")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
canvas: UI[Element] = mkElement("canvas")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
caption: UI[Element] = mkElement("caption")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
center: UI[Element] = mkElement("center")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
cite: UI[Element] = mkElement("cite")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
code: UI[Element] = mkElement("code")  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
ddef: UI[Element] = mkElement("dd")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
define: UI[Element] = mkElement("dfn")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
div: UI[Element] = mkElement("div")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
new = div  #50 (line in Coconut source)
dlist: UI[Element] = mkElement("dl")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
dterm: UI[Element] = mkElement("dt")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
emphasize: UI[Element] = mkElement("em")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
fieldset: UI[Element] = mkElement("fieldset")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
font: UI[Element] = mkElement("font")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
form: UI[Element] = mkElement("form")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
frame: UI[Element] = mkElement("frame")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
frameset: UI[Element] = mkElement("frameset")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
h1: UI[Element] = mkElement("h1")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
h2: UI[Element] = mkElement("h2")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
h3: UI[Element] = mkElement("h3")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
h4: UI[Element] = mkElement("h4")  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
h5: UI[Element] = mkElement("h5")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
h6: UI[Element] = mkElement("h6")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
header: UI[Element] = mkElement("head")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
hr: UI[Element] = mkElement("hr")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
image: UI[Element] = mkElement("img")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
img = image  #68 (line in Coconut source)
input: UI[Element] = mkElement("input")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
italics: UI[Element] = mkElement("i")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
keyboard: UI[Element] = mkElement("kbd")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
label: UI[Element] = mkElement("label")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
legend: UI[Element] = mkElement("legend")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
li: UI[Element] = mkElement("li")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
link: UI[Element] = mkElement("link")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
map: UI[Element] = mkElement("map")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
meta: UI[Element] = mkElement("meta")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
noframes: UI[Element] = mkElement("noframes")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
olist: UI[Element] = mkElement("ol")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
option: UI[Element] = mkElement("option")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
p: UI[Element] = mkElement("p")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
paragraph: UI[Element] = mkElement("p")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
param: UI[Element] = mkElement("param")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
pre: UI[Element] = mkElement("pre")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
sample: UI[Element] = mkElement("samp")  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
select: UI[Element] = mkElement("select")  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
small: UI[Element] = mkElement("small")  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
source: UI[Element] = mkElement("source")  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
strong: UI[Element] = mkElement("strong")  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
sub: UI[Element] = mkElement("sub")  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
sup: UI[Element] = mkElement("sup")  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
table: UI[Element] = mkElement("table")  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
td: UI[Element] = mkElement("td")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
textarea: UI[Element] = mkElement("textarea")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
th: UI[Element] = mkElement("th")  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
thebase: UI[Element] = mkElement("base")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
thehtml: UI[Element] = mkElement("html")  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
span: UI[Element] = mkElement("span")  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
title_: UI[Element] = mkElement("title")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
tr: UI[Element] = mkElement("tr")  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
tt: UI[Element] = mkElement("tt")  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
ul: UI[Element] = mkElement("ul")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
underline: UI[Element] = mkElement("u")  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)
variable: UI[Element] = mkElement("var")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)
video: UI[Element] = mkElement("video")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)


__all__ = [  #108 (line in Coconut source)
    "addStyleSheet",  #109 (line in Coconut source)
    "address",  #110 (line in Coconut source)
    "anchor",  #111 (line in Coconut source)
    "a",  #112 (line in Coconut source)
    "applet",  #113 (line in Coconut source)
    "area",  #114 (line in Coconut source)
    "audio",  #115 (line in Coconut source)
    "basefont",  #116 (line in Coconut source)
    "big",  #117 (line in Coconut source)
    "blockquote",  #118 (line in Coconut source)
    "body",  #119 (line in Coconut source)
    "bold",  #120 (line in Coconut source)
    "br",  #121 (line in Coconut source)
    "button",  #122 (line in Coconut source)
    "canvas",  #123 (line in Coconut source)
    "caption",  #124 (line in Coconut source)
    "center",  #125 (line in Coconut source)
    "cite",  #126 (line in Coconut source)
    "code",  #127 (line in Coconut source)
    "ddef",  #128 (line in Coconut source)
    "define",  #129 (line in Coconut source)
    "div",  #130 (line in Coconut source)
    "new",  #131 (line in Coconut source)
    "dlist",  #132 (line in Coconut source)
    "dterm",  #133 (line in Coconut source)
    "emphasize",  #134 (line in Coconut source)
    "fieldset",  #135 (line in Coconut source)
    "font",  #136 (line in Coconut source)
    "form",  #137 (line in Coconut source)
    "frame",  #138 (line in Coconut source)
    "frameset",  #139 (line in Coconut source)
    "h1",  #140 (line in Coconut source)
    "h2",  #141 (line in Coconut source)
    "h3",  #142 (line in Coconut source)
    "h4",  #143 (line in Coconut source)
    "h5",  #144 (line in Coconut source)
    "h6",  #145 (line in Coconut source)
    "header",  #146 (line in Coconut source)
    "hr",  #147 (line in Coconut source)
    "image",  #148 (line in Coconut source)
    "img",  #149 (line in Coconut source)
    "input",  #150 (line in Coconut source)
    "italics",  #151 (line in Coconut source)
    "keyboard",  #152 (line in Coconut source)
    "label",  #153 (line in Coconut source)
    "legend",  #154 (line in Coconut source)
    "li",  #155 (line in Coconut source)
    "link",  #156 (line in Coconut source)
    "map",  #157 (line in Coconut source)
    "meta",  #158 (line in Coconut source)
    "noframes",  #159 (line in Coconut source)
    "olist",  #160 (line in Coconut source)
    "option",  #161 (line in Coconut source)
    "p",  #162 (line in Coconut source)
    "paragraph",  #163 (line in Coconut source)
    "param",  #164 (line in Coconut source)
    "pre",  #165 (line in Coconut source)
    "sample",  #166 (line in Coconut source)
    "select",  #167 (line in Coconut source)
    "small",  #168 (line in Coconut source)
    "source",  #169 (line in Coconut source)
    "strong",  #170 (line in Coconut source)
    "sub",  #171 (line in Coconut source)
    "sup",  #172 (line in Coconut source)
    "table",  #173 (line in Coconut source)
    "td",  #174 (line in Coconut source)
    "textarea",  #175 (line in Coconut source)
    "th",  #176 (line in Coconut source)
    "thebase",  #177 (line in Coconut source)
    "thehtml",  #178 (line in Coconut source)
    "span",  #179 (line in Coconut source)
    "title_",  #180 (line in Coconut source)
    "tr",  #181 (line in Coconut source)
    "tt",  #182 (line in Coconut source)
    "ul",  #183 (line in Coconut source)
    "underline",  #184 (line in Coconut source)
    "variable",  #185 (line in Coconut source)
    "video"]  #186 (line in Coconut source)
