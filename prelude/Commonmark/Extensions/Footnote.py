#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20cb5632

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Commonmark/Extensions/Footnote.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Extensions.Footnote: "[^1]", and what it says in "[^1]: …".
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import mconcat  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.instances import instance  #9 (line in Coconut source)
from prelude.base.instances import noInstance  #9 (line in Coconut source)
from prelude.base.instances import overloaded  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Commonmark.Blocks import BPState  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockNode  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockParser  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockSpec  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartMatch  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import BlockStartResult  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import addNodeToStack  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import getBlockOutput  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import getBlockText  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import nonindentedStart  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _blocks_of  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _closed  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _modify  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _new_node  #11 (line in Coconut source)
from prelude.Commonmark.Blocks import _render_all  #11 (line in Coconut source)
from prelude.Commonmark.Html import Html  #28 (line in Coconut source)
from prelude.Commonmark.Html import addAttribute  #28 (line in Coconut source)
from prelude.Commonmark.Html import htmlBlock  #28 (line in Coconut source)
from prelude.Commonmark.Html import htmlInline  #28 (line in Coconut source)
from prelude.Commonmark.Html import htmlRaw  #28 (line in Coconut source)
from prelude.Commonmark.Html import htmlText  #28 (line in Coconut source)
from prelude.Commonmark.Inlines import InlineParser  #29 (line in Coconut source)
from prelude.Commonmark.Inlines import getReferenceMap  #29 (line in Coconut source)
from prelude.Commonmark.Inlines import pEscaped  #29 (line in Coconut source)
from prelude.Commonmark.Inlines import startsWith  #29 (line in Coconut source)
from prelude.Commonmark.Inlines import withAttributes  #29 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import ReferenceMap  #30 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import insertReference  #30 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import lookupReference  #30 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #31 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #32 (line in Coconut source)
from prelude.Commonmark.Tokens import SourcePos  #32 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #32 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #32 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #32 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleSpaces  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import lineEnd  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import nonindentSpaces  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipSpaces  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #33 (line in Coconut source)
from prelude.Commonmark.TokParsers import withRaw  #33 (line in Coconut source)
from prelude.Commonmark.Types import noContent  #44 (line in Coconut source)
from prelude.Data.Graph import flattenSCC  #45 (line in Coconut source)
from prelude.Data.Graph import stronglyConnComp  #45 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #46 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #46 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #46 (line in Coconut source)
from prelude.Text.Parsec import getState  #46 (line in Coconut source)
from prelude.Text.Parsec import lazy  #46 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #46 (line in Coconut source)
from prelude.Text.Parsec import many  #46 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #46 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #46 (line in Coconut source)
from prelude.Text.Parsec import runParser  #46 (line in Coconut source)
from prelude.Text.Parsec import try_  #46 (line in Coconut source)


@overloaded  #61 (line in Coconut source)
@_coconut_tco  #62 (line in Coconut source)
def footnote(contents: T.Any, number: int, name: str) -> T.Any:  #62 (line in Coconut source)
    """
    footnote :: HasFootnote il bl => Int -> Text -> bl -> bl
    -- but what it says is first here, whose type implements this with __footnote__
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasFootnote", contents)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footnote)  #61 (line in Coconut source)


@overloaded  #70 (line in Coconut source)
@_coconut_tco  #71 (line in Coconut source)
def footnoteList(tp: T.Any, notes: T.List[T.Any]) -> T.Any:  #71 (line in Coconut source)
    """
    footnoteList :: HasFootnote il bl => [bl] -> bl
    -- first, it's given the type of the result, which implements this with a
    --  static method __footnoteList__
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasFootnote", tp)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footnoteList)  #70 (line in Coconut source)


