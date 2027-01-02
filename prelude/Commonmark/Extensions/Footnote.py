#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde73bdbd

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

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
from prelude.Commonmark.Inlines import InlineParser  #36 (line in Coconut source)
from prelude.Commonmark.Inlines import getReferenceMap  #36 (line in Coconut source)
from prelude.Commonmark.Inlines import pEscaped  #36 (line in Coconut source)
from prelude.Commonmark.Inlines import startsWith  #36 (line in Coconut source)
from prelude.Commonmark.Inlines import withAttributes  #36 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import ReferenceMap  #43 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import insertReference  #43 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import lookupReference  #43 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #48 (line in Coconut source)
from prelude.Commonmark.Tokens import LineEnd  #49 (line in Coconut source)
from prelude.Commonmark.Tokens import SourcePos  #49 (line in Coconut source)
from prelude.Commonmark.Tokens import Symbol  #49 (line in Coconut source)
from prelude.Commonmark.Tokens import Tok  #49 (line in Coconut source)
from prelude.Commonmark.Tokens import untokenize  #49 (line in Coconut source)
from prelude.Commonmark.TokParsers import anyTok  #50 (line in Coconut source)
from prelude.Commonmark.TokParsers import gobbleSpaces  #50 (line in Coconut source)
from prelude.Commonmark.TokParsers import guard_  #50 (line in Coconut source)
from prelude.Commonmark.TokParsers import lineEnd  #50 (line in Coconut source)
from prelude.Commonmark.TokParsers import nonindentSpaces  #50 (line in Coconut source)
from prelude.Commonmark.TokParsers import satisfyTok  #50 (line in Coconut source)
from prelude.Commonmark.TokParsers import skipSpaces  #50 (line in Coconut source)
from prelude.Commonmark.TokParsers import symbol  #50 (line in Coconut source)
from prelude.Commonmark.TokParsers import withRaw  #50 (line in Coconut source)
from prelude.Commonmark.Types import noContent  #61 (line in Coconut source)
from prelude.Data.Graph import flattenSCC  #62 (line in Coconut source)
from prelude.Data.Graph import stronglyConnComp  #62 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #63 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #63 (line in Coconut source)
from prelude.Text.Parsec import getPosition  #63 (line in Coconut source)
from prelude.Text.Parsec import getState  #63 (line in Coconut source)
from prelude.Text.Parsec import lazy  #63 (line in Coconut source)
from prelude.Text.Parsec import lookAhead  #63 (line in Coconut source)
from prelude.Text.Parsec import many  #63 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #63 (line in Coconut source)
from prelude.Text.Parsec import parserZero  #63 (line in Coconut source)
from prelude.Text.Parsec import runParser  #63 (line in Coconut source)
from prelude.Text.Parsec import try_  #63 (line in Coconut source)


@overloaded  #78 (line in Coconut source)
@_coconut_tco  #79 (line in Coconut source)
@_coconut_lazy_annotated  #79 (line in Coconut source)
def footnote(contents: T.Any, number: int, name: str) -> T.Any:  #79 (line in Coconut source)
    """
    footnote :: HasFootnote il bl => Int -> Text -> bl -> bl
    -- but what it says is first here, whose type implements this with __footnote__
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasFootnote", contents)  #84 (line in Coconut source)



@overloaded  #87 (line in Coconut source)
@_coconut_tco  #88 (line in Coconut source)
@_coconut_lazy_annotated  #88 (line in Coconut source)
def footnoteList(tp: T.Any, notes: T.List[T.Any]) -> T.Any:  #88 (line in Coconut source)
    """
    footnoteList :: HasFootnote il bl => [bl] -> bl
    -- first, it's given the type of the result, which implements this with a
    --  static method __footnoteList__
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasFootnote", tp)  #94 (line in Coconut source)



