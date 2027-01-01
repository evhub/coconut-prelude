#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd7f369d1

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Hakyll/Web/Markdown.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Markdown: items that are written in Markdown, with Commonmark, in
place of the hakyll package's Hakyll.Web.Pandoc.

    match_("posts/*.md", route(setExtension("html")), compile_(markdownCompiler))

There are tables, footnotes, definition lists, math, and attributes, among
others: see hakyllSyntaxSpec. HTML files are left as they are.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.Commonmark import commonmarkWith  #13 (line in Coconut source)
from prelude.Commonmark import defaultSyntaxSpec  #13 (line in Coconut source)
from prelude.Commonmark import Html  #13 (line in Coconut source)
from prelude.Commonmark import renderHtml  #13 (line in Coconut source)
from prelude.Commonmark import SyntaxSpec  #13 (line in Coconut source)
from prelude.Commonmark.Extensions import attributesSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import autoIdentifiersSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import bracketedSpanSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import definitionListSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import fancyListSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import fencedDivSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import footnoteSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import implicitHeadingReferencesSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import mathSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import pipeTableSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import rawAttributeSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import smartPunctuationSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import strikethroughSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import subscriptSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import superscriptSpec  #20 (line in Coconut source)
from prelude.Commonmark.Extensions import taskListSpec  #20 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import cached  #38 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import getResourceBody  #38 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #39 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #39 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #40 (line in Coconut source)
from prelude.Hakyll.Web.FileType import itemFileType  #41 (line in Coconut source)
from prelude.Hakyll.Web.FileType import Markdown  #41 (line in Coconut source)
from prelude.Hakyll.Web.FileType import PlainText  #41 (line in Coconut source)
from prelude.Hakyll.Web.FileType import Html as _HtmlFile  #42 (line in Coconut source)

