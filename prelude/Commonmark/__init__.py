#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4fae635

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Commonmark/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark: CommonMark, the standard Markdown, parsed to HTML or to anything
else that has its class methods (the commonmark package):
    commonmark(Html, "input", "*Hello*").__fmap__(renderHtml) == Right("<p><em>Hello</em></p>\\n")
What a document can have in it is a value, so that extensions, such as those of
Commonmark.Extensions, are added to it with (<>).
"""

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



from prelude.Commonmark.Html import addAttribute  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import escapeHtml  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import escapeURI  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import Html  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import htmlBlock  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import HtmlConcat  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import HtmlElement  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import htmlInline  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import HtmlNull  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import HtmlRaw  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import htmlRaw  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import HtmlText  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import htmlText  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import RangedHtml  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Html import renderHtml  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Commonmark.Parser import commonmark  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Commonmark.Parser import commonmarkWith  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Commonmark.Parser import parseCommonmarkWith  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Commonmark.Parser import ParseError  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Commonmark.SourceMap import addName  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Commonmark.SourceMap import runWithSourceMap  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Commonmark.SourceMap import SourceMap  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Commonmark.SourceMap import WithSourceMap  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Commonmark.SourceMap import withSourceMap  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Commonmark.Syntax import defaultSyntaxSpec  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Commonmark.Tokens import comparePos  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import posEq  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import posLE  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import posLT  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import Spaces  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import tokenize  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import TokType  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import UnicodeSpace  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Tokens import WordChars  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Commonmark.Types import addAttributes  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import Attribute  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import Attributes  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import blockQuote  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import BulletList  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import code  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import codeBlock  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import Decimal  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import DelimiterType  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import emph  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import entity  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import EnumeratorType  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import escapedChar  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import Format  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import heading  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import image  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import lineBreak  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import link  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import list_  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import ListSpacing  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import ListType  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import LooseList  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import LowerAlpha  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import LowerRoman  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import noContent  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import OneParen  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import OrderedList  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import paragraph  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import Period  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import plain  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import prettyRange  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import ranged  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import rawBlock  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import rawInline  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import referenceLinkDefinition  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import softBreak  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import SourceRange  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import str_  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import strong  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import thematicBreak  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import TightList  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import toPlainText  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import TwoParens  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import UpperAlpha  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Commonmark.Types import UpperRoman  # NOQA (re-exported)  #58 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "addAttribute",  #108 (line in Coconut source)
    "escapeHtml",  #109 (line in Coconut source)
    "escapeURI",  #110 (line in Coconut source)
    "Html",  #111 (line in Coconut source)
    "htmlBlock",  #112 (line in Coconut source)
    "HtmlConcat",  #113 (line in Coconut source)
    "HtmlElement",  #114 (line in Coconut source)
    "htmlInline",  #115 (line in Coconut source)
    "HtmlNull",  #116 (line in Coconut source)
    "HtmlRaw",  #117 (line in Coconut source)
    "htmlRaw",  #118 (line in Coconut source)
    "HtmlText",  #119 (line in Coconut source)
    "htmlText",  #120 (line in Coconut source)
    "RangedHtml",  #121 (line in Coconut source)
    "renderHtml",  #122 (line in Coconut source)
    "commonmark",  #123 (line in Coconut source)
    "commonmarkWith",  #124 (line in Coconut source)
    "parseCommonmarkWith",  #125 (line in Coconut source)
    "ParseError",  #126 (line in Coconut source)
    "addName",  #127 (line in Coconut source)
    "runWithSourceMap",  #128 (line in Coconut source)
    "SourceMap",  #129 (line in Coconut source)
    "WithSourceMap",  #130 (line in Coconut source)
    "withSourceMap",  #131 (line in Coconut source)
    "defaultSyntaxSpec",  #132 (line in Coconut source)
    "SyntaxSpec",  #133 (line in Coconut source)
    "comparePos",  #134 (line in Coconut source)
    "LineEnd",  #135 (line in Coconut source)
    "posEq",  #136 (line in Coconut source)
    "posLE",  #137 (line in Coconut source)
    "posLT",  #138 (line in Coconut source)
    "Spaces",  #139 (line in Coconut source)
    "Symbol",  #140 (line in Coconut source)
    "Tok",  #141 (line in Coconut source)
    "tokenize",  #142 (line in Coconut source)
    "TokType",  #143 (line in Coconut source)
    "UnicodeSpace",  #144 (line in Coconut source)
    "untokenize",  #145 (line in Coconut source)
    "WordChars",  #146 (line in Coconut source)
    "addAttributes",  #147 (line in Coconut source)
    "Attribute",  #148 (line in Coconut source)
    "Attributes",  #149 (line in Coconut source)
    "blockQuote",  #150 (line in Coconut source)
    "BulletList",  #151 (line in Coconut source)
    "code",  #152 (line in Coconut source)
    "codeBlock",  #153 (line in Coconut source)
    "Decimal",  #154 (line in Coconut source)
    "DelimiterType",  #155 (line in Coconut source)
    "emph",  #156 (line in Coconut source)
    "entity",  #157 (line in Coconut source)
    "EnumeratorType",  #158 (line in Coconut source)
    "escapedChar",  #159 (line in Coconut source)
    "Format",  #160 (line in Coconut source)
    "heading",  #161 (line in Coconut source)
    "image",  #162 (line in Coconut source)
    "lineBreak",  #163 (line in Coconut source)
    "link",  #164 (line in Coconut source)
    "list_",  #165 (line in Coconut source)
    "ListSpacing",  #166 (line in Coconut source)
    "ListType",  #167 (line in Coconut source)
    "LooseList",  #168 (line in Coconut source)
    "LowerAlpha",  #169 (line in Coconut source)
    "LowerRoman",  #170 (line in Coconut source)
    "noContent",  #171 (line in Coconut source)
    "OneParen",  #172 (line in Coconut source)
    "OrderedList",  #173 (line in Coconut source)
    "paragraph",  #174 (line in Coconut source)
    "Period",  #175 (line in Coconut source)
    "plain",  #176 (line in Coconut source)
    "prettyRange",  #177 (line in Coconut source)
    "ranged",  #178 (line in Coconut source)
    "rawBlock",  #179 (line in Coconut source)
    "rawInline",  #180 (line in Coconut source)
    "referenceLinkDefinition",  #181 (line in Coconut source)
    "softBreak",  #182 (line in Coconut source)
    "SourceRange",  #183 (line in Coconut source)
    "str_",  #184 (line in Coconut source)
    "strong",  #185 (line in Coconut source)
    "thematicBreak",  #186 (line in Coconut source)
    "TightList",  #187 (line in Coconut source)
    "toPlainText",  #188 (line in Coconut source)
    "TwoParens",  #189 (line in Coconut source)
    "UpperAlpha",  #190 (line in Coconut source)
    "UpperRoman"]  #191 (line in Coconut source)