@overloaded  #97 (line in Coconut source)
@_coconut_tco  #98 (line in Coconut source)
@_coconut_lazy_annotated  #98 (line in Coconut source)
def footnoteRef(contents: T.Any, number: str, name: str) -> T.Any:  #98 (line in Coconut source)
    """
    footnoteRef :: HasFootnote il bl => Text -> Text -> bl -> il
    -- but what the note says is first here, whose type implements this with
    --  __footnoteRef__
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasFootnote", contents)  #104 (line in Coconut source)



_nl: Html = htmlRaw("\n")  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)


@instance(Html)  #110 (line in Coconut source)
class _HtmlFootnote():  #111 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def __footnote__(self: T.Any, number: int, name: str) -> Html:  #112 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(("class", "footnote"), addAttribute(("id", "fn-" + name), htmlBlock("div", mconcat([  #113 (line in Coconut source)
            _nl,  #114 (line in Coconut source)
            addAttribute(("class", "footnote-number"), htmlBlock("div", mconcat([  #115 (line in Coconut source)
                _nl,  #116 (line in Coconut source)
                addAttribute(  #117 (line in Coconut source)
                    ("href", "#fnref-" + name), htmlInline("a", htmlText(str(number)))),  #118 (line in Coconut source)
                _nl]))),  #120 (line in Coconut source)
            addAttribute(  #122 (line in Coconut source)
                ("class", "footnote-contents"), htmlBlock("div", mconcat([_nl, self])))]))))  #123 (line in Coconut source)


    @staticmethod  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __footnoteList__(notes: T.List[Html]) -> Html:  #128 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(  #129 (line in Coconut source)
            ("class", "footnotes"), htmlBlock("section", mconcat([_nl, *notes])))  #130 (line in Coconut source)


    @_coconut_tco  #133 (line in Coconut source)
    def __footnoteRef__(self: T.Any, number: str, name: str) -> Html:  #133 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(("class", "footnote-ref"), htmlInline("sup", addAttribute(  #134 (line in Coconut source)
            ("href", "#fn-" + name),  #135 (line in Coconut source)
            addAttribute(("id", "fnref-" + name), htmlInline("a", htmlText(number))))))  #136 (line in Coconut source)


    # What the reference map has for a footnote. It's rendered once all of the
    #  references are known, those that it uses before it:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #134 (line in Coconut source)

class FootnoteDef(_coconut.NamedTuple("FootnoteDef", [("noteNumber", 'int'), ("noteName", 'str'), ("noteUses", 'T.List[str]'), ("noteContents", '_coconut.typing.Callable[[ReferenceMap], Either[ParseError, T.Any]]')])):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('noteNumber', 'noteName', 'noteUses', 'noteContents')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        noteNumber: int  #144 (line in Coconut source)
        noteName: str  #144 (line in Coconut source)
        noteUses: T.List[str]  #144 (line in Coconut source)
        noteContents: _coconut.typing.Callable[[ReferenceMap], Either[ParseError, T.Any]]  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (noteNumber, noteName, noteUses, noteContents,) = _coconut.data_field_getters(4)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('noteNumber', 'noteName', 'noteUses', 'noteContents'))  #144 (line in Coconut source)


class FootnoteRendered(_coconut.NamedTuple("FootnoteRendered", [("renderedNumber", 'int'), ("renderedContents", 'T.Any')])):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('renderedNumber', 'renderedContents')  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        renderedNumber: int  #152 (line in Coconut source)
        renderedContents: T.Any  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (renderedNumber, renderedContents,) = _coconut.data_field_getters(2)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('renderedNumber', 'renderedContents'))  #152 (line in Coconut source)

class FootnoteInProgress(_coconut.collections.namedtuple("FootnoteInProgress", ())):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ()  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)



def _is_name(text: str) -> bool:  #157 (line in Coconut source)
    return (text.startswith("^") and bool(text[1:].strip(" \t")) and "\n" not in text)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_name)  #157 (line in Coconut source)


@lazy  #162 (line in Coconut source)
@do  #163 (line in Coconut source)
@_coconut_lazy_annotated  #164 (line in Coconut source)
async def _label() -> Parsec[str]:  #164 (line in Coconut source)
    await symbol("[")  #165 (line in Coconut source)
    _, toks = await withRaw(many(pEscaped.__alt__(  #166 (line in Coconut source)
        satisfyTok(  #167 (line in Coconut source)
            lambda tok: tok.tokContents not in (  #168 (line in Coconut source)
                "]", "["  #169 (line in Coconut source)
            ) and not (isinstance)(tok.tokType, LineEnd)))))  #170 (line in Coconut source)
    await symbol("]")  #173 (line in Coconut source)
    text = untokenize(toks)  #174 (line in Coconut source)
    await guard_(_is_name(text))  #175 (line in Coconut source)
    return pure(text[1:])  #176 (line in Coconut source)



_footnote_label: Parsec[str] = try_(_label)  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)


@lazy  #182 (line in Coconut source)
@do  #183 (line in Coconut source)
@_coconut_lazy_annotated  #184 (line in Coconut source)
async def _start() -> BlockParser[BlockStartResult]:  #184 (line in Coconut source)
    await nonindentSpaces  #185 (line in Coconut source)
    pos = await getPosition  #186 (line in Coconut source)
    name = await _footnote_label  #187 (line in Coconut source)
    await symbol(":")  #188 (line in Coconut source)
    st = await getState  #189 (line in Coconut source)
    number = st.counters.get("footnote", 1)  #190 (line in Coconut source)
    await _modify(counters=st.counters | {"footnote": number + 1})  #191 (line in Coconut source)
    await addNodeToStack(_new_node(footnoteBlockSpec, pos, blockData=(number, name)))  #192 (line in Coconut source)
    return pure(BlockStartMatch())  #193 (line in Coconut source)



@do  #196 (line in Coconut source)
@_coconut_lazy_annotated  #197 (line in Coconut source)
async def _continue(node: BlockNode) -> BlockParser[(_coconut.typing.Tuple[SourcePos, BlockNode])]:  #197 (line in Coconut source)
    await gobbleSpaces(4).__fmap__(const(())).__alt__(  #198 (line in Coconut source)
        skipSpaces.__bind__(lambda _: lookAhead(lineEnd)).__fmap__(const(())))  #199 (line in Coconut source)
    pos = await getPosition  #201 (line in Coconut source)
    return pure((pos, node))  #202 (line in Coconut source)



def _all_toks(node: BlockNode) -> T.List[Tok]:  #205 (line in Coconut source)
    return ((list)(  #210 (line in Coconut source)
        (flatten)(  #209 (line in Coconut source)
        (map)(getBlockText,  #208 (line in Coconut source)
        (_blocks_of)([node,])))))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_toks)  #205 (line in Coconut source)


def _uses(toks: T.List[Tok]) -> T.List[str]:  #214 (line in Coconut source)
    """The footnotes that something refers to."""  #215 (line in Coconut source)
    _coconut_case_match_to_0 = runParser(  #216 (line in Coconut source)
        many(_footnote_label.__alt__(anyTok.__fmap__(const(None)))), (), "", toks)  #217 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #219 (line in Coconut source)
    if TYPE_CHECKING:  #219 (line in Coconut source)
        _coconut_match_set_name_names = _coconut.unmatched  #219 (line in Coconut source)
        names = _coconut.unmatched  #219 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #219 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #219 (line in Coconut source)
            _coconut_match_set_name_names = _coconut_match_temp_0[0]  #219 (line in Coconut source)
            _coconut_case_match_check_0 = True  #219 (line in Coconut source)
    if _coconut_case_match_check_0:  #219 (line in Coconut source)
        names = _coconut_match_set_name_names  #219 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #219 (line in Coconut source)
        return [name for name in names if name is not None]  #219 (line in Coconut source)
    return []  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uses)  #214 (line in Coconut source)


@do  #223 (line in Coconut source)
@_coconut_lazy_annotated  #224 (line in Coconut source)
async def _end(node: BlockNode, parent: BlockNode) -> BlockParser[BlockNode]:  #224 (line in Coconut source)
    st = await getState  #225 (line in Coconut source)
    number, name = node.rootLabel.blockData  #226 (line in Coconut source)
    ordered = _closed(node)  #227 (line in Coconut source)

    @_coconut_tco  #229 (line in Coconut source)
    def contents(refs: ReferenceMap) -> Either[ParseError, T.Any]:  #229 (line in Coconut source)
        return _coconut_tail_call_of(runParser)(_render_all(ordered), st._replace(referenceMap=refs), "source", [])  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(contents, None, lambda: {"ReferenceMap": lambda: ReferenceMap, "Either": lambda: Either, "ParseError": lambda: ParseError, "T": lambda: T})  #229 (line in Coconut source)


    note = FootnoteDef(number, name, _uses(_all_toks(node)), contents)  #232 (line in Coconut source)
    await _modify(referenceMap=insertReference(name, note, st.referenceMap))  #233 (line in Coconut source)
    return pure(parent)  #234 (line in Coconut source)



footnoteBlockSpec = BlockSpec(  #237 (line in Coconut source)
    "Footnote",  #238 (line in Coconut source)
    try_(_start),  #239 (line in Coconut source)
    _render_all,  #240 (line in Coconut source)
    _coconut_partial(nonindentedStart, [Symbol("["),]),  #241 (line in Coconut source)
    const(True),  #242 (line in Coconut source)
    blockContinue=lambda node: try_(_continue(node)),  #243 (line in Coconut source)
    blockFinalize=_end)  #244 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def _rendered(  #248 (line in Coconut source)
    name: str,  #249 (line in Coconut source)
    note: FootnoteDef,  #250 (line in Coconut source)
    refs: ReferenceMap  #251 (line in Coconut source)
    ) -> Either[ParseError, T.Any]:  #252 (line in Coconut source)
    return _coconut_tail_call_of(note.noteContents)(insertReference(name, FootnoteInProgress(), refs))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #248 (line in Coconut source)


@lazy  #256 (line in Coconut source)
@do  #257 (line in Coconut source)
@_coconut_lazy_annotated  #258 (line in Coconut source)
async def _reference() -> InlineParser[T.Any]:  #258 (line in Coconut source)
    name = await _footnote_label  #259 (line in Coconut source)
    refs = await getReferenceMap  #260 (line in Coconut source)
    # (one in the footnote itself is only text)
    await guard_(not (isinstance)(lookupReference(FootnoteInProgress, name, refs), Just))  #262 (line in Coconut source)
    _coconut_case_match_to_1 = lookupReference(FootnoteRendered, name, refs)  #263 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #264 (line in Coconut source)
    if TYPE_CHECKING:  #264 (line in Coconut source)
        _coconut_match_set_name_done = _coconut.unmatched  #264 (line in Coconut source)
        done = _coconut.unmatched  #264 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #264 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #264 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_match_temp_1[0]  #264 (line in Coconut source)
            _coconut_case_match_check_1 = True  #264 (line in Coconut source)
    if _coconut_case_match_check_1:  #264 (line in Coconut source)
        done = _coconut_match_set_name_done  #264 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #264 (line in Coconut source)
        return pure(  #265 (line in Coconut source)
            footnoteRef(done.renderedContents, str(done.renderedNumber), name))  #266 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #268 (line in Coconut source)
        pass  #269 (line in Coconut source)
    _coconut_case_match_to_2 = lookupReference(FootnoteDef, name, refs)  #270 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #271 (line in Coconut source)
    if TYPE_CHECKING:  #271 (line in Coconut source)
        _coconut_match_set_name_note = _coconut.unmatched  #271 (line in Coconut source)
        note = _coconut.unmatched  #271 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #271 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #271 (line in Coconut source)
            _coconut_match_set_name_note = _coconut_match_temp_2[0]  #271 (line in Coconut source)
            _coconut_case_match_check_2 = True  #271 (line in Coconut source)
    if _coconut_case_match_check_2:  #271 (line in Coconut source)
        note = _coconut_match_set_name_note  #271 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #271 (line in Coconut source)
        _coconut_case_match_to_3 = _rendered(name, note, refs)  #272 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #273 (line in Coconut source)
        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #273 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut.unmatched  #273 (line in Coconut source)
            contents = _coconut.unmatched  #273 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #273 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_3, Right, 'Right', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #273 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_match_temp_3[0]  #273 (line in Coconut source)
                _coconut_case_match_check_3 = True  #273 (line in Coconut source)
        if _coconut_case_match_check_3:  #273 (line in Coconut source)
            contents = _coconut_match_set_name_contents  #273 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #273 (line in Coconut source)
            return pure(footnoteRef(contents, str(note.noteNumber), name))  #274 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #275 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #275 (line in Coconut source)
                err = _coconut.unmatched  #275 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #275 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #275 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_4[0]  #275 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #275 (line in Coconut source)
            if _coconut_case_match_check_3:  #275 (line in Coconut source)
                err = _coconut_match_set_name_err  #275 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #275 (line in Coconut source)
                return parserFail(str(err))  #276 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #272 (line in Coconut source)
                    _coconut.match_already_handled()  #272 (line in Coconut source)
                else:  #272 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_3)  #272 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_3)  #272 (line in Coconut source)

    else:  #277 (line in Coconut source)
        return parserZero  #278 (line in Coconut source)



@lazy  #281 (line in Coconut source)
@do  #282 (line in Coconut source)
@_coconut_lazy_annotated  #283 (line in Coconut source)
async def _add_footnotes() -> BlockParser[T.Any]:  #283 (line in Coconut source)
    st: BPState = await getState  #284 (line in Coconut source)
    output = await getBlockOutput  #285 (line in Coconut source)
    refs = st.referenceMap  #286 (line in Coconut source)
    found = [lookupReference(FootnoteDef, name, refs) for name in refs.unReferenceMap]  #287 (line in Coconut source)
    notes = sorted([note.x for note in found if (isinstance)(note, Just)], key=((lambda _coconut_obj: _coconut_obj.noteNumber) if TYPE_CHECKING else _coconut.operator.attrgetter("noteNumber")))  #288 (line in Coconut source)
    # (this can be there twice, if the extension is)
    if not notes or "footnote:listAdded" in st.counters:  #290 (line in Coconut source)
        return pure(noContent(output))  #291 (line in Coconut source)
    components = stronglyConnComp([  #292 (line in Coconut source)
        (note, _normal(note.noteName), list(map(_normal, note.noteUses)))  #293 (line in Coconut source)
        for note in notes])  #294 (line in Coconut source)
    done = await _render_notes(  #296 (line in Coconut source)
        [note for component in components for note in flattenSCC(component)], refs)  #297 (line in Coconut source)
    await _modify(referenceMap=done, counters=st.counters | {"footnote:listAdded": True})  #299 (line in Coconut source)
    rendered = [lookupReference(FootnoteRendered, note.noteName, done) for note in notes]  #300 (line in Coconut source)
    return pure(footnoteList(output, [  #301 (line in Coconut source)
        footnote(x.x.renderedContents, note.noteNumber, note.noteName)  #302 (line in Coconut source)
        for note, x in zip(notes, rendered) if (isinstance)(x, Just)]))  #303 (line in Coconut source)



@_coconut_tco  #307 (line in Coconut source)
def _normal(text: str) -> str:  #307 (line in Coconut source)
    return _coconut_tail_call_of(" ".join(text.split()).casefold)()  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal)  #307 (line in Coconut source)


@do  #310 (line in Coconut source)
@_coconut_lazy_annotated  #311 (line in Coconut source)
async def _render_notes(  #311 (line in Coconut source)
    notes: T.List[FootnoteDef],  #312 (line in Coconut source)
    refs: ReferenceMap  #313 (line in Coconut source)
    ) -> BlockParser[ReferenceMap]:  #314 (line in Coconut source)
    if not notes:  #315 (line in Coconut source)
        return pure(refs)  #316 (line in Coconut source)
    note = notes[0]  #317 (line in Coconut source)
    _coconut_case_match_to_4 = _rendered(note.noteName, note, refs)  #318 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #319 (line in Coconut source)
    if TYPE_CHECKING:  #319 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #319 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #319 (line in Coconut source)
        contents = _coconut.unmatched  #319 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #319 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #319 (line in Coconut source)
            _coconut_match_set_name_contents = _coconut_match_temp_5[0]  #319 (line in Coconut source)
            _coconut_case_match_check_4 = True  #319 (line in Coconut source)
    if _coconut_case_match_check_4:  #319 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #319 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #319 (line in Coconut source)
        return _render_notes(  #320 (line in Coconut source)
            notes[1:],  #321 (line in Coconut source)
            insertReference(  #322 (line in Coconut source)
                note.noteName, FootnoteRendered(note.noteNumber, contents), refs))  #323 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #326 (line in Coconut source)
        if TYPE_CHECKING:  #326 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #326 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #326 (line in Coconut source)
            err = _coconut.unmatched  #326 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #326 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #326 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_6[0]  #326 (line in Coconut source)
                _coconut_case_match_check_4 = True  #326 (line in Coconut source)
        if _coconut_case_match_check_4:  #326 (line in Coconut source)
            err = _coconut_match_set_name_err  #326 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #326 (line in Coconut source)
            return parserFail(str(err))  #327 (line in Coconut source)


    #: footnoteSpec :: (Monad m, IsBlock il bl, IsInline il, HasFootnote il bl) => SyntaxSpec m il bl
    if _coconut_case_match_check_4 is False:  #318 (line in Coconut source)
        if TYPE_CHECKING:  #318 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #318 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #318 (line in Coconut source)
                _coconut.match_already_handled()  #318 (line in Coconut source)
            else:  #318 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #318 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #318 (line in Coconut source)


footnoteSpec = SyntaxSpec(  #331 (line in Coconut source)
    syntaxBlockSpecs=[footnoteBlockSpec,],  #332 (line in Coconut source)
    syntaxInlineParsers=[startsWith([Symbol("["),], withAttributes(try_(_reference))),],  #333 (line in Coconut source)
    syntaxFinalParsers=[_add_footnotes,])  #334 (line in Coconut source)


__all__ = [  #338 (line in Coconut source)
    "footnote",  #339 (line in Coconut source)
    "footnoteList",  #340 (line in Coconut source)
    "footnoteRef",  #341 (line in Coconut source)
    "FootnoteDef",  #342 (line in Coconut source)
    "FootnoteRendered",  #343 (line in Coconut source)
    "FootnoteInProgress",  #344 (line in Coconut source)
    "footnoteBlockSpec",  #345 (line in Coconut source)
    "footnoteSpec"]  #346 (line in Coconut source)
