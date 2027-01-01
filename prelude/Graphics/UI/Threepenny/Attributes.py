#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9bfd0a9e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/Attributes.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny.Attributes (the threepenny-gui package): an attribute
for each of HTML's, and some of what's only in a browser.

    UI.input |> set$(UI.type_, "checkbox") |> set$(UI.checked, True)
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



from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import Attr  #9 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import attr  #9 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import bimapAttr  #9 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import fromJQueryProp  #9 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import WriteAttr  #9 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Element  #12 (line in Coconut source)


#: checked :: Attr Element Bool
#: -- whether a checkbox is
checked: Attr[Element, bool] = fromJQueryProp("checked", (_coconut_complex_partial(_coconut.operator.is_, {1: True}, 2, ())), ident)  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)

#: enabled :: Attr Element Bool
enabled: Attr[Element, bool] = fromJQueryProp("disabled", (_coconut_complex_partial(_coconut.operator.is_, {1: False}, 2, ())), (_coconut.operator.not_))  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)

#: selection :: Attr Element (Maybe Int)
#: -- which option of a select is selected
selection: Attr[Element, Maybe[int]] = fromJQueryProp(  #24 (line in Coconut source)
    "selectedIndex", (lambda n: nothing if n in (-1, None) else Just(n)), _coconut_partial(maybe, -1, ident))  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def _int_attr(name: str) -> WriteAttr[Element, int]:  #29 (line in Coconut source)
    return _coconut_tail_call_of(bimapAttr)(str, ident, attr(name))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_attr)  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _empty_attr(name: str) -> WriteAttr[Element, bool]:  #32 (line in Coconut source)
    return _coconut_tail_call_of(bimapAttr)((lambda on: "1" if on else "0"), ident, attr(name))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_empty_attr)  #32 (line in Coconut source)


action: WriteAttr[Element, str] = attr("action")  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
align: WriteAttr[Element, str] = attr("align")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
alink: WriteAttr[Element, str] = attr("alink")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
alt: WriteAttr[Element, str] = attr("alt")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
altcode: WriteAttr[Element, str] = attr("altcode")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
archive: WriteAttr[Element, str] = attr("archive")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
background: WriteAttr[Element, str] = attr("background")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
base: WriteAttr[Element, str] = attr("base")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
bgcolor: WriteAttr[Element, str] = attr("bgcolor")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
border: WriteAttr[Element, int] = _int_attr("border")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
bordercolor: WriteAttr[Element, str] = attr("bordercolor")  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
cellpadding: WriteAttr[Element, int] = _int_attr("cellpadding")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
cellspacing: WriteAttr[Element, int] = _int_attr("cellspacing")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
checked_: WriteAttr[Element, bool] = _empty_attr("checked")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
clear_: WriteAttr[Element, str] = attr("clear")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
code_: WriteAttr[Element, str] = attr("code")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
codebase: WriteAttr[Element, str] = attr("codebase")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
color: WriteAttr[Element, str] = attr("color")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
cols: WriteAttr[Element, str] = attr("cols")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
colspan: WriteAttr[Element, int] = _int_attr("colspan")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
compact: WriteAttr[Element, bool] = _empty_attr("compact")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
content: WriteAttr[Element, str] = attr("content")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
coords: WriteAttr[Element, str] = attr("coords")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
enctype: WriteAttr[Element, str] = attr("enctype")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
face: WriteAttr[Element, str] = attr("face")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
for_: WriteAttr[Element, str] = attr("for")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
frameborder: WriteAttr[Element, int] = _int_attr("frameborder")  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
height: WriteAttr[Element, int] = _int_attr("height")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
href: WriteAttr[Element, str] = attr("href")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
hspace: WriteAttr[Element, int] = _int_attr("hspace")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
httpequiv: WriteAttr[Element, str] = attr("http-equiv")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
id_: WriteAttr[Element, str] = attr("id")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
ismap: WriteAttr[Element, bool] = _empty_attr("ismap")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
lang: WriteAttr[Element, str] = attr("lang")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
marginheight: WriteAttr[Element, int] = _int_attr("marginheight")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
marginwidth: WriteAttr[Element, int] = _int_attr("marginwidth")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
maxlength: WriteAttr[Element, int] = _int_attr("maxlength")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
method: WriteAttr[Element, str] = attr("method")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
multiple: WriteAttr[Element, bool] = _empty_attr("multiple")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
name: WriteAttr[Element, str] = attr("name")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
nohref: WriteAttr[Element, bool] = _empty_attr("nohref")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
noresize: WriteAttr[Element, bool] = _empty_attr("noresize")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
noshade: WriteAttr[Element, bool] = _empty_attr("noshade")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
nowrap: WriteAttr[Element, bool] = _empty_attr("nowrap")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
rel: WriteAttr[Element, str] = attr("rel")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
rev: WriteAttr[Element, str] = attr("rev")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
rows: WriteAttr[Element, str] = attr("rows")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
rowspan: WriteAttr[Element, int] = _int_attr("rowspan")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
rules: WriteAttr[Element, str] = attr("rules")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
scrolling: WriteAttr[Element, str] = attr("scrolling")  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
selected: WriteAttr[Element, bool] = _empty_attr("selected")  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
shape: WriteAttr[Element, str] = attr("shape")  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
size: WriteAttr[Element, str] = attr("size")  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
src: WriteAttr[Element, str] = attr("src")  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
target: WriteAttr[Element, str] = attr("target")  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
text_: WriteAttr[Element, str] = attr("text")  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
class_: WriteAttr[Element, str] = attr("class")  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
type_: WriteAttr[Element, str] = attr("type")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
title__: WriteAttr[Element, str] = attr("title")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
usemap: WriteAttr[Element, str] = attr("usemap")  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
valign: WriteAttr[Element, str] = attr("valign")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
version: WriteAttr[Element, str] = attr("version")  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
vlink: WriteAttr[Element, str] = attr("vlink")  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
vspace: WriteAttr[Element, int] = _int_attr("vspace")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
width: WriteAttr[Element, int] = _int_attr("width")  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)


