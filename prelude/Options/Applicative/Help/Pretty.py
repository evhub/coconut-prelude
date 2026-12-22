#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaab83fe5

# Compiled with Coconut version 3.4.0-post_dev14
# This file was compiled from ../../../../prelude-source/Options/Applicative/Help/Pretty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Options.Applicative.Help.Pretty: Prettyprinter and its terminal styles, with
the layouts that help texts are made of.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.Prettyprinter import Doc  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import pretty  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import viaShow  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import unsafeViaShow  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import emptyDoc  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import hardline  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import line  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import line_  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import softline  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import softline_  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import group  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import flatAlt  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import nest  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import column  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import nesting  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import pageWidth  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import align  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import hang  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import indent  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import spaces  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import width  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import fill  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import fillBreak  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import concatWith  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import hsep  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import vsep  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import fillSep  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import sep  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import hcat  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import vcat  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import fillCat  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import cat  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import punctuate  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import enclose  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import surround  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import encloseSep  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import list  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import tupled  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import plural  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import squotes  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import dquotes  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import parens  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import angles  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import brackets  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import braces  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import lparen  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import rparen  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import langle  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import rangle  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import lbracket  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import rbracket  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import lbrace  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import rbrace  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import squote  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import dquote  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import semi  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import colon  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import comma  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import space  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import dot  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import slash  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import backslash  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import equals  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import pipe  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import annotate  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import alterAnnotations  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import unAnnotate  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import reAnnotate  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import PageWidth  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import AvailablePerLine  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import Unbounded  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import LayoutOptions  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import defaultLayoutOptions  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import SimpleDoc  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import SimpleDocStream  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import SText  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import SLine  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import SAnnPush  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import SAnnPop  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import layoutPretty  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import layoutSmart  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import layoutCompact  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import renderString  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import alterAnnotationsS  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import reAnnotateS  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import unAnnotateS  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import removeTrailingWhitespace  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import FusionDepth  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import Shallow  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import Deep  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import fuse  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Prettyprinter import _coconut_op_U3c_U2b_U3e  #101 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import AnsiStyle  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Black  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Red  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Green  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Yellow  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Blue  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Magenta  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import Cyan  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import White  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import color  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import colorDull  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import bgColor  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import bgColorDull  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import bold  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import italicized  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import underlined  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import renderStrict  # NOQA (re-exported)  #102 (line in Coconut source)
from prelude.Prettyprinter.Render.Terminal import putDoc  # NOQA (re-exported)  #102 (line in Coconut source)


#: linebreak :: Doc
linebreak: Doc = line_  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


def above(x: T.Any, y: T.Any) -> Doc:  #128 (line in Coconut source)
    """
    (.$.) :: Doc -> Doc -> Doc
    """  #131 (line in Coconut source)
    return pretty(x) + line + y  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(above)  #128 (line in Coconut source)


def softly(x: T.Any, y: T.Any) -> Doc:  #135 (line in Coconut source)
    """
    (</>) :: Doc -> Doc -> Doc
    """  #138 (line in Coconut source)
    return pretty(x) + softline + y  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(softly)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def ifElseAtRoot(at_root: _coconut.typing.Callable[[Doc], Doc], elsewhere: _coconut.typing.Callable[[Doc], Doc], doc: Doc) -> Doc:  #142 (line in Coconut source)
    """
    ifElseAtRoot :: (Doc -> Doc) -> (Doc -> Doc) -> Doc -> Doc
    -- at_root(doc) at the start of the nesting level, and elsewhere(doc) if not
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(nesting)(lambda i: column(lambda j: at_root(doc) if i == j else elsewhere(doc)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifElseAtRoot)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def ifNotAtRoot(func: _coconut.typing.Callable[[Doc], Doc], doc: Doc) -> Doc:  #150 (line in Coconut source)
    """
    ifNotAtRoot :: (Doc -> Doc) -> Doc -> Doc
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(ifElseAtRoot)(ident, func, doc)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifNotAtRoot)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def ifAtRoot(func: _coconut.typing.Callable[[Doc], Doc], doc: Doc) -> Doc:  #157 (line in Coconut source)
    """
    ifAtRoot :: (Doc -> Doc) -> Doc -> Doc
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(ifElseAtRoot)(func, ident, doc)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifAtRoot)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def groupOrNestLine(doc: Doc) -> Doc:  #164 (line in Coconut source)
    """
    groupOrNestLine :: Doc -> Doc
    -- doc on the rest of this line if it fits, or else nested on the next
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(group)(ifNotAtRoot((_coconut_left_section(_coconut.operator.add, linebreak)), nest(2, doc)))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupOrNestLine)  #164 (line in Coconut source)