@overloaded  #80 (line in Coconut source)
@_coconut_tco  #81 (line in Coconut source)
def footnoteRef(contents: T.Any, number: str, name: str) -> T.Any:  #81 (line in Coconut source)
    """
    footnoteRef :: HasFootnote il bl => Text -> Text -> bl -> il
    -- but what the note says is first here, whose type implements this with
    --  __footnoteRef__
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasFootnote", contents)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footnoteRef)  #80 (line in Coconut source)


_nl: Html = htmlRaw("\n")  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


@instance(Html)  #93 (line in Coconut source)
class _HtmlFootnote():  #94 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def __footnote__(self: T.Any, number: int, name: str) -> Html:  #95 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(("class", "footnote"), addAttribute(("id", "fn-" + name), htmlBlock("div", mconcat([  #96 (line in Coconut source)
            _nl,  #97 (line in Coconut source)
            addAttribute(("class", "footnote-number"), htmlBlock("div", mconcat([  #98 (line in Coconut source)
                _nl, addAttribute(("href", "#fnref-" + name), htmlInline("a", htmlText(str(number)))), _nl]))),  #99 (line in Coconut source)
            addAttribute(("class", "footnote-contents"), htmlBlock("div", mconcat([_nl, self])))]))))  #101 (line in Coconut source)


    @staticmethod  #104 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def __footnoteList__(notes: T.List[Html]) -> Html:  #105 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(("class", "footnotes"), htmlBlock("section", mconcat([_nl, *notes])))  #106 (line in Coconut source)


    @_coconut_tco  #108 (line in Coconut source)
    def __footnoteRef__(self: T.Any, number: str, name: str) -> Html:  #108 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(("class", "footnote-ref"), htmlInline("sup", addAttribute(  #109 (line in Coconut source)
            ("href", "#fn-" + name), addAttribute(("id", "fnref-" + name), htmlInline("a", htmlText(number))))))  #110 (line in Coconut source)


# What the reference map has for a footnote. It's rendered once all of the
#  references are known, those that it uses before it:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #109 (line in Coconut source)

class FootnoteDef(_coconut.typing.NamedTuple("FootnoteDef", [("noteNumber", 'int'), ("noteName", 'str'), ("noteUses", 'T.List[str]'), ("noteContents", '_coconut.typing.Callable[[ReferenceMap], Either[ParseError, T.Any]]')])):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('noteNumber', 'noteName', 'noteUses', 'noteContents')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        noteNumber: int  #118 (line in Coconut source)
        noteName: str  #118 (line in Coconut source)
        noteUses: T.List[str]  #118 (line in Coconut source)
        noteContents: _coconut.typing.Callable[[ReferenceMap], Either[ParseError, T.Any]]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (noteNumber, noteName, noteUses, noteContents,) = _coconut.data_field_getters(4)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('noteNumber', 'noteName', 'noteUses', 'noteContents'))  #118 (line in Coconut source)

class FootnoteRendered(_coconut.typing.NamedTuple("FootnoteRendered", [("renderedNumber", 'int'), ("renderedContents", 'T.Any')])):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('renderedNumber', 'renderedContents')  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        renderedNumber: int  #122 (line in Coconut source)
        renderedContents: T.Any  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (renderedNumber, renderedContents,) = _coconut.data_field_getters(2)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('renderedNumber', 'renderedContents'))  #122 (line in Coconut source)

class FootnoteInProgress(_coconut.collections.namedtuple("FootnoteInProgress", ())):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ()  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)



def _is_name(text: str) -> bool:  #127 (line in Coconut source)
    return text.startswith("^") and bool(text[1:].strip(" \t")) and "\n" not in text  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_name)  #127 (line in Coconut source)


@lazy  #130 (line in Coconut source)
@do  #131 (line in Coconut source)
async def _label() -> Parsec[str]:  #132 (line in Coconut source)
    await symbol("[")  #133 (line in Coconut source)
    _, toks = await withRaw(many(pEscaped.__alt__(  #134 (line in Coconut source)
        satisfyTok(lambda tok: tok.tokContents not in ("]", "[") and not (isinstance)(tok.tokType, LineEnd)))))  #135 (line in Coconut source)
    await symbol("]")  #137 (line in Coconut source)
    text = untokenize(toks)  #138 (line in Coconut source)
    await guard_(_is_name(text))  #139 (line in Coconut source)
    return pure(text[1:])  #140 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_label)  #130 (line in Coconut source)


_footnote_label: Parsec[str] = try_(_label)  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


@lazy  #146 (line in Coconut source)
@do  #147 (line in Coconut source)
async def _start() -> BlockParser[BlockStartResult]:  #148 (line in Coconut source)
    await nonindentSpaces  #149 (line in Coconut source)
    pos = await getPosition  #150 (line in Coconut source)
    name = await _footnote_label  #151 (line in Coconut source)
    await symbol(":")  #152 (line in Coconut source)
    st = await getState  #153 (line in Coconut source)
    number = st.counters.get("footnote", 1)  #154 (line in Coconut source)
    await _modify(counters=st.counters | {"footnote": number + 1})  #155 (line in Coconut source)
    await addNodeToStack(_new_node(footnoteBlockSpec, pos, blockData=(number, name)))  #156 (line in Coconut source)
    return pure(BlockStartMatch())  #157 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #146 (line in Coconut source)


@do  #160 (line in Coconut source)
async def _continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #161 (line in Coconut source)
    await gobbleSpaces(4).__fmap__(const(())).__alt__(  #162 (line in Coconut source)
        skipSpaces.__bind__(lambda _: lookAhead(lineEnd)).__fmap__(const(())))  #163 (line in Coconut source)
    pos = await getPosition  #165 (line in Coconut source)
    return pure((pos, node))  #166 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #160 (line in Coconut source)


def _all_toks(node: BlockNode) -> T.List[Tok]:  #169 (line in Coconut source)
    return list(flatten(map(getBlockText, _blocks_of([node,]))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_toks)  #169 (line in Coconut source)


def _uses(toks: T.List[Tok]) -> T.List[str]:  #172 (line in Coconut source)
    """The footnotes that something refers to."""  #173 (line in Coconut source)
    _coconut_case_match_to_0 = runParser(many(_footnote_label.__alt__(anyTok.__fmap__(const(None)))), (), "", toks)  #174 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_match_set_name_names = _coconut_sentinel  #175 (line in Coconut source)
        names = _coconut_sentinel  #175 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #175 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #175 (line in Coconut source)
            _coconut_match_set_name_names = _coconut_match_temp_0[0]  #175 (line in Coconut source)
            _coconut_case_match_check_0 = True  #175 (line in Coconut source)
    if _coconut_case_match_check_0:  #175 (line in Coconut source)
        names = _coconut_match_set_name_names  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
        return [name for name in names if name is not None]  #175 (line in Coconut source)
    return []  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uses)  #172 (line in Coconut source)


@do  #179 (line in Coconut source)
async def _end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #180 (line in Coconut source)
    st = await getState  #181 (line in Coconut source)
    number, name = node.rootLabel.blockData  #182 (line in Coconut source)
    ordered = _closed(node)  #183 (line in Coconut source)

    @_coconut_tco  #185 (line in Coconut source)
    def contents(refs: ReferenceMap) -> Either[ParseError, T.Any]:  #185 (line in Coconut source)
        return _coconut_tail_call_of(runParser)(_render_all(ordered), st._replace(referenceMap=refs), "source", [])  #186 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(contents, None, lambda: {"ReferenceMap": lambda: ReferenceMap, "Either": lambda: Either, "ParseError": lambda: ParseError, "T": lambda: T})  #185 (line in Coconut source)


    note = FootnoteDef(number, name, _uses(_all_toks(node)), contents)  #188 (line in Coconut source)
    await _modify(referenceMap=insertReference(name, note, st.referenceMap))  #189 (line in Coconut source)
    return pure(parent)  #190 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #179 (line in Coconut source)


footnoteBlockSpec = BlockSpec(  #193 (line in Coconut source)
    "Footnote",  #194 (line in Coconut source)
    try_(_start),  #195 (line in Coconut source)
    _render_all,  #196 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("["),]),  #197 (line in Coconut source)
    const(True),  #198 (line in Coconut source)
    blockContinue=lambda node: try_(_continue(node)),  #199 (line in Coconut source)
    blockFinalize=_end)  #200 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def _rendered(name: str, note: FootnoteDef, refs: ReferenceMap) -> Either[ParseError, T.Any]:  #204 (line in Coconut source)
    return _coconut_tail_call_of(note.noteContents)(insertReference(name, FootnoteInProgress(), refs))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #204 (line in Coconut source)


@lazy  #208 (line in Coconut source)
@do  #209 (line in Coconut source)
async def _reference() -> InlineParser[T.Any]:  #210 (line in Coconut source)
    name = await _footnote_label  #211 (line in Coconut source)
    refs = await getReferenceMap  #212 (line in Coconut source)
# (one in the footnote itself is only text)
    await guard_(not (isinstance)(lookupReference(FootnoteInProgress, name, refs), Just))  #214 (line in Coconut source)
    _coconut_case_match_to_1 = lookupReference(FootnoteRendered, name, refs)  #215 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #216 (line in Coconut source)
    if TYPE_CHECKING:  #216 (line in Coconut source)
        _coconut_match_set_name_done = _coconut_sentinel  #216 (line in Coconut source)
        done = _coconut_sentinel  #216 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #216 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #216 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_match_temp_1[0]  #216 (line in Coconut source)
            _coconut_case_match_check_1 = True  #216 (line in Coconut source)
    if _coconut_case_match_check_1:  #216 (line in Coconut source)
        done = _coconut_match_set_name_done  #216 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #216 (line in Coconut source)
        return pure(footnoteRef(done.renderedContents, str(done.renderedNumber), name))  #217 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #218 (line in Coconut source)
        pass  #219 (line in Coconut source)
    _coconut_case_match_to_2 = lookupReference(FootnoteDef, name, refs)  #220 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #221 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_match_set_name_note = _coconut_sentinel  #221 (line in Coconut source)
        note = _coconut_sentinel  #221 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #221 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #221 (line in Coconut source)
            _coconut_match_set_name_note = _coconut_match_temp_2[0]  #221 (line in Coconut source)
            _coconut_case_match_check_2 = True  #221 (line in Coconut source)
    if _coconut_case_match_check_2:  #221 (line in Coconut source)
        note = _coconut_match_set_name_note  #221 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #221 (line in Coconut source)
        _coconut_case_match_to_3 = _rendered(name, note, refs)  #222 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #223 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_sentinel  #223 (line in Coconut source)
            contents = _coconut_sentinel  #223 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Right):  #223 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #223 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_3[0]  #223 (line in Coconut source)
                _coconut_case_match_check_3 = True  #223 (line in Coconut source)
        if _coconut_case_match_check_3:  #223 (line in Coconut source)
            contents = _coconut_match_set_name_contents  #223 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #223 (line in Coconut source)
            return pure(footnoteRef(contents, str(note.noteNumber), name))  #224 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #225 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #225 (line in Coconut source)
                err = _coconut_sentinel  #225 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Left):  #225 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #225 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_4[0]  #225 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #225 (line in Coconut source)
            if _coconut_case_match_check_3:  #225 (line in Coconut source)
                err = _coconut_match_set_name_err  #225 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #225 (line in Coconut source)
                return parserFail(str(err))  #226 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #222 (line in Coconut source)
                    _coconut.match_already_handled()  #222 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #222 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #222 (line in Coconut source)

    else:  #227 (line in Coconut source)
        return parserZero  #228 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference)  #208 (line in Coconut source)


@lazy  #231 (line in Coconut source)
@do  #232 (line in Coconut source)
async def _add_footnotes() -> BlockParser[T.Any]:  #233 (line in Coconut source)
    st: BPState = await getState  #234 (line in Coconut source)
    output = await getBlockOutput  #235 (line in Coconut source)
    refs = st.referenceMap  #236 (line in Coconut source)
    found = [lookupReference(FootnoteDef, name, refs) for name in refs.unReferenceMap]  #237 (line in Coconut source)
    notes = sorted([note.x for note in found if (isinstance)(note, Just)], key=((lambda _coconut_obj: _coconut_obj.noteNumber) if TYPE_CHECKING else _coconut.operator.attrgetter("noteNumber")))  #238 (line in Coconut source)
# (this can be there twice, if the extension is)
    if not notes or "footnote:listAdded" in st.counters:  #240 (line in Coconut source)
        return pure(noContent(output))  #241 (line in Coconut source)
    components = stronglyConnComp([  #242 (line in Coconut source)
        (note, _normal(note.noteName), list(map(_normal, note.noteUses))) for note in notes])  #243 (line in Coconut source)
    done = await _render_notes([note for component in components for note in flattenSCC(component)], refs)  #245 (line in Coconut source)
    await _modify(referenceMap=done, counters=st.counters | {"footnote:listAdded": True})  #246 (line in Coconut source)
    rendered = [lookupReference(FootnoteRendered, note.noteName, done) for note in notes]  #247 (line in Coconut source)
    return pure(footnoteList(output, [  #248 (line in Coconut source)
        footnote(x.x.renderedContents, note.noteNumber, note.noteName)  #249 (line in Coconut source)
        for note, x in zip(notes, rendered) if (isinstance)(x, Just)]))  #250 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_footnotes)  #231 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _normal(text: str) -> str:  #254 (line in Coconut source)
    return _coconut_tail_call_of(" ".join(text.split()).casefold)()  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal)  #254 (line in Coconut source)


@do  #257 (line in Coconut source)
async def _render_notes(notes: T.List[FootnoteDef], refs: ReferenceMap) -> BlockParser[ReferenceMap]:  #258 (line in Coconut source)
    if not notes:  #259 (line in Coconut source)
        return pure(refs)  #260 (line in Coconut source)
    note = notes[0]  #261 (line in Coconut source)
    _coconut_case_match_to_4 = _rendered(note.noteName, note, refs)  #262 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #263 (line in Coconut source)
    if TYPE_CHECKING:  #263 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #263 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #263 (line in Coconut source)
        contents = _coconut_sentinel  #263 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right):  #263 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #263 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_5[0]  #263 (line in Coconut source)
            _coconut_case_match_check_4 = True  #263 (line in Coconut source)
    if _coconut_case_match_check_4:  #263 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #263 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #263 (line in Coconut source)
        return _render_notes(  #264 (line in Coconut source)
            notes[1:], insertReference(note.noteName, FootnoteRendered(note.noteNumber, contents), refs))  #265 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #267 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #267 (line in Coconut source)
            err = _coconut_sentinel  #267 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Left):  #267 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #267 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_6[0]  #267 (line in Coconut source)
                _coconut_case_match_check_4 = True  #267 (line in Coconut source)
        if _coconut_case_match_check_4:  #267 (line in Coconut source)
            err = _coconut_match_set_name_err  #267 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #267 (line in Coconut source)
            return parserFail(str(err))  #268 (line in Coconut source)


#: footnoteSpec :: (Monad m, IsBlock il bl, IsInline il, HasFootnote il bl) => SyntaxSpec m il bl
    if _coconut_case_match_check_4 is False:  #262 (line in Coconut source)
        if TYPE_CHECKING:  #262 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #262 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #262 (line in Coconut source)
                _coconut.match_already_handled()  #262 (line in Coconut source)
            else:  #262 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #262 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_notes)  #257 (line in Coconut source)


footnoteSpec = SyntaxSpec(  #272 (line in Coconut source)
    syntaxBlockSpecs=[footnoteBlockSpec,],  #273 (line in Coconut source)
    syntaxInlineParsers=[startsWith([Symbol("["),], withAttributes(try_(_reference))),],  #274 (line in Coconut source)
    syntaxFinalParsers=[_add_footnotes,])  #275 (line in Coconut source)


__all__ = [  #279 (line in Coconut source)
    "footnote",  #280 (line in Coconut source)
    "footnoteList",  #281 (line in Coconut source)
    "footnoteRef",  #282 (line in Coconut source)
    "FootnoteDef",  #283 (line in Coconut source)
    "FootnoteRendered",  #284 (line in Coconut source)
    "FootnoteInProgress",  #285 (line in Coconut source)
    "footnoteBlockSpec",  #286 (line in Coconut source)
    "footnoteSpec"]  #287 (line in Coconut source)