__all__ = [  #103 (line in Coconut source)
    "checked",  #104 (line in Coconut source)
    "enabled",  #105 (line in Coconut source)
    "selection",  #106 (line in Coconut source)
    "action",  #107 (line in Coconut source)
    "align",  #108 (line in Coconut source)
    "alink",  #109 (line in Coconut source)
    "alt",  #110 (line in Coconut source)
    "altcode",  #111 (line in Coconut source)
    "archive",  #112 (line in Coconut source)
    "background",  #113 (line in Coconut source)
    "base",  #114 (line in Coconut source)
    "bgcolor",  #115 (line in Coconut source)
    "border",  #116 (line in Coconut source)
    "bordercolor",  #117 (line in Coconut source)
    "cellpadding",  #118 (line in Coconut source)
    "cellspacing",  #119 (line in Coconut source)
    "checked_",  #120 (line in Coconut source)
    "clear_",  #121 (line in Coconut source)
    "code_",  #122 (line in Coconut source)
    "codebase",  #123 (line in Coconut source)
    "color",  #124 (line in Coconut source)
    "cols",  #125 (line in Coconut source)
    "colspan",  #126 (line in Coconut source)
    "compact",  #127 (line in Coconut source)
    "content",  #128 (line in Coconut source)
    "coords",  #129 (line in Coconut source)
    "enctype",  #130 (line in Coconut source)
    "face",  #131 (line in Coconut source)
    "for_",  #132 (line in Coconut source)
    "frameborder",  #133 (line in Coconut source)
    "height",  #134 (line in Coconut source)
    "href",  #135 (line in Coconut source)
    "hspace",  #136 (line in Coconut source)
    "httpequiv",  #137 (line in Coconut source)
    "id_",  #138 (line in Coconut source)
    "ismap",  #139 (line in Coconut source)
    "lang",  #140 (line in Coconut source)
    "marginheight",  #141 (line in Coconut source)
    "marginwidth",  #142 (line in Coconut source)
    "maxlength",  #143 (line in Coconut source)
    "method",  #144 (line in Coconut source)
    "multiple",  #145 (line in Coconut source)
    "name",  #146 (line in Coconut source)
    "nohref",  #147 (line in Coconut source)
    "noresize",  #148 (line in Coconut source)
    "noshade",  #149 (line in Coconut source)
    "nowrap",  #150 (line in Coconut source)
    "rel",  #151 (line in Coconut source)
    "rev",  #152 (line in Coconut source)
    "rows",  #153 (line in Coconut source)
    "rowspan",  #154 (line in Coconut source)
    "rules",  #155 (line in Coconut source)
    "scrolling",  #156 (line in Coconut source)
    "selected",  #157 (line in Coconut source)
    "shape",  #158 (line in Coconut source)
    "size",  #159 (line in Coconut source)
    "src",  #160 (line in Coconut source)
    "target",  #161 (line in Coconut source)
    "text_",  #162 (line in Coconut source)
    "class_",  #163 (line in Coconut source)
    "type_",  #164 (line in Coconut source)
    "title__",  #165 (line in Coconut source)
    "usemap",  #166 (line in Coconut source)
    "valign",  #167 (line in Coconut source)
    "version",  #168 (line in Coconut source)
    "vlink",  #169 (line in Coconut source)
    "vspace",  #170 (line in Coconut source)
    "width"]  #171 (line in Coconut source)