def altSep(x: Doc, y: Doc) -> Doc:  #172 (line in Coconut source)
    """
    altSep :: Doc -> Doc -> Doc
    -- x | y, with a line break after the | if it's needed
    """  #176 (line in Coconut source)
    return group(((_coconut_op_U3c_U2b_U3e)(x, "|")) + line) + group(linebreak) + y  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altSep)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def hangAtIfOver(i: int, j: int, doc: Doc) -> Doc:  #180 (line in Coconut source)
    """
    hangAtIfOver :: Int -> Int -> Doc -> Doc
    -- doc, aligned if this is column j or earlier, or else indented by i on
    --  the next line
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(column)(lambda k: align(doc) if k <= j else linebreak + ifAtRoot(_coconut_partial(indent, i), doc))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hangAtIfOver)  #180 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def renderPretty(ribbon: float, columns: int, doc: Doc) -> SimpleDocStream:  #189 (line in Coconut source)
    """
    renderPretty :: Double -> Int -> Doc -> SimpleDocStream AnsiStyle
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(layoutPretty)(LayoutOptions(AvailablePerLine(columns, ribbon)), doc)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderPretty)  #189 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def prettyString(ribbon: float, columns: int, doc: Doc) -> str:  #196 (line in Coconut source)
    """
    prettyString :: Double -> Int -> Doc -> String
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(renderStrict)(renderPretty(ribbon, columns, doc))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyString)  #196 (line in Coconut source)


__all__ = ["linebreak", "above", "softly", "ifElseAtRoot", "ifNotAtRoot", "ifAtRoot", "groupOrNestLine", "altSep", "hangAtIfOver", "renderPretty", "prettyString", "AnsiStyle", "Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White", "color", "colorDull", "bgColor", "bgColorDull", "bold", "italicized", "underlined", "Doc", "pretty", "viaShow", "unsafeViaShow", "emptyDoc", "hardline", "line", "line_", "softline", "softline_", "group", "flatAlt", "nest", "column", "nesting", "pageWidth", "align", "hang", "indent", "spaces", "width", "fill", "fillBreak", "concatWith", "hsep", "vsep", "fillSep", "sep", "hcat", "vcat", "fillCat", "cat", "punctuate", "enclose", "surround", "encloseSep", "list", "tupled", "plural", "squotes", "dquotes", "parens", "angles", "brackets", "braces", "lparen", "rparen", "langle", "rangle", "lbracket", "rbracket", "lbrace", "rbrace", "squote", "dquote", "semi", "colon", "comma", "space", "dot", "slash", "backslash", "equals", "pipe", "annotate", "alterAnnotations", "unAnnotate", "reAnnotate", "PageWidth", "AvailablePerLine", "Unbounded", "LayoutOptions", "defaultLayoutOptions", "SimpleDoc", "SimpleDocStream", "SText", "SLine", "SAnnPush", "SAnnPop", "layoutPretty", "layoutSmart", "layoutCompact", "renderString", "renderStrict", "putDoc", "alterAnnotationsS", "reAnnotateS", "unAnnotateS", "removeTrailingWhitespace", "FusionDepth", "Shallow", "Deep", "fuse", "_coconut_op_U3c_U2b_U3e"]  #203 (line in Coconut source)