#: hakyllSyntaxSpec :: SyntaxSpec
#: -- what's allowed: about what Pandoc's Markdown has, with quotes and dashes
#: --  that are made into the right ones
hakyllSyntaxSpec: SyntaxSpec = reduce(lambda x, y: x.__mappend__(y), [  #47 (line in Coconut source)
    smartPunctuationSpec,  #48 (line in Coconut source)
    attributesSpec,  #49 (line in Coconut source)
    rawAttributeSpec,  #50 (line in Coconut source)
    fencedDivSpec,  #51 (line in Coconut source)
    bracketedSpanSpec,  #52 (line in Coconut source)
    strikethroughSpec,  #53 (line in Coconut source)
    superscriptSpec,  #54 (line in Coconut source)
    subscriptSpec,  #55 (line in Coconut source)
    mathSpec,  #56 (line in Coconut source)
    pipeTableSpec,  #57 (line in Coconut source)
    footnoteSpec,  #58 (line in Coconut source)
    definitionListSpec,  #59 (line in Coconut source)
    fancyListSpec,  #60 (line in Coconut source)
    taskListSpec,  #61 (line in Coconut source)
    autoIdentifiersSpec,  #62 (line in Coconut source)
    implicitHeadingReferencesSpec,  #63 (line in Coconut source)
    defaultSyntaxSpec])  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def renderMarkdown(item: Item[str]) -> Compiler[Item[str]]:  #68 (line in Coconut source)
    """
    renderMarkdown :: Item String -> Compiler (Item String)
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(renderMarkdownWith)(hakyllSyntaxSpec, item)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderMarkdown)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def renderMarkdownWith(spec: SyntaxSpec, item: Item[str]) -> Compiler[Item[str]]:  #75 (line in Coconut source)
    """
    renderMarkdownWith :: SyntaxSpec -> Item String -> Compiler (Item String)
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(renderMarkdownWithTransformM)(spec, Compiler.__pure__, item)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderMarkdownWith)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def renderMarkdownWithTransform(  #82 (line in Coconut source)
    spec: SyntaxSpec,  #83 (line in Coconut source)
    func: _coconut.typing.Callable[[Html], Html],  #84 (line in Coconut source)
    item: Item[str]  #85 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #86 (line in Coconut source)
    """
    renderMarkdownWithTransform :: SyntaxSpec -> (Html -> Html) -> Item String -> Compiler (Item String)
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(renderMarkdownWithTransformM)(spec, _coconut_base_compose(func, (Compiler.__pure__, 0, False)), item)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderMarkdownWithTransform)  #82 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def renderMarkdownWithTransformM(  #93 (line in Coconut source)
    spec: SyntaxSpec,  #94 (line in Coconut source)
    func: _coconut.typing.Callable[[Html], Compiler[Html]],  #95 (line in Coconut source)
    item: Item[str]  #96 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #97 (line in Coconut source)
    """
    renderMarkdownWithTransformM :: SyntaxSpec -> (Html -> Compiler Html) -> Item String -> Compiler (Item String)
    """  #100 (line in Coconut source)
    _coconut_case_match_to_0 = itemFileType(item)  #101 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #102 (line in Coconut source)
    _coconut_case_match_check_0 = True  #102 (line in Coconut source)
    if _coconut_case_match_check_0:  #102 (line in Coconut source)
        _coconut_case_match_check_0 = False  #102 (line in Coconut source)
        if not _coconut_case_match_check_0:  #102 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Markdown if TYPE_CHECKING or _coconut_type(Markdown) is _coconut_type else _coconut_checkable(Markdown)):  #102 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Markdown, 'Markdown', 0)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #102 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #102 (line in Coconut source)

        if not _coconut_case_match_check_0:  #102 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, PlainText if TYPE_CHECKING or _coconut_type(PlainText) is _coconut_type else _coconut_checkable(PlainText)):  #102 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, PlainText, 'PlainText', 0)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #102 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #102 (line in Coconut source)

    if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_parsed(spec, item).__bind__(lambda html: asCompiler(func(html))).__fmap__)(  #103 (line in Coconut source)
            lambda html: item.__fmap__(lambda _: renderHtml(html)))  #104 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _HtmlFile if TYPE_CHECKING or _coconut_type(_HtmlFile) is _coconut_type else _coconut_checkable(_HtmlFile)):  #106 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, _HtmlFile, '_HtmlFile', 0)  # type: _coconut_matched_fields  #106 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #106 (line in Coconut source)
                _coconut_case_match_check_0 = True  #106 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
            return _coconut_tail_call_of(Compiler.__pure__)(item)  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            other = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_0, (_coconut.unhandled_data_type(Markdown, 0)[0] or Markdown, _coconut.unhandled_data_type(PlainText, 0)[0] or PlainText, _coconut.unhandled_data_type(_HtmlFile, 0)[0] or _HtmlFile))  #108 (line in Coconut source)
        other = _coconut_case_match_to_0  #108 (line in Coconut source)
        return _coconut_tail_call_of(Compiler.__fail__)(  #109 (line in Coconut source)
            f"Hakyll.Web.Markdown: I don't know how to read a file of the type {show(other)} "  #110 (line in Coconut source)
            + f"for: {show(item.itemIdentifier)}")  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderMarkdownWithTransformM)  #93 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _parsed(spec: SyntaxSpec, item: Item[str]) -> Compiler[Html]:  #115 (line in Coconut source)
    return _coconut_tail_call_of((either))(  #116 (line in Coconut source)
        lambda err: Compiler.__fail__(f"Hakyll.Web.Markdown: parse failed: {err}"),  #117 (line in Coconut source)
        Compiler.__pure__,  #118 (line in Coconut source)
        commonmarkWith(Html, spec, show(item.itemIdentifier), item.itemBody))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def markdownCompilerWith(spec: SyntaxSpec) -> Compiler[Item[str]]:  #122 (line in Coconut source)
    """
    markdownCompilerWith :: SyntaxSpec -> Compiler (Item String)
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(getResourceBody.__bind__)(_coconut_partial(renderMarkdownWith, spec))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdownCompilerWith)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def markdownCompilerWithTransform(  #129 (line in Coconut source)
    spec: SyntaxSpec,  #130 (line in Coconut source)
    func: _coconut.typing.Callable[[Html], Html]  #131 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #132 (line in Coconut source)
    """
    markdownCompilerWithTransform :: SyntaxSpec -> (Html -> Html) -> Compiler (Item String)
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(getResourceBody.__bind__)(_coconut_partial(renderMarkdownWithTransform, spec, func))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdownCompilerWithTransform)  #129 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def markdownCompilerWithTransformM(  #139 (line in Coconut source)
    spec: SyntaxSpec,  #140 (line in Coconut source)
    func: _coconut.typing.Callable[[Html], Compiler[Html]]  #141 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #142 (line in Coconut source)
    """
    markdownCompilerWithTransformM :: SyntaxSpec -> (Html -> Compiler Html) -> Compiler (Item String)
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(getResourceBody.__bind__)(_coconut_partial(renderMarkdownWithTransformM, spec, func))  #146 (line in Coconut source)


#: markdownCompiler :: Compiler (Item String)
#: -- HTML from the file with the item's name
if not TYPE_CHECKING: _coconut_lazy_annotate_def(markdownCompilerWithTransformM)  #139 (line in Coconut source)


markdownCompiler: Compiler[Item[str]] = cached(  #151 (line in Coconut source)
    "Hakyll.Web.Markdown.markdownCompiler", markdownCompilerWith(hakyllSyntaxSpec))  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


__all__ = [  #156 (line in Coconut source)
    "hakyllSyntaxSpec",  #157 (line in Coconut source)
    "renderMarkdown",  #158 (line in Coconut source)
    "renderMarkdownWith",  #159 (line in Coconut source)
    "renderMarkdownWithTransform",  #160 (line in Coconut source)
    "renderMarkdownWithTransformM",  #161 (line in Coconut source)
    "markdownCompilerWith",  #162 (line in Coconut source)
    "markdownCompilerWithTransform",  #163 (line in Coconut source)
    "markdownCompilerWithTransformM",  #164 (line in Coconut source)
    "markdownCompiler"]  #165 (line in Coconut source)
